"""The Works' world (Part 57): the series' model industries joined into one supply web, and links pulled out of it.
numpy only; no manim.

**The web.**  Chokepoints (a plant, a country's processing, a toolmaker, a sea route) feed industries, which feed final
goods.  Every node makes one thing from one or more inputs.  Each input comes partly from one named supplier node
(the share that supplier holds of this buyer's input) and partly from everyone else, who are not shocked.  A buyer keeps
some days of each input in stock.  When a supplier fails, the buyer draws down its stock; when the stock runs out it can
make only what its scarcest input allows (inputs are complements: a car without fuel lines is not 90% of a car).  After a
switching delay, part of the lost supply can be found elsewhere (``flex``), if other suppliers exist at all.

**The price deck.**  ``Deck``, ``deck_prices`` and ``pass_through`` (at the end of this module) link the model companies
by price: crude, gas and the policy rate go in; jet fuel, diesel, power, ethylene, steel, wafers, the loan rate, an
airliner's rent, the truck mile, the voyage and the seat-mile come out of the earlier parts' own models.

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


# ------------------------------------------------------------------------------------------------- the price deck
# SYLLABUS §2.1: from Part 8 on, a model company buys its inputs at prices set by earlier parts' model companies.  The
# coupling is light: prices pass down the chain, quantities do not come back up, and there is no general equilibrium.
# Three prices are set outside the Works: crude oil, natural gas and the central bank's rate.  Everything else is
# computed by the model company that makes it, with the code of its own part.  The conversion factors below are this
# series' assumptions, chosen so that at the base deck each model company's own default input price comes back (Part
# 27's truck buys diesel at $3.65, Part 26's ship bunkers at $600 a tonne, Part 28's flight costs 16 cents a seat-mile);
# a test holds them to that, so the films' numbers do not move.

@dataclass(frozen=True)
class Deck:
    crude: float = 70.0          # $ a barrel
    gas: float = 3.5             # $ per million Btu
    policy: float = 0.04         # the central bank's rate
    jet_crack: float = 25.0      # $ a barrel: what a refinery earns turning crude into jet fuel (Part 8's spread)
    diesel_crack: float = 28.0   # $ a barrel, for diesel
    load: float = 1.0            # electricity demand against normal


DIESEL_MARKUP = 1.32           # $ a gallon from the refinery's rack to the pump: taxes, distribution, marketing
BUNKER_PER_BBL = 600.0 / 70.0  # $ a tonne of ship fuel per $ a barrel of crude
GAL_PER_ASM = 0.0145           # gallons of jet fuel per available seat-mile
EAF_MWH = 0.45                 # MWh an electric-arc furnace uses a tonne of steel
WAFER_MWH = 1.5                # MWh a leading-edge wafer uses
FLEET = (("renewables", 0.30, 0.0), ("nuclear", 0.20, 10.0), ("coal", 0.15, 30.0))   # (name, share of peak, $ a MWh)
GAS_UNITS = (("combined cycle", 0.30, 6.8, 3.0), ("peakers", 0.15, 10.0, 5.0))      # (name, share, MMBtu a MWh, $ a MWh)
LOAD_CURVE = tuple(0.45 + 0.055 * k for k in range(11))                              # load as a share of peak, by hour


def power_price(gas: float, load: float = 1.0) -> float:
    """Part 13's merit order: the average wholesale price over a year's load curve, $ a MWh, with the gas plants'
    offers set by the gas price."""
    from explainer.industry.works import power
    units = [power.Unit(n, s * 100, c) for n, s, c in FLEET]
    units += [power.Unit(n, s * 100, heat * gas + vom) for n, s, heat, vom in GAS_UNITS]
    return sum(power.dispatch(units, 100 * min(h * load, 1.08), cap=1000.0)["price"] for h in LOAD_CURVE) / len(LOAD_CURVE)


def _rent(price: float, rate: float, years: int = 20) -> float:
    """The monthly payment that repays ``price`` with interest at ``rate`` over ``years``."""
    return price * rate / (1 - (1 + rate) ** -years) / 12


def deck_prices(d: Deck | None = None) -> dict:
    """Every price in the Works from the deck, keyed by what is bought, each with the part whose model sets it."""
    from explainer.industry.works import aircraft, airline, bank, cracker, fab, freight, mill, ship
    d = d or Deck()
    base = Deck()
    jet = (d.crude + d.jet_crack) / 42
    diesel = (d.crude + d.diesel_crack) / 42 + DIESEL_MARKUP
    bunker = d.crude * BUNKER_PER_BBL
    pw, pw0 = power_price(d.gas, d.load), power_price(base.gas, base.load)
    eth = cracker.Cracker("ethane").cost(d.gas, d.crude)
    nap = cracker.Cracker("naphtha").cost(d.gas, d.crude)
    b = bank.Bank()
    loan = d.policy + (b.loan_yield - b.policy)
    f = fab.Fab()
    wafer = f.cost_per_wafer(0.9 * f.capacity) + WAFER_MWH * (pw - pw0)
    steel = mill.MINIMILL.unit_cost(0.8) + EAF_MWH * (pw - pw0)
    truck = freight.Truck(diesel=diesel).per_mile()
    speed = ship.best_speed(fuel_price=bunker)
    voyage = ship.voyage(speed=speed, fuel_price=bunker)["total"]
    casm0 = airline.Flight().casm
    jet0 = (base.crude + base.jet_crack) / 42
    casm = casm0 + GAL_PER_ASM * (jet - jet0)
    return {
        "crude": (d.crude, "$ a barrel", "the deck"),
        "gas": (d.gas, "$ per million Btu", "the deck"),
        "jet fuel": (jet, "$ a gallon", "Part 8: crude plus the refinery's spread"),
        "diesel": (diesel, "$ a gallon at the pump", "Part 8"),
        "ship fuel": (bunker, "$ a tonne", "Part 8"),
        "electricity": (pw, "$ a MWh, wholesale", "Part 13: the merit order"),
        "ethylene (ethane cracker)": (eth, "$ a tonne, cash cost", "Part 12"),
        "ethylene (world price)": (cracker.world_price([eth, nap]), "$ a tonne", "Part 12: the dearest cracker"),
        "steel (minimill)": (steel, "$ a tonne, cost at 80% utilisation", "Part 11, with Part 13's power"),
        "wafer": (wafer, "$ a wafer, cost at 90% utilisation", "Part 15, with Part 13's power"),
        "loan rate": (loan, "a year", "Part 43: policy plus the bank's spread"),
        "airliner rent": (_rent(aircraft.Programme().price, loan), "$ a month over 20 years",
                          "Part 18's price, financed at Part 43's rate"),
        "truck mile": (truck, "$ a mile", "Part 27, with Part 8's diesel"),
        "ship's best speed": (speed, "knots", "Part 26, with Part 8's fuel"),
        "Asia-Europe voyage": (voyage, "$ a voyage", "Part 26"),
        "seat-mile": (casm, "$ a seat-mile", "Part 28, with Part 8's jet fuel"),
    }


def pass_through(**change) -> list[dict]:
    """Change the deck (``crude=100``, ``gas=7``, ``policy=0.06``) and follow the change down the Works: each price
    before and after, and the change in per cent."""
    a, b = deck_prices(), deck_prices(replace(Deck(), **change))
    return [{"item": k, "unit": a[k][1], "set_by": a[k][2], "before": a[k][0], "after": b[k][0],
             "change": 100 * (b[k][0] / a[k][0] - 1) if a[k][0] else 0.0} for k in a]


if __name__ == "__main__":
    for row in pass_through(crude=100.0):
        print(f"{row['item']:28s} {row['before']:12,.3f} -> {row['after']:12,.3f}  {row['change']:+6.1f}%  "
              f"({row['unit']}; {row['set_by']})")
