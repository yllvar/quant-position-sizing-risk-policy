---
name: position-sizing-risk-policy
description: Size positions by risk, not conviction — fixed-fractional, ATR-stop, volatility-target and fractional-Kelly methods compared side by side by the bundled calculator, plus a personal risk policy (per-trade/day limits, leverage cap, kill switch). Use when someone asks how much to trade, how big a position Kelly or ATR suggests, or wants portfolio risk limits written down.
license: MIT (code) / CC BY 4.0 (prose) — see LICENSE
---

# Position sizing & risk policy

## When to use / when not

- Use when: computing position sizes, comparing sizing methods, setting risk limits/kill switch.
- Do not use for: choosing the signal itself (use the strategy skill); Kelly theory deep-dives without a sizing decision (still answer here with the calculator).

## Bundled calculator

`scripts/position_sizing.py` (stdlib only, offline):

```bash
python scripts/position_sizing.py --account 20000 --risk-pct 1 --entry 50 --stop 46
python scripts/position_sizing.py --kelly --win-prob 0.55 --payoff 1
python scripts/position_sizing.py --kelly --mu 0.08 --sigma 0.16   # continuous μ/σ²
```

`--account/--risk-pct/--entry/--stop` prints position size + shares under fixed-fractional risk; `--atr` variant uses ATR × multiplier as the stop distance. Run it; quote real output, never hand-wave numbers.

## Workflow

1. **Get the inputs**: account size, max loss per trade (default guidance 0.5–1%), entry/stop or ATR, strategy vol if vol-targeting.
2. **Compare methods side by side**: fixed-fractional (risk $ ÷ risk/share), ATR-based, vol-target per position, fractional Kelly (¼–½ of full Kelly — full Kelly's drawdowns are not survivable; 2× Kelly has zero growth).
3. **Apply portfolio limits**: per-day loss cap (2–3%), single-position cap (10–20%), leverage cap (1–2× for beginners), review drawdown (15–20% ⇒ stop and reassess).
4. **Write the risk policy**: per-trade/day/week limits, kill switch (max loss + what proves the strategy wrong), leverage allowed. A sizing answer without written limits is incomplete.
5. **Stress it**: how big is the loss if the stop gaps through by 2×? Reference crash scenarios in `references/drawdowns-and-crashes.md`.

## Rules

- Size by risk per trade, never by conviction or "sure thing" feel.
- Kelly inputs (edge estimate) are usually wrong optimistically — default to fractional Kelly and say why.
- Educational only, not financial advice.

## Worked example

Calculator output (real): 'risk budget: $200 (1% of $20,000) / risk/share: $4.00 -> position: 50 shares ($2,500 notional)'. Kelly demo: p=0.55,b=1 -> f*=0.10, half-Kelly 0.05.

## Decision table

| Situation | Action |
|---|---|
| Request matches this skill's description | Follow the workflow above |
| Request fits a sibling skill better | Route there (see *When to use / when not*) |
| Run under `--synthetic` looks brilliant | Leakage/bug hunt before any real-data claim |
| Inputs missing (market, size, dates) | Ask one question; otherwise use stated defaults and say so |

## Failure modes

Full Kelly on a guessed edge; sizing by conviction; no written daily-loss/kill-switch limits; ignoring gap-through-stop risk.

## Troubleshooting

- **`ModuleNotFoundError: qtlib`** — run scripts from this repo (`python scripts/<name>.py ...`); qtlib is vendored beside them.
- **`No data downloaded`** — check tickers/internet, or run `--synthetic` offline.
- **Brilliant results on `--synthetic`** — that's leakage, not edge: hunt same-bar fills/full-sample stats before trusting real-data output.
- **NaN/empty early rows** — expected: long lookbacks need a burn-in period.
- **`--plot` PNGs** are written to your current directory.

## References

- `references/position-sizing.md` — the five methods + limits table.
- `references/kelly.md` — Kelly derivations, half-Kelly rationale, fraction table.
- `references/drawdowns-and-crashes.md` — loss-recovery asymmetry + 9 crashes 1987–2022.
- `references/glossary.md` — plain-English terms, when present.
