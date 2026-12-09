
# 🎯 The Kelly criterion

How much of your bankroll should you bet when you have an edge? Too little and you grow slowly; too much and you go broke even with an edge. Kelly is the size that maximises long-run growth.

## The formula

For a bet that wins b× your stake with probability p and loses your stake with probability q = 1 − p:

> **f\* = p − q / b**

For continuous returns with mean excess return μ and volatility σ:

> **f\* ≈ μ / σ²**   (and the growth-optimal portfolio's Sharpe-based version: leverage ≈ Sharpe / σ)

## Worked example

Win probability 55%, wins pay 1:1 (b = 1) → f\* = 0.55 − 0.45 / 1 = **10% of bankroll per bet**.

Strategy with 8% excess return and 16% volatility → f\* ≈ 0.08 / 0.16² = **3.1× leverage**. That number is exactly why full Kelly is dangerous.

## Why practitioners use half-Kelly (or less)

- **Your edge estimate is wrong.** Overestimate it and Kelly over-bets, which can be catastrophic. Under-betting only costs a bit of growth.
- **Drawdowns are huge.** At full Kelly there's roughly a 50% chance of halving your bankroll at some point.
- **Half-Kelly** keeps ~75% of the growth rate with far smaller drawdowns.

| Fraction of Kelly | Growth rate (vs full) | Volatility (vs full) |
|---|---|---|
| 0.25 | ~44% | 25% |
| 0.5 | ~75% | 50% |
| 1.0 | 100% | 100% |
| 2.0 | **0%** (growth gone) | 200% |

Betting **twice** Kelly gives zero long-run growth; beyond that, you go broke with certainty even with a positive edge.

📘 Interactive: [Lesson 20 · Kelly criterion (3D)](https://hft.md/learn/kelly/) · [Kelly formula](https://hft.md/formulas/risk/kelly-criterion/) · [Risk of ruin](https://hft.md/formulas/risk/risk-of-ruin/)

## Where it shows up

- Sizing in prediction markets (fractional Kelly on your probability edge)
- Leverage decisions in risk parity
- Interview classics: see the [hft.md question bank](https://hft.md/questions/)
