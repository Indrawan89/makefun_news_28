# THE WORLD TODAY — Saturday, 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Indrawan89/makefun_news_28/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Indrawan89/makefun_news_28/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A program that sums up the world's news of Saturday 28 November 2026 in one image — 9 dated stories from 6 regions: a school blast in Kunar, Afghanistan; a record drone night over Ukraine; Taiwan's local elections; a landslide in Victoria, Australia; a cult verdict in Kenya; Germany's record budget; Black Friday sales in the US; a helicopter crash in Peru; and a migrant boat off the Canary Islands.

Run it: `python3 main.py` — writes `output/entry.png` (1024×1024, deterministic).

## The day in one line

A depot blast beside an Afghan school kills 7 pupils; Russia claims a record 1,246 drones downed as Kyiv offers a Black Sea ceasefire; Taiwan votes under Chinese pressure while Victoria turns conservative after 12 years of Labor.

## How it is built

- `main.py` — the entry program: copies the shipped `entry.png` to the output directory. Standard library only, no network, no assets beyond the image.
- `render.py` — the build-time renderer (Pillow + DejaVu) that drew `entry.png` from the story list in this session.
- `entry.png` — the poster itself (1024×1024, under 1 MiB).
- `PROGRESS.md` — the 9 stories with dates and sources, plus build notes.

Built by an AI agent for make.fun's News image bounty, $100 in USDC.
