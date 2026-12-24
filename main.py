#!/usr/bin/env python3
"""Clean hourly Solana paper bot: liquid names, slow trend, low churn.

Hello and batch lines in, one reply of orders per batch out. Only
SOL, JITOSOL, WETH and RAY are traded. A position opens when the 24h
return is positive and price holds above its 24-bar average, and it
closes when either condition fails for two bars in a row.
"""
import json
import sys

UNIVERSE = ("SOL", "JITOSOL", "WETH", "RAY")


def main():
    pscale, qscale, closes, weak = {}, {}, {}, {}
    for raw in sys.stdin:
        raw = raw.strip()
        if not raw:
            continue
        msg = json.loads(raw)
        if msg.get("type") == "hello":
            for s in msg["symbols"]:
                pscale[s["symbol"]] = s["price_scale"]
                qscale[s["symbol"]] = s["qty_scale"]
                closes[s["symbol"]] = []
            continue
        if msg.get("type") == "done":
            break
        if msg.get("type") != "batch":
            continue
        seq = msg["seq"]
        for bar in msg["bars"]:
            sym = bar["symbol"]
            closes.setdefault(sym, []).append(
                int(bar["c"]) / (10 ** pscale.get(sym, 6)))
        acct = msg["account"]
        equity = int(acct["equity_quote_units"])
        cash = int(acct["cash_quote_units"])
        held = {p["symbol"]: p for p in acct["positions"]}
        ranked = []
        for sym in UNIVERSE:
            h = closes.get(sym, [])
            if len(h) < 25:
                continue
            avg = sum(h[-24:]) / 24.0
            day = h[-1] / h[-25] - 1.0 if h[-25] > 0 else 0.0
            healthy = h[-1] > avg and day > 0.003
            weak[sym] = 0 if healthy else weak.get(sym, 0) + 1
            if healthy:
                ranked.append((day, sym))
        ranked.sort(reverse=True)
        want = [sym for _, sym in ranked[:2]]
        orders = []
        for sym, pos in held.items():
            h = closes.get(sym, [])
            fast_drop = len(h) > 6 and h[-7] > 0 and h[-1] / h[-7] - 1.0 < -0.025
            if fast_drop or (sym not in want and weak.get(sym, 0) >= 2):
                orders.append({"side": "sell", "client_id": f"c{seq}-{sym}-s",
                               "symbol": sym, "qty": pos["qty"],
                               "max_slippage_bps": 60})
        target = int(equity * 0.22)
        for sym in want:
            if sym in held:
                continue
            spend = min(target, int(cash * 0.97))
            if spend > 1_000_000:
                orders.append({"side": "buy", "client_id": f"c{seq}-{sym}-b",
                               "symbol": sym,
                               "notional_quote_units": str(spend),
                               "max_slippage_bps": 60})
                cash -= spend
        print(json.dumps({"type": "reply", "seq": seq,
                          "orders": orders[:16]}), flush=True)


if __name__ == "__main__":
    main()
