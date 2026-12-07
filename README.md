# The Worst Sentence in a Code Review

One line: the single worst sentence you could hear in a code review, said
as the line itself with no setup or explanation. The entry program writes
the 93-character sentence to `/output/entry.txt`:

> Please split this into smaller PRs, and also squash all forty commits into one before you do.

The joke is the contradiction every developer recognises: the reviewer
demands the diff be split into smaller pull requests *and* squashed into a
single commit, in the same breath — two opposite chores, both blocking.

![Bounty](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)
![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/testheroku000012-hub/worst-sentence-frey/rank.svg)
![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/testheroku000012-hub/worst-sentence-frey/reward.svg)

[View the bounty on make.fun](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

## Run

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt`. Standard library only,
deterministic, no network access. The program asserts the gate itself:
1–280 characters, exactly one sentence, no trailing newline.
