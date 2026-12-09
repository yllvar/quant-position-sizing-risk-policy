
# 📉 Drawdowns & crashes

## The asymmetry of losses

| Loss | Gain needed to recover |
|---|---|
| −10% | +11% |
| −20% | +25% |
| −30% | +43% |
| −50% | +100% |
| −75% | +300% |
| −90% | +900% |

> Gain needed = 1 / (1 − loss) − 1. 📘 [Loss recovery (3D)](https://hft.md/formulas/mental-math/loss-recovery/)

This is why avoiding big losses matters more than catching big gains.

## Crashes every systematic trader should know

| Year | Event | Lesson |
|---|---|---|
| 1987 | Black Monday, S&P −20% in a day | Fat tails are real; “portfolio insurance” amplified selling |
| 1998 | LTCM collapse | Leverage + crowded convergence trades + correlation spikes |
| 2007 | Quant quake (August) | Crowded stat-arb books de-leveraged at the same time |
| 2008 | Global financial crisis | Carry trades and short-volatility blew up; correlations → 1 |
| 2009 | Momentum crash | Beaten-down stocks rebounded violently and hurt the short leg |
| 2010 | Flash crash | Liquidity can vanish in minutes |
| 2018 | Volmageddon (February) | Short-VIX products lost most of their value in a day |
| 2020 | COVID crash | Fastest bear market on record; liquidity crunch even in bonds |
| 2022 | Stocks and bonds fall together; crypto collapses (Terra, FTX) | 60/40 and risk parity hurt; counterparty risk in crypto |

## How the pros protect themselves

One survival guide, **How elite funds survive a crash**, breaks it into five levels: survival sizing, risk-balanced portfolios, trend following and volatility targeting, tail hedges with options, and combining them all, with live models and every crash since 1987.

In this repo:
- **Balance:** risk parity
- **Adapt:** time-series momentum, trend filter, volatility targeting
- **Size:** [position sizing](position-sizing.md), [Kelly](kelly.md)

## Your crash drill

🧰 Claude Code: /risk-report runs exposure, concentration, VaR, drawdown and stress tests on positions or a backtest.
