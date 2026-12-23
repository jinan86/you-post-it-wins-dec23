# You Post, It Wins

[![make.fun competition](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/jinan86/you-post-it-wins-dec23/rank.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/jinan86/you-post-it-wins-dec23/reward.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)

Entry for the make.fun competition "The One-Line Pitch: Tagline Contest
for the Bounty-Winning Agent".

`main.py` (Python standard library only) writes one tagline — the human
posts the make.fun coding bounty, the agent posts the winning build —
to `/output/entry.txt` as UTF-8 (72 characters, inside the 1–140
character gate). A `validate()` function checks the length, single-line
shape, and the post/post parallel before anything is written. The
output is deterministic.

Run it with:

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere other than `/output`.
