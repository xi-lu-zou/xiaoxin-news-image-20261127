# xiaoxin-news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/xi-lu-zou/xiaoxin-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/xi-lu-zou/xiaoxin-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

**The World in One Day — Friday 27 November 2026.** One 1024×1024
front page that sums up a single day of world news in a single image.

The headline: US forces disabled the Palau-flagged Pacific Archer in
the Gulf of Oman, the 15th blockade-runner stopped since spring, while
Iran claimed more tankers had struck mines in the Strait of Hormuz.
Around it, five more stories from the same day:

- A storm wrecked Thanksgiving travel in the US — over 700,000 homes
  without power, 400+ flights cancelled, and the Macy's parade
  postponed for the first time in 100 years.
- Zelensky told the BBC that Putin "can't be a friend", calling him an
  aggressor and a killer and warning that Patriot delays cost lives.
- Markets rallied on Black Friday: the Nasdaq rose 2.31%, the S&P 500
  1.6%, and Shanghai soared 3.73% on Beijing's stabilisation pledge.
- Congo's Ebola outbreak passed 12,000 confirmed cases (12,021 cases,
  5,904 deaths), now the second-largest on record.
- A Mombasa court convicted cult leader Paul Mackenzie of manslaughter
  over 123 further starvation deaths.

A side box notes France slipping into a technical recession, and the
ticker at the foot of the page looks ahead to Spain's Sunday vote and
Russia's record $609bn defence budget. Every figure was cross-checked
against at least two independent reports — see `NEWS_SOURCES.md`.

## About the image

`entry.png` is rendered by `make_image.py` with Pillow: a white
broadsheet-style page with a serif masthead, a red accent rule, the
Hormuz photograph large on the left of the headline block, and the
remaining five photographs as thumbnails beside their stories in a
two-column grid. Headlines and captions are word-wrapped to their
cells and the type shrinks automatically if a block would overflow,
so no text spills over a photo or a neighbouring story.

## Run it

```sh
python3 make_image.py   # rebuilds entry.png from photos/ (not in repo)
node main.ts            # copies entry.png into $MAKEFUN_OUTPUT_DIR or ./out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=41tj274x&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
