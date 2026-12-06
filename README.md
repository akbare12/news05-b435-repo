# Saturday 5 December 2026 — 31 stories, 13 pictured

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b435-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b435-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024x1024 front page for **Saturday 5 December 2026**: dark
masthead, red ticker, seven KPI figures, three numbered hero stories,
ten pictured cards, a world map whose pins match the story numbers,
an 18-item ALSO panel, and a DATE CHECK footer that keeps 4 December
finals out of today's leads. Every item carries a status pill —
CONFIRMED, REPORTED, or CLAIM — so disputed assertions (the Hormuz
F-16 cause, the Kaniv dam) are never presented as settled fact, and
the Fort Hood execution is labelled scheduled, not done.

`gen.py` renders `entry.png` with PIL at build time; `main.py` is
standard-library only and copies the image into `MAKEFUN_OUTPUT_DIR`.
Geometry (hero order, KPI strip, map/ALSO split, dark panels) is
specific to this entry.
