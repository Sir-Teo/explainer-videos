"""The Works' life cycle (Part 59): a new industry with entry, learning and exit, which rises to many producers and
then shakes out to a few.  numpy only; no manim.

**The market.**  Demand is Q = A(t) p^-eps, and A(t) grows along an S-curve (Part 7) to its full size.  The price each
year is the one at which buyers take what the producers make.

**A firm** has a unit cost and an output.  Each year its output grows with its margin (it reinvests what it earns) and
its cost falls by process improvement whose return rises with its output, as in Klepper (1996): a firm making more
spreads the cost of each improvement over more units, so large firms get cheaper faster, down to the lowest cost the
technology allows.  A firm leaves after ``exit_years`` years in which the price is below its cost by more than
``exit_loss``, or its share is below the share needed to keep dealers and buyers, which rises from nothing to
``min_share`` as the market matures (Klepper and Simons found distribution mattered to tyre makers' survival).  A
would-be entrant stays out once its first-year output would be less than half that share.

**Entry.**  Each year some would-be producers look at the market.  Each can make the product at a cost drawn around the
entrants' best-practice cost, which falls slowly as know-how spreads.  It enters, small, if the price beats its cost by
``entry_margin``.  Early on many enter.  Entry stops first because a newcomer, starting small, cannot win the share it
needs to keep dealers; then, as the incumbents grow and get cheaper, the price falls below what newcomers can manage at
all.  The small, dear producers leave: the shakeout.

``industry`` runs a random industry; ``cohort`` runs a fixed list of entrants (Run it); ``per_mile`` is the arithmetic of
a robotaxi mile against a driven one.

    >>> r = industry(seed=1)
    >>> r["peak"] > 3 * r["firms"][-1] and r["peak_year"] < len(r["firms"]) - 10
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Market:
    years: int = 60
    a_max: float = 100.0          # full market size (units at price 1)
    eps: float = 1.5              # price elasticity of demand
    t_mid: float = 18.0           # year of fastest growth
    tau: float = 5.0              # S-curve width
    c0: float = 1.0               # entrants' best-practice cost in year 0
    spill: float = 0.01           # yearly fall in entrants' best-practice cost (know-how spreading)
    sigma: float = 0.25           # spread of entrants' costs (log)
    pool: int = 8                 # would-be entrants each year
    entry_margin: float = 0.10    # price must beat an entrant's cost by this share
    q0: float = 0.4               # an entrant's first-year output
    growth: float = 0.5           # output growth per unit of margin
    learn: float = 0.03           # process improvement per year, per unit of log output
    exit_loss: float = 0.10       # leave when the price is this far below cost
    exit_years: int = 3           # ... for this many years running
    floor: float = 0.3            # the lowest unit cost the technology allows, as a share of c0
    min_share: float = 0.04       # a producer with less of the market than this cannot keep its dealers and leaves


def demand_scale(m: Market, t: float) -> float:
    return m.a_max / (1.0 + math.exp(-(t - m.t_mid) / m.tau))


def price(m: Market, t: int, total: float) -> float:
    """The price at which buyers take ``total`` units in year t (capped at 5 times the entrants' first cost)."""
    if total <= 0:
        return 5.0 * m.c0
    return min(5.0 * m.c0, (demand_scale(m, t) / total) ** (1.0 / m.eps))


def threshold(m: Market, t: int) -> float:
    """The share of the market a producer needs to keep its dealers: nothing in the early years, rising to ``min_share``
    as the market matures (between t_mid - 2 tau and t_mid + 2 tau)."""
    return m.min_share * min(1.0, max(0.0, (t - m.t_mid + 2 * m.tau) / (4 * m.tau)))


def _step(m: Market, t: int, firms: list) -> float:
    """One year: price, growth, cost reduction, exit (in place).  Returns the price."""
    live = [f for f in firms if f["alive"]]
    total = sum(f["q"] for f in live)
    p = price(m, t, total)
    for f in live:
        margin = (p - f["c"]) / p
        f["q"] *= max(0.3, 1.0 + m.growth * max(-0.5, min(0.5, margin)))
        lo = m.floor * m.c0
        f["c"] = lo + (f["c"] - lo) * math.exp(-m.learn * math.log1p(f["q"]))
        losing = p < f["c"] * (1.0 - m.exit_loss) or f["q"] < threshold(m, t) * total
        f["bad"] = f["bad"] + 1 if losing else 0
        if f["bad"] >= m.exit_years:
            f["alive"], f["exit"] = False, t
    return p


def industry(m: Market | None = None, seed: int = 59) -> dict:
    """A random industry: each year would-be entrants draw costs and enter if the price is high enough.  Returns the
    number of producers, entrants, exits and the price each year; the peak; and survival by entry year."""
    m = m or Market()
    rng = np.random.default_rng(seed)
    firms: list = []
    n, ent, ex, ps, top = [], [], [], [], []
    for t in range(m.years):
        live = [f for f in firms if f["alive"]]
        p_now = price(m, t, sum(f["q"] for f in live))
        best = m.c0 * (1.0 - m.spill) ** t
        new = 0
        for _ in range(m.pool):
            c = best * math.exp(m.sigma * rng.standard_normal())
            if p_now > c * (1.0 + m.entry_margin) and m.q0 >= 0.5 * threshold(m, t) * sum(f["q"] for f in live):
                firms.append({"c": c, "q": m.q0, "alive": True, "entry": t, "exit": None, "bad": 0})
                new += 1
        before = sum(f["alive"] for f in firms)
        p = _step(m, t, firms)
        after = sum(f["alive"] for f in firms)
        n.append(after)
        ent.append(new)
        ex.append(before - after)
        ps.append(p)
        qs = sorted((f["q"] for f in firms if f["alive"]), reverse=True)
        top.append(sum(qs[:4]) / sum(qs) if qs else 0.0)
    peak = int(np.argmax(n))
    by_cohort: dict = {}
    for f in firms:
        c = by_cohort.setdefault(f["entry"], [0, 0])
        c[0] += 1
        c[1] += 1 if f["alive"] else 0
    shares = sorted(((f["q"], i) for i, f in enumerate(firms) if f["alive"]), reverse=True)
    total = sum(q for q, _ in shares)
    return {"firms": n, "entry": ent, "exit": ex, "price": ps, "top4_path": top, "peak": n[peak], "peak_year": peak,
            "entrants": len(firms), "survivors": n[-1], "cohorts": by_cohort,
            "top4": sum(q for q, _ in shares[:4]) / total if total else 0.0}


def cohort(entrants: list, m: Market | None = None, years: int = 30) -> list:
    """A fixed list of entrants (name, entry year, starting cost, starting output) and nobody else: who is still
    producing after ``years``?  Returns each entrant's fate: exit year (None if alive), final share and cost, and its
    path: (year, unit cost, share of the market) for every year it produced."""
    m = m or Market()
    firms = []
    for t in range(years):
        for name, year, c, q in entrants:
            if year == t:
                firms.append({"name": name, "c": c, "q": q, "alive": True, "entry": t, "exit": None, "bad": 0, "path": []})
        live = [f for f in firms if f["alive"]]
        _step(m, t, firms)
        tot = sum(f["q"] for f in live) or 1.0
        for f in live:
            f["path"].append((t, f["c"], f["q"] / tot))
    total = sum(f["q"] for f in firms if f["alive"])
    return [{"name": f["name"], "entry": f["entry"], "exit": f["exit"], "alive": f["alive"],
             "share": f["q"] / total if (f["alive"] and total) else 0.0, "cost": f["c"], "path": f["path"]} for f in firms]


def per_mile(vehicle: float, life_miles: float, remote_per_hour: float, vehicles_per_remote: float, mph_paid: float,
             insurance: float, energy: float, upkeep: float, depot: float) -> dict:
    """A robotaxi's cost per paid mile: the vehicle (and its sensors) spread over the paid miles of its life, the remote
    assistance shared among vehicles, insurance, energy, upkeep and cleaning, and the depot; dollars per paid mile."""
    parts = {"vehicle": vehicle / life_miles,
             "remote help": remote_per_hour / vehicles_per_remote / mph_paid,
             "insurance": insurance, "energy": energy, "upkeep and cleaning": upkeep, "depot and charging": depot}
    return {"parts": parts, "total": sum(parts.values())}
