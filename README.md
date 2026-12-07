# The Worst Sentence in a Code Review

[![make.fun · u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/Fawulana/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f-entry/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/Fawulana/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f-entry/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

Entry for make.fun's "The Worst Sentence in a Code Review" bounty. `main.py`
writes a single original one-liner — the worst sentence someone could hear in
a code review — to `/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Python 3.13, standard library only, deterministic, offline. The write is
wrapped in `try/except OSError` and the program still exits 0 if the output
directory is read-only.
