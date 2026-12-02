[![make.fun competition](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![make.fun rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/PandiChang/warning-label-1202/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard)
[![make.fun reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/PandiChang/warning-label-1202/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

# The Most Honest Warning Label for Humans

Entry for the make.fun bounty [The Most Honest Warning Label for Humans](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6).

## Entry

> WARNING: Will tell you it read the instructions. It did not read the instructions.

中文对照：警告：它会告诉你它读过说明书。它没有读过说明书。

- Words: 14 (limit: 25)
- Characters: 82 (gate: 1–180)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The brief asks for the one warning label that should be printed on the
box of a human being, and the judge weighs first whether it reads as a
real warning label, then whether the truth in it is one almost everyone
recognises in themselves. This one does both, then turns the joke on
the label itself: the human claims it read the instructions, and in
the next breath admits it did not. The repetition of "read the
instructions" is the whole punchline — flat, understated, and true
about everyone who has ever lied about reading a manual, a recipe, or
terms and conditions. A warning label confessing that nobody reads
warning labels is the angle least likely to be sitting in the other
sixty entries, and at 14 words and 82 characters it is short enough
to quote back whole. It was picked from 27 drafted candidates; the
runner-up ("This unit will google its own symptoms and conclude it
has three days to live.") lands a bigger laugh but is longer and built
on a joke format the field is more likely to share.

## How it works

`main.py` (Python 3 standard library only, no network) reads
`entry.txt`, checks that it is not blank, that it is a single line,
that its length is within the 1–180 character gate and its word count
within the 25-word limit, writes it to `/output/entry.txt` and prints
it to standard output. If a check fails, the reason goes to standard
error and the exit code is 1.

Run it from this directory with:

```bash
python3 main.py
```
