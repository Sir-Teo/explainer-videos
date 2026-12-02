"""The Works' group (Part 58): a holding company that owns several of the series' model businesses and allocates one pool
of cash among them, against the same businesses standing alone.  numpy only; no manim.

**A business** has capital, earns operating cash on it each year (``cash_yield``) and has a schedule of new projects:
the first dollar invested returns ``a`` a year forever, and the return falls by a factor of e for every ``s`` billion
invested in a year, so the marginal return on the I-th billion is a exp(-I/s).  A project is worth doing when its return
beats the cost of capital r.  A year's investment I creates value

    V(I) = (a s (1 - exp(-I/s)) - r I) / r,

the extra return above r on every dollar, kept forever.  The best investment is I*(r) = s ln(a / r) (none if a <= r).

**Standing alone**, a business invests its own cash first; money from outside costs a premium ``wedge`` over r, so a
business short of cash invests only up to I*(r + wedge), or all its cash if that is more.  Cash it does not need is
paid out.

**The group** pools every business's cash, pays its head office, and allocates by one of four rules:

- ``pick`` (winner-picking): invest where the marginal return is highest, so returns are equal across businesses; pay
  out what is left once every project beating r is funded; borrow at r + wedge only for projects beating that.  The
  head office sees each business's ``a`` with error ``noise`` (a lognormal factor), and allocates on what it sees.
- ``socialist``: share the pooled cash in proportion to capital, whatever the returns, and each business spends its
  share (Scharfstein and Stein's 'socialism').
- ``empire``: like ``pick``, but nothing is paid out: all the pooled cash is invested, even below r.
- ``alone``: the businesses stand alone (the comparison).

``run`` plays ten years and reports the value created, discounted at r, net of the head office.  ``pyramid`` works out
a family's cash-flow rights and control at the bottom of a chain of holdings.

    >>> g = example_group()
    >>> run(g, "pick")["value"] > run(g, "alone")["value"] > run(g, "socialist")["value"]
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class Unit:
    name: str
    capital: float        # US$ billion
    cash_yield: float     # operating cash a year per dollar of capital
    a: float              # return on the first dollar of new investment
    s: float              # US$ billion a year: scale of the opportunities


def marginal(u: Unit, inv: float) -> float:
    return u.a * math.exp(-inv / u.s)


def best(u: Unit, rate: float) -> float:
    """Investment at which the marginal return falls to ``rate``."""
    return u.s * math.log(u.a / rate) if u.a > rate else 0.0


def created(u: Unit, inv: float, r: float) -> float:
    """Value created by investing ``inv`` this year: the excess return over r, capitalized at r."""
    return (u.a * u.s * (1.0 - math.exp(-inv / u.s)) - r * inv) / r


def example_group(**over) -> list:
    """Five of the series' businesses (every figure is this series' assumption): a soap maker with cash and few
    projects, a cloud business with projects and little cash, a steel mill whose projects return less than they cost, a
    drug laboratory with good projects and little cash, and a hotel chain near the cost of capital."""
    units = [Unit("soap brands", 20.0, 0.20, 0.10, 1.0), Unit("cloud", 10.0, 0.10, 0.30, 4.0),
             Unit("steel mill", 15.0, 0.12, 0.07, 2.0), Unit("drug lab", 8.0, 0.05, 0.25, 2.0),
             Unit("hotels", 10.0, 0.10, 0.09, 3.0)]
    return [replace(u, **over.get(u.name, {})) for u in units]


def _equalize(units: list, seen_a: list, money: float, floor: float) -> tuple[list, float]:
    """Split ``money`` so that the seen marginal returns are equal, at a level not below ``floor``; returns the split
    and the common return.  If every project above ``floor`` costs less than ``money``, those are funded and the
    rest is left over."""
    def need(lam):
        return sum(u.s * math.log(a / lam) if a > lam else 0.0 for u, a in zip(units, seen_a))
    if need(floor) <= money:
        lam = floor
    else:
        lo, hi = floor, max(seen_a)
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if need(mid) > money else (lo, mid)
        lam = 0.5 * (lo + hi)
    return [u.s * math.log(a / lam) if a > lam else 0.0 for u, a in zip(units, seen_a)], lam


def year(units: list, caps: list, rule: str, r: float = 0.08, wedge: float = 0.05, head: float = 0.0,
         noise: float = 0.0, rng=None) -> dict:
    """One year's investment by each business under ``rule``, given each business's capital this year."""
    cash = [u.cash_yield * k for u, k in zip(units, caps)]
    if rule == "alone":
        inv = []
        for u, c in zip(units, cash):
            want = best(u, r)
            inv.append(want if c >= want else max(c, best(u, r + wedge)))
        return {"inv": inv, "cash": cash, "head": 0.0, "borrowed": sum(max(0.0, i - c) for i, c in zip(inv, cash))}
    pool = sum(cash) - head
    seen = [u.a * (math.exp(noise * rng.standard_normal()) if (noise and rng is not None) else 1.0) for u in units]
    if rule == "socialist":
        tot = sum(caps)
        inv = [max(0.0, pool) * k / tot for k in caps]
        return {"inv": inv, "cash": cash, "head": head, "borrowed": 0.0}
    if rule == "empire":
        inv, _ = _equalize(units, seen, max(0.0, pool), 1e-6)
        return {"inv": inv, "cash": cash, "head": head, "borrowed": 0.0}
    if rule == "pick":
        inv, lam = _equalize(units, seen, max(0.0, pool), r)
        borrowed = 0.0
        if lam > r + wedge:        # projects beating the outside rate are funded with outside money
            inv = [max(i, u.s * math.log(a / (r + wedge)) if a > r + wedge else 0.0) for i, u, a in zip(inv, units, seen)]
            borrowed = sum(inv) - max(0.0, pool)
        return {"inv": inv, "cash": cash, "head": head, "borrowed": borrowed}
    raise ValueError(rule)


def run(units: list, rule: str, years: int = 10, r: float = 0.08, wedge: float = 0.05, head: float = 0.0,
        noise: float = 0.0, seed: int = 58) -> dict:
    """Ten years under ``rule``: each business's capital grows by what is invested in it.  ``value`` is the value
    created by all the investment, discounted to today at r, less the head office's cost (and, standing alone, the
    premium paid on outside money); ``by_unit`` splits the investment value by business."""
    rng = np.random.default_rng(seed)
    caps = [u.capital for u in units]
    value, by_unit, inv_tot, paid, borrowed = 0.0, [0.0] * len(units), [0.0] * len(units), 0.0, 0.0
    path = []
    for t in range(years):
        y = year(units, caps, rule, r, wedge, head, noise, rng)
        disc = (1 + r) ** -(t + 1)
        for i, (u, inv) in enumerate(zip(units, y["inv"])):
            v = created(u, inv, r) * disc
            by_unit[i] += v
            inv_tot[i] += inv
            value += v
        value -= y["head"] * disc
        if rule == "alone":        # the premium on outside money, paid forever on what was borrowed
            value -= wedge * y["borrowed"] / r * disc
        elif y["borrowed"] > 0:
            value -= wedge * y["borrowed"] / r * disc
        paid += sum(y["cash"]) - y["head"] - sum(y["inv"]) + y["borrowed"]
        borrowed += y["borrowed"]
        caps = [k + i for k, i in zip(caps, y["inv"])]
        path.append({"inv": list(y["inv"]), "cash": list(y["cash"])})
    return {"value": value, "by_unit": by_unit, "invested": inv_tot, "paid_out": paid, "borrowed": borrowed,
            "path": path, "rule": rule}


def compare(units: list, **kw) -> dict:
    """Value created under each rule, with the same businesses."""
    return {rule: run(units, rule, **kw)["value"] for rule in ("alone", "pick", "socialist", "empire")}


def pyramid(stakes: list) -> dict:
    """A family owns stakes[0] of the first company, which owns stakes[1] of the second, and so on.  Its claim on the
    last company's profits is the product of the stakes; its control, if each owner with a majority controls the
    next, runs down the chain while every stake is at least a half (the weakest link, La Porta et al. 1999).  Moving a
    dollar of profit out of the last company into one the family owns outright gains it 1 - (its claim)."""
    claim = float(np.prod(stakes))
    control = min(stakes)
    return {"claim": claim, "control": control, "controls": all(x > 0.5 for x in stakes) or min(stakes) >= 0.5,
            "gain_per_dollar_moved": 1.0 - claim}
