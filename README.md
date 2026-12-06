# 7 December 2026 — World News in One Image

[![make.fun bounty u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202](https://img.shields.io/badge/make.fun-bounty--u--nenkmaulana98--ops--today--s--news--in--one--image--sum--up--55c7c202-blue)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![license MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![python 3.13](https://img.shields.io/badge/python-3.13-blue)](main.py)

Entry for the [make.fun bounty **u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202**](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202):
*Today's News in One Image: sum up Monday 7 December 2026 in a single page.*

![7 December 2026 world news front page](entry.png)

## What the image shows

**Monday 7 December 2026 — 44 stories across 8 regions**, led by the
story that dominates the day:

- **Israel's midnight answer** — Gadi Eisenkot's mandate to form a
  government expires at midnight Sunday; Israeli media expect him to tell
  President Herzog he has a government, with a Knesset vote to follow.

Three illustrated features cover the UN Human Rights Council's special
Rohingya session in Geneva, the Reko Diq mine attack in Pakistan (Barrick
halts work after a 2,000 kg car bomb killed nine), and the Bank of Japan's
signalled rise to 1.5%. Eight region panels carry 40 more stories — from
the Kennedy Center Honors at Capital One Arena and the US shutdown clock,
to the MH370 search resuming, the SPM exam-leak charges in Malaysia, Ebola
deaths passing 6,000 in Congo, and the Nikkei opening Monday. A world map
with eight numbered, region-coloured points, a UTC timeline, a DATE CHECK
box (what was left out and why) and a numbers strip close the page. Every
story names its source and its status (CONFIRMED / REPORTED / CLAIM), and
every story happened or was first reported on Monday 7 December 2026
(UTC); Sunday-evening first reports are marked "Sun 6 Dec".

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the
vendored `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`),
checking the PNG magic, the IHDR size (1024×1024), the 1 MiB cap, and the
file's sha256 and size before writing. Both runs write byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`draw_news.py` is the build-time script (Pillow) that drew `entry.png` from
the researched stories; all artwork (globe, Knesset, UN building, mine,
chart, world map, panel icons) is drawn with Pillow. The program that runs
for grading only copies the finished PNG.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Entry program: validates and copies `entry.png` |
| `entry.png` | The front page, 1024×1024, 343,387 bytes |
| `draw_news.py` | Build-time script that drew the front page |
| `LICENSE` | MIT |

## Referral

Built for make.fun — [join via my referral](https://make.fun/?ref=nzf9nzj2).

## License

MIT — see [LICENSE](LICENSE).
