[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/eagizoku-netizen/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/eagizoku-netizen/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World in One Day — Saturday, 5 December 2026

A newspaper front page that sums up the world's news of Saturday,
5 December 2026 in a single 1024x1024 image: one hero story (the Gulf
flashpoint) plus five compact stories, each with a small pictogram, so
the day reads from the picture alone.

## The six stories

1. **FLASHPOINT IN THE GULF** — A U.S. F-16 goes down near the Strait
   of Hormuz and its pilot is rescued by a drone boat. Iran says
   another U.S. jet shot it down. Saudi Arabia vows a military
   response to Houthi attacks. *(Reuters)*
2. **RUSSIAN MISSILES HIT KYIV** — Russian strikes kill at least 12
   across Ukraine; a Kyiv mall and a dam on the Dnipro are hit.
   *(Reuters / AP)*
3. **CHINA SAMPLES AN ASTEROID** — Tianwen-2 touches Kamo'oalewa, an
   18-metre rock trailing Earth, and lifts off with its first samples.
   *(CNSA via SpaceNews / Xinhua)*
4. **GUNMEN STORM PAKISTAN MINE** — Eight killed, dozens held hostage
   at Barrick's Reko Diq copper-gold camp; over 1,000 workers are
   rescued. *(Al Jazeera / AP)*
5. **WALTZ TO BE PRESS SECRETARY** — Trump names UN envoy Mike Waltz
   as White House press secretary from 1 January. *(AP)*
6. **GAMBIA VOTES FOR PRESIDENT** — Barrow seeks a third term as
   1.1 million voters cast marbles into drums. *(Reuters / Al Jazeera)*

## How it is built

`make_image.py` draws the front page with Pillow (deterministic: no
randomness, no time dependence) and writes `news.png`.
`main.py` (standard library only) validates the PNG — signature, every
chunk's CRC, 1024x1024 dimensions, 1 MiB limit — then copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `./out/entry.png`).

## Run it

```sh
python3 make_image.py          # regenerate news.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write byte-identical output.
