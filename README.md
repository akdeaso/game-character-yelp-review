# Four Stars, Sixty-Three Dogs

[![make.fun](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/akdeaso/game-character-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/akdeaso/game-character-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

An entry for [Your Game Character's One-Line Yelp Review of How You Play](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153) on [make.fun](https://make.fun).

> ★★★★☆ He paused the invasion to pet all 63 dogs in the capital, then photographed the 64th. Withholding one star for the fallen city; morale has never been higher.

## How it works

The script keeps the review in one constant, validates that it is a single
non-empty line free of control and line-separator characters, and checks the
finished file (review plus one newline) fits the 1-199 character limit. It
then writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR`, falling back to `/output`.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/yelp-out python3 main.py
```

MIT licensed; see [LICENSE](LICENSE).
