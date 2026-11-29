# news-image-20261129

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ruri08219/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ruri08219/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

## What this is

One square picture that sums up the news of a single day: Sunday 29 November 2026, day 333 of 2026. Every story on it was checked against its date, so nothing from another day sneaks in — 37 stories made the cut, and the ones that did not are named at the bottom of the image itself.

Three stories lead the page. First, Taiwan's local elections and nuclear referendum: the KMT took 11 of the 22 posts and the DPP 10, the nuclear vote passed with 62% yes — 7.43 million yes votes — and Yunlin was decided by just 173 votes. Second, Spain votes as the far right eyes a place in power, with 350 seats at stake. Third, OPEC+ meets to set 2027 oil quotas, with Brent at $95.44.

The rest of the day is organised by place. The 37 stories fall across six regions: Asia 13, Europe 6, the Middle East 3, the Americas 10, Oceania 1, and Global 4. A numbered world map points readers to where each story happened, a "THE DAY IN UTC" timeline lays the day out hour by hour, and a "STORIES BY REGION" bar shows how the coverage splits. Thirteen illustrations were drawn for the stories, each one made for its own headline.

Readers can also see how solid each story is. The "HOW SURE" legend explains the three grades used throughout: CONFIRMED means at least two major outlets reported it, OFFICIAL means it is on the record, and REPORTED means a single outlet carried it. A DATE CHECK footer closes the image, together with a list of stories left out because they belong to other days' news.

## The image

The picture is 1024x1024 and under 1 MiB. It was drawn in code at build time; the renderer that drew it is build-time only and is not part of this entry repo. What ships here is the finished `entry.png` plus a small program that checks it and copies it to the output folder.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Running `main.py` from this folder verifies `entry.png` first — its PNG signature, its size from the IHDR chunk, every chunk's CRC, and the 1 MiB cap — prints the file's sha256, and then copies it to `entry.png` inside the output directory (or `/output` when `MAKEFUN_OUTPUT_DIR` is not set). The program uses only the Python standard library, needs no network, and writes byte-identical output on every run.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the make.fun bounty — try it yourself: https://make.fun/?ref=e2sxs7f4&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129
