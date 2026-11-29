"""The Works' console (Part 40): a games platform that sets the price of its hardware and the fee it takes on every game
sold, against a rival, with players and developers each following the other.

Players buy the console that offers the best mix of a low price and many games; developers make games for the console
with the most players, net of the platform's fee.  Each side brings the other, so a platform can lose money on every box
it sells and make it back from the fee on the games, many times over.  No manim.

    >>> g = Generation()
    >>> r = g.run(price=399, fee=0.30)
    >>> r["profit"] > g.run(price=599, fee=0.30)["profit"]
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class Generation:
    """One console generation of ``years`` years.  Money in dollars."""

    households: float = 100e6        # households that might buy a console this generation
    consider: float = 0.30           # share of households without a console that decide each year
    cost: float = 500.0              # cost to make a console at launch, falling each year
    cost_fall: float = 0.08
    spend: float = 60.0              # what an owner spends on games a year at launch's library, before the fee
    spend_lib: float = 0.3           # how an owner's spending grows with the library (elasticity)
    b_price: float = 0.006           # how much a dollar of console price puts players off
    b_games: float = 0.9             # how much the library draws them (on log titles)
    outside: float = 1.5             # the appeal of buying no console this year
    dev_cost: float = 30e6           # cost to make a game
    dev_share: float = 0.002         # a new game's share of a year's game spending on the platform
    elasticity: float = 3.0          # how strongly developers choose the platform that pays them more
    titles0: float = 60.0            # games available at launch
    life: float = 4.0                # years a game keeps selling
    rival_price: float = 499.0
    rival_fee: float = 0.30
    years: int = 7

    def with_(self, **kw) -> "Generation":
        return replace(self, **kw)

    def run(self, price: float = 499.0, fee: float = 0.30) -> dict:
        """Both consoles launch together; returns the path and the platform's totals."""
        base = [0.0, 0.0]
        lib = [self.titles0, self.titles0]
        prices, fees = (price, self.rival_price), (fee, self.rival_fee)
        out = dict(base=[], titles=[], share=[], hw=[], sw=[], profit_y=[])
        hw_tot = sw_tot = 0.0
        for t in range(self.years):
            cost = self.cost * (1 - self.cost_fall) ** t
            left = self.households - sum(base)
            u = [self.b_games * math.log(lib[i]) - self.b_price * prices[i] for i in (0, 1)]
            e = [math.exp(x) for x in u] + [math.exp(self.outside)]
            buy = [self.consider * left * e[i] / sum(e) for i in (0, 1)]
            for i in (0, 1):
                base[i] += buy[i]
            soft = [base[i] * self.spend * (lib[i] / self.titles0) ** self.spend_lib for i in (0, 1)]
            hw = buy[0] * (price - cost)
            sw = soft[0] * fee
            hw_tot += hw
            sw_tot += sw
            # a year's new games go where a game can expect the most money after the fee
            net = [self.dev_share * soft[i] * (1 - fees[i]) * self.life for i in (0, 1)]
            pool = self.titles0 * 2 * (sum(net) / 2 / self.dev_cost) ** 0.5
            w = [x ** self.elasticity for x in net]
            for i in (0, 1):
                lib[i] += pool * w[i] / sum(w)
            out["base"].append(base[0])
            out["titles"].append(lib[0])
            out["share"].append(base[0] / max(sum(base), 1))
            out["hw"].append(hw)
            out["sw"].append(sw)
            out["profit_y"].append(hw + sw)
        return dict(out, profit=hw_tot + sw_tot, hw_total=hw_tot, sw_total=sw_tot, final_base=base[0], rival_base=base[1],
                    final_titles=lib[0], rival_titles=lib[1], final_share=base[0] / max(sum(base), 1), price=price, fee=fee)

    def grid(self, prices=None, fees=None) -> dict:
        prices = np.arange(249, 750, 50) if prices is None else prices
        fees = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5) if fees is None else fees
        return {(float(p), float(f)): self.run(float(p), float(f)) for p in prices for f in fees}


def store_split(price: float = 70.0, fee: float = 0.30, engine: float = 0.0, marketing: float = 0.15) -> list:
    """Where a game's price goes: the store's fee, an engine royalty, marketing, and what the publisher keeps."""
    store = price * fee
    eng = price * engine
    mkt = price * marketing
    return [("store or platform", store), ("engine", eng), ("marketing", mkt), ("publisher and developer", price - store - eng - mkt)]


def f2p(users: float = 138e6, payer_share: float = 0.013, per_payer_day: float = 9.98) -> dict:
    """A free-to-play game's day: users, payers and what they spend."""
    payers = users * payer_share
    return dict(users=users, payers=payers, revenue=payers * per_payer_day, per_user=payers * per_payer_day / users)
