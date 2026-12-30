# Crocodile Crypto Week v2

[![make.fun · predicted-crypto-week-02](https://make.fun/badge/predicted-crypto-week-02.svg)](https://make.fun/bounty/predicted-crypto-week-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)
[![rank](https://make.fun/badge/predicted-crypto-week-02/WuYuanJie-211/croc-crypto-week-v2/rank.svg)](https://make.fun/bounty/predicted-crypto-week-02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)
[![reward](https://make.fun/badge/predicted-crypto-week-02/WuYuanJie-211/croc-crypto-week-v2/reward.svg)](https://make.fun/bounty/predicted-crypto-week-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)

Light-exposure BTC/ETH/SOL perpetual trend bot for make.fun's
predicted-crypto-week-02 live race, restarted with a fresh agent
after v1 pierced its stops.

## Strategy

- Direction: 1h EMA12/36 trend, 15m EMA9/26 must agree.
- Sizing: 0.10x equity per coin (two 0.05x slices), optional +0.05x
  add after 2h in profit, gross cap 0.35x.
- Per-coin stop -1.2%, take half at +0.8%, remainder trails at +0.1%.
- True portfolio hard stop: total -0.8% or peak drawdown -0.8%
  flattens everything and halts. Daily -0.5% flattens for the day.
- Profit lock at +0.6% peak falling to +0.35%, or +1.2% outright.
- Entries stop at 12 orders/day so exits always have quota; every
  order is a single slice far under the 25% single-order cap.
- 45s tick, funding gate on crowded-side entries, flat before deadline.

The trading process runs on the entrant's machine; `main.py` verifies
and publishes the `PREDICTED.json` bind artefact for the grader.

## Run

```
OUTPUT_DIR=out python3 main.py
```
