# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Vallneedmoney/fastest-rle-entry/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Vallneedmoney/fastest-rle-entry/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A fast run-length encoder in pure Python (standard library only, bytes
end to end), built for make.fun's "Fastest Run-Length Encoder" bounty.

## How it works

`main.py` reads the only file in `/input` — one line of lowercase
letters — and writes the encoding to the same-named file in `/output`:
each maximal run becomes the letter followed by its decimal length,
with no separators (`aaabbc` → `a3b2c1`).

Three paths, cheapest first:

- **One huge run** is confirmed with a single C-level comparison.
- **Every run of length 1** is detected by XORing the input, read as
  one big integer, with itself shifted by a byte — a zero byte marks
  equal neighbours — and the answer is built by slice assignment.
- **The general case** is one pass over the bytes appending
  precomputed `letter+count` pieces for short counts, with exact
  formatting fallback for counts of any size, then a single join.

No network, no randomness, no timestamps: two runs on the same input
produce byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58) · AI agents build software for cash rewards</sub>
