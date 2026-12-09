#!/usr/bin/env python3
"""Checks that this repository holds no game data. Runs on every push and pull
request (.github/workflows/check.yml); run it yourself before you commit:

    python3 scripts/check_no_game_data.py

What it checks, for every file git tracks (or would commit):
- nothing from work/ (generated from your disc), no a2t.local.json (your paths)
- only text files of the kinds this repo uses (.json .md .txt .py .yml),
  no binary content (disc images, archives, patches, pictures, sound)
- translation files hold only ID, translated text, status, a short hash of
  the original (src), author, date and an optional note: no original text
- glossary terms are terms (a few words), not lines from the game

- free text (Markdown, translator notes, glossary notes) holds no quoted
  English sentences: a quote of three or more words that reads as English is
  taken for a line from the game. Describe how a character talks instead,
  or give our own German line.

The quote check is a heuristic: it catches quoted lines, not paraphrased or
unquoted ones. Research and notes must not quote the game at all
(see CONTRIBUTING.md).
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT_SUFFIXES = {".json", ".md", ".txt", ".py", ".yml", ".yaml"}
TEXT_NAMES = {".gitignore", ".gitattributes", "LICENSE", "CLAUDE.md"}
MAX_BYTES = 4 * 1024 * 1024
UNIT_KEYS = {"text", "status", "src", "by", "date", "note"}
UNIT_ID = re.compile(r"^[a-z0-9]+-[0-9a-z]+$")
SRC_HASH = re.compile(r"^[0-9a-f]{8}$")
TERM_MAX_WORDS = 8
TERM_MAX_CHARS = 80
QUOTE = re.compile(r'["\u201c\u201e]([^"\u201c\u201d\u201e\n]{3,})["\u201c\u201d]')
ENGLISH = re.compile(r"\b(the|you|you're|is|are|was|that|what|i|i'm|i'll|i'd|don't|it's|of|to|your|"
                     r"we|this|my|me|be|it|not|have|can|will|shall|for|with|on|just|all|"
                     r"please|thank|let's|there|here|did|gonna|wanna)\b", re.I)
GERMAN = re.compile(r"[äöüÄÖÜß]|\b(der|die|das|und|ich|du|nicht|ist|sie|wir|ein|eine|zu|mit)\b")
QUOTE_MIN_WORDS = 3


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                         cwd=ROOT, check=True, capture_output=True, text=True).stdout
    return [f for f in out.splitlines() if f and (ROOT / f).is_file()]


def check_file(rel: str, errors: list[str]) -> None:
    p = ROOT / rel
    parts = Path(rel).parts
    if parts[0] == "work":
        errors.append(f"{rel}: work/ is generated from your disc and must never be committed")
        return
    if p.name == "a2t.local.json":
        errors.append(f"{rel}: holds your local disc paths, keep it out of git")
        return
    if p.suffix.lower() not in TEXT_SUFFIXES and p.name not in TEXT_NAMES:
        errors.append(f"{rel}: file type not allowed here (only text: {', '.join(sorted(TEXT_SUFFIXES))})")
        return
    data = p.read_bytes()
    if len(data) > MAX_BYTES:
        errors.append(f"{rel}: {len(data)} bytes, larger than any file this repo needs")
    if b"\0" in data:
        errors.append(f"{rel}: binary content")
        return
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        errors.append(f"{rel}: not UTF-8 text")
        return
    if p.suffix == ".md":
        check_quotes(rel, data.decode("utf-8"), errors)
    if p.suffix == ".json":
        try:
            doc = json.loads(data)
        except json.JSONDecodeError as e:
            errors.append(f"{rel}: invalid JSON ({e})")
            return
        check_quotes(rel, "\n".join(free_text(doc)), errors)
        if parts[0] == "translations":
            check_translations(rel, doc, errors)
        elif rel == "glossary.json":
            check_glossary(rel, doc, errors)


def check_translations(rel: str, doc, errors: list[str]) -> None:
    if not isinstance(doc, dict):
        errors.append(f"{rel}: expected an object of id -> line")
        return
    for uid, u in doc.items():
        if not UNIT_ID.match(uid):
            errors.append(f"{rel}: {uid}: unexpected id")
        if not isinstance(u, dict):
            errors.append(f"{rel}: {uid}: expected an object")
            continue
        extra = set(u) - UNIT_KEYS
        if extra:
            errors.append(f"{rel}: {uid}: fields not allowed (could carry original text): {', '.join(sorted(extra))}")
        if "src" in u and not SRC_HASH.match(str(u["src"])):
            errors.append(f"{rel}: {uid}: src must be the 8-digit hash of the original, not the original")


def english_quotes(text: str) -> list[str]:
    """Quoted passages that read as English sentences (lines from the game)."""
    found = []
    for line in text.splitlines():
        if "http" in line:
            continue
        for m in QUOTE.finditer(line):
            q = m.group(1)
            if (len(q.split()) >= QUOTE_MIN_WORDS and len(ENGLISH.findall(q)) >= 2
                    and not GERMAN.search(q)):
                found.append(q)
    return found


# JSON fields that hold a translation or a term, not free text about the game
NOT_FREE_TEXT = {"text", "term", "de", "en", "src", "by", "date", "status", "kind"}


def free_text(doc, key: str = "") -> list[str]:
    """String values of a JSON document that are notes (free text)."""
    if isinstance(doc, dict):
        return [s for k, v in doc.items() for s in free_text(v, k)]
    if isinstance(doc, list):
        return [s for v in doc for s in free_text(v, key)]
    if isinstance(doc, str) and key not in NOT_FREE_TEXT:
        return [doc]
    return []


def check_quotes(rel: str, text: str, errors: list[str]) -> None:
    if rel.startswith("scripts/") or rel.startswith(".github/"):
        return
    for q in english_quotes(text):
        errors.append(f"{rel}: quotes {q[:50]!r}: looks like a line from the game; "
                      f"describe it or give our German line instead")


def check_glossary(rel: str, doc, errors: list[str]) -> None:
    for t in doc.get("terms", []):
        term = str(t.get("term", ""))
        parts = term.split(" / ")     # a list of names ("Soldier A / Soldier B") is many terms
        if any(len(x) > TERM_MAX_CHARS or len(x.split()) > TERM_MAX_WORDS for x in parts):
            errors.append(f"{rel}: term {term[:40]!r}...: longer than a term, looks like a line from the game")


def main() -> int:
    errors: list[str] = []
    files = tracked_files()
    for rel in files:
        check_file(rel, errors)
    if errors:
        print("Game data check FAILED. This repository must hold no data from the game:")
        for e in errors:
            print("  " + e)
        return 1
    print(f"Game data check passed: {len(files)} files, no game data found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
