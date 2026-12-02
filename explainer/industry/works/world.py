"""The Works' world (Part 57): the series' model industries joined into one supply web, and links pulled out of it.
numpy only; no manim.

**The web.**  Chokepoints (a plant, a country's processing, a toolmaker, a sea route) feed industries, which feed final
goods.  Every node makes one thing from one or more inputs.  Each input comes partly from one named supplier node
(the share that supplier holds of this buyer's input) and partly from everyone else, who are not shocked.  A buyer keeps
some days of each input in stock.  When a supplier fails, the buyer draws down its stock; when the stock runs out it can
make only what its scarcest input allows (inputs are complements: a car without fuel lines is not 90% of a car).  After a
switching delay, part of the lost supply can be found elsewhere (``flex``), if other suppliers exist at all.

``simulate`` runs the web day by day after one or more nodes stop for a number of days and reports each node's output and
the value of final goods lost; ``rank`` stops each node in turn and sorts them by the damage; ``resilience`` compares a
firm's private reason to pay for a second source with society's.

    >>> w = example_web()
    >>> r = rank(w, days=60)
    >>> r[0]["loss"] > r[-1]["loss"] >= 0
    True
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace


@dataclass(frozen=True)
class Slot:
    supplier: str          # the named supplier node
    share: float           # its share of this input
    stock: float = 30.0    # days of this input the buyer keeps
    switch: float = 60.0   # days before lost supply can be replaced elsewhere
    flex: float = 0.5      # share of the lost supply that can then be replaced


@dataclass(frozen=True)
class Node:
    name: str
    tier: int
    value: float = 0.0     # US$ billion a day of final sales (final goods only)
    inputs: tuple = ()     # Slots
    final: bool = False


def example_web(**over) -> dict:
    """The Works' web: eight chokepoints (a plant, a country's processing, a toolmaker, a sea route), six industries
    that draw part of an input from them, and three final goods.  Every figure is this series' assumption; shares are
    set near the concentrations the film shows.  ``over`` replaces a chokepoint's share, e.g. ``{"PA12 plant": 0.2}``."""
    S = Slot
    sh = {"PA12 plant": 0.4, "car-chip plant": 0.3, "leading-edge fabs": 0.9, "rare-earth separation": 0.9,
          "polysilicon plants": 0.8, "neon supplier": 0.5, "EUV toolmaker": 1.0, "shipping lane": 0.3}
    sh.update(over)
    nodes = [Node(k, 0) for k in sh]
    nodes += [
        Node("nylon fuel lines", 1, inputs=(S("PA12 plant", sh["PA12 plant"], 10, 60, 0.6),)),
        Node("car chips", 1, inputs=(S("car-chip plant", sh["car-chip plant"], 10, 120, 0.3),
                                     S("neon supplier", sh["neon supplier"], 60, 60, 0.7))),
        Node("leading-edge chips", 1, inputs=(S("leading-edge fabs", sh["leading-edge fabs"], 20, 9999, 0.0),
                                              S("neon supplier", sh["neon supplier"], 60, 60, 0.7),
                                              S("EUV toolmaker", sh["EUV toolmaker"], 365, 9999, 0.0))),
        Node("magnets", 1, inputs=(S("rare-earth separation", sh["rare-earth separation"], 30, 180, 0.2),)),
        Node("solar wafers", 1, inputs=(S("polysilicon plants", sh["polysilicon plants"], 15, 120, 0.3),)),
        Node("parts by sea", 1, inputs=(S("shipping lane", sh["shipping lane"], 5, 14, 0.9),)),
        Node("cars", 2, value=8.0, final=True, inputs=(S("nylon fuel lines", 1.0, 5, 9999, 0.0), S("car chips", 1.0, 5, 9999, 0.0),
                                                     S("magnets", 0.3, 10, 9999, 0.0), S("parts by sea", 1.0, 5, 9999, 0.0))),
        Node("phones", 2, value=1.4, final=True, inputs=(S("leading-edge chips", 1.0, 15, 9999, 0.0),
                                                       S("parts by sea", 1.0, 10, 9999, 0.0))),
        Node("solar modules", 2, value=0.15, final=True, inputs=(S("solar wafers", 1.0, 10, 9999, 0.0),
                                                               S("parts by sea", 1.0, 10, 9999, 0.0))),
    ]
    return {n.name: n for n in nodes}


def with_slot(web: dict, node: str, supplier: str, **kw) -> dict:
    """A copy of ``web`` with one input of ``node`` changed (e.g. a bigger stock or a second source)."""
    n = web[node]
    ins = tuple(replace(s, **kw) if s.supplier == supplier else s for s in n.inputs)
    out = dict(web)
    out[node] = replace(n, inputs=ins)
    return out


def simulate(web: dict, shocked: dict, horizon: int = 180) -> dict:
    """Stop each node in ``shocked`` (name -> days) and run the web day by day for ``horizon`` days.  Returns each node's
    daily output (1 = normal), the days each final good was short, and the value of final goods lost (US$ billion)."""
    order = sorted(web.values(), key=lambda n: n.tier)
    stock = {(n.name, s.supplier): s.stock for n in order for s in n.inputs}
    short_days = {(n.name, s.supplier): 0 for n in order for s in n.inputs}
    out = {n.name: [] for n in order}
    lost = {n.name: 0.0 for n in order if n.final}
    for t in range(horizon):
        today = {}
        for n in order:
            if t < shocked.get(n.name, 0):
                today[n.name] = 0.0
                continue
            level = 1.0
            for s in n.inputs:
                key = (n.name, s.supplier)
                supply = 1.0 - s.share * (1.0 - today[s.supplier])
                if supply < 1.0:
                    short_days[key] += 1
                    if short_days[key] > s.switch:
                        supply += s.flex * (1.0 - supply)
                gap = 1.0 - supply
                if gap > 0 and stock[key] > 0:
                    use = min(gap, stock[key])
                    stock[key] -= use
                    supply += use
                elif gap <= 0 and stock[key] < s.stock:
                    stock[key] = min(s.stock, stock[key] + 0.1)          # rebuild slowly when supply is normal
                level = min(level, supply)
            today[n.name] = level
        for k, v in today.items():
            out[k].append(v)
        for n in order:
            if n.final:
                lost[n.name] += n.value * (1.0 - today[n.name])
    return {"output": out, "lost": lost, "total": sum(lost.values()),
            "short": {k: sum(1 for v in out[k] if v < 0.999) for k in lost}}


def rank(web: dict, days: int = 60, horizon: int = 180) -> list:
    """Stop each chokepoint (tier 0) alone for ``days`` days; sort by the value of final goods lost."""
    res = []
    for n in web.values():
        if n.tier != 0:
            continue
        r = simulate(web, {n.name: days}, horizon)
        res.append({"node": n.name, "tier": n.tier, "loss": r["total"], "lost": r["lost"]})
    return sorted(res, key=lambda d: -d["loss"])


def resilience(p_outage: float, days: float, own_loss_day: float, others_loss_day: float, cost: float) -> dict:
    """A firm can pay ``cost`` a year for a second source that would remove an outage of ``days`` days, which happens with
    probability ``p_outage`` a year and costs the firm ``own_loss_day`` and everyone downstream ``others_loss_day`` a day.
    The firm buys the second source only if its own expected saving covers the cost; society would buy it if everyone's
    did."""
    private = p_outage * days * own_loss_day
    social = p_outage * days * (own_loss_day + others_loss_day)
    return {"private": private, "social": social, "cost": cost, "firm_buys": private >= cost, "society_buys": social >= cost,
            "gap": social - private}
