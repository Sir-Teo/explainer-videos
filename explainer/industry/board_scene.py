"""The Board on screen: one beat that sets an industry's ten cells against every other industry in the series.

    from explainer.industry.board_scene import board_beat
    board_beat(self, PART)                          # at the end of the landscape chapter
    board_beat(self, PART, close="...")             # with the part's own last sentence

Each row is a strip: one small dot per industry of the series, placed by its rank on the row, and the part's own
industry as the bright dot, with its figure beside the strip.  A cell measured on a BEA line much broader than the
industry is shown grey and not placed; a gap says so.  The narration is written from the Board itself
(:func:`board_say`): the row in each group on which the industry stands out most, said as a plain sentence.
"""

from __future__ import annotations

from manim import DOWN, LEFT, RIGHT, UP, Circle, Line, VGroup

from explainer.industry import board as B
from explainer.industry.beats import beat
from explainer.industry.draw import tx
from explainer.industry.kit import source
from explainer.industry.style import I

GROUPS = (("size", ("revenue", "va", "jobs")),
          ("money", ("gross", "capital", "roic")),
          ("shape", ("cr4", "cycle", "growth", "rnd")))

# Row labels for the screen; the strip's right end is always "more" of what the label says.
LABEL = {"revenue": "Revenue", "va": "Value added", "jobs": "Employment", "gross": "Gross margin",
         "capital": "Capital per $ of sales", "roic": "Return on capital", "cr4": "Top four's share",
         "cycle": "Fall in a recession", "growth": "Real growth", "rnd": "Research spending"}
FLIP = {"cycle"}          # rows whose value is drawn reversed, so the right end means more of the label
STANDOUT = 0.3            # |percentile - 0.5| at or above which a row counts as a standout (top or bottom fifth)


GAP_SHORT = {  # reasons too long for the strip's figure column: a phrase in the reason, and what the column says
    "big clouds": "not published: the clouds sit inside larger firms",
    "folded online shops": "online shops are no longer counted apart",
    "colleges and universities": "not published for colleges and universities",
    "private funds' managers": "not published for private funds' managers",
    "game publishers inside": "counted inside software publishers",
}


def gap_short(reason: str) -> str:
    """A gap's reason, short enough for the strip's figure column."""
    if "raw material is money" in reason:
        return "not comparable where the raw material is money"
    if "interest margins" in reason:
        return "measured from interest margins: losses do not show"
    for key, short in GAP_SHORT.items():
        if key in reason:
            return short
    return reason.split(":")[0].split(";")[0]


def _pos(part: int, key: str) -> float | None:
    p = B.percentile(part, key)
    if p is None:
        return None
    return 1 - p if key in FLIP else p


def _num(x: float, digits: int = 0) -> str:
    return f"{x:,.{digits}f}"


def say_cell(cell: B.Cell) -> str:
    """The cell as a narrator says it, in words a general viewer can hold."""
    said = _say_cell(cell)
    if said and cell.source.endswith("(SEC company facts)"):    # a row taken from one filer's accounts (Spec.filer)
        said += ", going by the accounts of its one large listed firm"
    return said


def _say_cell(cell: B.Cell) -> str:
    v, k = cell.value, cell.row
    if v is None:
        return ""
    if k == "revenue":
        amount = f"{_num(v / 1000, 1)} trillion" if v >= 1000 else f"{_num(v)} billion"
        return f"its American firms took in about {amount} dollars in 2022, as the Census counts them"
    if k == "va":
        share = float(cell.text.split(", ")[1].split("%")[0])
        return f"it adds about {_num(share, 1)} per cent of everything the American economy produces"
    if k == "jobs":
        return (f"it employs about {_num(v / 1000, 1)} million people" if v >= 1000
                else f"it employs about {_num(v)} thousand people")
    if k == "gross":
        return f"its companies keep about {_num(v)} cents of each dollar of sales once the direct cost of what they sold is paid"
    if k == "capital":
        amount = f"{_num(v * 100)} cents" if v < 1 else f"{_num(v, 2)} dollars"
        return f"it ties up about {amount} of capital for every dollar of sales a year"
    if k == "roic":
        spread = float(cell.text.split("(")[1].split(" ")[0])
        rel = (f"about {_num(abs(spread))} points above what that capital costs" if spread > 0.5
               else f"about {_num(abs(spread))} points below what that capital costs" if spread < -0.5
               else "about what that capital costs")
        return f"in a typical year of the last decade it earned about {_num(v)} per cent on its capital, {rel}"
    if k == "cr4":
        return f"the four largest firms make about {_num(v)} per cent of its sales"
    if k == "cycle":
        if v > -0.5:
            return "its value added did not fall in either of the last two recessions"
        parts = cell.text.split(", ")
        gfc = float(parts[0].split("%")[0])
        cov = float(parts[1].split("%")[0])
        when = "in the recession of 2008 and 2009" if gfc <= cov else "in 2020"
        return f"its value added fell about {_num(abs(v))} per cent {when}"
    if k == "growth":
        if v < -0.05:
            return f"its real output shrank about {_num(abs(v), 1)} per cent a year over the last decade"
        return f"its real output grew about {_num(v, 1)} per cent a year over the last decade"
    if k == "rnd":
        if v < 0.05:
            return "its companies report next to nothing spent on research"
        return f"its companies spend about {_num(v, 1)} per cent of their sales on research"
    raise KeyError(k)


def _pick(part: int, keys) -> tuple[str, float] | None:
    best = None
    for k in keys:
        if k == "jobs":
            continue
        p = B.percentile(part, k)
        if p is None:
            continue
        d = abs(p - 0.5)
        if k == "rnd" and p < 0.5:
            d *= 0.5  # spending nothing on research is common, so seldom the most telling row
        if best is None or d > best[1]:
            best = (k, d)
    return best


# How the narrator says a standout: (when at the top of the row, when at the bottom).  The subject is "it".
SAY_EXTREME = {
    "revenue": ("one of the largest industries by revenue", "one of the smallest by revenue"),
    "va": ("one of the largest parts of the economy", "one of the smallest parts of the economy"),
    "jobs": ("one of the largest employers", "one of the smallest employers"),
    "gross": ("one of the widest gross margins", "one of the thinnest gross margins"),
    "capital": ("one of the most capital-hungry", "one of the lightest on capital"),
    "roic": ("one of the best returns on capital", "one of the worst returns on capital"),
    "cr4": ("one of the most concentrated", "one of the least concentrated"),
    "cycle": ("one of the steadiest through recessions", "one of the hardest hit in recessions"),
    "growth": ("one of the fastest growing", "one of the slowest growing"),
    "rnd": ("one of the heaviest spenders on research", "one of the lightest spenders on research"),
}
VERB = {"gross": "it has", "roic": "it earns"}       # the rest: "it is"
LEAD = {"size": "On size", "money": "On money", "shape": "On competition and change"}


def _words(part: int, key: str) -> str:
    hi, lo = SAY_EXTREME[key]
    return f"{VERB.get(key, 'it is')} {hi if B.percentile(part, key) >= 0.5 else lo}"


def board_say(part: int, close: str = "", intro: str | None = None) -> str:
    """The beat's narration, with bookmarks a, b, c for the three groups of rows.  ``intro`` replaces the opening
    sentences that say what the Board is, for a chapter that has already said it."""
    col = B.column(part)
    nm = B.name(part).lower()
    if intro is None:
        intro = (f"One more view: the Board. It sets all {len(B.SPECS)} industries these films cover on the same ten "
                 "rows, measured the same way from the same public sources, so any two can be compared.")
    lines = [f"<bookmark mark='a'/> {intro} Each small dot is one industry; the bright one is {nm}."]
    for (g, keys), mk in zip(GROUPS, "abc"):
        pick = _pick(part, keys)
        if g != "size":
            lines.append(f"<bookmark mark='{mk}'/>")
        if pick and pick[1] >= STANDOUT:
            k = pick[0]
            lines.append(f"{LEAD[g]}, {_words(part, k)}: {say_cell(col[k])}.")
            continue
        k = pick[0] if pick else next((k for k in keys if col[k].value is not None), None)
        if k is not None:
            lines.append(f"{LEAD[g]}, it sits near the middle: {say_cell(col[k])}.")
        elif g == "money" and any("raw material is money" in col[k].gap for k in keys):
            lines.append("On money, the usual measures do not apply: when the raw material is money itself, capital and "
                         "margins cannot be compared with a factory's, so those rows are left blank.")
        elif g == "money":
            why = next(col[k].gap for k in keys if col[k].gap)
            lines.append(f"On money, these rows are left blank: {why.split(';')[0]}.")
        else:
            lines.append(f"{LEAD[g]}, the public sources leave these rows blank.")
    broad = [k for k in B.ROW_KEYS if col[k].broad]
    if broad:
        lines.append(f"The grey figures come from a wider government line, {B.BY_PART[B.ALIASES.get(part, part)].broad}, "
                     "so they are shown but not ranked.")
    if close:
        lines.append(close)
    return " ".join(lines)


def board_mobjects(part: int, top: float = 2.35, row_h: float = 0.47):
    """(base, steps) for :func:`beat`: the header and the strips' tracks in the base, each group's dots and figures a
    step."""
    col = B.column(part)
    hi = I.ACCENT
    x_label, x0, x1, x_val = -6.5, -3.0, 1.6, 2.0
    base = []
    head = VGroup(tx(f"The Board: {B.name(part)}", 22, I.TEXT, bold=True),
                  tx("each dot is one industry of the series, placed by its rank on the row", 13, I.DIM)
                  ).arrange(DOWN, buff=0.1).move_to([0, top + 0.95, 0])
    ends = VGroup(tx("least", 12, I.DIM).move_to([x0, top + 0.32, 0]), tx("most", 12, I.DIM).move_to([x1, top + 0.32, 0]))
    base += [head, ends]
    steps = []
    i = 0
    for g, keys in GROUPS:
        step = VGroup()
        for k in keys:
            y = top - row_h * i - (0.18 if g == "money" else 0.36 if g == "shape" else 0.0)
            i += 1
            cell = col[k]
            lab = tx(LABEL[k], 15, I.TEXT).move_to([x_label, y, 0], aligned_edge=LEFT)
            track = Line([x0, y, 0], [x1, y, 0], stroke_color=I.EDGE, stroke_width=3)
            base += [lab, track]
            dots = VGroup()
            vals = B.values(k)
            n = len(vals)
            for p in vals:
                if p == B.ALIASES.get(part, part):
                    continue
                q = B.percentile(p, k)
                q = 1 - q if k in FLIP else q
                dots.add(Circle(radius=0.045, stroke_width=0, fill_color=I.FAINT, fill_opacity=1).move_to(
                    [x0 + (x1 - x0) * q, y, 0]))
            pos = _pos(part, k)
            if cell.value is None:
                txt = tx("gap: " + gap_short(cell.gap), 12, I.COST)
                if txt.width > 4.7:
                    txt.scale_to_fit_width(4.7)
                step.add(VGroup(dots, txt.move_to([x_val, y, 0], aligned_edge=LEFT)))
                continue
            shown = cell.text.split(" (")[0] if cell.broad else cell.text
            if k == "roic":
                shown = cell.text.replace(" points over its cost", " pts vs cost")
            if k == "cycle":
                shown = cell.text.split(" (")[0]
            txt = tx(shown, 13, I.DIM if cell.broad else hi, bold=not cell.broad)
            if txt.width > 4.7:
                txt.scale_to_fit_width(4.7)
            txt.move_to([x_val, y, 0], aligned_edge=LEFT)
            if pos is None:
                step.add(VGroup(dots, txt))
                continue
            me = Circle(radius=0.11, stroke_color=I.TEXT, stroke_width=1.5, fill_color=hi, fill_opacity=1).move_to(
                [x0 + (x1 - x0) * pos, y, 0])
            step.add(VGroup(dots, me, txt))
        steps.append(step)
    note = []
    if any(c.broad for c in col.values()):
        note.append(f"grey: a wider BEA line ({B.BY_PART[B.ALIASES.get(part, part)].broad}), not ranked")
    filer = B.BY_PART[B.ALIASES.get(part, part)].filer
    src = source("Census SUSB and Economic Census 2022; BEA value added by industry; Damodaran, January 2026"
                 + (f"; {filer[1]}'s Forms 10-K" if filer else "") + ("; " + note[0] if note else ""), size=12)
    base.append(src)
    return base, steps


def board_beat(scene, part: int, close: str = "", say: str | None = None, intro: str | None = None):
    """Play the Board beat for ``part`` in ``scene`` (any :class:`IndustryScene`)."""
    base, steps = board_mobjects(part)
    beat(scene, say if say is not None else board_say(part, close, intro), base=base, steps=steps)


# ------------------------------------------------------------------------------------------- reading across the Board
ACROSS_LABELS = {26: ("Property", DOWN), 56: ("Renewable power", UP), 13: ("Electricity", UP), 8: ("Oil and gas", DOWN),
                 17: ("Automobiles", DOWN), 38: ("Advertising", RIGHT), 51: ("Health insurance", RIGHT),
                 16: ("Electronics", RIGHT), 31: ("Grocery", DOWN), 22: ("Consumer goods", RIGHT)}


def across_numbers() -> dict:
    """The capital-and-return pattern across every industry with both cells: Spearman's rank correlation, the count,
    and the median return of the most and least capital-hungry thirds."""
    from scipy.stats import spearmanr
    c, r = B.values("capital"), B.values("roic")
    ps = sorted(set(c) & set(r), key=lambda p: c[p])
    rho = float(spearmanr([c[p] for p in ps], [r[p] for p in ps])[0])
    k = len(ps) // 3
    import statistics
    return {"parts": ps, "rho": rho, "n": len(ps),
            "light": statistics.median(r[p] for p in ps[:k]), "heavy": statistics.median(r[p] for p in ps[-k:])}


def across_say(close: str = "") -> str:
    a = across_numbers()
    say = (
        "<bookmark mark='a'/> Read across the whole Board, and one pattern stands out. Each dot is an industry: across, "
        "the capital it ties up for each dollar of a year's sales; up, what it earns on that capital in a typical year. "
        "<bookmark mark='b'/> The industries that need the most capital, property, renewable power, electricity, earn "
        "the least on it, a few per cent. <bookmark mark='c'/> The ones that need little, advertising, the middlemen of "
        f"health insurance, the brands of electronics, earn the most. Split the {a['n']} industries into thirds by the "
        f"capital they need: the lightest third earns a median of about {a['light']:.0f} per cent on its capital, the "
        f"heaviest about {a['heavy']:.0f}. Capital that anyone can buy is competed down to its cost; what earns more is "
        "what a competitor cannot buy, a brand, a network, a licence, a habit.")
    return say + (" " + close if close else "")


def across_mobjects(part: int | None = None):
    import math

    from manim import DashedLine

    from explainer.industry import viz
    a = across_numbers()
    c, r = B.values("capital"), B.values("roic")
    x0 = math.log10(0.08)

    def lx(v):
        return math.log10(v) - x0          # shifted so the axes start at zero, where manim draws the y-axis

    pa = viz.plot_axes([0, lx(8.0)], [0, 55], x_length=9.6, y_length=4.9,
                       xticks=[lx(v) for v in (0.1, 0.3, 1, 3)], yticks=[0, 10, 20, 30, 40, 50],
                       xfmt=lambda v: f"${10 ** (v + x0):.1f}" if 10 ** (v + x0) < 1 else f"${10 ** (v + x0):.0f}",
                       yfmt=lambda v: f"{v:.0f}%", ylabel="return on capital, median year 2015-2025", size=13
                       ).move_to([-0.2, -0.3, 0])
    xl = tx("capital tied up per $1 of a year's sales (log scale)", 13, I.DIM).next_to(pa, DOWN, buff=0.12)
    head = tx("The Board, read across: capital against return", 22, I.TEXT, bold=True).to_edge(UP, buff=0.45)

    def dot(p, col, rad=0.075):
        return Circle(radius=rad, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to(pa.ax.c2p(lx(c[p]), r[p]))

    def label(p, d, col):
        name, side = ACROSS_LABELS[p]
        return tx(name, 12, col).next_to(d, side, buff=0.07)

    heavy = [p for p in a["parts"] if c[p] >= 1.0]
    light = [p for p in a["parts"] if c[p] <= 0.3]
    mid = [p for p in a["parts"] if p not in heavy and p not in light]
    base_dots = VGroup()
    for p in mid:
        d = dot(p, I.FAINT)
        base_dots.add(d)
        if p in ACROSS_LABELS:
            base_dots.add(label(p, d, I.DIM))
    steps = []
    for grp, col in ((heavy, I.COST), (light, I.PROFIT)):
        g = VGroup()
        for p in grp:
            d = dot(p, col)
            g.add(d)
            if p in ACROSS_LABELS:
                g.add(label(p, d, col))
        steps.append(g)
    if part is not None and part in a["parts"]:
        me = Circle(radius=0.12, stroke_color=I.TEXT, stroke_width=2, fill_color=I.ACCENT, fill_opacity=1).move_to(
            pa.ax.c2p(lx(c[part]), r[part]))
        base_dots.add(me, tx(B.name(part), 13, I.ACCENT, bold=True).next_to(me, LEFT, buff=0.08))
    filers = "; ".join(f"{B.name(s.part).lower()}: {s.filer[1]}'s Forms 10-K" for s in B.SPECS if s.filer)
    src = source("the Board: Damodaran's US industries, January 2026 (capital per dollar of sales; return on capital, "
                 f"2015-2025){'; ' + filers if filers else ''}", size=12)
    return [head, pa, xl, base_dots, src], [VGroup(), steps[0], steps[1]]


def across_beat(scene, part: int | None = None, close: str = ""):
    """Play the read-across beat: every industry's capital intensity against its return on capital."""
    base, steps = across_mobjects(part)
    beat(scene, across_say(close), base=base, steps=steps)
