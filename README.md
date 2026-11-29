# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ruri08219/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ruri08219/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image summing up 29 November 2026's world news — 37 date-checked stories, 3 leads, 6 regions, drawn in code. Sum up 29 November's world news in one image — make.fun competition `news-image-20261129` ($100, free entry). The program writes one image summing up the world's news of Sunday 29 November 2026 to `/output/entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=e2sxs7f4&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>

## The image

A front page drawn in code (Pillow, build-time only; the renderer script is build-time only and not part of the entry repo):

- **37 date-checked stories** — 3 leads with drawn illustrations, 10 ranked
  medium stories, 24 more in the "ALSO ON 29 NOVEMBER" list. Lead: Taiwan's
  local elections and nuclear referendum — KMT 11, DPP 10 of 22 posts, the
  nuclear vote passing 62%.
- **Numbered world map** ("WHERE IT HAPPENED") with pins for all 13
  lead + medium stories.
- **"THE DAY IN NUMBERS"** strip (11–10–1 Taiwan KMT–DPP–Ind · 350 Spain
  seats · $95.44 Brent · 2 Falcon 9 launches · 62% yes to nuclear · 7.43m
  referendum yes votes), **"STORIES BY REGION"** bar (Asia 13, Europe 6,
  Middle East 3, Americas 10, Oceania 1, Global 4), **"THE DAY IN UTC"**
  timeline.
- **DATE CHECK footer**: every story happened, or was first reported, on
  Sunday 29 November 2026. Stories from other days are listed as left out
  (Myanmar wedding airstrikes, LA quake M5.0, Black Friday $13.1bn, NZ
  deadlock count, Nvidia chip pause, Macy's parade — all 26–28 Nov).
- **HOW SURE legend**: CONFIRMED = 2+ major outlets, OFFICIAL = on the
  record, REPORTED = 1 outlet. Sources per story (CEC, CNA, Reuters, WSJ,
  Washington Post, CNN, BBC, Spaceflight Now, NDTV, The Hindu, TOI,
  ChessBase, Mashable, WIRED, Sacnilk, CNET, PL, NFL).

## The program

`main.py` is Python 3.13 **standard library only**: it copies the finished
`entry.png` (rendered at build time) to `/output/entry.png`
and verifies it first — PNG signature, IHDR size, every chunk CRC, 1 MiB cap.
No network. Both runs write the same bytes.

## Files

- `main.py` — the entry program (stdlib only)
- `entry.png` — the finished image, 1024×1024, under 1 MiB
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
