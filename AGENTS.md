# Xenosaga translations – instructions for AI agents

## Rule number one: no game data

Never commit, push, paste into an issue or pull request, or attach to a release
anything that comes from the game: original text (not even quoted lines),
graphics, sound, program files, disc bytes, disc images, or anything from a
project's `work/` folder (it is generated from the user's disc and gitignored).
Translations hold only ID, translated text, status and a short hash of the
original. Language packs are made with `a2t pack`, which refuses patches that
carry original bytes. When in doubt, leave it out and ask the user.

This repo holds translations only. The tool and the full guide are in
agent2translate, next to this repo: read `../agent2translate/AGENTS.md` first.

- Run `a2t` from this folder: `../agent2translate/bin/a2t ...` (it finds `a2t.json` here).
- Style guide: `style/<lang>.md` (German: `style/de.md`). Story and character voices:
  `research/*.md`. Glossary: `a2t glossary list`.
- Never commit anything from `work/` and never put original game text into
  `translations/`, `glossary.json` notes or `research/`: it comes from the user's disc.
