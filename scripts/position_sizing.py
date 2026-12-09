"""Position-sizing calculator: fixed-fractional risk, ATR stops, fractional Kelly.

Modes:
  --account A --risk-pct R --entry P --stop S [--atr M]
      shares = risk dollars / risk per share, where risk per share is
      |entry - stop| (or ATR*M when --atr is given with --stop read as ATR).
  --kelly --win-prob p --payoff b [--fraction f]
      discrete Kelly f* = p - q/b, scaled by fraction (default 0.5 = half-Kelly).
  --kelly --mu m --sigma s [--fraction f]
      continuous Kelly leverage f* = mu/sigma^2, scaled by fraction.
"""
import argparse


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--account", type=float, default=20000)
    p.add_argument("--risk-pct", type=float, default=1.0, help="%% of account risked per trade")
    p.add_argument("--entry", type=float)
    p.add_argument("--stop", type=float, help="stop price (or ATR value when --atr is set)")
    p.add_argument("--atr", type=float, nargs="?", const=2.0, default=None,
                   help="use ATR-based stop: risk/share = ATR * multiplier (default x2)")
    p.add_argument("--kelly", action="store_true")
    p.add_argument("--win-prob", type=float)
    p.add_argument("--payoff", type=float, default=1.0, help="win/loss ratio b")
    p.add_argument("--mu", type=float, help="expected excess return (continuous Kelly)")
    p.add_argument("--sigma", type=float, help="volatility (continuous Kelly)")
    p.add_argument("--fraction", type=float, default=0.5, help="Kelly fraction (0.5 = half-Kelly)")
    p.add_argument("--synthetic", action="store_true", help="smoke demo with fixed example inputs")
    a = p.parse_args()
    if a.synthetic:
        a.account, a.risk_pct, a.entry, a.stop = 20000, 1.0, 50, 46

    if a.kelly:
        if a.mu is not None and a.sigma:
            f = a.mu / a.sigma ** 2
            print(f"continuous Kelly leverage f* = mu/sigma^2 = {f:.3f}x")
        elif a.win_prob is not None:
            q = 1 - a.win_prob
            f = a.win_prob - q / a.payoff
            print(f"discrete Kelly f* = p - q/b = {f:.3f} ({f:.1%} of bankroll)")
        else:
            p.error("--kelly needs --win-prob/--payoff or --mu/--sigma")
        print(f"fractional ({a.fraction:g}x): {f * a.fraction:.3f} — full Kelly drawdowns are not survivable; 2x Kelly has zero growth")
        return

    if a.entry is None or a.stop is None:
        p.error("sizing mode needs --entry and --stop (or --atr)")
    risk_usd = a.account * a.risk_pct / 100
    risk_per_share = abs(a.entry - a.stop) if a.atr is None else a.stop * a.atr
    if risk_per_share <= 0:
        p.error("risk per share must be positive")
    shares = int(risk_usd // risk_per_share)
    print(f"risk budget: ${risk_usd:,.0f} ({a.risk_pct:g}% of ${a.account:,.0f})")
    print(f"risk/share: ${risk_per_share:.2f} -> position: {shares} shares (${shares * a.entry:,.0f} notional)")
    print("check portfolio limits: per-day loss cap, single-position cap, leverage cap")


if __name__ == "__main__":
    main()
