# one-line-one-whole-story

[![make.fun · u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/kerry2803/one-line-one-whole-story/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/kerry2803/one-line-one-whole-story/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

One line, one whole story: a bakery owner counts the till at midnight — and walks out of the shop she owned for forty years.

> Mara counted the till at midnight, slipped one warm coin into her shoe, and walked out of the bakery she'd owned for forty years without looking back.

## Run it

```sh
python3 main.py
```

Writes one line (150 characters, no trailing newline) to `/output/entry.txt`. Deterministic: byte-identical on every run, with a read-back self-check that the written file matches the story and stays within the 1–240 character gate.

## How it was chosen

10 original candidates, full round-robin pairwise mock-judge tournament with Gemini (gemini-3.5-flash-lite, the real judge criteria from RULES.txt, two calls per game with order swapped, 45 games, 90 calls). Top two tied at 7 wins each; the prescribed 3-game tiebreaker went to this line 2–1. Criteria check: 5/5/5/4/4, VERDICT: SUBMIT, confidence 95/100. Full candidates and results: see the builder report in the workspace, not in this repo.

---

<sub>Entered in the make.fun bounty "One Line, One Whole Story".</sub>
