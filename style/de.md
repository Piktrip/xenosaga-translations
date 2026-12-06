# Styleguide Deutsch – Xenosaga-Trilogie

Gilt für alle Episoden. Wer übersetzt (Mensch oder Agent), liest das hier zuerst,
dann das Glossar (`a2t glossary list`) und bei Bedarf die Recherche in `research/`.

## Hintergrund in 30 Sekunden

Science-Fiction-Epos (Monolith Soft, 2002). Ernst, philosophisch, mit religiösen und
gnostischen Motiven; dazu viel Militär- und Technikjargon und zwischendurch Klamauk in den
Feldgesprächen (Elsa-Crew, Jr., der Professor, Minispiele). Die Zwischensequenzen sind
vertont (englische Sprachausgabe bleibt). Die Episodentitel sind schon im Original deutsch
(Nietzsche): *Der Wille zur Macht*,
*Jenseits von Gut und Böse*, *Also sprach Zarathustra*.

Ausführlich: `research/story-und-ton.md`, Figuren: `research/figuren-hauptcast.md`,
`research/figuren-nebencast.md`, Begriffe: `research/terminologie-de.md`.

## Grundregeln

1. **Natürliches, gesprochenes Deutsch, nicht eins zu eins.** Nicht am englischen Satzbau
   und an englischen Wendungen kleben. Wenn eine andere Formulierung im Deutschen besser
   passt, nimm sie: umstellen, zusammenziehen, kürzen, eine deutsche Redewendung statt der
   englischen. Maßstab ist, wie man das auf Deutsch in der Situation sagen würde, solange
   Inhalt, Ton und Figur stimmen. Beispiel: „Getting a visual feed is nothing compared to
   immersing yourself in the real thing.“ → „Zuschauen ist doch was ganz anderes, als
   mittendrin zu sein.“
2. **Bedeutung und Ton vor Wörtlichkeit.** Wortspiele und Witze durch deutsche ersetzen,
   wenn das Original sonst verpufft. Running Gags bleiben Running Gags.
3. **Jede Figur behält ihre Stimme** (siehe unten und die Figurenprofile).
4. **Platz ist knapp.** `a2t check` zeigt Pixelbreite und Zeilenzahl. Ziel: nicht mehr
   Zeilen als das Original. In Zwischensequenzen (Box `scene`) sind die Untertitel vertont:
   ähnliche Länge wie das Englische, Zeilenumbrüche (`\n`) von Hand setzen, max. 3 Zeilen.
5. **Konsistenz.** Vor einem Begriff, der schon vorkam: `a2t find "Begriff" --target`
   zeigt, wie er bisher übersetzt wurde. Glossar-Begriffe mit Status `fixed` sind Pflicht.
6. **Nichts weglassen, nichts dazuerfinden.** Keine Inhalte aus späteren Episoden verraten.

## Anrede (Du/Sie) – Stand der Vorschläge

Grundsatz: **Du** unter Freunden, Crew-Kollegen, Kindern und gegenüber Realians.
**Sie** gegenüber Vorgesetzten, Offizieren, Fremden und im formellen Dienstverkehr.

| Wer → wen | Anrede |
|---|---|
| Shion ↔ Allen, MOMO, Jr., chaos, Ziggy | du |
| Allen → Shion | du, Anrede „Chefin“ (für „Chief“) – *Vorschlag, s. u.* |
| Shion → KOS-MOS | du |
| **KOS-MOS → alle** | **Sie** (formell, keine Umgangssprache, keine Verkürzungen) |
| Shion, Allen → Cherenkov, Matthews, Offiziere | Sie (Anrede mit deutschem Dienstgrad) |
| MOMO → Professor | Sie, „Herr Professor“ |
| Jr. → Professor | du (frech, Absicht) |
| Untergebene → Gaignun Kukai Sr. | Sie |

Vollständige (teils unsichere) Tabelle: `research/figuren-hauptcast.md`, Abschnitt
„Wer spricht wen wie an“.

## Stimmen der Hauptfiguren (Kurzfassung)

- **Shion**: warm, schlagfertig, technisch versiert; neckt Allen freundlich. Verlegenheits-
  Stottern (doppelte Anfangssilbe) nur dort übernehmen, wo es wirklich Verlegenheit zeigt.
- **KOS-MOS**: Systemsprache. Vollständige Sätze, keine Kontraktionen → im Deutschen keine
  Umgangssprache, kein „nö“, „'s“, „gibt's“. „Affirmative.“ → „Bestätigt.“ / „Verstanden.“
  Zahlen exakt übernehmen (Dezimalkomma!).
- **Allen**: nervös, loyal, stottert, besonders bei Shion. Seine Unsicherheit ist Komik.
- **Ziggy**: knapp, sachlich, militärisch, trockener Ton; kaum Füllwörter.
- **MOMO**: höflich, kindlich-ernst, wohlerzogen; nie frech.
- **chaos**: ruhig, sanft, etwas rätselhaft; einfache, freundliche Sätze.
- **Jr.**: großspurig, flapsig, jugendlich-cool, aber herzlich. Umgangssprache erlaubt.
- **Der Professor / Scott**: exzentrisches Genie mit Monologen / genervter Assistent.
- **Elsa-Crew (Matthews, Hammer, Tony)**: raues Raumfahrer-Milieu, Umgangssprache,
  Hammer nerdig-ängstlich, Tony großmäulig. Kein echter Regionaldialekt.
- **Ansagen/Systeme** („Warning“, Bordcomputer): knappe, formelle Durchsagen im Sie-Stil.

## Typografie und Zeichen

Der Spielfont kann (geprüft durch Rendern des Fonts):

- **Umlaute**: Ä Ö Ü ä ö ü – einfach normal schreiben.
- **ß**: fehlt im Original-Font, wird aber nachgerüstet: Das ß aus dem Font von
  Episode II (PAL) wird beim Bauen in die freie Zelle `#1F` kopiert und an den Font
  angepasst (`font_patches` in `a2t.json`, Spenderdisc in `a2t.local.json`). Fehlt die
  Spenderdisc, wird ß automatisch zu „ss“. **Immer normal „ß“ schreiben.**
- **Anführungszeichen**: deutsche „…“ (U+201E / U+201C) und ‚…‘ – sind im Font.
  Keine geraden " im deutschen Text.
- **Auslassungspunkte**: „…“ (ein Zeichen, schmaler als drei Punkte – spart Platz).
  Das Englische schreibt „...“ ohne Leerzeichen; im Deutschen: „Ich … weiß nicht.“ bzw.
  „Warte …“ (mit Leerzeichen vor dem … wenn ein Wort abbricht und neu angesetzt wird,
  direkt angehängt bei abgebrochenem Wort: „Das ist doch Wahn…“).
- **Gedankenstrich**: „–“ (Halbgeviertstrich). Der lange Strich „—“ wird im Font nur
  5 px breit gezeichnet und wird automatisch zu „–“.
- **Bindestriche in Zusammensetzungen** nur, wo sie nötig sind (Entscheidung 5.12.2026).
  Normale Wörter werden zusammengeschrieben: Technikangriff, Doppeltechnik, Cyberkampf,
  Beobachtungsrealianer, Realianertechnik, Raumzeitanomalie, Speicherkartenslot.
  Mit Bindestrich bleiben: Abkürzungen, Akronyme und Einzelbuchstaben (E-Mail, KI-Agent,
  U-TIC-Organisation, A.G.W.S.-Hangar, Phys.-ANG), Eigennamen und Spielwelt-Namen als
  Bestandteil (Kukai-Stiftung, Zohar-Emulator, Hilbert-Effekt, Gnosis-Abwehr,
  Encephalon-Tauchgang, Vector-Kiste, Zweit-Miltia), feste Schreibungen (Plug-in,
  Datenbank-Plug-in, T-Shirt, U-Bahn), Ex-…, englische Begriffe aus dem Original
  (Auto-Tech) und Stottern („I-ich“).
- **Zahlen**: deutsches Format (1.400; 82,256 %), Uhrzeiten „14:00 Uhr“.
- **Akzente**: é è ê à ç usw. sind vorhanden. Nicht vorhanden: z. B. ő, ł, Emoji.
  `a2t check` meldet jedes nicht darstellbare Zeichen.

## Technisches (wichtig für das Spiel)

- **Tags nie verändern**: `/[waitkey(64)]`, `/[clear()]`, `/[close()]`, `/[color(0x…)]`,
  `/[wait(n)]` bleiben exakt. Nur der Name in `/[label(Name)]` folgt dem Glossar.
  Farb-Tags umschließen hervorgehobene Wörter: das deutsche Gegenstück einschließen.
- **Menüs** (Box `menu`): jede Zeile ist ein Menüpunkt. Gleiche Zeilenzahl wie im Original.
- **Zeilenumbrüche**: In Feldgesprächen (Box `cf`) bricht das Spiel selbst um – keine
  `\n` einfügen, außer das Original hat sie. In Zwischensequenzen (Box `scene`) bricht
  man von Hand; jede Zeile muss in 480 px passen.
- **Leerzeichen und Umbrüche am Anfang/Ende** wie im Original übernehmen.
- **Speicher**: Jede Szenendatei hat ein festes Speicherbudget (`a2t budget`). Deutsch ist
  länger als Englisch; bei sehr knappen Dateien (z. B. SCE03003D) knapp formulieren.
- **Programmtexte** (Menüs, Items, Kampf; Buckets `c_…`): Jeder Text hat ein festes
  Byte-Budget (`max_bytes`), Umlaute und ß kosten je 3 Byte. Abkürzen ist hier erlaubt und
  üblich (Menüspalten sind schmal), aber einheitlich: einmal gewählte Abkürzungen ins
  Glossar. `{..}`-Steuercodes und `%d`/`%s` bleiben, wie sie sind.
- **Menü-Beschriftungen im Tag-Font** (Box `tag`: Spaltenköpfe, Fenstertitel, kleine
  Labels wie Preis, Gesamt, Tempo): eigener Sprite-Font mit nur A–Z, a–z, 0–9, Leerzeichen
  und `: / . -`. Keine Umlaute, kein ß: anderes Wort wählen oder ae/oe/ue/ss. Ein `{01}` am
  Anfang heißt rechtsbündig und bleibt. Länge nahe am Original halten. Kleinbuchstaben
  sind dort kleine Großbuchstaben (11 statt 16 px).
- **Werte-Kürzel** (Entscheidung 5.12.2026), überall gleich, im Menü wie in Hilfe-, Item-
  und Dialogtexten: KRA (Kraft, STR), VIT, GES (Geschick, DEX), AUS (Ausweichen, EVA),
  AGI (Agilität, AGL), EANG (Ätherangriff, EATK), EABW (Ätherabwehr, EDEF); E steht wie
  im Original für Äther. Technikangriffe: TECH bleibt, TEMPO (SPEED), WARTEN (WAIT).
  Punkte: S.Pkt, E.Pkt, T.Pkt. A.G.W.S.: SHP (Struktur-HP, FHP), ANG (DPOW), PABW (PARM),
  EABW (EARM), AGI (AGL), WAGI (Waffen-Agilität, WAGL). Gemischt geschriebene Labels
  folgen der Schreibung des Originals (Kra, Eang).
- **Kampfnamen** (Box `battle_name`): Der Kampf-Font kennt keine Umlaute: ae, oe, ue, ss.
- **U.M.N.-Mails**: Kein automatischer Umbruch, Zeilen von Hand umbrechen. Der Mailtext
  steht in festen 10-px-Kästchen: Rahmen aus Strichen und Zeichen müssen ihre Spaltenzahl
  behalten. Im Ton sind Mails Briefe/Pressemitteilungen/Werbung der Spielwelt: so schreiben,
  wie eine deutsche Firma oder Privatperson schreiben würde.

## Offene Grundsatzentscheidungen (Patrick entscheidet)

Bis zur Entscheidung stehen sie im Glossar als `proposed`. Agenten verwenden den
Vorschlag und markieren Unsicheres mit einer `note` im Batch. Wo die offizielle deutsche
Fassung von Episode II einen Begriff hat, folgt der Vorschlag ihr, damit die Teile
zusammenpassen (Begriffe ja, Stil nein: siehe `research/ep2-de-qualitaet.md`).

1. ~~Dienstgrade~~ **entschieden:** deutsch nach Marine-Dienstgraden (Kapitän,
   Fregattenkapitän = Erster Offizier Cherenkov, Korvettenkapitän, Leutnant, Feldwebel, Maat,
   Konteradmiral). Nie „Kommandant“ für den Commander. Details: `research/dienstgrade.md`.
   Offen ist nur die direkte Anrede Cherenkovs.
   **Gate** ist entschieden: deutsch „Tor“ (Transfertor, Transporttor, Torsprung,
   Toraustritt, U.M.N.-Tor).
   Ebenfalls entschieden (5.12.2026): *column* = **Säule** (Transfersäule, Säulenzone),
   *Accessory* = **Zubehör**, *Abyss* bleibt Eigenname, **U.M.N.-Kontrollzentrum**,
   **Spezialoperationsflotte**, **Vorsitzender des Exekutivausschusses**.
2. **„Chief“** (Allen → Shion): Vorschlag „Chefin“ (passt zu den deutschen
   Dienstgraden; Ep. II lässt „Chief“ englisch).
3. **„Little Master“** (Elsa-Crew/Diener → Jr.): Vorschlag „Kleiner Meister“ (so in Ep. II).
4. **Federation**: „Föderation“ / „galaktische Föderation“ (so in Ep. II).
5. **Kukai Foundation**: „Kukai-Stiftung“, „die Stiftung“ (so in Ep. II, auch als Ort).
6. **Ether**: „Äther“ (offiziell in Ep. II).
7. **Realian**: Vorschlag „Realianer/Realianerin“ (so in Ep. II). Alternative „Realian“.
8. **Generische Sprecher-Labels** („Soldier A“, „Temp Person“, „Warning“) übersetzen?
   (Vorschlag: ja.)
