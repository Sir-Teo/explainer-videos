"""The Works' decline (Part 60): a profitable business in a shrinking market, and rivals deciding who leaves first.
numpy only; no manim.

**A shrinking business.**  Revenue falls by ``decline`` a year.  What is left after variable costs (the contribution,
``margin`` of revenue) pays fixed costs: plants, offices, a sales force.  Run as usual, the fixed costs stay; harvested,
they are cut by ``cut`` a year down to a ``floor`` the business cannot go below.  The business closes in the first year
its profit would be negative, and then pays what it owes that the business cannot outlive (pensions, clean-up: the
``liability``), less what its assets fetch (``salvage``).  Its value is the discounted profits until then, less the
discounted bill.

**Three choices** (Run it).  *Harvest*: cut and collect.  *Reinvest*: spend for some years on a successor, which works
with some probability and then grows, while the old business shrinks faster because the new one takes its customers.
*Sell*: a consolidator that owns similar businesses can cut deeper (shared presses, offices, trucks); it pays the
harvest value plus a share of what its deeper cuts are worth, and takes on the liabilities.

**Who leaves first.**  Ghemawat and Nalebuff (1985): firms with capacities sell into a market whose demand shrinks; the
price is P = A(t) - Q, each sells its Cournot output up to its capacity at a unit cost ``c``, and each pays ``f`` a year
for every unit of capacity it keeps.  Every firm knows the date after which even it alone could not cover its costs:
with equal costs, the smaller the firm, the later that date, because its capacity costs less to keep.  So when the
market can no longer carry everyone, the firm that would last least long alone gives up first: with equal costs, the
largest; with a large enough cost advantage, the large firm outlasts the small.  ``exit_order`` plays that rule, and
``exit_order(..., rule="small first")`` the opposite one for comparison.

    >>> r = exit_order([("big", 30.0, 1.0, 1.0), ("small", 10.0, 1.0, 1.0)], a0=60.0, decline=0.05)
    >>> r["order"]
    ['big', 'small']
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Business:
    revenue: float = 1.0      # this year's revenue, $bn
    margin: float = 0.45      # contribution: revenue less variable costs, as a share of revenue
    fixed: float = 0.25       # fixed costs a year, $bn
    decline: float = 0.08     # yearly fall in revenue
    cut: float = 0.06         # share of fixed costs a harvester cuts each year
    floor: float = 0.35       # fixed costs cannot fall below this share of today's
    liability: float = 0.50   # pensions and clean-up due at closure, $bn
    salvage: float = 0.10     # what the assets fetch at closure, $bn
    rate: float = 0.08        # discount rate
    years: int = 60


def path(b: Business, harvest: bool = True, extra_decline: float = 0.0, fixed_mult: float = 1.0) -> dict:
    """Year-by-year revenue, fixed costs and profit until the business closes.  ``fixed_mult`` scales the fixed costs
    (a consolidator's deeper cuts); ``extra_decline`` adds to the yearly fall (a successor taking customers)."""
    rev, fix, prof = [], [], []
    close = b.years
    for t in range(b.years):
        r = b.revenue * (1.0 - b.decline - extra_decline) ** t
        f = b.fixed * fixed_mult * (max(b.floor, (1.0 - b.cut) ** t) if harvest else 1.0)
        p = b.margin * r - f
        if p < 0:
            close = t
            break
        rev.append(r)
        fix.append(f)
        prof.append(p)
    pv = sum(p / (1.0 + b.rate) ** (t + 1) for t, p in enumerate(prof))
    bill = (b.liability - b.salvage) / (1.0 + b.rate) ** (close + 1)
    return {"revenue": rev, "fixed": fix, "profit": prof, "close": close, "pv_profit": pv, "pv_bill": bill,
            "value": pv - bill, "cash": sum(prof)}


def harvest(b: Business) -> dict:
    return path(b, harvest=True)


def as_usual(b: Business) -> dict:
    return path(b, harvest=False)


def reinvest(b: Business, spend: float = 0.10, years: int = 4, p: float = 0.35, start: float = 0.15,
             growth: float = 0.15, margin: float = 0.25, mature: int = 15, cannibal: float = 0.03) -> dict:
    """Harvest the old business while spending ``spend`` a year for ``years`` years on a successor.  With probability
    ``p`` the successor works: from year ``years`` its revenue starts at ``start`` and grows at ``growth`` for ``mature``
    years, then holds, earning ``margin``; and it takes customers, so the old business falls ``cannibal`` a year faster.
    If it fails, the spending is lost and the old business shrinks as before."""
    old_hit = path(b, harvest=True, extra_decline=cannibal)
    old_miss = path(b, harvest=True)
    pv_spend = sum(spend / (1.0 + b.rate) ** (t + 1) for t in range(years))
    pv_new = 0.0
    for t in range(years, b.years):
        k = min(t - years, mature)
        pv_new += margin * start * (1.0 + growth) ** k / (1.0 + b.rate) ** (t + 1)
    win = old_hit["value"] + pv_new - pv_spend
    lose = old_miss["value"] - pv_spend
    return {"value": p * win + (1.0 - p) * lose, "win": win, "lose": lose, "pv_new": pv_new, "pv_spend": pv_spend, "p": p}


def sell(b: Business, buyer_cut: float = 0.25, share: float = 0.5) -> dict:
    """Sell to a consolidator whose fixed costs for the business are ``buyer_cut`` lower (merged back offices, shared
    plants).  It pays the seller's own harvest value plus ``share`` of the difference; the liabilities go with the
    business."""
    own = harvest(b)
    theirs = path(b, harvest=True, fixed_mult=1.0 - buyer_cut)
    synergy = theirs["value"] - own["value"]
    return {"price": own["value"] + share * synergy, "synergy": synergy, "buyer_value": theirs["value"],
            "buyer_close": theirs["close"], "value": own["value"] + share * synergy}


def choices(b: Business, **kw) -> dict:
    """The three choices' values for one business (and running it as usual), in $bn."""
    return {"as usual": as_usual(b)["value"], "harvest": harvest(b)["value"],
            "reinvest": reinvest(b, **kw.get("reinvest", {}))["value"], "sell": sell(b, **kw.get("sell", {}))["value"]}


def cournot(a: float, firms: dict, active: list) -> dict:
    """Outputs of the active firms in a market with price a - Q: each sells its best response to the others, up to its
    capacity (Cournot with capacity limits), found by iterating best responses."""
    q = {n: min(firms[n]["k"], max(0.0, (a - firms[n]["c"]) / (len(active) + 1))) for n in active}
    for _ in range(500):
        old = dict(q)
        for n in active:
            rest = sum(q[m] for m in active if m != n)
            q[n] = min(firms[n]["k"], max(0.0, (a - firms[n]["c"] - rest) / 2.0))
        if max(abs(q[n] - old[n]) for n in active) < 1e-10:
            break
    return q


def exit_order(firms: list, a0: float = 60.0, decline: float = 0.05, years: int = 80, rule: str = "survivability") -> dict:
    """Firms (name, capacity, unit cost, yearly cost of keeping a unit of capacity) in a market with price A(t) - Q and
    A(t) = a0 (1 - decline)^t.  Each year the active firms sell their Cournot outputs up to capacity and pay for all
    their capacity.  While some active firm is losing money, one firm leaves: under ``survivability`` (Ghemawat and
    Nalebuff's equilibrium) the one whose last profitable year as the only producer comes first; under ``small first``,
    the smallest.  Returns the order, exit years, each firm's last year alone, and discounted profits (at 8%)."""
    def a(t):
        return a0 * (1.0 - decline) ** t

    info = {n: {"k": k, "c": c, "f": f} for n, k, c, f in firms}

    def alone(n):              # last year the firm alone covers its costs, producing its best output
        d = info[n]
        last = -1
        for t in range(years * 4):
            q = min(d["k"], max(0.0, (a(t) - d["c"]) / 2.0))
            if (a(t) - q - d["c"]) * q - d["f"] * d["k"] >= 0:
                last = t
            elif last >= 0:
                break
        return last
    for n in info:
        info[n]["alone"] = alone(n)
    active = [n for n, *_ in firms]
    order, exit_year, pv = [], {}, {n: 0.0 for n in info}
    for t in range(years):
        while active:
            q = cournot(a(t), info, active)
            tot = sum(q.values())
            prof = {n: (a(t) - tot - info[n]["c"]) * q[n] - info[n]["f"] * info[n]["k"] for n in active}
            if all(v >= 0 for v in prof.values()):
                break
            if rule == "small first":
                out = min(active, key=lambda n: (info[n]["k"], -info[n]["alone"]))
            else:
                out = min(active, key=lambda n: (info[n]["alone"], -info[n]["k"]))
            active.remove(out)
            order.append(out)
            exit_year[out] = t
        if active:
            q = cournot(a(t), info, active)
            tot = sum(q.values())
            for n in active:
                pv[n] += ((a(t) - tot - info[n]["c"]) * q[n] - info[n]["f"] * info[n]["k"]) / 1.08 ** (t + 1)
    return {"order": order, "exit": exit_year, "pv": pv, "alone": {n: d["alone"] for n, d in info.items()}}


def years_of_cash(profits: list, horizon_value: float) -> float:
    """The part's unit: how many of this year's cash flows the business has left, counting each future year's
    discounted profit as a fraction of this year's."""
    return horizon_value / profits[0] if profits and profits[0] > 0 else 0.0


__all__ = ["Business", "path", "harvest", "as_usual", "reinvest", "sell", "choices", "cournot", "exit_order", "years_of_cash", "replace"]
