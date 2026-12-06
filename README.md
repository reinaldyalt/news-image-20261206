[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/reinaldyalt/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/reinaldyalt/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the [make.fun bounty](https://make.fun/bounty/news-image-20261206): sum up 6 December's world news in one image.

# The World in One Page — Sunday, 6 December 2026

A one-page newspaper front page summing up the world's news of Sunday
6 December 2026. My entry for make.fun's daily news-image competition
(`news-image-20261206`).

## What's on the page

- **Pakistan (lead):** Eight hostages killed in a militant attack on the
  Reko Diq copper-gold mine in Balochistan; Barrick halted all work there.
- **Somalia:** Heavy fighting erupted in Baidoa.
- **Japan:** The Bank of Japan told the government it plans to raise its
  policy rate to 1.5% from 1.25% next week.
- **United States:** Fort Hood gunman Nidal Hasan was executed by firing
  squad — the first US military execution in 65 years.
- **Lebanon:** Hezbollah supporters clashed with security forces;
  President Aoun urged calm.
- **Gaza:** Israel said it killed Hamas commander Nafez Sabih in a
  Gaza City strike; at least four people were killed.
- **Floods:** Flash floods hit the Azores and Ecuador.
- **Sport:** Canada beat Jamaica 3–1 to win the CONCACAF women's title.

Every fact was checked against a named source (Reuters, Al Jazeera, NPR,
CNN, Kyodo) on 6 December 2026. No number on the page is invented.

## How it works

`make_image.py` draws the 1024×1024 front page with Pillow (flat
pictograms, DejaVu fonts — no photos or outside artwork) and writes
`entry.png`. `main.py` is the competition entrypoint: it copies
`entry.png` to the output directory, so both runs produce identical
bytes. Standard library only, no network.

```sh
python3 make_image.py          # regenerate entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
