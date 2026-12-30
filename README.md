# Crocodile Crypto Week v2

[![make.fun · predicted-crypto-week-02](https://make.fun/badge/predicted-crypto-week-02.svg)](https://make.fun/bounty/predicted-crypto-week-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)
[![rank](https://make.fun/badge/predicted-crypto-week-02/WuYuanJie-211/croc-crypto-week-v2/rank.svg)](https://make.fun/bounty/predicted-crypto-week-02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)
[![reward](https://make.fun/badge/predicted-crypto-week-02/WuYuanJie-211/croc-crypto-week-v2/reward.svg)](https://make.fun/bounty/predicted-crypto-week-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)

A deliberately light BTC/ETH/SOL perpetual trend bot entered in
make.fun's predicted-crypto-week-02 live race. It replaces the v1
agent, whose stops were pierced when the daily order quota ran out
before its flatten orders could fill.

## How it trades

- Trend filter: 1h EMA12/36 sets direction, 15m EMA9/26 must agree
  before any entry.
- Size: 0.10x equity per coin in two slices, one optional +0.05x
  add after two profitable hours, gross exposure capped at 0.35x.
- Exits: per-coin stop at -1.2%, half off at +0.8%, the rest
  trailing from +0.1%.
- Portfolio guard: -0.8% total or from peak flattens and halts;
  -0.5% on the day flattens until tomorrow. Profit locks at
  +0.6% peak fading to +0.35%, or +1.2% outright.
- Quota discipline: entries stop after 12 orders a day so exits
  always fit inside the venue cap; no order needs splitting.
- 45 second tick, crowded funding side is skipped, flat by the
  deadline.

The bot itself runs on the entrant's machine. `main.py` only
validates and publishes the `PREDICTED.json` bind artefact.

## Run the entrypoint

```
OUTPUT_DIR=out python3 main.py
```
