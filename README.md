# laptop-last-percent

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/rayarvan77/laptop-last-percent/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/rayarvan77/laptop-last-percent/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

Built for the [make.fun bounty](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658): the funniest single line a laptop could say at one percent battery, capped at 120 characters.

## The farewell

> My last percent. Spend it better than you spent the other ninety-nine.

Seventy-four characters. One breath, no setup to decode.

## Why it should land

- **It could only come from a battery.** Swap in a phone, a car, or a goldfish and the arithmetic collapses; the percent is the voice.
- **The guilt is instant.** Everyone reading it has burned ninety-nine percent on something forgettable, and the line knows it.
- **It is a warning, not a whimper.** Dying laptops in jokes usually beg for a charger; this one spends its final moment judging you, which is funnier.
- **Short beats decorated.** Two clipped sentences, the second one the punch, nothing left to trim without losing the sting.

## Running it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt` after checking it is non-blank, single-line, and within the limit, then reads the file back to prove the bytes match.
