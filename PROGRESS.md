# PROGRESS — news-image-20261128

## Stories (all first reported Saturday 28 November 2026)

| # | Story | Region | Source |
|---|-------|--------|--------|
| 1 | Blast beside a middle school in Asadabad, Kunar: 7 pupils killed, up to 99 hurt; officials blame negligence at a mining-explosives depot | Asia (Afghanistan) | AP / Reuters |
| 2 | Russia says it downed 1,246 Ukrainian drones overnight, incl. 400+ toward Moscow; Kyiv offers a Black Sea ceasefire | Europe (Ukraine) | Reuters |
| 3 | Taiwan votes in local elections in 22 counties + nuclear-power referendum; China sends 33 warplanes around the island | Asia (Taiwan) | Reuters |
| 4 | Conservatives win Victoria in a landslide, ending 12 years of Labor; Jess Wilson to be premier | Oceania (Australia) | Reuters / AP |
| 5 | Cult leader Paul Mackenzie guilty over 123 more deaths (Shakahola fast-to-death) | Africa (Kenya) | Reuters |
| 6 | Bundestag passes record €556bn budget for 2027, 317–260, with €210.4bn new borrowing | Europe (Germany) | Reuters |
| 7 | US Black Friday online sales forecast to pass $13bn (Adobe) | North America (USA) | Adobe / Reuters |
| 8 | Army helicopter crash kills 8 in the VRAEM valley; pilot sole survivor | South America (Peru) | AP |
| 9 | 14 dead on a migrant boat off Spain's Canary Islands | Europe (Spain) | Reuters |

Date check: every story above was verified against a same-day (28 Nov 2026)
report before being drawn. No story from any other date is used. Stories
that happened on 27 Nov but were only acknowledged on 28 Nov (e.g. the
Gaza MSF strike) were left out to keep the date clean.

## Design

Clean broadsheet, not dense: 1 lead + 3 number chips + 3 panels + 2
one-line extras. Dark navy field, white/yellow type, one red accent.
Masthead names the day twice ("THE WORLD TODAY" + "SATURDAY, 28
NOVEMBER 2026") plus a "9 STORIES • 6 REGIONS • EVERY STORY DATED
28 NOV 2026" line. All body text ≥20 px at 1024 px wide, so it stays
readable at a 300 px downscale.

Difference from the 27 Nov variant ("THE WORLD TODAY", 45 stories,
10 regions, map + timeline): this one is deliberately sparse and
readable — 9 stories instead of 45, no tiny text, no map, big numbers
(7 / 99 / 1,246 / 123 / €556bn / $13bn) as the visual anchors. The
27 Nov edition's blind prediction was ~50–55% vs a ~67.75% top-50 bar,
and the 26 Nov final showed dense tiny text does not win; readability
at 300 px is judge criterion 5 and the first thing a picture editor
notices.

## Build notes

- `render.py` (Pillow + DejaVu Sans, build-time only) draws `entry.png`
  from the story list above; `main.py` ships the PNG and copies it to
  the output directory, per RULES.txt's simplest-entry layout.
- Determinism: fixed text, fonts and geometry; no clock, no randomness.
- Tests (29 Nov 2026 ~02:30 WIB, all passed): determinism 3x main.py —
  sha256 6efd54a7a6bffe043573b5186f444332a47a23422c61a7cff11477959a40ab2a
  identical all 3 runs; render.py re-run byte-identical too; clean-room
  1x (fresh dir, only repo files) — same sha256; visual 3 rounds
  (incl. 300 px downscale: masthead, date, lead headline, big numbers,
  chips and panel headlines all readable); gate check — PNG magic OK,
  1024x1024, 137,506 bytes (< 1 MiB), decodes cleanly.
- Local commit only. No push, no submit, no About change in this build.
