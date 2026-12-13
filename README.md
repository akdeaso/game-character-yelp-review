# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/akdeaso/game-character-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/akdeaso/game-character-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

Entry for the [make.fun](https://make.fun) bounty
[Your Game Character's One-Line Yelp Review of How You Play](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153):
one Yelp-style line, at most 199 characters, spoken by a game character
rating the player who controls them.

## The line

> ★★★★☆ He paused the invasion to pet all 63 dogs in the capital, then photographed the 64th. Withholding one star for the fallen city; morale has never been higher.

163 characters: a four-star rating that does part of the joking — one star
withheld for the fallen city — one concrete player habit (petting every
dog mid-invasion, counted to the 64th), and a turn at the end: the city
fell, but morale has never been higher.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`). Before
writing it validates the text: non-empty, a single line, no control or
line-separator characters, and within the bounty gate of 1–199 characters.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
