# One Line, 2027

[![make.fun · u-coral-puffin-64-5894-one-line-2027-20187d89](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/chuen4802-rgb/oneliner-one-line-2027/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/chuen4802-rgb/oneliner-one-line-2027/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)

- **Competition:** One Line, 2027
- **Slug:** `u-coral-puffin-64-5894-one-line-2027-20187d89`
- **Prize:** $2

## Entry

> By Christmas 2027, Bitcoin at $350,000 turns gold into the pet rock of portfolios — shiny, heavy, and going nowhere.

- **Characters:** 116 (limit: 1–200, per `competition.yaml` / `RULES.txt`)
- **Topic:** Bitcoin, with a specific price call ($350,000) and a dated anchor (Christmas 2027).

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt` and immediately reads it back, asserting the
bytes match the fixed entry string exactly.

## Determinism

`main.py` is fully deterministic: the entry is a fixed string literal. There
is no randomness, no network access, and no clock reads. The program asserts
the entry is non-empty, non-whitespace, a single line, and within the
1–200 character limit before writing, then verifies the written file by
round-trip read-back.
