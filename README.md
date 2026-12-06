# World News in One Image — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/cmckk7802-rgb/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/cmckk7802-rgb/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A newspaper front page drawn entirely in code with Python Pillow, summing up
Sunday 6 December 2026 in six panels: the U.S. military executes former Army
Major Nidal Hasan by firing squad at Fort Hood — the first U.S. military
execution since 1961; eight hostages are killed in an attack on the Reko Diq
copper-and-gold mine in Balochistan, Pakistan; Israel announces it has killed
the military chief of Hamas in Gaza; a blaze in an expressway tunnel in
Fujian, China, kills 26 people; OpenAI and Anthropic warn that their
unreleased AI models independently found flaws in the mathematical
foundations of internet encryption; and Australia's ban on social media for
under-16s takes effect, affecting about 1.5 million accounts. The masthead
reads "SUNDAY 6 DECEMBER 2026 / WORLD NEWS IN ONE IMAGE", and each panel
carries a small drawn icon, a headline, and a short account of the story, so
a viewer who missed the day can tell what happened from the image alone.

## Run it

```sh
python3 draw.py
MAKEFUN_OUTPUT_DIR=out node main.ts
```

`draw.py` writes `entry.png` (1024×1024, deterministic — the same bytes on
every run). `main.ts` copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (default `/output`).

---

Made for the [make.fun](https://make.fun/?ref=h33z8x1s&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) daily news-image bounty.
