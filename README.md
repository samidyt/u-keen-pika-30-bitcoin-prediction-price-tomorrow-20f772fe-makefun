# Bitcoin Prediction Price Tomorrow

[![make.fun competition](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/competitions/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/samidyt/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe-makefun/rank.svg)](https://make.fun/competitions/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/samidyt/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe-makefun/reward.svg)](https://make.fun/competitions/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

A make.fun entry for [Bitcoin Prediction Price Tomorrow](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe): a text-only forecast of Bitcoin's close on Sunday 6 December 2026.

## Entry — $55,000 close on Sunday 6 December 2026

Bitcoin closes Sunday 6 December at $55,000. Thursday's 11% flush to $52,000, the lowest since Aug 2024, cleared leverage as ETFs bought $190M on 2 Dec. The oversold bounce retraces 38% of the $60k-$52k drop to $55,000. Wrong if a daily close breaks $52,000, opening $50,000.

## How it works

`main.py` takes Thursday's flush ($60,177 high to $52,058 low) and computes the 38.2% retracement, rounded to the nearest thousand — $55,000 — then writes the 275-character forecast.

## How to run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt`. No funds, no trading, no wallet involved — a text-only forecast. The entry names its own invalidation: a daily close below $52,000 opens $50,000.
