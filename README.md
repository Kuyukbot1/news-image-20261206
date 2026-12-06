[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Kuyukbot1/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Kuyukbot1/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# news-image-20261206 — Sunday 6 December 2026

Bounty: https://make.fun/bounty/news-image-20261206 — "Sum up 6 December's world news in one image"

One 1024×1024 PNG front page for Sunday 6 December 2026: 29 verified stories from
8 regions (Europe 14, North America 6, Middle East 3, South Asia 2, Africa 1,
Oceania 1, Latin America 1, East Asia 1) — 13 numbered illustrated main cards plus
16 briefs, a UTC timeline ruler, a dot-matrix world map with numbered pins, a
"THE DAY IN NUMBERS" column, and a DATE CHECK box listing older stories that were
deliberately left out. Every story happens on 6 December 2026; scheduled events are
shown as ONGOING with no result claimed. See `RESEARCH_6DEC.md` for per-story
date evidence and consistency checks.

`draw.py` (Python 3.13 + Pillow, fully deterministic) renders `entry.png`.
`main.ts` (Node 22, stdlib only) is copy-only: it validates the committed
`entry.png` (PNG signature, IHDR 1024×1024, ≤1 MiB) and writes the same bytes to
`MAKEFUN_OUTPUT_DIR` (falling back to `OUTPUT_DIR`, then `/output`).
