"""The Works' card network (Part 48): a two-sided market in which a network sets the interchange fee that the merchant's
bank pays the cardholder's bank; issuers turn interchange into rewards, which make people pay by card; merchants accept
cards only if the fee is worth it.  No manim.  Rates are fractions of the purchase.

Too little interchange and issuers have nothing to offer cardholders, who keep paying in cash; too much and merchants stop
accepting cards.  A network that earns a small fee on every transaction sets interchange to make the volume as large as
it can.  Merchants pass their fees on in their prices, which everyone pays, so customers who pay in cash help pay for card
rewards.

    >>> n = Network()
    >>> best = n.best()
    >>> n.volume(0.0) < n.volume(best) > n.volume(0.03)
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class Network:
    acquirer: float = 0.003      # the merchant's bank's (acquirer's) margin, a share of the purchase
    network: float = 0.0015      # the network's fees, a share of the purchase
    issuer_cost: float = 0.006   # the issuer's cost of running cards (fraud, funding, service), a share of purchases
    m0: float = 0.025            # merchant fee at which half of merchants accept cards
    k: float = 250.0             # how quickly acceptance falls around m0 (per unit of fee)
    u0: float = 0.30             # share of spending put on cards, where accepted, with no rewards
    u1: float = 40.0             # extra share per unit of rewards (40: 4 points per 0.1 point of rewards)
    umax: float = 0.95

    def with_(self, **kw) -> "Network":
        return replace(self, **kw)

    def merchant_fee(self, i: float) -> float:
        """What the merchant pays on each purchase: interchange, plus the acquirer's margin and the network's fees."""
        return i + self.acquirer + self.network

    def acceptance(self, i: float) -> float:
        """Share of merchants that accept cards at this interchange."""
        return 1 / (1 + math.exp(self.k * (self.merchant_fee(i) - self.m0)))

    def rewards(self, i: float) -> float:
        """Rewards the issuer can pay: interchange less its costs."""
        return max(0.0, i - self.issuer_cost)

    def usage(self, i: float) -> float:
        """Share of spending at accepting merchants that people put on cards."""
        return min(self.umax, self.u0 + self.u1 * self.rewards(i))

    def volume(self, i: float) -> float:
        """Card spending as a share of all spending: acceptance times usage."""
        return self.acceptance(i) * self.usage(i)

    def best(self, lo: float = 0.0, hi: float = 0.035, n: int = 351) -> float:
        xs = np.linspace(lo, hi, n)
        return float(xs[int(np.argmax([self.volume(x) for x in xs]))])

    def sweep(self, xs=None) -> dict:
        xs = list(xs) if xs is not None else [round(x, 4) for x in np.linspace(0, 0.035, 36)]
        return {x: {"acceptance": self.acceptance(x), "usage": self.usage(x), "volume": self.volume(x)} for x in xs}

    def purchase(self, i: float, amount: float = 100.0) -> dict:
        """Where a card purchase's money goes: the merchant keeps the rest; interchange goes to the issuer, which pays
        rewards out of it; the acquirer and the network take their fees."""
        fee = self.merchant_fee(i) * amount
        inter = i * amount
        rew = self.rewards(i) * amount
        return {"merchant": amount - fee, "interchange": inter, "rewards": rew, "issuer_keeps": inter - rew,
                "acquirer": self.acquirer * amount, "network": self.network * amount, "fee": fee}

    def who_pays(self, i: float, spend: float = 10_000.0) -> dict:
        """Merchants raise prices by their card costs, spread over all their sales.  A household that spends ``spend`` a
        year by card at accepting merchants gets rewards and pays the higher prices; one that pays cash pays the higher
        prices and gets nothing.  (A share-of-sales approximation: prices rise by fee x card share of sales.)"""
        share = self.usage(i)
        rise = self.merchant_fee(i) * share
        card = spend * (self.rewards(i) - rise)
        cash = -spend * rise
        return {"price_rise": rise, "card_user": card, "cash_user": cash}
