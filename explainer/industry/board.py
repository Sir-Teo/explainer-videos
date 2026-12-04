"""The Board (SYLLABUS §2.6): the same ten rows for every industry in the series, so any two can be compared.

    from explainer.industry import board
    board.column(28)                 # Part 28's ten cells: value, text, source, scope
    board.rank(28, "roic")           # where airlines sit among the Board's industries on that row
    board.columns()                  # every industry part's column

No manim; the scenes' picture of it is ``explainer/industry/board_scene.py``.

Every cell is computed from frozen extracts in the Filing Room, so every industry is measured the same way:

=========================  ==========================================================================================
row                        source
=========================  ==========================================================================================
revenue pool               Census Bureau, Statistics of US Businesses 2022: receipts of employer firms in the
                           industry's NAICS codes (``susb_naics_2022.csv``; NAICS 2017)
value added                BEA, value added by industry, 2025, and its share of GDP (``bea_va_lines.csv``), for the
                           BEA line that holds the industry
employment                 Statistics of US Businesses 2022: employment in the same NAICS codes
gross margin               Damodaran, US companies, January 2026: gross profit over revenue (``damodaran_board.csv``)
capital intensity          the same: invested capital per dollar of revenue (the inverse of sales to invested capital)
return on capital          Damodaran's return on capital, 2015-2025: the median year, and the median spread over his
                           cost of capital (``damodaran_roc.csv``)
concentration              2022 Economic Census: the four largest firms' share of sales in one six-digit NAICS 2022
                           industry (``census_conc_2022.csv``)
cyclicality                BEA's value added in current dollars for the industry's line: the fall from 2007 to the
                           lower of 2008 and 2009, and from 2019 to 2020 (``bea_va_lines.csv``; current dollars, so a
                           collapse in the industry's prices counts, as it does for its firms)
growth                     the same index: average real growth a year, 2015 to 2025
research and development   Damodaran, January 2026: research and development over revenue
=========================  ==========================================================================================

The scope of each cell differs (a BEA line is broader than the NAICS codes; Damodaran's industries are listed companies,
the Census's are every employer firm), so each cell carries its scope, and the scenes say which is which.  Where the BEA
line is much broader than the industry (semiconductors inside all computers and electronics), its three cells are marked
``broad``: shown with their scope, but left out of every ranking.  Return on capital and capital intensity are left
blank for the industries whose raw material is money (banks, dealers, fund managers, payments), where invested capital
includes the money lent or held and the ratio says nothing comparable.  Where Damodaran's group is far wider than the
industry and one listed firm dominates it (death care), the listed-company rows come from that firm's 10-Ks. A cell the
sources cannot fill is a gap with a reason, never a guess.  Parts 1-7 (the method) and 57-63 (systems and the job) have
no column of their own; Part 61's steel is Part 11's column.
"""

from __future__ import annotations

import csv
import functools
import statistics
from dataclasses import dataclass
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"

# (key, label, unit kind, plain definition)
ROWS = [
    ("revenue", "Revenue pool", "money", "what US employer firms in the industry took in, 2022"),
    ("va", "Value added", "money", "the industry's own contribution to US GDP, 2025"),
    ("jobs", "Employment", "people", "people employed by US firms in the industry, 2022"),
    ("gross", "Gross margin", "pct", "revenue left after the direct cost of what was sold, listed US companies"),
    ("capital", "Capital intensity", "ratio", "invested capital per dollar of revenue, listed US companies"),
    ("roic", "Return on capital", "pct", "after-tax return on invested capital, median year of 2015-2025"),
    ("cr4", "Concentration", "pct", "the four largest firms' share of sales, 2022"),
    ("cycle", "Cyclicality", "pct", "the fall in value added in the worse of the last two downturns"),
    ("growth", "Growth", "pct", "real growth of value added a year, 2015-2025"),
    ("rnd", "Research", "pct", "research and development as a share of revenue, listed US companies"),
]
ROW_KEYS = [r[0] for r in ROWS]


@dataclass(frozen=True)
class Spec:
    """Where an industry's column comes from."""
    part: int
    name: str                 # the industry, as the Board labels it
    naics: tuple = ()         # NAICS 2017 codes for the Census's revenue and employment (non-overlapping)
    bea: int = 0              # BEA line (``bea_va_lines.csv`` / ``bea_real.csv``)
    dam: str = ""             # Damodaran's industry
    cr4: str = ""             # one six-digit NAICS 2022 industry for concentration
    gaps: tuple = ()          # (row key, reason) for cells the sources cannot fill
    broad: str = ""           # when the BEA line is much broader than the industry: what it holds, e.g. "all computers and electronics"
    filer: tuple = ()         # (Filing Room extract, ticker, name): take the listed-company rows from one filer's 10-Ks
                              # where Damodaran's group is far wider than the industry (death care in "Business &
                              # Consumer Services"); the cost of capital stays the group's


SPECS = [
    Spec(8, "Oil and gas", ("211", "213111", "213112", "324110", "4861", "4862"), 7, "Oil/Gas (Production and Exploration)", "211120"),
    Spec(9, "Mining and metals", ("2121", "2122", "2123", "213113", "213114", "213115"), 8, "Metals & Mining", "212230"),
    Spec(10, "Farming and food", ("115", "311"), 4, "Food Processing", "311611",
         gaps=(("revenue", "farms are outside the Census's business statistics; this is food processing and farm services"),)),
    Spec(11, "Heavy materials", ("3311", "3312", "3313", "3272", "3273", "322"), 16, "Steel", "331110"),
    Spec(12, "Chemicals", ("3251", "3252", "3253", "3255", "3256", "3259"), 32, "Chemical (Basic)", "325211", broad="all chemicals, medicines included"),
    Spec(13, "Electricity", ("2211",), 10, "Utility (General)", "221122", broad="all utilities, gas and water included"),
    Spec(14, "Water and waste", ("2213", "562"), 73, "Environmental & Waste Services", "562212"),
    Spec(15, "Semiconductors", ("334413", "333242"), 19, "Semiconductor", "334413", broad="all computers and electronics"),
    Spec(16, "Electronics", ("3341", "3342", "3343", "334418"), 19, "Computers/Peripherals", "334111", broad="all computers and electronics, chips included"),
    Spec(17, "Automobiles", ("3361", "3362", "3363"), 21, "Auto & Truck", "336110"),
    Spec(18, "Aerospace and defence", ("3364",), 22, "Aerospace/Defense", "336411"),
    Spec(19, "Machinery", ("333",), 18, "Machinery", "333120"),
    Spec(20, "Pharmaceuticals", ("3254",), 32, "Drugs (Pharmaceutical)", "325412", broad="all chemicals"),
    Spec(21, "Medical technology", ("3391", "334510", "334516", "334517"), 24, "Healthcare Products", "339112", broad="all miscellaneous manufacturing"),
    Spec(22, "Consumer goods", ("3121", "3122", "3256"), 26, "Household Products", "325611", broad="all food, drink and tobacco"),
    Spec(23, "Fashion and luxury", ("315", "316", "4481", "4482"), 28, "Apparel", "458110", broad="clothing and leather made in America only"),
    Spec(24, "Construction", ("2362", "237", "238"), 11, "Engineering/Construction", "237310", broad="all construction, homes included"),
    Spec(25, "Homes", ("2361",), 62, "Homebuilding", "236115", broad="housing services: rents, paid and imputed to owners"),
    Spec(26, "Property", ("531",), 63, "R.E.I.T.", "531120"),
    Spec(27, "Shipping and ports", ("483", "4883"), 43, "Shipbuilding & Marine", "483111"),
    Spec(28, "Airlines", ("481",), 41, "Air Transport", "481111"),
    Spec(29, "Rail, trucks and parcels", ("484", "492", "4931"), 44, "Trucking", "492110",
         gaps=(("revenue", "railroads are outside the Census's business statistics; trucks, couriers and warehouses"),)),
    Spec(30, "Telecoms", ("517",), 52, "Telecom. Services", "517111"),
    Spec(31, "Grocery and mass retail", ("4451", "452311", "452210"), 37, "Retail (Grocery and Food)", "445110"),
    Spec(32, "E-commerce", ("4541",), 39, "Retail (General)", "", broad="all retail but cars, food and general stores",
         gaps=(("cr4", "NAICS 2022 folded online shops into the store industries, so the Census no longer measures them apart"),)),
    Spec(33, "The middlemen", ("423", "424"), 34, "Retail (Distributors)", "424210"),
    Spec(34, "Restaurants and franchising", ("7225",), 87, "Restaurant/Dining", "722513"),
    Spec(35, "Travel and hotels", ("7211", "5615", "7132"), 86, "Hotel/Gaming", "721110"),
    Spec(36, "Software", ("5112",), 50, "Software (System & Application)", "513210"),
    Spec(37, "Cloud and data centres", ("5182",), 53, "", "518210", broad="data processing, search and social media together",
         gaps=tuple((k, "the big clouds are divisions of Amazon, Microsoft and Google, which publish no balance sheet or "
                        "cost of sales for them; Damodaran's nearest group, information services, is credit bureaus "
                        "and data firms") for k in ("gross", "capital", "roic", "rnd"))),
    Spec(38, "Advertising", ("5418", "519130"), 69, "Advertising", "541810", broad="all miscellaneous professional services"),
    Spec(39, "Media and streaming", ("5121", "515"), 51, "Entertainment", "516210"),
    Spec(40, "Video games", (), 50, "Software (Entertainment)", "", broad="all software and publishing",
         gaps=(("revenue", "the Census counts game publishers inside software publishers"),
               ("jobs", "the Census counts game publishers inside software publishers"),
               ("cr4", "the Census counts game publishers inside software publishers"))),
    Spec(41, "Music, books and creators", ("5122", "511130"), 51, "Publishing & Newspapers", "513130"),
    Spec(42, "Artificial intelligence", (), 53, "Software (System & Application)", "", broad="data processing, search and social media together",
         gaps=(("revenue", "no statistical office yet counts AI as an industry; its revenue sits in software, cloud and chips"),
               ("jobs", "no statistical office yet counts AI as an industry"),
               ("cr4", "no statistical office yet counts AI as an industry"))),
    Spec(43, "Banks", ("5221",), 56, "Banks (Regional)", "522110",
         gaps=(("roic", "for a firm whose raw material is money, invested capital includes the money it lends or holds: no comparable return"), ("capital", "for a firm whose raw material is money, invested capital includes the money it lends or holds"), ("gross", "a bank has no cost of goods sold; its margin is the spread between loans and deposits"), ("cycle", "the BEA measures banking partly by its interest margins, which widened as rates fell in 2008-09: its losses do not show"),)),
    Spec(44, "Investment banks and markets", ("5231", "5232"), 57, "Brokerage & Investment Banking", "523150", gaps=(("roic", "for a firm whose raw material is money, invested capital includes the money it lends or holds: no comparable return"), ("capital", "for a firm whose raw material is money, invested capital includes the money it lends or holds"),)),
    Spec(45, "Insurance", ("5241",), 58, "Insurance (Prop/Cas.)", "524126",
         gaps=(("gross", "an insurer has no cost of goods sold; its measure is the combined ratio"),)),
    Spec(46, "Asset management", ("523920", "523930"), 57, "Investments & Asset Management", "523940", broad="all securities and investment firms",
         gaps=(("roic", "for a firm whose raw material is money, invested capital includes the money it lends or holds: no comparable return"), ("capital", "for a firm whose raw material is money, invested capital includes the money it lends or holds"),)),
    Spec(47, "Private equity and venture capital", ("523910",), 57, "Investments & Asset Management", "", broad="all securities and investment firms",
         gaps=(("roic", "for a firm whose raw material is money, invested capital includes the money it lends or holds: no comparable return"), ("capital", "for a firm whose raw material is money, invested capital includes the money it lends or holds"), ("cr4", "the Census does not publish concentration for private funds' managers apart"),)),
    Spec(48, "Payments", ("5223",), 56, "Financial Svcs. (Non-bank & Insurance)", "522320", broad="all credit intermediation, banks included",
         gaps=(("roic", "for a firm whose raw material is money, invested capital includes the money it lends or holds: no comparable return"), ("capital", "for a firm whose raw material is money, invested capital includes the money it lends or holds"), ("cycle", "the BEA measures banking partly by its interest margins, which widened as rates fell in 2008-09: its losses do not show"),)),
    Spec(49, "The toll collectors", ("5232", "561450"), 57, "Information Services", "561450", broad="all securities and investment firms"),
    Spec(50, "Hospitals and doctors", ("622", "6211"), 78, "Hospitals/Healthcare Facilities", "622110"),
    Spec(51, "Health insurance and the drug channel", ("524114", "446110"), 58, "Healthcare Support Services", "524114", broad="all insurance"),
    Spec(52, "Education", ("6113",), 75, "Education", "",
         gaps=(("cr4", "the Economic Census does not publish concentration for colleges and universities"),
               ("revenue", "the Census counts private colleges only; public universities are outside its business statistics"))),
    Spec(53, "Professional services", ("5411", "5412", "5416"), 66, "Business & Consumer Services", "541211", broad="all professional, scientific and technical services"),
    Spec(54, "Outsourcing and staffing", ("5613", "5415"), 72, "Computer Services", "561320"),
    Spec(55, "Sports and live entertainment", ("7112", "7113"), 83, "Entertainment", "711211"),
    Spec(56, "Renewable power", ("221114", "221115"), 10, "Green & Renewable Energy", "221114", broad="all utilities"),
    Spec(64, "Death care", ("8122",), 88, "Business & Consumer Services", "812210",
         filer=("sec_deathcare", "SCI", "Service Corporation International"),
         gaps=(("va", "not published for an industry this small: at least its payroll, less than its receipts"),
               ("growth", "the BEA does not publish death care apart"), ("cycle", "the BEA does not publish death care apart"))),
]
BY_PART = {s.part: s for s in SPECS}
ALIASES = {61: 11}  # Part 61 is steel again


# --------------------------------------------------------------------------------------------------- the extracts
def _rows(name: str) -> list[dict]:
    with (DATA / f"{name}.csv").open() as f:
        return list(csv.DictReader(ln for ln in f if not ln.startswith("#")))


def _num(v) -> float | None:
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


@functools.lru_cache(maxsize=None)
def _data():
    susb = {r["naics"]: r for r in _rows("susb_naics_2022")}
    va = {int(r["line"]): r for r in _rows("bea_va_lines")}
    real = {int(r["line"]): r for r in _rows("bea_real") if r["measure"] == "quantity"}
    dam = {r["name"]: r for r in _rows("damodaran_board")}
    roc: dict = {}
    for r in _rows("damodaran_roc"):
        roc.setdefault(r["name"], []).append(r)
    conc = {r["code"]: r for r in _rows("census_conc_2022")}
    return susb, va, real, dam, roc, conc


SOURCE = {
    "revenue": "US Census Bureau, Statistics of US Businesses 2022",
    "jobs": "US Census Bureau, Statistics of US Businesses 2022",
    "va": "BEA, value added by industry, 2025",
    "growth": "BEA, real value added by industry, 2015-2025",
    "cycle": "BEA, value added by industry in current dollars, 2007-2009 and 2019-2020",
    "gross": "Damodaran (NYU Stern), margins by sector, US companies, January 2026",
    "capital": "Damodaran (NYU Stern), capital expenditures by sector, January 2026",
    "rnd": "Damodaran (NYU Stern), margins by sector, January 2026",
    "roic": "Damodaran (NYU Stern), excess returns by industry, 2015-2025",
    "cr4": "US Census Bureau, 2022 Economic Census, concentration of the largest firms",
}


@dataclass(frozen=True)
class Cell:
    row: str
    value: float | None       # in the row's unit: $bn, thousands of people, per cent, or a ratio
    text: str                 # as shown on the Board
    scope: str                # what was measured (the codes, the line, the listed companies)
    source: str
    gap: str = ""             # why there is no value
    broad: bool = False       # measured on a BEA line much broader than the industry: shown, never ranked


def _money(v: float) -> str:
    return f"${v / 1000:,.1f}tn" if v >= 1000 else (f"${v:,.0f}bn" if v >= 10 else f"${v:,.1f}bn")


def _cell(s: Spec, key: str) -> Cell:
    susb, va, real, dam, roc, conc = _data()
    gaps = dict(s.gaps)
    if key in gaps and key not in ("revenue",):
        return Cell(key, None, "gap", "", SOURCE[key], gaps[key])
    if key in ("revenue", "jobs"):
        if not s.naics:
            return Cell(key, None, "gap", "", SOURCE[key], gaps.get(key, "no Census industry"))
        tot = 0.0
        for c in s.naics:
            v = _num(susb[c]["receipts_k" if key == "revenue" else "employment"])
            if v is None:
                return Cell(key, None, "gap", "", SOURCE[key], f"the Census withholds NAICS {c}")
            tot += v
        names = "; ".join(f"{c} {susb[c]['industry']}" for c in s.naics)
        if key == "revenue":
            val = tot / 1e6  # $1,000 to $bn
            return Cell(key, val, _money(val), f"NAICS {names}", SOURCE[key], gaps.get("revenue", ""))
        val = tot / 1e3
        return Cell(key, val, f"{val / 1000:,.1f}m" if val >= 1000 else f"{val:,.0f}k", f"NAICS {names}", SOURCE[key])
    wide = bool(s.broad)
    tail = f" ({s.broad})" if wide else ""
    if key == "va":
        line = va[s.bea]
        v, gdp = _num(line["2025"]), _num(va[1]["2025"])
        val = v / 1000
        return Cell(key, val, f"{_money(val)}, {100 * v / gdp:.1f}% of GDP{tail}", f"BEA line {s.bea}: {line['industry']}",
                    SOURCE[key], broad=wide)
    if key == "growth":
        q = real[s.bea]
        a, b = _num(q["2015"]), _num(q["2025"])
        val = 100 * ((b / a) ** (1 / 10) - 1)
        return Cell(key, val, f"{val:+.1f}% a year{tail}", f"BEA line {s.bea}: {q['industry']}", SOURCE[key], broad=wide)
    if key == "cycle":
        q = va[s.bea]
        gfc = 100 * (min(_num(q["2008"]), _num(q["2009"])) / _num(q["2007"]) - 1)
        cov = 100 * (_num(q["2020"]) / _num(q["2019"]) - 1)
        val = min(gfc, cov, 0.0)
        txt = f"{gfc:+.0f}% in 2008-09, {cov:+.0f}% in 2020{tail}"
        return Cell(key, val, txt, f"BEA line {s.bea}: {q['industry']}, current dollars", SOURCE[key], broad=wide)
    if s.filer and key in ("gross", "capital", "rnd", "roic"):
        return _filer_cell(s, key)
    if key in ("gross", "capital", "rnd"):
        d = dam.get(s.dam)
        if d is None:
            return Cell(key, None, "gap", "", SOURCE[key], f"no Damodaran industry {s.dam!r}")
        scope = f"Damodaran: {s.dam}, {int(float(d['firms']))} listed US companies"
        if key == "capital":
            stc = _num(d["sales_to_capital"])
            if not stc:
                return Cell(key, None, "gap", scope, SOURCE[key], "not published")
            val = 1 / stc
            return Cell(key, val, f"${val:.2f} per $1 of revenue", scope, SOURCE[key])
        v = _num(d["gross_margin" if key == "gross" else "rnd_sales"])
        if v is None:
            return Cell(key, None, "gap", scope, SOURCE[key], "not published")
        val = 100 * v
        return Cell(key, val, f"{val:.0f}%" if key == "gross" else f"{val:.1f}%", scope, SOURCE[key])
    if key == "roic":
        rs = [r for r in roc.get(s.dam, []) if _num(r["roc"]) is not None]
        if not rs:
            return Cell(key, None, "gap", "", SOURCE[key], f"no Damodaran industry {s.dam!r}")
        med = 100 * statistics.median(_num(r["roc"]) for r in rs)
        spread = 100 * statistics.median(_num(r["roc"]) - _num(r["wacc"]) for r in rs if _num(r["wacc"]) is not None)
        return Cell(key, med, f"{med:.0f}% ({spread:+.0f} points over its cost)",
                    f"Damodaran: {s.dam}, {len(rs)} years", SOURCE[key])
    if key == "cr4":
        r = conc.get(s.cr4)
        if r is None:
            return Cell(key, None, "gap", "", SOURCE[key], gaps.get("cr4", f"not published for NAICS {s.cr4}"))
        val = _num(r["cr4"])
        return Cell(key, val, f"{val:.0f}%", f"NAICS 2022 {s.cr4}: {r['name']}", SOURCE[key])
    raise KeyError(key)


def _filer_cell(s: Spec, key: str) -> Cell:
    """A listed-company row from one filer's 10-Ks: the latest year, or the median year of 2015-2025 for the return."""
    extract, ticker, who = s.filer
    yrs = {int(r["year_end"][:4]): r for r in _rows(extract) if r["ticker"] == ticker}
    last = yrs[max(yrs)]
    src = f"{who}, Forms 10-K (SEC company facts)"
    scope = f"{who} ({ticker}), the one large listed firm, {max(yrs)}"
    rev, cap = _num(last["revenue"]), _num(last["debt"]) + _num(last["equity"])
    if key == "gross":
        val = 100 * _num(last["gross_profit"]) / rev
        return Cell(key, val, f"{val:.0f}% ({ticker})", scope, src)
    if key == "capital":
        val = cap / rev
        return Cell(key, val, f"${val:.2f} per $1 of revenue ({ticker})", scope, src)
    if key == "rnd":
        rd = _num(last["rd"])
        val = 100 * rd / rev if rd else 0.0
        return Cell(key, val, f"{val:.1f}% ({ticker})" if rd else f"none reported ({ticker})", scope, src)
    rs = [0.75 * _num(r["opinc"]) / (_num(r["debt"]) + _num(r["equity"])) for y, r in sorted(yrs.items())
          if 2015 <= y <= 2025 and _num(r["opinc"]) and _num(r["debt"]) and _num(r["equity"])]
    med = 100 * statistics.median(rs)
    _, _, _, _, roc, _ = _data()
    wacc = 100 * statistics.median(_num(r["wacc"]) for r in roc.get(s.dam, []) if _num(r["wacc"]) is not None)
    return Cell(key, med, f"{med:.0f}% ({med - wacc:+.0f} points over its cost; {ticker})",
                f"{who} ({ticker}): operating income after a 25% tax over debt plus equity, {len(rs)} years; cost of "
                f"capital: Damodaran's {s.dam}", src)


@functools.lru_cache(maxsize=None)
def column(part: int) -> dict:
    """Part ``part``'s ten cells, keyed by row ({} for a part with no column of its own)."""
    part = ALIASES.get(part, part)
    s = BY_PART.get(part)
    if s is None:
        return {}
    return {k: _cell(s, k) for k in ROW_KEYS}


def columns() -> dict:
    return {s.part: column(s.part) for s in SPECS}


def name(part: int) -> str:
    return BY_PART[ALIASES.get(part, part)].name


def values(key: str) -> dict:
    """Every industry's value on one row (gaps left out), by part."""
    return {p: c[key].value for p, c in columns().items() if c[key].value is not None and not c[key].broad}


def rank(part: int, key: str) -> tuple[int, int]:
    """(position, count): 1 is the highest value on the row among the industries that have one."""
    vals = values(key)
    part = ALIASES.get(part, part)
    if part not in vals:
        return (0, len(vals))
    order = sorted(vals, key=lambda p: -vals[p])
    return (order.index(part) + 1, len(vals))


def percentile(part: int, key: str) -> float | None:
    """0 for the lowest on the row, 1 for the highest; tied values share the mean of their places."""
    vals = values(key)
    part = ALIASES.get(part, part)
    if part not in vals or len(vals) < 2:
        return None
    v = vals[part]
    below = sum(1 for x in vals.values() if x < v)
    ties = sum(1 for x in vals.values() if x == v) - 1
    return (below + ties / 2) / (len(vals) - 1)


# Words for the extremes of each row: (when highest, when lowest)
EXTREMES = {
    "revenue": ("among the largest pools of revenue", "among the smallest pools of revenue"),
    "va": ("among the largest contributions to the economy", "among the smallest contributions to the economy"),
    "jobs": ("among the largest employers", "among the smallest employers"),
    "gross": ("among the widest gross margins", "among the thinnest gross margins"),
    "capital": ("among the most capital-hungry", "among the lightest on capital"),
    "roic": ("among the best returns on capital", "among the worst returns on capital"),
    "cr4": ("among the most concentrated", "among the least concentrated"),
    "cycle": ("among the steadiest through recessions", "among the hardest hit in recessions"),
    "growth": ("among the fastest growing", "among the slowest growing, or shrinking"),
    "rnd": ("among the heaviest spenders on research", "among the lightest spenders on research"),
}


def standouts(part: int, k: int = 3) -> list[tuple[str, str, float]]:
    """The rows on which this industry is most extreme: (row, words, percentile), most extreme first."""
    out = []
    for key in ROW_KEYS:
        if key == "jobs":
            continue  # employment says much the same as revenue and value added
        p = percentile(part, key)
        if p is None:
            continue
        hi, lo = EXTREMES[key]
        out.append((key, hi if p >= 0.5 else lo, abs(p - 0.5)))
    out.sort(key=lambda t: -t[2])
    return out[:k]


def problems() -> list[str]:
    """Cells that are gaps without a reason, or whose sources are missing: empty when the Board is sound."""
    bad = []
    for p, col in columns().items():
        for k, c in col.items():
            if c.value is None and not c.gap:
                bad.append(f"Part {p} {k}: gap with no reason")
    return bad
