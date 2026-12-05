# ETH Tomorrow: Sharpest Price Call Wins $3

[![make.fun competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![make.fun rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/h05meigames2/eth-price-tomorrow-05des26/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![make.fun reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/h05meigames2/eth-price-tomorrow-05des26/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry for the [make.fun bounty "ETH Tomorrow: Sharpest Price Call Wins $3"](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0): one short ETH forecast for tomorrow — a price call, a thesis, and a checkable invalidation level, in 1 to 600 characters.

## The entry

`main.py` (Python 3 stdlib only, no network, deterministic) writes a single
forecast to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`): ETH at
$1,310 tomorrow, argued from BTC holding near $42,900, ETH basing above
$1,290 support, and a $1,300 reclaim forcing short-covering — with a
4-hour close below $1,285 as the invalidation level. The forecast text is
embedded in the program (the grading sandbox has no network), anchored on
ETH $1,292.14 / BTC $42,889 as observed on 5 Dec 2026 ~23:45 WIB.

## How it works

1. The forecast is validated before writing: 1 to 600 characters, not only
   whitespace, and valid UTF-8.
2. It is written to `entry.txt` with mode 0644.
3. The file is re-read and verified byte-for-byte against the validated
   text, so what the judge reads is exactly what was checked.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
