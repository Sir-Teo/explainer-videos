"""The Works' partnership (Part 53): a professional firm as a pyramid of people.  No manim.

Associates are hired each year into the bottom of the pyramid and move up one year at a time; some leave each year of their
own accord, and in their last year as associates a share are made partners and the rest leave: up or out.  Partners retire
at a steady rate.  Every lawyer has a target of billable hours; the firm bills the share its clients demand, up to a
ceiling, at a rate that rises with seniority.  Associates are paid salaries; every lawyer carries the cost of offices and
support staff; the partners share what is left.  So profit per partner is the product of four things:

    profit / partners = (profit / revenue) x (revenue / billed hour) x (billed hours / lawyer) x (lawyers / partner)

margin, rate, utilization and leverage, after David Maister.  ``simulate`` runs the firm for some years from its steady
state with a new hiring and promotion policy; ``tournament`` gives a new hire's odds of partnership and the prize.

    >>> f = Firm()
    >>> base = f.simulate(5)[-1]
    >>> generous = f.simulate(5, promote=0.6)[-1]
    >>> generous["partners"] > base["partners"] and generous["ppp"] < base["ppp"]
    True
"""

from __future__ import annotations

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Firm:
    hires: float = 82.0               # associates hired a year
    years: int = 8                    # years as an associate before the partnership decision
    stay: float = 0.85                # share of associates who stay each year of their own accord
    promote: float = 0.19             # share of final-year associates made partner (the rest leave)
    retire: float = 0.05              # share of partners who retire each year
    hours: float = 1_900.0            # target billable hours a lawyer a year
    rate0: float = 450.0              # first-year associate's hourly rate ($)
    rate_step: float = 40.0           # added each associate year ($ an hour)
    partner_rate: float = 1_100.0     # partner's hourly rate ($)
    partner_hours: float = 0.75       # a partner bills this share of an associate's hours
    pay0: float = 250_000.0           # first-year associate's pay with benefits ($)
    pay_step: float = 25_000.0        # added each year ($)
    overhead: float = 330_000.0       # offices, support staff and systems per lawyer ($ a year)
    demand0: float = 0.85             # clients' demand at the start, as a share of the steady-state firm's target hours
    growth: float = 0.02              # demand growth a year
    cap: float = 0.92                 # the most of its target hours a firm can bill (holidays, training, write-offs)

    def with_(self, **kw) -> "Firm":
        return replace(self, **kw)

    # the steady state -------------------------------------------------------------------------------------------------
    def cohorts(self, hires: float | None = None) -> list:
        h = self.hires if hires is None else hires
        return [h * self.stay ** k for k in range(self.years)]

    def steady_partners(self, hires: float | None = None, promote: float | None = None) -> float:
        p = self.promote if promote is None else promote
        return p * self.cohorts(hires)[-1] / self.retire

    def capacity(self, cohorts, partners) -> float:
        return self.hours * (sum(cohorts) + self.partner_hours * partners)

    # one year's accounts ----------------------------------------------------------------------------------------------
    def accounts(self, cohorts, partners, demand_hours: float) -> dict:
        cap_h = self.capacity(cohorts, partners)
        util = min(self.cap, demand_hours / cap_h) if cap_h else 0.0
        billings = sum(n * self.hours * (self.rate0 + self.rate_step * k) for k, n in enumerate(cohorts))
        billings += partners * self.hours * self.partner_hours * self.partner_rate
        revenue = util * billings
        lawyers = sum(cohorts) + partners
        salaries = sum(n * (self.pay0 + self.pay_step * k) for k, n in enumerate(cohorts))
        costs = salaries + lawyers * self.overhead
        profit = revenue - costs
        return {"associates": sum(cohorts), "partners": partners, "lawyers": lawyers, "util": util, "revenue": revenue,
                "salaries": salaries, "overhead": lawyers * self.overhead, "profit": profit,
                "margin": profit / revenue if revenue else 0.0, "ppp": profit / partners if partners else 0.0,
                "leverage": sum(cohorts) / partners if partners else 0.0, "rev_lawyer": revenue / lawyers if lawyers else 0.0,
                "billed_hours": util * cap_h, "cohorts": list(cohorts)}

    def simulate(self, years: int = 5, hires: float | None = None, promote: float | None = None) -> list:
        """Start from the steady state of the firm's own policy, then run ``years`` years with a new policy.  Year 0 is
        the starting point.  Demand grows each year whatever the firm does."""
        h = self.hires if hires is None else hires
        p = self.promote if promote is None else promote
        co, partners = self.cohorts(), self.steady_partners()
        d0 = self.demand0 * self.capacity(co, partners)
        out = [self.accounts(co, partners, d0)]
        for t in range(1, years + 1):
            made = p * co[-1]
            co = [h] + [n * self.stay for n in co[:-1]]
            partners = partners * (1 - self.retire) + made
            out.append(dict(self.accounts(co, partners, d0 * (1 + self.growth) ** t), year=t, made=made))
        out[0]["year"], out[0]["made"] = 0, self.promote * self.cohorts()[-1]
        return out

    # the tournament ---------------------------------------------------------------------------------------------------
    def tournament(self, hires: float | None = None, promote: float | None = None) -> dict:
        """A new hire's chance of reaching the partnership decision and of being made partner, and the prize: a partner's
        share of profit against a final-year associate's pay, in the steady state."""
        p = self.promote if promote is None else promote
        reach = self.stay ** (self.years - 1)
        ss = self.with_(promote=p, hires=self.hires if hires is None else hires)
        co, partners = ss.cohorts(), ss.steady_partners()
        a = ss.accounts(co, partners, ss.cap * ss.capacity(co, partners))
        senior = self.pay0 + self.pay_step * (self.years - 1)
        return {"reach": reach, "odds": reach * p, "ppp": a["ppp"], "senior_pay": senior, "prize": a["ppp"] - senior}

    def levers(self, a: dict) -> dict:
        """Maister's four factors for one year's accounts; their product is profit per partner."""
        billed = a["billed_hours"]
        return {"margin": a["margin"], "rate": a["revenue"] / billed if billed else 0.0,
                "hours_per_lawyer": billed / a["lawyers"] if a["lawyers"] else 0.0,
                "lawyers_per_partner": a["lawyers"] / a["partners"] if a["partners"] else 0.0}


def maister(margin: float, rev_per_lawyer: float, lawyers_per_partner: float) -> float:
    """Profit per partner from margin, revenue per lawyer and lawyers per partner."""
    return margin * rev_per_lawyer * lawyers_per_partner


def automate(firm: Firm, junior_cut: float = 0.3, years: int = 5, keep_billing: bool = False) -> list:
    """Software that does a share of the work of the first three associate years: clients need that many fewer junior
    hours.  If the firm keeps billing by the hour and cuts junior hiring to match, revenue and leverage fall; if
    ``keep_billing`` (a fixed fee for the same matter) it keeps the revenue with fewer juniors.  Returns the simulation
    after the firm has cut hires by the junior share of the work it lost."""
    co = firm.cohorts()
    junior = sum(co[:3]) / sum(co)
    new_hires = firm.hires * (1 - junior_cut)
    f = firm if keep_billing else firm.with_(demand0=firm.demand0 * (1 - junior_cut * junior))
    out = f.simulate(years, hires=new_hires)
    if keep_billing:
        base = firm.simulate(years)
        for a, b in zip(out, base):
            extra = b["revenue"] - a["revenue"]
            a["revenue"] += extra
            a["profit"] += extra
            a["ppp"] = a["profit"] / a["partners"]
            a["margin"] = a["profit"] / a["revenue"]
    return out
