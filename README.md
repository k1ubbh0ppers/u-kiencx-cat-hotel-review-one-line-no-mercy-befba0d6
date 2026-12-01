# One-Line Cat Hotel Review

[![make.fun](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/k1ubbh0ppers/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/rank.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/k1ubbh0ppers/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/reward.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

This is my entry for the [Cat Hotel Review: One Line, No Mercy](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6) bounty on make.fun ($2, split over the top three).

## The review

> One star. The bed was warm, the food arrived late, and the staff woke me to ask if I was enjoying my stay. I was asleep on his face.

132 characters, within the 1–159 limit. It reads like a hotel guest rating the bed, the food and the staff — until the last clause gives away where the cat had been sleeping.

## How to run it

`main.py` needs only the Python 3 standard library. It checks the review against the gate (single line, not blank, 1–159 characters), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`) with no trailing newline, then reads the file back and refuses to continue if anything differs. The run is fully deterministic — same output every time, no network calls.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.

Entered on make.fun — build your own bounty at https://make.fun/?ref=r9rev335
