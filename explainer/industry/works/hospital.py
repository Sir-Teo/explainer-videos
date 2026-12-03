"""The Works' hospital (Part 50): beds, a case mix, staff and four kinds of payer.  No manim.

A hospital's costs are mostly people and buildings; its prices are set by whoever pays.  Medicare and Medicaid set theirs by
rule, below the average cost of a case; private insurers negotiate, and pay well above it; the uninsured pay little.  The
hospital lives on the mix.  ``Hospital.year`` gives one year's revenue, costs and margin; ``Hospital.incentive`` shows what
paying by the day, by the case, by the service or by the head makes a hospital do about the length of a stay;
``Hospital.budget`` runs five years of rising wages against public prices that rise more slowly, with the levers a board
actually has: raise private prices (and risk insurers steering patients elsewhere), close a service that loses money, or
staff more thinly.

    >>> h = Hospital()
    >>> y = h.year()
    >>> y["margin"] > 0 and y["by_payer"]["Medicare"]["margin"] < 0 < y["by_payer"]["commercial"]["margin"]
    True
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace

PAYERS = ("Medicare", "Medicaid", "commercial", "uninsured")


@dataclass(frozen=True)
class Hospital:
    beds: int = 300
    occupancy: float = 0.73              # share of beds filled on an average day
    alos: float = 4.8                    # average length of stay, days
    staff_day: float = 1_650.0           # staff cost per occupied bed-day ($): nurses, aides, doctors on salary
    supplies_case: float = 3_000.0       # supplies, drugs and devices per admission ($)
    fixed: float = 125e6                 # buildings, equipment, administration, a year ($)
    mix: tuple = (("Medicare", 0.45), ("Medicaid", 0.18), ("commercial", 0.32), ("uninsured", 0.05))
    price: tuple = (("Medicare", 15_900.0), ("Medicaid", 14_300.0), ("commercial", 28_500.0), ("uninsured", 1_500.0))
    # a service line that loses money: maternity, mostly Medicaid
    line_cases: int = 1_800
    line_mix: tuple = (("Medicare", 0.0), ("Medicaid", 0.62), ("commercial", 0.33), ("uninsured", 0.05))
    line_alos: float = 2.6
    line_fixed: float = 25e6             # its own unit, round-the-clock obstetric and newborn staff: saved if it closes

    def with_(self, **kw) -> "Hospital":
        return replace(self, **kw)

    def admissions(self) -> float:
        return self.beds * self.occupancy * 365 / self.alos

    def year(self, prices: dict | None = None, staff_day: float | None = None, supplies: float | None = None,
             fixed: float | None = None, mix: dict | None = None, close_line: bool = False, cases: float | None = None) -> dict:
        """One year: revenue, costs and margin, in total and by payer (costs shared by cases)."""
        p = dict(self.price) if prices is None else prices
        sd = self.staff_day if staff_day is None else staff_day
        sc = self.supplies_case if supplies is None else supplies
        fx = self.fixed if fixed is None else fixed
        mx = dict(self.mix) if mix is None else mix
        n = self.admissions() if cases is None else cases
        lm = dict(self.line_mix)
        if close_line:
            # the line's patients go elsewhere; its own fixed costs go; its share of the others' mix is removed
            n_main = n - self.line_cases
            mx = {k: (mx[k] * n - lm[k] * self.line_cases) / n_main for k in PAYERS}
            n = n_main
            fx = fx - self.line_fixed
        var_case = sd * self.alos + sc
        cost_case = var_case + fx / n
        by = {}
        rev = 0.0
        for k in PAYERS:
            c = mx[k] * n
            r = c * p[k]
            rev += r
            by[k] = {"cases": c, "revenue": r, "cost": c * cost_case, "margin": r - c * cost_case}
        cost = n * var_case + fx
        return {"cases": n, "revenue": rev, "cost": cost, "margin": (rev - cost) / rev, "cost_case": cost_case,
                "var_case": var_case, "by_payer": by, "staff": n * sd * self.alos, "supplies": n * sc, "fixed": fx}

    def line(self) -> dict:
        """The service line on its own: its revenue against the costs it alone causes."""
        p = dict(self.price)
        lm = dict(self.line_mix)
        rev = sum(self.line_cases * lm[k] * p[k] for k in PAYERS)
        cost = self.line_cases * (self.staff_day * self.line_alos + self.supplies_case) + self.line_fixed
        return {"revenue": rev, "cost": cost, "loss": rev - cost}

    def incentive(self, system: str, alos: float, day_rate: float = 4_200.0, case_rate: float = 20_000.0,
                  fee: float = 1_400.0, capitation: float = 3_000.0, admits_per_member: float = 0.12) -> float:
        """Profit per admission (per member, for capitation) when paid ``system`` and patients stay ``alos`` days:
        'per day' (a rate per day), 'per case' (one price per admission), 'per service' (a fee per test or procedure,
        which grow with the stay) or 'per head' (a yearly sum per member, whatever is done)."""
        cost = self.staff_day * alos + self.supplies_case + self.fixed / self.admissions()
        services = 6.0 + 3.0 * alos
        if system == "per day":
            return day_rate * alos - cost
        if system == "per case":
            return case_rate - cost
        if system == "per service":
            return fee * services - cost
        if system == "per head":
            return capitation - admits_per_member * cost
        raise ValueError(system)

    def budget(self, raise_comm: float = 0.0, close_line: bool = False, staff_cut: float = 0.0, years: int = 5,
               wages: float = 0.05, supplies_g: float = 0.03, fixed_g: float = 0.025, medicare_g: float = 0.026,
               medicaid_g: float = 0.01, tolerance: float = 0.06, steer: float = 2.0) -> dict:
        """Five years of wage growth against slower public price growth.  Private prices rise ``raise_comm`` a year; any
        raise above ``tolerance`` loses commercial patients (``steer`` points of share per point above it, each year) as
        insurers steer them elsewhere.  ``staff_cut`` lowers staff cost per day once (thinner ratios)."""
        p = dict(self.price)
        mx = dict(self.mix)
        sd = self.staff_day * (1 - staff_cut)
        sc, fx = self.supplies_case, self.fixed
        n = self.admissions()
        out = []
        for t in range(years + 1):
            if t:
                sd *= 1 + wages
                sc *= 1 + supplies_g
                fx *= 1 + fixed_g
                p["Medicare"] *= 1 + medicare_g
                p["Medicaid"] *= 1 + medicaid_g
                p["commercial"] *= 1 + raise_comm
                lost = max(0.0, raise_comm - tolerance) * steer
                if lost:
                    gone = mx["commercial"] * lost
                    n = n * (1 - gone)
                    mx = {k: (mx[k] - (gone if k == "commercial" else 0.0)) / (1 - gone) for k in PAYERS}
            y = self.year(prices=p, staff_day=sd, supplies=sc, fixed=fx, mix=mx, close_line=close_line, cases=n)
            out.append({"year": t, "margin": y["margin"], "revenue": y["revenue"], "cost": y["cost"], "cases": y["cases"],
                        "commercial_share": mx["commercial"]})
        return {"path": out, "final": out[-1]["margin"]}
