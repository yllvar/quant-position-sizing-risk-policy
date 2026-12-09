# position-sizing-risk-policy

Size positions by risk: fixed-fractional, ATR, vol-target and fractional-Kelly calculator (stdlib) plus a written risk policy with kill switch.

![license](https://img.shields.io/badge/license-MIT%20code%20·%20CC%20BY%204.0-blue) ![skill](https://img.shields.io/badge/Claude%20Code-skill-191919) ![version](https://img.shields.io/badge/version-0.2.0-D97757)

Position sizing by risk (fixed-fractional, ATR, vol-target, fractional Kelly) plus a personal risk policy with kill switch.

## What this skill does

Position sizing by risk (fixed-fractional, ATR, vol-target, fractional Kelly) plus a personal risk policy with kill switch.

The `SKILL.md` workflow plus the distilled references in `references/` carry the full method — the description above is the trigger, the body is the procedure.

## When to use it — and when not

**Use it when:** account $20k, risk 1% per trade, entry 50 stop 46 — how many shares?; half-kelly fraction for p=0.55, b=1?

**Use a different skill when:** tasks outside the description above — see the sibling skills below for the routing boundary.

## Install

Personal (available in every project):

```bash
git clone https://github.com/yllvar/quant-position-sizing-risk-policy.git ~/.claude/skills/position-sizing-risk-policy
```

Per-project (only this repo gets it):

```bash
mkdir -p .claude/skills
git clone https://github.com/yllvar/quant-position-sizing-risk-policy.git .claude/skills/position-sizing-risk-policy
```

Or download the release zip (`position-sizing-risk-policy-0.2.0.zip` on the
[Releases page](https://github.com/yllvar/quant-position-sizing-risk-policy/releases)), unzip it,
and place the `position-sizing-risk-policy/` folder in either skills directory above.

### Requirements

- Python 3.10+ — stdlib only, no third-party dependencies, runs offline.

## Try it

Ask Claude (in Claude Code or claude.ai with this skill installed):

- "Account $20k, risk 1% per trade, entry 50 stop 46 — how many shares?"
- "Half-Kelly fraction for p=0.55, b=1?"
- "Write my risk policy with a kill switch"

Or invoke directly in Claude Code: `/position-sizing-risk-policy`

## Worked example

Calculator output (real): 'risk budget: $200 (1% of $20,000) / risk/share: $4.00 -> position: 50 shares ($2,500 notional)'. Kelly demo: p=0.55,b=1 -> f*=0.10, half-Kelly 0.05.

## How it works

Claude matches your request against the `SKILL.md` description, loads the skill body, then reads only the `references/` files the step needs (progressive disclosure). Bundled scripts run locally; `--synthetic` mode works fully offline on random data — a good strategy must *not* look brilliant there.

## Failure modes (read before trusting it)

Full Kelly on a guessed edge; sizing by conviction; no written daily-loss/kill-switch limits; ignoring gap-through-stop risk.

## Troubleshooting

- **`ModuleNotFoundError: qtlib`** — run scripts from this repo (`python scripts/<name>.py ...`) so `scripts/` is on the path; qtlib is vendored beside them.
- **`No data downloaded`** — check tickers/internet, or run `--synthetic` offline.
- **Brilliant results on `--synthetic`** — that's leakage, not edge: hunt same-bar fills/full-sample stats before trusting real-data output.
- **`--plot` PNGs** are written to your current directory (gitignored in most repos).

## Repository layout

```
position-sizing-risk-policy/
├── SKILL.md            # trigger description + workflow (loaded when the skill fires)
├── references/         # distilled guides, loaded on demand
├── scripts/          # runnable code (see Scripts below)
├── evals/
│   └── trigger-cases.yml   # should / should-not trigger tests
└── .factory.lock.json  # pinned shared-component hashes (factory drift detector)
```

## References in this repo

- `references/drawdowns-and-crashes.md`
- `references/kelly.md`
- `references/position-sizing.md`
- `references/glossary.md`

## Scripts

- `scripts/position_sizing.py`

## Related skills

- [`quant-backtest-engine`](https://github.com/yllvar/quant-backtest-engine) — Honest daily-bar backtesting on the shared qtlib engine (next-bar fills, costs, hold-out).
- [`quant-honest-backtest`](https://github.com/yllvar/quant-honest-backtest) — Audit and build backtests against the 12 pitfalls + pre-flight checklist; net/gross, full/hold-out verdicts.
- [`quant-strategy-spec`](https://github.com/yllvar/quant-strategy-spec) — Turn a one-line trading idea into a falsifiable spec (universe, signal, sizing, costs, rejection rule).
- [`quant-paper-to-rules`](https://github.com/yllvar/quant-paper-to-rules) — Extract exact, testable rules and a replication plan from a paper, thread or blog post.
- [`quant-walk-forward-validation`](https://github.com/yllvar/quant-walk-forward-validation) — Choose parameters on past data only, step forward, and stitch the out-of-sample curve.
- [`quant-backtest-skeptic`](https://github.com/yllvar/quant-backtest-skeptic) — Hostile pass/fix/reject review of a backtest or strategy file, citing pitfalls by line.
- [`quant-paper-trading-runbook`](https://github.com/yllvar/quant-paper-trading-runbook) — Paper-trading setup and graduation rule: kill switch, logs, idempotent orders, go-live criteria.
- [`quant-trade-journal-review`](https://github.com/yllvar/quant-trade-journal-review) — Compare live/paper fills against the backtest; slippage and rule-break review, one lesson per day.
- [`quant-learning-coach`](https://github.com/yllvar/quant-learning-coach) — Diagnostic placement, staged learning plan with checkpoints, 30-day sprint, and quizzing.
- [`quant-strategy-explainer`](https://github.com/yllvar/quant-strategy-explainer) — Explain a strategy in plain English with a numeric example, who-is-on-the-other-side, and how it fails.
- [`quant-interview-coach`](https://github.com/yllvar/quant-interview-coach) — Quant interview drills: probability, mental maths, market making, EV puzzles, Fermi, with scoring.
- [`quant-maths-tutor`](https://github.com/yllvar/quant-maths-tutor) — Teach probability, time-series and options maths for traders, with worked examples and checks.
- [`quant-is-edge-real`](https://github.com/yllvar/quant-is-edge-real) — Statistical evidence check: t-stat, confidence intervals, variant counting, alpha/beta regression.
- [`quant-leakage-safe-ml-validation`](https://github.com/yllvar/quant-leakage-safe-ml-validation) — Leakage-safe ML validation for trading signals: purged/walk-forward CV, baselines, after-cost reporting.
- [`quant-onchain-signal-vetting`](https://github.com/yllvar/quant-onchain-signal-vetting) — Vet an on-chain signal honestly: hypothesis, source, point-in-time labels, baseline, rejection rule.
- [`quant-data-and-tool-picker`](https://github.com/yllvar/quant-data-and-tool-picker) — Choose data sources, brokers/APIs and open-source libraries by need, cost, paper support and maintenance risk.
- [`quant-trading-guardrails`](https://github.com/yllvar/quant-trading-guardrails) — Set up guardrails before any broker connection: paper-only defaults, hard limits in code, secret hygiene, confirm-before-trade.
- [`quant-prompts-library`](https://github.com/yllvar/quant-prompts-library) — 100 categorised copy-paste Claude prompts for quant learning, research, coding, backtesting, risk, data, crypto, journaling and interviews.
- [`quant-cross-sectional-factor-ranking`](https://github.com/yllvar/quant-cross-sectional-factor-ranking) — Rank a universe by a score (momentum, reversal, low-vol, beta) and hold top/bottom quantiles, long-only or long-short.
- [`quant-trend-following-gtaa`](https://github.com/yllvar/quant-trend-following-gtaa) — Per-asset trend rules: sign of past return or moving-average filter, vol-sized, across asset classes.
- [`quant-volatility-targeting-risk-parity`](https://github.com/yllvar/quant-volatility-targeting-risk-parity) — Scale exposure to constant target volatility; inverse-volatility (risk-parity style) portfolio weights.
- [`quant-pairs-statistical-arbitrage`](https://github.com/yllvar/quant-pairs-statistical-arbitrage) — Pairs trading with rolling hedge ratio and z-score entries/exits; PCA residual arbitrage sketch.
- [`quant-calendar-effects-decomposition`](https://github.com/yllvar/quant-calendar-effects-decomposition) — Calendar-window strategies (turn-of-month, Halloween) and overnight-vs-intraday return decomposition.

## Versioning & provenance

- Version `0.2.0` (see `CHANGELOG.md`). Built by a skill factory from an
  open-source course repository — see `NOTICE` for attribution. Shared
  components (engine, glossary, checklists) are vendored copies pinned in
  `.factory.lock.json`; upstream fixes flow in through factory syncs, so please
  file issues here but expect fixes to land via the factory (see
  `CONTRIBUTING.md`).

## Licence

Dual licence, matching the source repository: **code is MIT, prose is
CC BY 4.0** — see `LICENSE` (MIT) and `LICENSE-CC-BY.md`, plus attribution in
`NOTICE`. Educational only, not financial advice.
