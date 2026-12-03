"""The Works' report: the series' method as one pipeline, from sources to Register to a model company to the Map and
the Board, so that it can be pointed at any industry (Part 64, *The Report*).

    python -m explainer.industry.works.report            # the template, blank
    >>> r = blank("example")
    >>> len(r.checklist), len(r.board)
    (15, 10)

A :class:`Report` holds an industry's sources, the fifteen items of the coverage checklist (SYLLABUS 1.1) with the
chapter that covers each, and the ten rows of the Board (SYLLABUS 2.6) with a figure or a gap.  ``coverage`` and
``gaps`` say what is missing; ``board_rows`` lays the Board out.  For death care, Part 64's industry, :class:`Home` is
the model company, a funeral home: its calls a year, the share that are cremations, the price of each kind of service,
the merchandise it buys, its staff and its fixed costs; ``home`` returns its year and ``mix`` what a shift towards
cremation does to revenue per call.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace

CHECKLIST = ["the product and its segments", "five dates", "the process", "unit economics", "cost structure", "demand",
             "pricing", "the chain and the Dollar", "structure and returns", "the state", "the cycle and the risks",
             "the landscape, dated", "labour", "what is changing", "how to read it"]

BOARD = ["revenue pool", "value added and share of the economy", "employment", "gross margin", "capital intensity",
         "return on invested capital", "concentration", "cyclicality", "growth (ten-year, real)",
         "research and development"]


@dataclass(frozen=True)
class Source:
    name: str
    url: str
    kind: str            # filing, official, study, tracker, press
    licence: str = "public domain"


@dataclass
class Report:
    industry: str
    sources: list = field(default_factory=list)
    checklist: dict = field(default_factory=dict)    # item -> chapter (or "" if not covered)
    board: dict = field(default_factory=dict)        # row -> (figure text or None, note)


def blank(industry: str) -> Report:
    """An empty report: every checklist item uncovered, every Board row a gap."""
    return Report(industry, [], {k: "" for k in CHECKLIST}, {k: (None, "") for k in BOARD})


def coverage(r: Report) -> float:
    """Share of the checklist covered."""
    return sum(1 for k in CHECKLIST if r.checklist.get(k)) / len(CHECKLIST)


def gaps(r: Report) -> dict:
    """What is still missing: checklist items and Board rows."""
    return dict(checklist=[k for k in CHECKLIST if not r.checklist.get(k)],
                board=[k for k in BOARD if r.board.get(k, (None, ""))[0] is None])


def board_rows(r: Report) -> list[tuple]:
    """The Board as (row, figure or 'gap', note)."""
    return [(k, r.board.get(k, (None, ""))[0] or "gap", r.board.get(k, (None, ""))[1]) for k in BOARD]


def sources_by_kind(r: Report) -> dict:
    out: dict = {}
    for s in r.sources:
        out[s.kind] = out.get(s.kind, 0) + 1
    return out


@dataclass(frozen=True)
class Home:
    """A funeral home's year."""
    calls: float = 234            # funerals a year
    cremation: float = 0.644      # share of calls that are cremations
    price_burial: float = 9.0     # $k per traditional burial service, merchandise included
    price_cremation: float = 3.8  # $k per cremation service
    merchandise: float = 0.22     # caskets, urns and vaults bought, as a share of revenue
    staff: float = 6.0            # full-time staff
    wage: float = 62.0            # $k a year per member of staff, with benefits
    fixed: float = 330.0          # $k a year: the building, vehicles, upkeep, insurance


def home(h: Home) -> dict:
    """Revenue, costs and margin of the model funeral home, per year and per call ($k)."""
    burials = h.calls * (1 - h.cremation)
    cremations = h.calls * h.cremation
    revenue = burials * h.price_burial + cremations * h.price_cremation
    merch = h.merchandise * revenue
    labour = h.staff * h.wage
    costs = merch + labour + h.fixed
    profit = revenue - costs
    return dict(burials=burials, cremations=cremations, revenue=revenue, per_call=revenue / h.calls, merchandise=merch,
                labour=labour, fixed=h.fixed, costs=costs, profit=profit, margin=profit / revenue,
                fixed_share=(labour + h.fixed) / costs, break_even=(labour + h.fixed) / (revenue / h.calls * (1 - h.merchandise)))


def mix(h: Home, shift: float = 0.01) -> float:
    """Change in revenue per call ($k) when ``shift`` of calls move from burial to cremation."""
    return home(replace(h, cremation=h.cremation + shift))["per_call"] - home(h)["per_call"]


def volume_needed(h: Home, shift: float) -> float:
    """Growth in calls that keeps revenue flat when the cremation share rises by ``shift`` (a share)."""
    before = home(h)["per_call"]
    after = home(replace(h, cremation=h.cremation + shift))["per_call"]
    return before / after - 1


def main():
    r = blank("an industry of your choice")
    print("The template:", r.industry)
    print("Fifteen checklist items:")
    for i, k in enumerate(CHECKLIST, 1):
        print(f"  {i:2d}. {k}: chapter ...")
    print("Ten Board rows:")
    for i, k in enumerate(BOARD, 1):
        print(f"  {i:2d}. {k}: figure, source, date")
    h = home(Home())
    print(f"Model funeral home: revenue ${h['revenue']:.0f}k, margin {100 * h['margin']:.0f}%, "
          f"${h['per_call']:.2f}k a call; one point of cremation mix: ${1000 * mix(Home()):.0f} a call")


if __name__ == "__main__":
    main()
