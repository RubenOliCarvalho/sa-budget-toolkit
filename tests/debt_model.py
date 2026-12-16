"""Independent Python model of the debt payoff plan, for checking the workbook."""

from dataclasses import dataclass


@dataclass
class Result:
    order: list          # debt names in payoff order
    months: dict         # name -> months with a balance after payment
    cost: dict           # name -> interest and fees paid (None if not paid off)


def simulate(debts, method="Avalanche", extra=0.0, lumps=None, horizon=240):
    """debts: list of dicts with name, balance, rate, payment, fee, own_order.
    lumps: {month_index (1-based): amount}."""
    lumps = lumps or {}
    active = [d for d in debts if d.get("name") and (d.get("balance") or 0) > 0]
    if method == "Snowball":
        key = lambda i_d: (i_d[1]["balance"], i_d[0])
    elif method == "Own order":
        key = lambda i_d: (i_d[1].get("own_order") or 1000 + i_d[0] + 1, i_d[0])
    else:
        key = lambda i_d: (-(i_d[1].get("rate") or 0), i_d[0])
    ordered = [d for _, d in sorted(enumerate(active), key=key)]

    bal = {d["name"]: float(d["balance"]) for d in ordered}
    paid_total = {d["name"]: 0.0 for d in ordered}
    months = {d["name"]: 0 for d in ordered}
    budget = sum(d.get("payment") or 0 for d in ordered) + extra
    for t in range(1, horizon + 1):
        owed = {}
        for d in ordered:
            b = bal[d["name"]]
            owed[d["name"]] = 0.0 if b <= 0 else b * (1 + (d.get("rate") or 0) / 12) + (d.get("fee") or 0)
        pool = budget + lumps.get(t, 0) - sum(min(owed[d["name"]], d.get("payment") or 0) for d in ordered)
        for d in ordered:
            n = d["name"]
            base = min(owed[n], d.get("payment") or 0)
            room = max(0.0, owed[n] - (d.get("payment") or 0))
            extra_here = min(room, max(0.0, pool))
            pool -= room
            paid = base + extra_here
            paid_total[n] += paid
            left = owed[n] - paid
            bal[n] = 0.0 if left < 0.005 else left
            if bal[n] > 0:
                months[n] += 1
    cost = {n: (paid_total[n] - next(d["balance"] for d in ordered if d["name"] == n)
                if months[n] < horizon else None) for n in bal}
    return Result([d["name"] for d in ordered], months, cost)
