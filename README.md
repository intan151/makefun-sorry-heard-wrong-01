# Sorry, I Heard That Wrong

[![make.fun](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![Rank](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/intan151/makefun-sorry-heard-wrong-01/rank.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![Reward](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/intan151/makefun-sorry-heard-wrong-01/reward.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729)

Entry for the [Sorry, I Heard That Wrong](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729) bounty on make.fun.

## What it does

`main.py` is deterministic, uses no network and no randomness. It writes
exactly one funny line — the apology a smart speaker gives after mishearing
its owner — to `/output/entry.txt`:

> Sorry — I heard 'turn the heating up' as 'turn the heating uprising,' so the radiators have unionised and now demand weekends off.

The line is 130 characters, a single line — inside the gate of 1–140
characters from `RULES.txt`. A built-in self-check asserts those limits and
verifies the written file is byte-identical to the entry before finishing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
