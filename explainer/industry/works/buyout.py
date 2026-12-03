"""The Works' buyout (Part 47): a leveraged buyout with a debt schedule, a recession and a covenant; a private equity fund
with drawdowns, fees and a carried-interest waterfall; a venture portfolio drawn from a power law; a start-up's dilution
and an investor's liquidation preference.  No manim.  Money in US$ million.

The buyout: a company with EBITDA of 100 is bought at ten times EBITDA, with fees of 2%.  The buyer chooses how much debt
to borrow, in multiples of EBITDA; the interest rate rises with the debt.  Each year the company converts 60% of EBITDA
into cash before interest, pays interest (less a 25% tax saving) and uses the rest to repay debt.  The lenders' covenant
requires EBITDA of at least 1.5 times interest; below it, the lenders take the company and the equity is lost.  After
five years it is sold at ten times EBITDA (nine after a recession).

    >>> d = Deal()
    >>> calm, storm = d.run(6.0, recession=False), d.run(7.0, recession=True)
    >>> calm["moic"] > d.run(2.0, recession=False)["moic"] and storm["default"]
    True
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np

CALM = (0.07, 0.07, 0.07, 0.07, 0.07)
RECESSION = (0.07, 0.07, -0.25, 0.20, 0.10)


def irr(flows, lo: float = -0.9, hi: float = 10.0) -> float:
    """Internal rate of return of yearly cash flows (first at year 0), by bisection."""
    def npv(r):
        return sum(c / (1 + r) ** t for t, c in enumerate(flows))
    if npv(lo) * npv(hi) > 0:
        return float("nan")
    for _ in range(200):
        mid = (lo + hi) / 2
        if npv(lo) * npv(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


@dataclass(frozen=True)
class Deal:
    ebitda0: float = 100.0
    entry: float = 10.0          # price, in multiples of EBITDA
    exit_calm: float = 10.0      # sale multiple after five calm years
    exit_storm: float = 9.0      # ... after a recession
    fees: float = 0.02           # deal fees, a share of the price
    conversion: float = 0.60     # cash before interest, per unit of EBITDA (after capex, working capital and taxes)
    tax: float = 0.25            # tax saved on each unit of interest
    base_rate: float = 0.06      # interest on the first three turns of debt
    spread: float = 0.01         # extra interest for each turn of debt above three, on the whole loan
    covenant: float = 1.5        # minimum EBITDA over interest
    years: int = 5

    def with_(self, **kw) -> "Deal":
        return replace(self, **kw)

    def rate(self, lev: float) -> float:
        return self.base_rate + self.spread * max(0.0, lev - 3.0)

    def run(self, lev: float, recession: bool = False, growth=None) -> dict:
        """One deal: the debt, the equity, the path of EBITDA, interest and debt, and the outcome."""
        g = list(growth) if growth is not None else list(RECESSION if recession else CALM)
        price = self.ebitda0 * self.entry
        debt0 = lev * self.ebitda0
        equity = price * (1 + self.fees) - debt0
        r = self.rate(lev)
        e, d = self.ebitda0, debt0
        path = {"ebitda": [e], "debt": [d], "interest": [], "coverage": []}
        for t in range(self.years):
            e = e * (1 + g[t])
            i = r * max(d, 0.0)
            cov = e / i if i > 0 else float("inf")
            path["ebitda"].append(e)
            path["interest"].append(i)
            path["coverage"].append(cov)
            if cov < self.covenant:
                path["debt"].append(d)
                return {"lev": lev, "rate": r, "equity": equity, "debt0": debt0, "price": price, "default": True,
                        "year": t + 1, "value": 0.0, "moic": 0.0, "irr": -1.0, "path": path}
            d = d - (self.conversion * e - (1 - self.tax) * i)
            path["debt"].append(d)
        mult = self.exit_storm if recession else self.exit_calm
        value = e * mult - d
        moic = value / equity
        return {"lev": lev, "rate": r, "equity": equity, "debt0": debt0, "price": price, "default": False, "year": None,
                "value": value, "moic": moic, "irr": moic ** (1 / self.years) - 1, "exit_ebitda": e, "exit_debt": d,
                "exit_mult": mult, "path": path}

    def bridge(self, lev: float, recession: bool = False) -> dict:
        """Where the equity's gain came from: EBITDA growth, a change in the multiple, debt repaid (and cash built), fees."""
        r = self.run(lev, recession)
        if r["default"]:
            return {"growth": 0.0, "multiple": 0.0, "paydown": 0.0, "fees": 0.0, "gain": -r["equity"]}
        growth = (r["exit_ebitda"] - self.ebitda0) * self.entry
        multiple = r["exit_ebitda"] * (r["exit_mult"] - self.entry)
        paydown = r["debt0"] - r["exit_debt"]
        fees = -self.fees * r["price"]
        return {"growth": growth, "multiple": multiple, "paydown": paydown, "fees": fees, "gain": r["value"] - r["equity"]}

    def sweep(self, levs=None, p_recession: float = 0.3) -> dict:
        """Money multiple by debt, calm and with a recession, and the expected multiple at a recession probability."""
        levs = list(levs) if levs is not None else [x / 2 for x in range(0, 15)]
        out = {}
        for lv in levs:
            c, s = self.run(lv, False)["moic"], self.run(lv, True)["moic"]
            out[lv] = {"calm": c, "storm": s, "expected": (1 - p_recession) * c + p_recession * s}
        return out


@dataclass(frozen=True)
class Fund:
    commitments: float = 1000.0
    invest_years: int = 4         # the investment period: equal drawdowns for deals
    hold: int = 5                 # each year's deals are sold this many years later
    gross_moic: float = 2.0       # what the deals return before fees and carry
    fee_invest: float = 0.02      # management fee on commitments during the investment period
    fee_after: float = 0.01       # ... and afterwards
    life: int = 9                 # the fund ends with its last sale
    hurdle: float = 0.08          # preferred return to investors, compounded
    carry: float = 0.20

    def run(self) -> dict:
        """Year-by-year: the investors' contributions (deals and fees), the deals' proceeds, the split of proceeds
        (European waterfall: capital, the hurdle, the catch-up, then 80/20), the investors' net cash flows."""
        T = self.life + 1
        fees = [0.0] + [self.commitments * (self.fee_invest if t <= self.invest_years else self.fee_after) for t in range(1, T)]
        deal_total = self.commitments - sum(fees)
        invest = [0.0] * T
        for t in range(1, self.invest_years + 1):
            invest[t] = deal_total / self.invest_years
        proceeds = [0.0] * T
        for t in range(T):
            if invest[t] and t + self.hold < T:
                proceeds[t + self.hold] += invest[t] * self.gross_moic
        contrib = [invest[t] + fees[t] for t in range(T)]
        to_lp, to_gp = [0.0] * T, [0.0] * T
        H = 0.0                      # what investors must still receive to have their capital back plus the hurdle
        c_total = lp_total = gp_total = 0.0
        for t in range(T):
            H = H * (1 + self.hurdle) + contrib[t]
            c_total += contrib[t]
            cash = proceeds[t]
            x = min(cash, H)                                     # 1-2. capital and the preferred return
            to_lp[t] += x
            lp_total += x
            H -= x
            cash -= x
            if cash > 0:                                         # 3. the catch-up, to the manager
                need = (self.carry * (lp_total - c_total) - (1 - self.carry) * gp_total) / (1 - self.carry)
                z = min(cash, max(0.0, need))
                to_gp[t] += z
                gp_total += z
                cash -= z
            if cash > 0:                                         # 4. the split
                to_gp[t] += self.carry * cash
                gp_total += self.carry * cash
                to_lp[t] += (1 - self.carry) * cash
                lp_total += (1 - self.carry) * cash
        net = [to_lp[t] - contrib[t] for t in range(T)]
        gross = [proceeds[t] - invest[t] for t in range(T)]
        cum = [float(v) for v in np.cumsum(net)]
        return {"fees": fees, "invest": invest, "proceeds": proceeds, "contrib": contrib, "to_lp": to_lp, "to_gp": to_gp,
                "net": net, "cum": cum, "gross_irr": irr(gross), "net_irr": irr(net), "tvpi": sum(to_lp) / sum(contrib),
                "gross": sum(proceeds) / sum(invest), "fee_total": sum(fees), "carry_total": sum(to_gp),
                "trough": min(cum), "trough_year": int(np.argmin(cum))}


def venture(n_funds: int = 20000, n_companies: int = 25, seed: int = 11, p_fail: float = 0.55, p_mid: float = 0.30,
            alpha: float = 1.15, xmin: float = 2.0, cap: float = 300.0) -> dict:
    """Venture portfolios: each company returns nothing (with chance p_fail), a little (0.3x to 2x, with chance p_mid)
    or a draw from a power law (Pareto with index alpha above xmin, capped).  Each fund holds n_companies equal stakes.
    Returns the funds' gross multiples and the best company's share of each fund's value."""
    rng = np.random.default_rng(seed)
    u = rng.random((n_funds, n_companies))
    x = np.zeros((n_funds, n_companies))
    mid = (u >= p_fail) & (u < p_fail + p_mid)
    top = u >= p_fail + p_mid
    x[mid] = rng.uniform(0.3, 2.0, int(mid.sum()))
    x[top] = np.minimum(xmin * (1 - rng.random(int(top.sum()))) ** (-1 / alpha), cap)
    m = x.mean(axis=1)
    best = np.sort(x, axis=1)[:, -1] / np.maximum(x.sum(axis=1), 1e-12)
    return {"multiples": m, "companies": x, "median": float(np.median(m)), "mean": float(m.mean()),
            "below_1": float((m < 1).mean()), "above_3": float((m > 3).mean()), "best_share": float(np.median(best)),
            "pct": {p: float(np.percentile(m, p)) for p in (10, 25, 50, 75, 90, 99)},
            "company_fail": float((x == 0).mean())}


def dilution(rounds=(("seed", 0.20, 0.10), ("Series A", 0.20, 0.05), ("Series B", 0.15, 0.03), ("Series C", 0.12, 0.0))) -> list:
    """The founders' share through funding rounds: each round sells a share of the company to new investors and may top
    up the option pool for staff.  Returns [(round, founders, investors, pool)]."""
    f, inv, pool = 1.0, 0.0, 0.0
    out = [("founding", f, inv, pool)]
    for name, sold, pool_add in rounds:
        keep = 1 - sold - pool_add
        f, inv, pool = f * keep, inv * keep + sold, pool * keep + pool_add
        out.append((name, f, inv, pool))
    return out


def preference(exit_value: float, invested: float, stake: float, multiple: float = 1.0) -> dict:
    """A 1x non-participating liquidation preference: the investor takes the larger of its preference (invested x
    multiple) and its share of the sale; everyone else shares the rest."""
    pref = min(exit_value, invested * multiple)
    conv = stake * exit_value
    inv = max(pref, conv)
    return {"investor": inv, "others": exit_value - inv, "converts": conv > pref}
