"""The Works' regimes (Part 61): one steel industry, and one company in it, run under five rule books.  numpy only; no
manim.

**The market.**  Demand for steel is Q = A(t) / p: it grows quickly for fifteen years as the country builds, then
falls back in a slump and recovers slowly.  The same demand path is used under every rule book, so only the rules
differ.  When capacity can meet demand above the variable cost ``c``, the industry runs flat out and the price clears
the market; when it cannot sell everything above cost, the price is ``c`` and capacity stands idle.

**The rules.**  Each rule book (``Rules``) sets five things.  The cost of capital (``rate``): what owners and lenders
want for the money tied up in a unit of capacity.  How hard it is to shed workers (``fire``: the share of a desired cut
that cannot be made within the year; the rest are kept on the payroll).  Who may add capacity (``entry``): anyone who
expects to cover the cost of capital (*free*), only the incumbents (*coordinated*, as when a ministry and main banks
allocate it), almost nobody (*licensed*, as under India's licences), or local governments competing for plants whatever
the margin (*subsidized*).  The share of new capacity paid for by the state (``subsidy``).  And whether loss-making
capacity may close (``exit``).  Capacity is added when the margin over cost beats the user cost of capital, (rate +
depreciation) times the unsubsidized cost of a unit; it wears out at ``depreciation`` a year, faster when idle and exit
is allowed.

``run(rules)`` plays thirty years and reports capacity against demand, utilization, the price, jobs and the incumbent
company's profits; ``compare()`` runs the five rule books of the film.

    >>> r = compare()
    >>> r["China"]["overcapacity"] > r["America"]["overcapacity"] > r["India (licences)"]["overcapacity"]
    True
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class Rules:
    name: str
    rate: float = 0.08          # cost of capital
    fire: float = 0.1           # share of a desired layoff that cannot be made in the year
    entry: str = "free"         # free, coordinated, licensed, subsidized
    subsidy: float = 0.0        # share of new capacity's cost paid by the state
    exit: bool = True           # may idle capacity close?
    state_push: float = 0.0     # extra capacity local governments add each boom year, as a share of capacity


@dataclass(frozen=True)
class Market:
    years: int = 30
    a0: float = 80.0            # demand index in year 0 (spending on steel; at a price of c buyers take a0 / c)
    boom: float = 0.08          # demand growth a year for the first ``boom_years``
    boom_years: int = 15
    slump: float = 0.30         # the fall in demand when the boom ends
    after: float = 0.01         # growth a year after the slump
    c: float = 0.6              # variable cost per unit (iron ore, coal, scrap, power)
    k: float = 2.0              # cost of a unit of yearly capacity
    depreciation: float = 0.04
    idle_close: float = 0.10    # extra capacity closed a year when utilization is below ``idle_at`` and exit is allowed
    idle_at: float = 0.8
    beta: float = 0.5           # how strongly incumbents respond to the margin over the user cost
    gamma: float = 0.3          # how strongly entrants respond
    labour: float = 1.0         # workers per unit of output
    wage: float = 0.1           # yearly wage per worker
    share0: float = 0.25        # the incumbent company's share of capacity in year 0
    k0: float = 95.0            # capacity in year 0


def demand(m: Market, t: int) -> float:
    if t < m.boom_years:
        return m.a0 * (1 + m.boom) ** t
    peak = m.a0 * (1 + m.boom) ** (m.boom_years - 1)
    return peak * (1 - m.slump) * (1 + m.after) ** (t - m.boom_years)


def run(rules: Rules, m: Market | None = None) -> dict:
    """Thirty years of one steel industry under ``rules``.  Returns paths of demand at cost, capacity, output, price,
    utilization and jobs, the incumbent company's capacity and profits, and summaries."""
    m = m or Market()
    K, own = m.k0, m.k0 * m.share0
    N = None
    out = {k: [] for k in ("demand", "capacity", "output", "price", "util", "jobs", "own_cap", "own_profit", "hoarded")}
    pv = 0.0
    for t in range(m.years):
        A = demand(m, t)
        at_cost = A / m.c                       # what buyers would take at a price equal to variable cost
        Q = min(K, at_cost)
        p = max(m.c, A / K)
        util = Q / K
        target = m.labour * Q
        if N is None or target >= N:
            N = target
            hoard = 0.0
        else:
            N = N - (1 - rules.fire) * (N - target)
            hoard = N - target
        user = (rules.rate + m.depreciation) * m.k
        margin = p - m.c
        signal = (margin - user * (1 - rules.subsidy)) / user
        if rules.entry == "licensed":         # the licence allows replacing worn capacity and a little more
            inc = m.depreciation + 0.02 if signal > 0 else m.depreciation
        else:
            inc = float(np.clip(m.beta * signal, 0.0, 0.15))
        ent = 0.0
        if rules.entry == "free":
            ent = float(np.clip(m.gamma * signal, 0.0, 0.10))
        elif rules.entry == "subsidized":
            ent = float(np.clip(m.gamma * signal, 0.0, 0.10)) + (rules.state_push if t < m.boom_years else rules.state_push / 3)
        closing = m.depreciation + (m.idle_close if (rules.exit and util < m.idle_at) else 0.0)
        share = own / K
        own_profit = share * (margin * Q - m.wage * hoard) - (rules.rate + m.depreciation) * m.k * own \
            + rules.subsidy * m.k * inc * own
        pv += own_profit / (1 + rules.rate) ** (t + 1)
        for key, v in (("demand", at_cost), ("capacity", K), ("output", Q), ("price", p), ("util", util), ("jobs", N),
                       ("own_cap", own), ("own_profit", own_profit), ("hoarded", hoard)):
            out[key].append(v)
        own = own * (1 + inc - closing)          # the incumbent company grows with the incumbents
        K = max(K * (1 + inc + ent - closing), own)   # entrants add to the industry, not to the company
    b = m.boom_years
    jobs = out["jobs"]
    slump_cut = 100 * (1 - min(jobs[b:b + 3]) / jobs[b - 1])
    over = float(np.mean([k / d for k, d in zip(out["capacity"][b:], out["demand"][b:])]))
    return dict(out, rules=rules, pv=pv, overcapacity=over, util_after=float(np.mean(out["util"][b:])),
                price_boom=float(np.mean(out["price"][:b])), price_after=float(np.mean(out["price"][b:])),
                slump_job_cut=slump_cut, own_share_end=out["own_cap"][-1] / out["capacity"][-1],
                cap_end=out["capacity"][-1])


# the film's five rule books; the same figures are this series' assumptions in the Register (rows_p61.py, wk61.*)
RULEBOOKS = [
    Rules("America", rate=0.09, fire=0.1, entry="free", subsidy=0.0, exit=True),
    Rules("Germany", rate=0.07, fire=0.6, entry="free", subsidy=0.0, exit=True),
    Rules("Japan and Korea", rate=0.05, fire=0.8, entry="coordinated", subsidy=0.10, exit=False),
    Rules("China", rate=0.04, fire=0.4, entry="subsidized", subsidy=0.25, exit=False, state_push=0.08),
    Rules("India (licences)", rate=0.10, fire=0.9, entry="licensed", subsidy=0.0, exit=False),
]


def compare(m: Market | None = None, books=None) -> dict:
    return {r.name: run(r, m) for r in (books or RULEBOOKS)}


__all__ = ["Rules", "Market", "demand", "run", "compare", "RULEBOOKS", "replace"]
