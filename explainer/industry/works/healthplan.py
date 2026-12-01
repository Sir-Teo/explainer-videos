"""The Works' health plan (Part 51): a town of people with very different expected medical costs, a plan that must charge
them all one premium, and the selection that follows.  No manim.

Each person has an expected cost of care for the year (lognormal: most cost little, a few cost a great deal).  Their claims
in a year are uncertain around it; with a deductible D the plan pays the claims above it, which for exponentially
distributed claims of mean c is c x exp(-D / c) on average.  A person buys the plan when it is worth more to them than its
price after any subsidy: its value is the claims it expects to pay, raised for risk aversion, times a personal taste, plus a
flat value of being covered.  The plan's cost for a member is the claims it pays (lower in a narrow network, which also
lowers the value to members, most of all to the sick) plus administration.  Community rating means one premium for all, so
the people who buy are the ones the plan least wants: ``curves`` draws the demand and the average and marginal costs of the
buyers, as Einav and Finkelstein do; ``spiral`` reprices each year to last year's average cost; ``risk_adjust`` moves money
between plans by the risk of their members.

    >>> m = Market()
    >>> cheap, dear = m.result(6_000.0), m.result(12_000.0)
    >>> dear["share"] < cheap["share"] and dear["avg_claims"] > cheap["avg_claims"]
    True
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class Market:
    n: int = 20_000
    mean_cost: float = 7_000.0      # average expected cost of care a person a year ($)
    sigma: float = 0.70             # spread of expected costs across people (log scale): what each knows of next year
    admin: float = 750.0            # administration and margin a member a year ($)
    risk_value: float = 0.50        # what covering the risk is worth beyond the expected claims, as a share of them
    base_value: float = 2_000.0     # a flat value of being covered (access to negotiated prices, peace of mind) ($)
    taste: float = 0.50             # spread of personal tastes for insurance (log scale)
    narrow_cost: float = 0.85       # a narrow network's claims, as a share of a broad one's (lower negotiated prices)
    narrow_value: float = 0.75      # a narrow network's value of claims paid to a member, as a share of a broad one's
    mlr_floor: float = 0.80         # the minimum loss ratio in the individual market; below it the plan rebates the gap
    seed: int = 11

    def with_(self, **kw) -> "Market":
        return replace(self, **kw)

    def people(self) -> tuple[np.ndarray, np.ndarray]:
        """Expected costs (mean ``mean_cost``) and personal tastes, the same every call."""
        rng = np.random.default_rng(self.seed)
        z = rng.standard_normal(self.n)
        c = self.mean_cost * np.exp(self.sigma * z - self.sigma ** 2 / 2)
        t = np.exp(self.taste * rng.standard_normal(self.n) - self.taste ** 2 / 2)
        return c, t

    def paid(self, c: np.ndarray, deductible: float = 0.0, narrow: bool = False) -> np.ndarray:
        """Claims the plan pays for people of expected cost c, after a deductible, in a broad or narrow network."""
        covered = c * np.exp(-deductible / np.maximum(c, 1.0))
        return covered * (self.narrow_cost if narrow else 1.0)

    def value(self, c, t, deductible: float = 0.0, narrow: bool = False) -> np.ndarray:
        covered = c * np.exp(-deductible / np.maximum(c, 1.0))
        return (1 + self.risk_value) * covered * t * (self.narrow_value if narrow else 1.0) + self.base_value

    def buyers(self, premium: float, deductible: float = 0.0, narrow: bool = False, subsidy: float = 0.0,
               penalty: float = 0.0) -> np.ndarray:
        """Who buys at this premium: the plan's value plus any penalty for going without exceeds its net price."""
        c, t = self.people()
        net = max(0.0, premium - subsidy)
        return self.value(c, t, deductible, narrow) + penalty >= net

    def result(self, premium: float, deductible: float = 0.0, narrow: bool = False, subsidy: float = 0.0,
               penalty: float = 0.0) -> dict:
        """One year at one premium: who buys, what they cost, the loss ratio, the profit and any rebate the floor forces."""
        c, _ = self.people()
        b = self.buyers(premium, deductible, narrow, subsidy, penalty)
        k = int(b.sum())
        claims = self.paid(c[b], deductible, narrow)
        avg = float(claims.mean()) if k else 0.0
        lr = avg / premium if premium else 0.0
        rebate = max(0.0, self.mlr_floor - lr) * premium if k else 0.0
        profit = premium - avg - self.admin - rebate
        return {"premium": premium, "buyers": k, "share": k / self.n, "avg_claims": avg, "avg_cost": avg + self.admin,
                "loss_ratio": lr, "rebate": rebate, "profit": profit, "total": profit * k,
                "expected_cost": float(c[b].mean()) if k else 0.0}

    def curves(self, prices, deductible: float = 0.0, narrow: bool = False, subsidy: float = 0.0, penalty: float = 0.0) -> dict:
        """Demand (share who buy), average cost of the buyers and marginal cost (of those who buy at this price but not at
        the next one) at each price, as in Einav and Finkelstein's picture of adverse selection."""
        prices = sorted(prices)
        c, _ = self.people()
        rows = []
        prev = None
        for p in prices[::-1]:
            b = self.buyers(p, deductible, narrow, subsidy, penalty)
            paid = self.paid(c, deductible, narrow)
            avg = float(paid[b].mean()) + self.admin if b.any() else None
            marg = None
            if prev is not None:
                new = b & ~prev
                marg = float(paid[new].mean()) + self.admin if new.any() else None
            rows.append({"price": p, "share": float(b.mean()), "avg_cost": avg, "marginal_cost": marg})
            prev = b
        return {r["price"]: r for r in rows[::-1]}

    def equilibrium(self, deductible: float = 0.0, narrow: bool = False, subsidy: float = 0.0, penalty: float = 0.0,
                    start: float | None = None, years: int = 60) -> float | None:
        """The premium a competitive market settles at, repricing to the buyers' average cost; None if it unravels."""
        p = self.spiral(start, years, deductible, narrow, subsidy, penalty)
        last = p[-1]
        return last["premium"] if last["buyers"] > 0.005 * self.n else None

    def spiral(self, start: float | None = None, years: int = 8, deductible: float = 0.0, narrow: bool = False,
               subsidy: float = 0.0, penalty: float = 0.0) -> list:
        """Each year the plan charges last year's average cost of its buyers (claims and administration)."""
        c, _ = self.people()
        p = float(start) if start is not None else float(self.paid(c, deductible, narrow).mean()) + self.admin
        out = []
        for _ in range(years):
            r = self.result(p, deductible, narrow, subsidy, penalty)
            out.append(r)
            if r["buyers"] == 0:
                break
            p = r["avg_cost"]
        return out

    def concentration(self, seed: int = 3) -> dict:
        """Shares of one year's claims (exponential around each person's expected cost) from the costliest 1% and 5% of
        people and from the cheapest half."""
        c, _ = self.people()
        s = np.sort(np.random.default_rng(seed).exponential(c))[::-1]
        tot = s.sum()
        n = len(s)
        return {"top1": float(s[: n // 100].sum() / tot), "top5": float(s[: n // 20].sum() / tot),
                "bottom50": float(s[n // 2:].sum() / tot)}


def risk_adjust(plans: dict, coding: dict | None = None) -> dict:
    """Transfers that make each plan's revenue follow the risk of its members.  ``plans`` maps a name to (members, average
    expected cost); a plan's risk score is its average cost over the market's; each plan receives (score - 1) x the
    market's average premium per member (so the transfers sum to zero).  ``coding`` raises a plan's recorded score by a
    share (more diagnoses written down for the same people), which moves money to it from the others."""
    coding = coding or {}
    n = sum(m for m, _ in plans.values())
    avg = sum(m * c for m, c in plans.values()) / n
    true = {k: c / avg for k, (m, c) in plans.items()}
    rec = {k: true[k] * (1 + coding.get(k, 0.0)) for k in plans}
    norm = sum(plans[k][0] * rec[k] for k in plans) / n
    out = {}
    for k, (m, c) in plans.items():
        score = rec[k] / norm
        out[k] = {"members": m, "cost": c, "score": score, "transfer": (score - 1) * avg * m, "true_score": true[k]}
    return out
