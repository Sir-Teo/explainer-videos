"""The Board in words: the narration a Board beat speaks, written from the Board itself.  No manim, so the lecture
tools (``tools/lecture_text.py``, ``tools/lecture_length.py``) and the course site can read it where manim is not
installed; the picture is ``explainer/industry/board_scene.py``, which imports these.

    board_say(PART)            # the Board beat's narration for one part, bookmarks a, b, c for its three groups of rows
    across_say()               # the read-across beat's narration (Part 64)
"""

from __future__ import annotations

from explainer.industry import board as B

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
