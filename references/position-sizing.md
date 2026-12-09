
# 📐 Position sizing

Two traders with the same signals can end up with completely different results because of sizing alone.

## 1. Fixed-fractional (risk per trade)

Risk a fixed % of equity on each trade, measured as the loss if your stop is hit.

> **Position size = (equity × risk %) / (entry − stop)**

Example: $20,000 account, 1% risk = $200. Buy at $50 with a stop at $46 → $4 risk per share → **50 shares**.

Typical risk %: 0.25–1% per trade for systematic strategies.

## 2. Volatility sizing (risk parity per position)

Give each position the same expected volatility, not the same dollar amount.

> **Weight = target volatility / asset volatility**

Example: target 10% annual vol per position. Bonds at 6% vol → weight 1.67 (needs leverage) or capped at 1; Bitcoin at 60% vol → weight 0.17. This is how time-series momentum and risk parity size positions.

📘 [EWMA volatility](https://hft.md/formulas/time-series/ewma-volatility/) · [Volatility scaling](https://hft.md/formulas/time-series/volatility-scaling/)

## 3. ATR-based stops and sizes

Average True Range measures typical daily movement including gaps. Placing the stop at k × ATR (e.g. 2 ATR) and sizing with the fixed-fractional formula automatically shrinks positions in volatile markets.

## 4. Volatility targeting the whole portfolio

Scale the entire portfolio so its estimated volatility stays near a target (say 10–15%). See volatility-managed portfolios and run `python code/strategies/volatility_targeting.py`.

## 5. Kelly (and why you shouldn't use full Kelly)

The mathematically growth-optimal size, but it's brutal on drawdowns and very sensitive to errors in your edge estimate. Read the [Kelly page](kelly.md).

## Portfolio-level limits

| Limit | Sensible starting point |
|---|---|
| Max risk per trade | 0.5–1% of equity |
| Max loss per day | 2–3% → stop trading for the day |
| Max single position | 10–20% of equity (unlevered) |
| Max gross leverage | 1–2× until you've been live a year |
| Max drawdown before review | 15–20% → stop, review, resize |

🧰 In Claude Code: /position-size command (fixed-fractional, ATR and half-Kelly side by side) · position-sizing skill
