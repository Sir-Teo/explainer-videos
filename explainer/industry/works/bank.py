"""The Works' bank (Part 43): a bank that grows its loan book through a boom and meets the losses years later, the
spread it earns on deposits as interest rates move, and what a rise in rates does to a book of long bonds.

A bank lends deposits.  Each year's new loans (a *vintage*) carry an expected loss that rises with how fast the bank is
growing, because fast growth means lending to weaker borrowers; the losses do not arrive at once but over the following
years, and a recession multiplies them.  Profits look best while the book is growing and the losses are still to come.  No
manim.

    >>> b = Bank()
    >>> slow, fast = b.run(0.05), b.run(0.25)
    >>> fast["roe"][1] > slow["roe"][1] and min(fast["capital"]) < min(slow["capital"])
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np

# share of a vintage's lifetime losses that arrives in each year after it is made (loans season)
SEASONING = (0.02, 0.10, 0.23, 0.30, 0.22, 0.13)


@dataclass(frozen=True)
class Bank:
    """A bank of 100 of assets.  Rates and ratios are yearly; amounts in the bank's own units."""

    loans0: float = 60.0
    securities: float = 30.0
    cash: float = 10.0
    equity0: float = 10.0
    loan_yield: float = 0.060        # interest earned on loans
    sec_yield: float = 0.035
    policy: float = 0.04             # the central bank's rate, earned on cash
    beta: float = 0.40               # share of the policy rate paid on deposits
    cost: float = 0.022              # operating costs, as a share of assets
    fees: float = 0.008              # fee income, as a share of assets
    loss0: float = 0.008             # lifetime loss rate of a vintage made at normal growth
    growth0: float = 0.04            # normal loan growth
    looseness: float = 0.6           # how much each point of extra growth raises a vintage's lifetime loss, relative to loss0
    boom: int = 3                    # years of the boom
    recession: int = 4               # the year (0-based) the recession starts
    severity: float = 3.0            # how much a recession multiplies the losses arriving that year and the next
    tax: float = 0.21
    payout: float = 0.7              # share of profits paid out as dividends and buybacks
    years: int = 10
    minimum: float = 0.045           # the capital ratio at which supervisors step in
    buffer: float = 0.10             # below this capital ratio, no dividends or buybacks until capital is rebuilt

    def with_(self, **kw) -> "Bank":
        return replace(self, **kw)

    def vintage_loss(self, growth: float) -> float:
        return self.loss0 * (1 + self.looseness * max(0.0, growth - self.growth0) / 0.01)

    def run(self, boom_growth: float = 0.10) -> dict:
        loans, equity = self.loans0, self.equity0
        # a seasoned book: five earlier vintages made at normal growth
        vint = [(-k, self.loans0 * (self.growth0 + 0.15) / (1 + self.growth0) ** k, self.vintage_loss(self.growth0)) for k in range(5, 0, -1)]
        out = dict(loans=[], equity=[], capital=[], roe=[], losses=[], profit=[], nii=[], growth=[])
        failed_at = None
        for t in range(self.years):
            g = boom_growth if t < self.boom else (self.growth0 if t < self.recession else -0.02 if t < self.recession + 2 else self.growth0)
            new = loans * max(g, 0) + loans * 0.15          # growth plus replacing the 15% that is repaid each year
            vint.append((t, new, self.vintage_loss(g)))
            loans = loans * (1 + g)
            assets = loans + self.securities + self.cash
            deposits = assets - equity
            nii = loans * self.loan_yield + self.securities * self.sec_yield + self.cash * self.policy - deposits * self.beta * self.policy
            loss = 0.0
            for (v, amt, lr) in vint:
                age = t - v
                if 0 <= age < len(SEASONING):
                    f = self.severity if self.recession <= t < self.recession + 2 else 1.0
                    loss += amt * lr * SEASONING[age] * f
            pre = nii + assets * self.fees - assets * self.cost - loss
            profit = pre * (1 - self.tax) if pre > 0 else pre
            paid = max(profit, 0) * self.payout if equity / (loans + 0.2 * self.securities) >= self.buffer else 0.0
            equity += profit - paid
            cap = equity / (loans + 0.2 * self.securities)    # equity over a crude risk-weighted assets: loans at 100%, bonds at 20%
            out["loans"].append(loans)
            out["equity"].append(equity)
            out["capital"].append(cap)
            out["roe"].append(profit / max(equity - profit + paid, 1e-9))
            out["losses"].append(loss)
            out["profit"].append(profit)
            out["nii"].append(nii)
            out["growth"].append(g)
            if failed_at is None and cap < self.minimum:
                failed_at = t
        # a bank that breaches the minimum is closed: its owners collect no profit after that year
        kept = out["profit"] if failed_at is None else out["profit"][: failed_at + 1]
        return dict(out, failed_at=failed_at, cum_profit=sum(kept), boom_growth=boom_growth,
                    boom_roe=float(np.mean(out["roe"][: self.boom])), worst_capital=min(out["capital"]))


def margin(policy: float, loan_yield_spread: float = 0.015, beta: float = 0.35, deposits_share: float = 0.85,
           loans_share: float = 0.6, floor: float = 0.0) -> float:
    """Net interest margin when loans reprice at the policy rate plus a spread and deposits pay ``beta`` of it."""
    assets_yield = loans_share * (policy + loan_yield_spread) + (1 - loans_share) * policy
    return assets_yield - deposits_share * max(floor, beta * policy)


def bond_value(coupon: float, years: int, rate: float, face: float = 100.0) -> float:
    """Price of a bond paying ``coupon`` a year for ``years`` years, discounted at ``rate``."""
    t = np.arange(1, years + 1)
    return float(np.sum(face * coupon / (1 + rate) ** t) + face / (1 + rate) ** years)


def run_queue(cash: float = 8.0, other: float = 100.0, fire_sale: float = 0.15, deposits: float = 100.0, n: int = 20,
              insured: float = 0.0) -> list:
    """A run, first come first served.  ``n`` depositors each hold ``deposits / n`` and all ask for it at once; the bank pays
    from its cash, then sells its other assets (worth ``other`` at market) at a discount of ``fire_sale`` for selling in a
    hurry.  The insured share of each deposit is paid whatever happens.  Returns the share of each depositor's money that
    is paid, in the order they reach the counter.

    >>> q = run_queue()
    >>> q[0], q[-1] < 1.0
    (1.0, True)
    """
    each = deposits / n
    left = cash + other * (1 - fire_sale)
    out = []
    for _ in range(n):
        pay = min(each, max(left, 0.0))
        left -= pay
        out.append(max(pay / each, insured))
    return out


def _check():
    assert math.isfinite(bond_value(0.015, 10, 0.045))
    b = Bank()
    assert len(b.run()["roe"]) == b.years
    assert run_queue(insured=1.0)[-1] == 1.0
