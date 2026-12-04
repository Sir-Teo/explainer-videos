"""Beats and charts for *Industry, Built* scenes (manim).

A film is a run of beats: one narrated paragraph with bookmarks, a base picture put up as the paragraph starts, and one
step revealed at each bookmark.  :func:`beat` plays one, putting dim copies of every step on screen from the first
word so that no part of the narration runs over an empty frame (the series' dead-air rule).  The chart builders return
plain ``VGroup``s with their parts named, so a scene can pass them to :func:`beat` as steps or animate them itself.

    from explainer.industry.beats import beat, line_chart, hbars

    ch = line_chart({"China": (series, RED)}, x=(2015, 2025), y=(0, 120), yfmt=lambda v: f"${v:.0f}bn")
    beat(self, "Say this. <bookmark mark='a'/> Then this.", base=[ch.frame], steps=[ch.lines["China"]])
"""

from __future__ import annotations

import re

import numpy as np
from manim import (DL, DOWN, DR, LEFT, ORIGIN, PI, RIGHT, TAU, UL, UP, UR, Animation, AnimationGroup, Arc, Circle, Create,
                   DashedLine, Dot, FadeIn, Triangle,
                   Flash, GrowFromCenter, GrowFromEdge, LaggedStart, Line, Polygon, Rectangle, RoundedRectangle,
                   ShowPassingFlash, VGroup, VMobject, WHITE, rate_functions)

from explainer.industry import viz
from explainer.industry.draw import tx

GREY_A, GREY_B = "#C9D3E0", "#9AA3B2"
GOOD, BAD = "#7BD88F", "#E8554E"
TRACK = "#151A23"
_NUM = re.compile(r"^\s*([+\-\u2212]?)\s*([$\u20ac\u00a3]?)([+\-\u2212]?)(\d[\d,]*\.?\d*)\s*(%|x|k|m|bn|tn|c|pp|points?)?\s*$")


def parse_num(text: str):
    """A figure as written on screen ('$5,823', '64.4%', '-0.8%', '2.1x', '$16.0bn') as (value, unit, signed), or None
    for anything that is not a single figure."""
    m = _NUM.match(str(text))
    if not m:
        return None
    sign = (m.group(1) or m.group(3) or "").replace("\u2212", "-")
    v = float(m.group(4).replace(",", ""))
    return (-v if sign == "-" else v), (m.group(2) or "") + (m.group(5) or ""), bool(sign)


# ------------------------------------------------------------------------------------------------------------ beats
PANEL, EDGE = "#161B24", "#2A3140"
TEXT_TYPES = ("SingleStringMathTex", "MathTex", "Tex", "Text", "MarkupText")


def is_text(m) -> bool:
    return any(c.__name__ in TEXT_TYPES for c in type(m).__mro__)


def ghost(*mobs, opacity=0.3) -> VGroup:
    """Dim copies of what a beat will show, put up while its first sentence is spoken (fills stay unfilled for lines)."""
    g = VGroup(*[m.copy() for m in mobs])
    for sm in g.get_family():
        if isinstance(sm, VMobject):
            filled = sm.get_fill_opacity() > 0
            stroked = sm.get_stroke_width() > 0 and sm.get_stroke_opacity() > 0
            sm.set_fill(opacity=opacity if filled else 0)
            sm.set_stroke(opacity=opacity if stroked else 0)
        elif hasattr(sm, "set_opacity"):
            sm.set_opacity(opacity)
    return g


def _has_text(m) -> bool:
    return any(is_text(x) for x in m.get_family())


def _special(m) -> bool:
    return (getattr(m, "grow", None) is not None or getattr(m, "is_line", False) or getattr(m, "is_stat", False)
            or getattr(m, "is_marker", False))


def _reveal_one(m, depth: int = 0) -> Animation:
    """One mobject's entrance, by what it is: bars grow from their base, lines are drawn with a glint running along
    them (and the area under them fills), big numbers pop, markers flash, text slides in, lists and table rows cascade,
    drawings assemble from their parts."""
    if isinstance(m, Animation):
        return m
    if getattr(m, "grow", None) is not None:
        return GrowFromEdge(m, m.grow)
    if isinstance(m, VMobject) and getattr(m, "is_line", False):
        anims = [Create(m, rate_func=rate_functions.ease_in_out_sine)]
        glint = m.copy().set_stroke(color=WHITE, width=max(4.0, m.get_stroke_width() + 2), opacity=0.9)
        anims.append(ShowPassingFlash(glint, time_width=0.25, rate_func=rate_functions.ease_in_out_sine))
        if callable(getattr(m, "area", None)):
            a = m.area()
            if a is not None:
                anims.append(FadeIn(a))
        return AnimationGroup(*anims)
    if getattr(m, "is_stat", False):
        num, cap = m[0], m[1]
        rest = [x for x in m.submobjects[2:]]
        return AnimationGroup(*[FadeIn(x) for x in rest], FadeIn(num, scale=0.55, rate_func=rate_functions.ease_out_back),
                              FadeIn(cap, shift=UP * 0.12), lag_ratio=0.2)
    if getattr(m, "is_marker", False):
        d = m[0]
        return AnimationGroup(GrowFromCenter(d), Flash(d, color=d.get_color(), line_length=0.14, num_lines=10,
                                                       flash_radius=0.18, time_width=0.4),
                              *[FadeIn(x, shift=UP * 0.08) for x in m.submobjects[1:]], lag_ratio=0.15)
    if is_text(m):
        return FadeIn(m, shift=RIGHT * 0.22)
    if isinstance(m, Dot):
        return GrowFromCenter(m)
    subs = [x for x in m.submobjects if x.get_family() and (len(x.get_family()) > 1 or len(x.get_points()))]
    if isinstance(m, VGroup) and subs and (depth < 2 or any(_special(x) for x in subs)):
        lag = 0.12 if len(subs) <= 8 else 0.6 / len(subs)
        return LaggedStart(*[_reveal_one(x, depth + 1) for x in subs], lag_ratio=lag)
    if isinstance(m, VMobject) and not m.submobjects and m.get_fill_opacity() < 0.05:
        return Create(m)
    return FadeIn(m, scale=0.92)


def _reveal(step) -> list:
    """Animations that reveal a step (see :func:`_reveal_one`); animations in the step play as given."""
    items = step if isinstance(step, (list, tuple)) else [step]
    return [_reveal_one(it) for it in items]


def _mobs(step) -> list:
    items = step if isinstance(step, (list, tuple)) else [step]
    return [it for it in items if not isinstance(it, Animation)]


def _backdrops(mobs) -> list:
    """Panels, tracks and stripes the builders hang on what they return: ``.backdrop`` is a function that draws one
    from the mobject's geometry as it stands when the beat starts (so a chart or table moved after it was built keeps
    its backdrop underneath it).  Looked for two levels down; a table cell leads to its row's."""
    out, seen = [], set()
    for m in mobs:
        for x in [m] + list(getattr(m, "submobjects", [])) + [y for z in getattr(m, "submobjects", []) for y in
                                                             getattr(z, "submobjects", [])]:
            r = getattr(x, "row_of", None)
            if r is not None and callable(getattr(r, "backdrop", None)):
                x = r
            b = getattr(x, "backdrop", None)
            if callable(b) and id(x) not in seen:
                seen.add(id(x))
                try:
                    mob = b()
                except Exception:
                    mob = None
                if mob is not None:
                    out.append(mob.set_z_index(-1))
    return out


def _lines_of(step) -> list | None:
    """A step as lines of text: a text, a row of texts side by side, or a column of such; None if it is anything else."""
    if isinstance(step, (list, tuple, Animation)):
        return None
    if is_text(step):
        return [step]
    if not isinstance(step, VGroup) or not step.submobjects:
        return [] if isinstance(step, VGroup) else None
    kids = step.submobjects
    if not all(_text_only(k) for k in kids):
        return None
    ys = [k.get_center()[1] for k in kids]
    if max(ys) - min(ys) < 0.12 and step.height < 0.6:
        return [step]
    out = []
    for k in kids:
        sub = _lines_of(k)
        if sub is None:
            return None
        out += sub
    return out


def _list_cards(steps) -> list:
    """When a beat's steps are lines of text stacked in a column (a lesson, a list of findings, a dated list), give each
    line a card: a panel the width of the longest line, with an accent bar in the line's colour and its number.  A
    heading set larger than the lines below it keeps no card."""
    lines = []
    for st in steps:
        ls = _lines_of(st)
        if ls is None:
            return []
        lines += ls
    lines = [m for m in lines if m.height > 0.02 and m.width > 0.02]
    if len(lines) < 3:
        return []
    if any(isinstance(m, VGroup) and (len(m.submobjects) >= 3 or getattr(m, "backdrop", None) is not None) for m in lines):
        return []

    def _fs(m):
        try:
            return float(getattr(m if is_text(m) else m[0], "font_size", 0) or 0)
        except Exception:
            return 0.0
    fs = [_fs(m) for m in lines]
    if len(lines) >= 4 and fs[0] and fs[0] >= max(fs[1:]) + 2:
        lines = lines[1:]
    items = lines
    if any(m.width < 1.5 for m in items) and sum(m.width >= 1.5 for m in items) < len(items) - 1:
        return []
    lefts = [m.get_left()[0] for m in items]
    centers = [m.get_center()[0] for m in items]
    ys = [m.get_center()[1] for m in items]
    if any(b >= a for a, b in zip(ys, ys[1:])):
        return []
    left_aligned = max(lefts) - min(lefts) < 0.15
    centered = max(centers) - min(centers) < 0.15
    if not (left_aligned or centered):
        return []
    gap = min(a - b for a, b in zip(ys, ys[1:]))
    h = min(max(m.height for m in items) + 0.2, gap - 0.07)
    if h < max(m.height for m in items) + 0.04:
        # set too tight for a card each: one panel behind the whole list, a coloured marker by each line
        x0 = min(lefts) - (0.45 if left_aligned else 0.3)
        x1 = max(m.get_right()[0] for m in items) + 0.3
        top = items[0].get_top()[1] + 0.16
        bot = items[-1].get_bottom()[1] - 0.16
        panel = RoundedRectangle(corner_radius=0.08, width=x1 - x0, height=top - bot, fill_color=PANEL, fill_opacity=1,
                                 stroke_color=EDGE, stroke_width=1).move_to([(x0 + x1) / 2, (top + bot) / 2, 0])
        marks = VGroup()
        if left_aligned:
            for m in items:
                col = (m[0] if isinstance(m, VGroup) and m.submobjects else m).get_color()
                marks.add(Rectangle(width=0.06, height=max(0.12, m.height * 0.8), stroke_width=0, fill_color=col,
                                    fill_opacity=0.95).move_to([min(lefts) - 0.22, m.get_center()[1], 0]))
        return [VGroup(panel, marks).set_z_index(-1)]
    w = max(m.width for m in items) + 0.95
    out = []
    for i, m in enumerate(items):
        col = (m[0] if isinstance(m, VGroup) and m.submobjects else m).get_color()
        x = (min(lefts) - 0.62 + w / 2) if left_aligned else centers[0]
        panel = RoundedRectangle(corner_radius=0.06, width=w, height=h, fill_color=PANEL, fill_opacity=1,
                                 stroke_color=EDGE, stroke_width=1).move_to([x, ys[i], 0])
        bar = Rectangle(width=0.07, height=h - 0.06, fill_color=col, fill_opacity=0.95, stroke_width=0)
        bar.move_to(panel.get_left() + RIGHT * 0.1)
        num = tx(f"{i + 1:02d}", min(13, 40 * h), GREY_B, bold=True).move_to(panel.get_left() + RIGHT * 0.36)
        if not left_aligned:
            num.set_opacity(0)
        card = VGroup(panel, bar, num)
        card.set_z_index(-1)
        out.append(card)
    return out


def _text_only(m) -> bool:
    return is_text(m) or (bool(m.submobjects) and all(_text_only(x) for x in m.submobjects))


def _is_share(num: str, cap: str) -> bool:
    p = parse_num(num)
    c = " " + cap.lower()
    return (p is not None and p[1] == "%" and not p[2] and 0 < p[0] <= 100 and any(w in c for w in _SHARE_WORDS)
            and not any(w in c for w in _NOT_SHARE))


def _expand_cards(base, steps, floor: float = -2.95):
    """A beat that is nothing but a row of number tiles gets, in the empty space beneath them, what the numbers can
    honestly show: a share as a hundred squares with that many lit; money in one unit as columns in proportion.
    Anything else is left as it is."""
    mobs = [m for s in steps for m in _mobs(s)]
    cards = [m for m in mobs if getattr(m, "is_stat", False)]
    if not cards or len(cards) != len(mobs) or not all(_text_only(b) for b in base):
        return
    if any(getattr(c, "expanded", False) for c in cards):
        return
    low = min(c[2][0].get_bottom()[1] for c in cards)
    below = [b.get_top()[1] for b in base if not _is_stamp(b) and b.get_top()[1] < low and b.get_top()[1] > floor]
    if below:
        floor = max(below) + 0.2
    room = low - 0.3 - floor
    ps = [parse_num(c.num_text) for c in cards]
    drew = False
    if room < 1.3:
        ps = [None] * len(cards)
    if len(cards) >= 2 and all(p is not None for p in ps) and len({p[1] for p in ps}) == 1 and ps[0][1][:1] in "$\u20ac\u00a3" \
            and ps[0][1] and min(p[0] for p in ps) >= 0 and not any(p[2] for p in ps):
        n0 = len(cards[0][2])
        _columns(cards, [(c.num_text, c.cap_text, c.col) for c in cards], floor)
        drew = len(cards[0][2]) > n0
    else:
        all_pct = all(p is not None and p[1] == "%" and not p[2] and 0 < p[0] <= 100 for p in ps)
        any_share = any(_is_share(c.num_text, c.cap_text) for c in cards)
        for c, p in zip(cards, ps):
            if p is None or not (_is_share(c.num_text, c.cap_text) or (all_pct and any_share)):
                continue
            w = c[2][0].width
            cell = min((w - 0.3) / 10, min(room, 2.6) / 10)
            if cell < 0.09:
                continue
            pg = pictogram(p[0], total=100, cols=10, cell=cell, color=c.col)
            pg.move_to([c[2][0].get_center()[0], low - 0.3 - pg.height / 2, 0])
            lab = tx(f"{p[0]:g} in every 100", 12, GREY_B).next_to(pg, DOWN, buff=0.08)
            c[2].add(VGroup(pg, lab))
            drew = True
    for c in cards:
        c.expanded = True
    if not drew:
        lowest = min([low] + [b.get_bottom()[1] for b in base if not _is_stamp(b)])
        return dict(low=low, room=room, floor=floor, lowest=lowest, room2=lowest - 0.3 - (-2.95))
    return None


# Each part's pictures, for a beat of figures that nothing can chart: drawn under the tiles, rotating through the set.
MOTIFS = {
    18: ("plane", "turbofan", "fighter"), 19: ("excavator", "elevator", "gear"), 20: ("flask", "vial", "tablet"),
    21: ("surgical_robot", "scanner", "pacemaker"), 22: ("soap", "detergent", "cereal_box"),
    23: ("tshirt", "handbag", "sneaker"), 24: ("tower_crane", "skyscraper_frame", "bridge"),
    25: ("house_frame", "house_key", "sale_sign"), 26: ("office_tower", "warehouse", "mall"),
    27: ("ship", "quay_crane", "shoebox"), 28: ("plane", "cabin", "turbofan"), 29: ("locomotive", "semi", "van"),
    30: ("cell_tower", "phone", "satellite_dish"), 31: ("shelf", "cart", "shop"), 32: ("web_page", "parcel", "drive_robot"),
    33: ("pallet", "warehouse", "invoice"), 34: ("restaurant", "burger"), 35: ("hotel", "bed", "cruise_ship"),
    36: ("laptop", "server_rack"), 37: ("data_hall", "rack_row", "gpu_board"), 38: ("search_page", "billboard", "feed_phone"),
    39: ("tv", "film_roll", "newspaper"), 40: ("controller", "console_box"), 41: ("vinyl", "headphones", "book"),
    42: ("chip_package", "neural_net", "gpu_board"), 43: ("bank_building", "certificate"),
    44: ("price_board", "certificate", "hub"), 45: ("umbrella", "storm", "flame"), 46: ("fund_jar", "basket"),
    47: ("briefcase", "rocket", "certificate"), 48: ("pay_card", "terminal", "qr"), 49: ("rating_stamp", "price_board", "hub"),
    50: ("hospital", "ambulance", "stethoscope"), 51: ("pill_bottle", "pharmacy", "member_card"),
    52: ("mortarboard", "schoolhouse", "diploma"), 53: ("briefcase", "scales", "billing_clock"),
    54: ("headset", "passport", "satellite_dish"), 55: ("stadium", "trophy", "scoreboard"),
    56: ("solar_panel", "wind_turbine", "battery_pack"), 57: ("chip_fab", "ship", "flask"),
    58: ("org_chart", "holding_chain"), 59: ("rocket", "satellite"), 60: ("cigarette_pack", "newspaper", "vhs"),
    61: ("blast_furnace", "eaf", "coil"), 62: ("research_report", "spreadsheet", "magnifier"),
    63: ("folder", "slide", "magnifier"), 64: ("casket", "urn", "headstone"),
}


def _part_of(scene):
    for c in type(scene).__mro__:
        m = re.search(r"industry(\d+)", getattr(c, "__module__", "") or "")
        if m:
            return int(m.group(1))
    return None


MOTIF_TEXT_MIN = 0.11   # the height of a line of 12-point text, the films' smallest (sources)


def _motif(scene, say: str, space: dict):
    """A drawing of the part's industry under a row of figures that nothing else can show."""
    from explainer.industry import draw
    names = MOTIFS.get(_part_of(scene))
    if not names:
        return None
    name = names[sum(map(ord, say)) % len(names)]
    try:
        m = getattr(draw, name)()
    except Exception:
        return None
    top = space["low"]
    h = min(space["room"] - 0.25, 1.9)
    if h < 0.9:
        top = space["lowest"]
        h = min(space["room2"] - 0.25, 1.9)
        if h < 0.9:
            return None
    m.scale_to_fit_height(h)
    if m.width > 5.5:
        m.scale_to_fit_width(5.5)
    m.move_to([0, top - 0.3 - m.height / 2, 0])
    words = [sm for sm in m.get_family() if is_text(sm)]
    if words and min(w.height for w in words) < MOTIF_TEXT_MIN:   # shrunk past reading: noise, so the drawing goes wordless
        for w in words:
            w.set_opacity(0)
    return m


def _is_stamp(m) -> bool:
    """Sources, estimate tags and corner labels stay put while the rest of the frame drifts."""
    c = m.get_center()
    return is_text(m) and (abs(c[1]) > 3.45 or (abs(c[1]) > 3.2 and abs(c[0]) > 4.0))


def _hold(scene, dt: float, pending=(), drift: bool = True, state=None):
    """Spend ``dt`` seconds of narration.  An :class:`~explainer.industry.kit.IndustryScene` films these waits as a slow
    push-in of its camera (nothing on the frame moves relative to anything else); with ``drift`` False the wait is a
    still."""
    if dt <= 1 / 60:
        return
    if drift:
        scene.wait(dt)
    else:
        from explainer.voiceover import VoiceoverScene as _V
        _V.wait(scene, dt)


_PROB = re.compile(r"Probability:\s*(\d+(?:\.\d+)?)\s*%")


def _plain(m) -> str:
    return re.sub(r"\\[a-zA-Z]+|[{}\\]", "", getattr(m, "tex_string", "") or "").strip()


def _texts_in(st, parent=None):
    """(text, the group that holds it) for every text in a step (a mobject or a list of them)."""
    if isinstance(st, (list, tuple)):
        for x in st:
            yield from _texts_in(x, parent)
    elif is_text(st):
        yield st, parent
    elif isinstance(st, VGroup):
        for x in st.submobjects:
            yield from _texts_in(x, st)


def _chip(sign: int, color) -> VGroup:
    c = Circle(radius=0.1, stroke_width=0, fill_color=color, fill_opacity=1)
    bar = Line(LEFT * 0.055, RIGHT * 0.055, stroke_color="#0E1117", stroke_width=2.5)
    return VGroup(c, bar, bar.copy().rotate(PI / 2)) if sign > 0 else VGroup(c, bar)


def column_cards(cols) -> list:
    """Side-by-side columns of names, each a bold title over its list (the map of an industry by role): a panel behind
    each column with an accent strip in the title's colour, and a dot in that colour by every name.  Returns [] unless
    there are two or more such columns with their tops level."""
    def _fs(m):
        try:
            return float(getattr(m, "font_size", 0) or 0)
        except Exception:
            return 0.0
    cs = [c for c in cols if isinstance(c, VGroup) and len(c.submobjects) >= 2 and all(is_text(k) for k in c.submobjects)]
    if len(cs) < 2 or len(cs) != len([c for c in cols if not isinstance(c, Animation)]):
        return []
    if max(c.get_top()[1] for c in cs) - min(c.get_top()[1] for c in cs) > 0.3:
        return []
    for c in cs:
        fs = [_fs(k) for k in c.submobjects]
        if not fs[0] or fs[0] < max(fs[1:]) + 1:
            return []
        ys = [k.get_center()[1] for k in c.submobjects]
        if any(b >= a for a, b in zip(ys, ys[1:])):
            return []
    cs = sorted(cs, key=lambda c: c.get_left()[0])
    pad = 0.44   # room for the dots on the left and a margin on the right
    if any(b.get_left()[0] - a.get_right()[0] < pad + 0.1 for a, b in zip(cs, cs[1:])):
        # set too tight for a card each: spread the columns evenly across the frame first
        widths = [c.width for c in cs]
        spare = 13.3 - sum(widths) - pad * len(cs)
        if spare < 0.08 * (len(cs) - 1):
            return []
        gap = min(spare / (len(cs) - 1), 0.6)
        x = -(sum(widths) + pad * len(cs) + gap * (len(cs) - 1)) / 2
        for c, w in zip(cs, widths):
            c.shift(RIGHT * (x + 0.3 - c.get_left()[0]))
            x += w + pad + gap
    top = max(c.get_top()[1] for c in cs) + 0.2
    bot = min(c.get_bottom()[1] for c in cs) - 0.2
    out = []
    for i, c in enumerate(cs):
        room = 0.3
        x0 = c.get_left()[0] - room
        x1 = c.get_right()[0] + 0.14
        if i + 1 < len(cs):
            x1 = min(x1, cs[i + 1].get_left()[0] - room - 0.08)
        if x1 - x0 < c.width * 0.9:
            return []
        col = c.submobjects[0].get_color()
        panel = RoundedRectangle(corner_radius=0.08, width=x1 - x0, height=top - bot, fill_color=PANEL, fill_opacity=1,
                                 stroke_color=EDGE, stroke_width=1).move_to([(x0 + x1) / 2, (top + bot) / 2, 0])
        strip = Rectangle(width=x1 - x0 - 0.16, height=0.06, stroke_width=0, fill_color=col, fill_opacity=1)
        strip.move_to([(x0 + x1) / 2, top - 0.08, 0])
        dots = VGroup(*[Dot(k.get_left() + LEFT * 0.14, radius=0.035, color=col).set_opacity(0.85) for k in c.submobjects[1:]])
        out.append(VGroup(panel, strip, dots).set_z_index(-1))
    return out


def _call_dress(steps) -> tuple[list, list]:
    """A call is a beat with a line 'Probability: N%'.  When the claim and its reasons are text alone, the odds are
    drawn as a bar beside that line, each 'for:' and 'against:' reason gets a + or - chip, and the claim sits on a panel
    with an accent in its colour.  Returns the steps (bar and chips joined to theirs) and the panels for the base."""
    steps = list(steps)
    hit = None
    for k, st in enumerate(steps):
        for m, par in _texts_in(st):
            mt = _PROB.search(_plain(m))
            if mt:
                hit = (k, m, par, float(mt.group(1)) / 100)
                break
        if hit:
            break
    if hit is None:
        return steps, []
    k, m, par, p = hit
    if any(not _text_only(x) for x in _mobs(steps[k])):
        return steps, []          # the claim already has a picture of its own
    col = m.get_color()
    W = 2.6
    yes = Rectangle(width=max(W * p, 0.03), height=0.17, stroke_width=0, fill_color=col, fill_opacity=1)
    no = Rectangle(width=max(W * (1 - p), 0.03), height=0.17, stroke_width=0, fill_color=GREY_B, fill_opacity=0.3)
    yes.grow = LEFT
    bar = VGroup(yes, no).arrange(RIGHT, buff=0).next_to(m, RIGHT, buff=0.35)
    extras = []
    if bar.get_right()[0] < 6.9:
        steps[k] = list(steps[k]) + [bar] if isinstance(steps[k], (list, tuple)) else [steps[k], bar]
    if par is not None and _text_only(par):
        box = par
        pad = 0.22
        panel = RoundedRectangle(corner_radius=0.1, width=max(box.width, bar.get_right()[0] - box.get_left()[0]) + 2 * pad,
                                 height=box.height + 2 * pad, fill_color=PANEL, fill_opacity=1, stroke_color=EDGE,
                                 stroke_width=1)
        panel.move_to(box).align_to(box.get_left() + LEFT * pad, LEFT)
        accent = Rectangle(width=0.07, height=panel.height - 0.16, stroke_width=0, fill_color=col,
                           fill_opacity=1).next_to(panel.get_left(), RIGHT, buff=0.06)
        g = VGroup(panel, accent).set_z_index(-1)
        extras.append(g)
    for j, st in enumerate(steps):
        chips = []
        for t, _ in _texts_in(st):
            low = _plain(t).lower()
            sign = 1 if low.startswith("for:") or low.startswith("for ") else -1 if low.startswith("against") else 0
            if sign:
                chips.append(_chip(sign, GOOD if sign > 0 else BAD).next_to(t, LEFT, buff=0.14))
        if chips and all(c.get_left()[0] > -7.0 for c in chips):
            steps[j] = (list(st) if isinstance(st, (list, tuple)) else [st]) + chips
    return steps, extras


def _band(mobs, lo: float = -3.0, hi: float = 2.75):
    """The tallest empty band across the frame between what a beat shows (sources and tags left out), as the space
    dict :func:`_motif` takes, or None when no band is tall enough for a drawing."""
    spans = []
    for m in mobs:
        for x in ([m] if is_text(m) else m.get_family()):
            if is_text(x) and _is_stamp(x):
                continue
            if is_text(x) or (isinstance(x, VMobject) and len(x.get_points()) and not x.submobjects):
                spans.append((x.get_bottom()[1], x.get_top()[1]))
                if is_text(x):
                    continue
    if not spans:
        return None
    spans.sort()
    edges, top_ = [], lo
    for b, t in spans:
        if b > top_:
            edges.append((top_, b))
        top_ = max(top_, t)
    if hi > top_:
        edges.append((top_, hi))
    if not edges:
        return None
    # the tallest band, preferring one below what is shown (a drawing under a list reads as its ground)
    b, t = max(edges, key=lambda e: e[1] - e[0] + (0.4 if (e[0] + e[1]) / 2 < 0 else 0.0))
    room = t - b - 0.6
    if room < 1.0:
        return None
    return dict(low=t - 0.05, room=room, floor=b, lowest=t - 0.05, room2=room)


def beat(scene, say: str, base=(), steps=(), ghost_opacity: float = 0.3, run_time: float = 1.2, clear: bool = True,
         after=None, drift: bool = True):
    """Play one narrated beat: ``base`` slides in at once, with dim copies of every step; step k is revealed at bookmark
    k ('a', 'b', ...) of ``say``, each by its own kind of entrance (:func:`_reveal_one`), and the frame drifts in slowly
    between bookmarks.  ``after(vo)`` may play more inside the voiceover.  The frame slides away at the end unless
    ``clear`` is False.  The dim copies are kept as ``scene.beat_ghost``, so an ``after`` that moves the steps can fade
    them out.  Steps that are lists of text lines get cards (:func:`_list_cards`); builders' panels, tracks and stripes
    (``.backdrop``) come up with the base."""
    marks = "abcdefghijklmnop"
    base = [b for b in (base if isinstance(base, (list, tuple)) else [base]) if b is not None]
    steps, called = _call_dress(steps)
    space = _expand_cards(base, steps) if after is None else None
    listed = _list_cards(list(steps))
    if (called or listed) and not space and after is None:
        # a call, or a list set as cards (a chapter's lesson, its findings): the part's drawing in the empty band
        space = _band(base + [m for s_ in steps for m in _mobs(s_)])
    if space:
        mot = _motif(scene, say, space)
        if mot is not None:
            base = base + [mot]
    pending = [m for s in steps for m in _mobs(s)]
    extras = _backdrops(base + pending) + listed + called + column_cards(list(steps))
    state = {}
    with scene.voiceover(say) as vo:
        first = [FadeIn(b, shift=LEFT * 0.35) for b in extras + base]
        scene.beat_ghost = None
        if pending:
            scene.beat_ghost = ghost(*pending, opacity=ghost_opacity)
            first.append(FadeIn(scene.beat_ghost, shift=LEFT * 0.35))
        if first:
            scene.play(LaggedStart(*first, lag_ratio=0.12 if len(first) < 6 else 0.6 / len(first)), run_time=1.0)
        for i, (mk, step) in enumerate(zip(marks, steps)):
            if f"mark='{mk}'" in say:
                _hold(scene, vo.mark_time(mk) - vo.elapsed(), pending, drift, state)
            anims = _reveal(step)
            if anims:
                scene.play(*anims, run_time=run_time)
                for m in _mobs(step):
                    fam = set(m.get_family()[1:])
                    if fam:
                        scene.mobjects = [x for x in scene.mobjects if x not in fam]
                        if m not in scene.mobjects:
                            scene.add(m)
        if after is not None:
            after(vo)
        else:
            _hold(scene, vo.duration - vo.elapsed() - 0.05, pending, drift, state)
    if clear:
        scene.clear_scene(shift=LEFT * 0.6, run_time=0.7)


# ----------------------------------------------------------------------------------------------------------- charts
def poly(ax, pts, color, width: float = 3.0) -> VMobject:
    m = VMobject(stroke_color=color, stroke_width=width).set_points_as_corners([ax.c2p(x, y) for x, y in pts])
    m.is_line = True
    return m


def _area_fn(ln, ax, floor, col, opacity):
    """The area under a line down to ``floor`` (data units), drawn from where the line and the axes are now."""
    def make():
        pts = ln.get_anchors()
        if len(pts) < 2:
            return None
        fy = ax.c2p(ax.x_range[0], floor)[1]
        return Polygon(*pts, [pts[-1][0], fy, 0], [pts[0][0], fy, 0], stroke_width=0, fill_color=col,
                       fill_opacity=opacity).set_z_index(-1)
    return make


def line_chart(series: dict, x, y, xticks=None, yticks=None, xfmt=None, yfmt=None, ylabel: str = "", xlabel: str = "",
               width: float = 9.6, height: float = 4.4, center=(-0.6, -0.5), label_end: bool = True, size: float = 13,
               nudge: dict | None = None, lw: float = 3.0, fmt_end=None) -> VGroup:
    """Lines over a shared x axis.  ``series``: {name: (dict x -> value, colour)}.  Returns VGroup with ``.frame`` (axes and
    labels), ``.ax``, ``.lines`` {name: line} and ``.labels`` {name: end label}."""
    xticks = xticks or [x[0], x[1]]
    yticks = yticks or [y[0], y[1]]
    pa = viz.plot_axes([x[0], x[1]], [y[0], y[1]], x_length=width, y_length=height, xticks=xticks, yticks=yticks,
                       xfmt=xfmt or (lambda v: f"{int(v)}"), yfmt=yfmt, ylabel=ylabel, size=size)
    if xlabel:
        pa[1].add(tx(xlabel, size, GREY_B).next_to(pa.ax.c2p((x[0] + x[1]) / 2, y[0]), DOWN, buff=0.55))
    pa.move_to([center[0], center[1], 0])
    g = VGroup(pa)
    g.frame, g.ax, g.lines, g.labels = pa, pa.ax, {}, {}
    nudge = nudge or {}
    for name, (data, col) in series.items():
        pts = sorted((k, v) for k, v in data.items() if v is not None and x[0] <= k <= x[1])
        if len(pts) < 2:
            continue
        ln = poly(pa.ax, pts, col, lw)
        if len(series) == 1 or (len(series) == 2 and y[0] <= 0 <= y[1]):
            ln.area = _area_fn(ln, pa.ax, max(y[0], 0) if y[0] <= 0 <= y[1] else y[0], col, 0.08 if len(series) == 1 else 0.06)
        g.lines[name] = ln
        g.add(ln)
        if label_end:
            xe, ye = pts[-1]
            txt = name if fmt_end is None else f"{name} {fmt_end(ye)}"
            lab = tx(txt, size + 1, col, bold=True).next_to(pa.ax.c2p(xe, ye), RIGHT, buff=0.12).shift(UP * nudge.get(name, 0.0))
            g.labels[name] = lab
            g.add(lab)
    return g


def _track_h(b, L0, length, positive):
    """A row's track: the full scale of an :func:`hbars` chart behind its bar, from the bar's current geometry."""
    def make():
        k = b.width / L0 if L0 else 1.0
        w = length * k
        start = b.get_left()[0] if positive else b.get_right()[0]
        cx = start + w / 2 if positive else start - w / 2
        return Rectangle(width=w, height=b.height, stroke_width=0, fill_color=TRACK, fill_opacity=1).move_to(
            [cx, b.get_center()[1], 0])
    return make


def _track_v(b, w0, height):
    def make():
        k = b.width / w0 if w0 else 1.0
        h = height * k
        return Rectangle(width=b.width, height=h, stroke_width=0, fill_color=TRACK, fill_opacity=1).move_to(
            [b.get_center()[0], b.get_bottom()[1] + h / 2, 0])
    return make


def hbars(items, max_value: float | None = None, x0: float = 0.0, top: float = 2.2, row: float = 0.52,
          length: float = 6.0, size: float = 16, bar_h: float = 0.34, name_gap: float = 0.15) -> VGroup:
    """Horizontal bars, one row per (name, value, colour, value_text).  Negative values grow left from ``x0``; the
    name sits left of the axis for positive values and right of it for negative ones.  Each row is VGroup(name, bar,
    value) and its bar carries ``.grow`` for :func:`beat`."""
    max_value = max_value or max(abs(v) for _, v, _, _ in items) or 1.0
    rows = VGroup()
    for i, (name, v, col, vt) in enumerate(items):
        yy = top - row * i
        L = np.sign(v) * max(abs(v) * length / max_value, 0.04)
        b = Rectangle(width=abs(L), height=bar_h, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([x0 + L / 2, yy, 0])
        b.grow = LEFT if v >= 0 else RIGHT
        nm = tx(name, size, WHITE)
        if v >= 0:
            nm.move_to([x0 - name_gap, yy, 0], aligned_edge=RIGHT)
        else:
            nm.move_to([x0 + name_gap, yy, 0], aligned_edge=LEFT)
        val = tx(vt, size - 1, col, bold=True).next_to(b, RIGHT if v >= 0 else LEFT, buff=0.1)
        r = VGroup(nm, b, val)
        r.backdrop = _track_h(b, abs(L), length, v >= 0)
        rows.add(r)
    rows.axis = Line([x0, top + row * 0.6, 0], [x0, top - row * (len(items) - 0.4), 0], stroke_color=GREY_B, stroke_width=2)
    return rows


def vbars(items, base_y: float = -2.4, height: float = 4.2, width: float = 0.9, gap: float = 0.45, x0: float | None = None,
          max_value: float | None = None, size: float = 15) -> VGroup:
    """Vertical bars, one per (label, value, colour, value_text), left to right, growing up from ``base_y``."""
    max_value = max_value or max(v for _, v, _, _ in items) or 1.0
    n = len(items)
    x0 = -(n * width + (n - 1) * gap) / 2 + width / 2 if x0 is None else x0
    out = VGroup()
    for i, (lab, v, col, vt) in enumerate(items):
        h = max(height * v / max_value, 0.03)
        x = x0 + i * (width + gap)
        b = Rectangle(width=width, height=h, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([x, base_y + h / 2, 0])
        b.grow = DOWN
        c = VGroup(b, tx(vt, size, col, bold=True).next_to(b, UP, buff=0.08),
                   tx(lab, size - 1, GREY_A).next_to([x, base_y, 0], DOWN, buff=0.12))
        c.backdrop = _track_v(b, width, height)
        out.add(c)
    return out


def dumbbell(items, x, center=(1.0, -0.4), width: float = 8.6, height: float = 5.0, xticks=None, xfmt=None,
             size: float = 15) -> VGroup:
    """Rows of (name, before, after): a grey dot for before, an arrow to a coloured dot for after."""
    from manim import Arrow
    n = len(items)
    pa = viz.plot_axes([x[0], x[1]], [0, n], x_length=width, y_length=height, xticks=xticks or [x[0], x[1]],
                       xfmt=xfmt, grid=False, size=13).move_to([center[0], center[1], 0])
    rows = VGroup()
    for i, (name, a, b) in enumerate(items):
        yy = n - 0.5 - i
        col = GOOD if b >= a else BAD
        d0 = Dot(pa.ax.c2p(a, yy), radius=0.07, color=GREY_B)
        d1 = Dot(pa.ax.c2p(b, yy), radius=0.09, color=col)
        arr = Arrow(pa.ax.c2p(a, yy), pa.ax.c2p(b, yy), buff=0.08, stroke_width=3, color=col,
                    max_tip_length_to_length_ratio=0.35, tip_length=0.13)
        nm = tx(name, size, WHITE, bold=True).next_to(pa.ax.c2p(x[0], yy), LEFT, buff=0.2)
        rows.add(VGroup(nm, d0, arr, d1))
    g = VGroup(pa, rows)
    g.frame, g.rows, g.ax = pa, rows, pa.ax
    return g


def stat_cards(items, y: float = 0.4, size: float = 40, span: float = 12.0, columns: bool = False,
               floor: float = -2.75) -> VGroup:
    """A row of big numbers with captions, (number_text, caption, colour), each on a tile with an accent bar in its
    colour.  Each card is VGroup(number, caption, tile); the number pops when :func:`beat` reveals it.

    ``columns=True``, for figures of one kind and unit (three companies' revenue, a price then and now): under each tile
    a column in proportion to its figure rises from a shared floor at ``floor``, so the row reads as a column chart
    with the tiles as its heads.  Figures that cannot be read, or that differ in unit, leave the columns out."""
    n = len(items)
    out = VGroup()
    cards = []
    for i, (num, cap, col) in enumerate(items):
        x = -span / 2 + span * (i + 0.5) / n
        card = VGroup(tx(num, size, col, bold=True), tx(cap, 15, GREY_A)).arrange(DOWN, buff=0.12).move_to([x, y, 0])
        if card.width > span / n - 0.45:
            card.scale_to_fit_width(span / n - 0.45)
        cards.append((card, col, x, num, cap))
    hh = max(c[0].height for c in cards) + 0.42
    for card, col, x, num, cap in cards:
        w = min(span / n - 0.16, max(card.width + 0.6, 2.2))
        glyph = _stat_glyph(num, cap, col, card[0].height)
        if glyph is not None:
            gw = glyph.width + 0.15
            if card[0].width + gw > w - 0.35:
                glyph = None
            else:
                card[0].shift(RIGHT * gw / 2)
                glyph.next_to(card[0], LEFT, buff=0.15).set_y(card[0].get_center()[1])
        tile = RoundedRectangle(corner_radius=0.1, width=w, height=hh, fill_color=PANEL, fill_opacity=1,
                                stroke_color=EDGE, stroke_width=1).move_to([x, card.get_center()[1], 0])
        bar = Rectangle(width=w - 0.2, height=0.05, fill_color=col, fill_opacity=0.95, stroke_width=0)
        bar.move_to(tile.get_top() + DOWN * 0.09)
        tg = VGroup(tile, bar, *([glyph] if glyph is not None else [])).set_z_index(-1)
        card.add(tg)
        card.is_stat = True
        card.num_text, card.cap_text, card.col = num, cap, col
        out.add(card)
    if columns:
        _columns(out, items, floor)
    return out


def _columns(cards, items, floor):
    ps = [parse_num(num) for num, _, _ in items]
    if any(p is None for p in ps) or len({p[1] for p in ps}) != 1 or min(p[0] for p in ps) < 0:
        return
    top_y = min(c[2][0].get_bottom()[1] for c in cards) - 0.25
    room = top_y - floor
    if room < 0.9:
        return
    vmax = max(p[0] for p in ps) or 1.0
    for c, p, (_, _, col) in zip(cards, ps, items):
        h = max(room * p[0] / vmax, 0.04)
        w = min(c[2][0].width * 0.55, 1.6)
        colm = Rectangle(width=w, height=h, stroke_width=0, fill_color=col, fill_opacity=0.85)
        colm.move_to([c[2][0].get_center()[0], floor + h / 2, 0])
        trk = Rectangle(width=w, height=room, stroke_width=0, fill_color=TRACK, fill_opacity=1)
        trk.move_to([c[2][0].get_center()[0], floor + room / 2, 0])
        g = VGroup(trk, colm).set_z_index(-1)
        c[2].add(g)


_SHARE_WORDS = ("share", " of ", "rate", "of all", "per cent of")
_NOT_SHARE = ("return", "growth", "a year", "interest", "yield", "irr", "inflation", "per year", "cagr", "change")


def _stat_glyph(num: str, cap: str, col, h: float):
    """A small picture of what a figure means: an arrow for a change (a signed figure), a donut for a share."""
    p = parse_num(num)
    if p is None:
        return None
    v, unit, signed = p
    c = " " + cap.lower()
    if signed and v != 0:
        tri = Triangle(fill_color=GOOD if v > 0 else BAD, fill_opacity=1, stroke_width=0).scale(0.13 * max(h, 0.3) / 0.45)
        if v < 0:
            tri.rotate(PI)
        return tri
    if unit == "%" and 0 < v <= 100 and any(w in c for w in _SHARE_WORDS) and not any(w in c for w in _NOT_SHARE):
        r = max(0.16, min(0.3, 0.55 * h))
        ring = Circle(radius=r, stroke_color=EDGE, stroke_width=5)
        arc = Arc(radius=r, start_angle=PI / 2, angle=-TAU * v / 100, stroke_color=col, stroke_width=5)
        return VGroup(ring, arc)
    return None


def quote(lines, who: str, size: float = 16, width: float = 12.0) -> VGroup:
    """A quotation, its lines and its attribution, left-aligned."""
    g = VGroup(*[tx(l, size, WHITE) for l in lines], tx(who, size - 3, GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
    if g.width > width:
        g.scale_to_fit_width(width)
    g.backdrop = lambda: _quote_bar(g)
    return g


def _quote_bar(g) -> VGroup:
    """A quotation's mark: a faint panel with an accent bar down its left side."""
    panel = RoundedRectangle(corner_radius=0.08, width=g.width + 0.5, height=g.height + 0.3, fill_color=PANEL,
                             fill_opacity=1, stroke_width=0).move_to(g).shift(LEFT * 0.08)
    bar = Rectangle(width=0.06, height=g.height + 0.2, fill_color="#F6C453", fill_opacity=1, stroke_width=0)
    bar.next_to(g, LEFT, buff=0.18)
    return VGroup(panel, bar)


def bullets(lines, size: float = 17, color=WHITE, head: str = "", head_color: str = "#F6C453") -> VGroup:
    g = VGroup()
    if head:
        g.add(tx(head, size + 2, head_color, bold=True))
    for l in lines:
        g.add(tx(l, size, color))
    return g.arrange(DOWN, aligned_edge=LEFT, buff=0.1)


def table(rows, col_x, top: float = 2.0, row_h: float = 0.55, size: float = 16, colors=None, bold_first: bool = True) -> VGroup:
    """A table: ``rows`` is a list of lists of strings; ``col_x`` the x of each column's left edge.  Returns VGroup of
    row VGroups (the first is the header)."""
    out = VGroup()
    for i, r in enumerate(rows):
        g = VGroup()
        for j, (cell, x) in enumerate(zip(r, col_x)):
            col = (colors[i][j] if colors and colors[i] and colors[i][j] else (GREY_A if i == 0 else WHITE))
            t = tx(str(cell), size, col, bold=(i == 0 and bold_first))
            t.row_of = g  # a beat that reveals a table column by column still finds each row's stripe and bars
            g.add(t.move_to([x, top - row_h * i, 0], aligned_edge=LEFT))
        out.add(g)
    if len(out) >= 3:
        for i, r in enumerate(out):
            if i == 0 or i % 2 == 1:
                r.backdrop = _stripe(out, i)
        _data_bars(out, rows, col_x)
    return out


def _data_bars(t, rows, col_x):
    """In-cell bars for a table's numeric columns: each body cell of a column whose cells are all figures in one unit
    (years excepted, negatives excepted) gets a faint bar in proportion to the column's largest value."""
    body = rows[1:]
    if len(body) < 2:
        return
    for j in range(len(col_x)):
        cells = [r[j] if j < len(r) else None for r in body]
        ps = [parse_num(c) if c is not None else None for c in cells]
        if any(p is None for p in ps):
            continue
        vals = [p[0] for p in ps]
        units = {p[1] for p in ps}
        if len(units) != 1 or any(p[2] for p in ps) or min(vals) < 0 or max(vals) <= 0:
            continue
        if all(float(v).is_integer() and 1800 <= v <= 2100 for v in vals):
            continue
        nxt = col_x[j + 1] if j + 1 < len(col_x) else None
        widest = max(t[i + 1][j].width for i in range(len(vals)) if j < len(t[i + 1]))
        width = widest + 0.3 if nxt is None else min(widest + 0.3, nxt - col_x[j] - 0.15)
        width = max(0.5, min(width, 2.2))
        top = max(vals)
        for i, v in enumerate(vals):
            row = t[i + 1]
            if j >= len(row):
                continue
            cell = row[j]
            prev = getattr(row, "backdrop", None)
            row.backdrop = _with_bar(prev, cell, width * v / top)


def _with_bar(prev, cell, w):
    def make():
        bar = Rectangle(width=max(w, 0.02), height=cell.height + 0.12, stroke_width=0, fill_color=cell.get_color(),
                        fill_opacity=0.16).move_to(cell.get_left() + RIGHT * (max(w, 0.02) / 2 - 0.06))
        p = prev() if callable(prev) else None
        return VGroup(*([p] if p is not None else []), bar)
    return make


def _stripe(t, i):
    """Row ``i`` of a :func:`table`: a rule under the header, a faint stripe behind every other row."""
    def make():
        rows = [r for r in t if len(r)]
        x0 = min(r.get_left()[0] for r in rows) - 0.18
        x1 = max(r.get_right()[0] for r in rows) + 0.18
        ys = [r.get_center()[1] for r in rows]
        step = min(abs(a - b) for a, b in zip(ys, ys[1:])) if len(ys) > 1 else 0.5
        yy = t[i].get_center()[1]
        if i == 0:
            return Line([x0, yy - step / 2 + 0.02, 0], [x1, yy - step / 2 + 0.02, 0], stroke_color="#F6C453",
                        stroke_width=1.6, stroke_opacity=0.7)
        return Rectangle(width=x1 - x0, height=step * 0.92, fill_color=PANEL, fill_opacity=1, stroke_width=0).move_to(
            [(x0 + x1) / 2, yy, 0])
    return make


def head(text: str, size: float = 22):
    from manim import UP as _UP
    t = tx(text, size, WHITE, bold=True).to_edge(_UP, buff=0.3)
    t.backdrop = lambda: Line(LEFT * 0.3, RIGHT * 0.3, stroke_color="#F6C453", stroke_width=3).next_to(t, DOWN, buff=0.17)
    return t


def marker(ax, x, y, text: str, color, side=UP, size: float = 14, radius: float = 0.08) -> VGroup:
    """A dot on a chart with a label beside it."""
    d = Dot(ax.c2p(x, y), radius=radius, color=color)
    g = VGroup(d, tx(text, size, color, bold=True).next_to(d, side, buff=0.1))
    g.is_marker = True
    return g


def hline(ax, y, x0, x1, color=GREY_B, text: str = "", size: float = 13) -> VGroup:
    ln = DashedLine(ax.c2p(x0, y), ax.c2p(x1, y), stroke_color=color, stroke_width=1.5, dash_length=0.08)
    g = VGroup(ln)
    if text:
        g.add(tx(text, size, color).next_to(ax.c2p(x0, y), UR, buff=0.06))
    return g


def callout(ax, x, y, text: str, color, at, size: float = 14, radius: float = 0.08) -> VGroup:
    """A dot on a chart with its label placed at ``at`` (data coordinates) and a thin leader line between them, for a
    point whose neighbourhood is too crowded for a label beside it."""
    d = Dot(ax.c2p(x, y), radius=radius, color=color)
    lab = tx(text, size, color, bold=True).move_to(ax.c2p(*at))
    end = lab.get_bottom() if at[1] > y else lab.get_top()
    ln = Line(end, d.get_center(), stroke_color=color, stroke_width=1.5, buff=0.08)
    g = VGroup(d, ln, lab)
    g.is_marker = True
    return g


# ------------------------------------------------------------------------------------------------- compact graphics
def pictogram(filled: float, total: int = 100, cols: int = 20, cell: float = 0.2, color=GOOD, empty=EDGE,
              icon=None) -> VGroup:
    """``filled`` of ``total`` as a grid of small squares (or icons from ``icon(size)``), filled first in ``color``:
    a share you can count.  The filled cells are VGroup ``.on`` and are revealed one after another by :func:`beat`."""
    rows = int(np.ceil(total / cols))
    g, on, off = VGroup(), VGroup(), VGroup()
    k = 0
    for r in range(rows):
        for c in range(cols):
            if k >= total:
                break
            lit = k < round(filled)
            if icon is not None:
                m = icon(cell * 0.92).set_color(color if lit else empty)
            else:
                m = RoundedRectangle(corner_radius=cell * 0.15, width=cell * 0.82, height=cell * 0.82, stroke_width=0,
                                     fill_color=color if lit else empty, fill_opacity=1)
            m.move_to([c * cell, -r * cell, 0])
            (on if lit else off).add(m)
            k += 1
    g.add(off, on)
    g.on, g.off = on, off
    return g.center()


def sparkline(values: dict, color=GOOD, w: float = 2.2, h: float = 0.6, label: str = "", size: float = 13,
              fmt=None) -> VGroup:
    """A small line of ``values`` ({x: y}) with its last value written at the end, on a tile: a trend in a corner."""
    xs = sorted(values)
    ys = [values[x] for x in xs]
    lo, hi = min(ys), max(ys)
    span = (hi - lo) or 1.0
    pts = [[(x - xs[0]) / ((xs[-1] - xs[0]) or 1) * w - w / 2, (y - lo) / span * h - h / 2, 0] for x, y in zip(xs, ys)]
    ln = VMobject(stroke_color=color, stroke_width=2.5).set_points_as_corners(pts)
    ln.is_line = True
    end = Dot(pts[-1], radius=0.05, color=color)
    fmt = fmt or (lambda v: f"{v:,.0f}")
    lab = VGroup(tx(fmt(ys[-1]), size + 2, color, bold=True))
    if label:
        lab.add(tx(label, size - 1, GREY_A))
    lab.arrange(DOWN, aligned_edge=LEFT, buff=0.04).next_to(VGroup(ln, end), RIGHT, buff=0.18)
    body = VGroup(ln, end, lab)
    tile = RoundedRectangle(corner_radius=0.08, width=body.width + 0.4, height=max(body.height, h) + 0.36,
                            fill_color=PANEL, fill_opacity=1, stroke_color=EDGE, stroke_width=1).move_to(body)
    tile.set_z_index(-1)
    return VGroup(tile, body)


def timeline(events, width: float = 12.0, size: float = 14, y: float = 0.0, colors=None) -> VGroup:
    """Dated events on a horizontal line, spaced by date: ``events`` is [(year, label)] (year may be fractional).
    Labels alternate above and below the line.  Each event is VGroup(dot, year, label) and is revealed in turn."""
    ys = [e[0] for e in events]
    lo, hi = min(ys), max(ys)
    span = (hi - lo) or 1.0
    line = Line([-width / 2, y, 0], [width / 2, y, 0], stroke_color=GREY_B, stroke_width=2)
    g = VGroup()
    for i, (yr, label) in enumerate(events):
        col = colors[i] if colors else "#F6C453"
        x = -width / 2 + 0.3 + (yr - lo) / span * (width - 0.6)
        d = Dot([x, y, 0], radius=0.08, color=col)
        up = i % 2 == 0
        yl = tx(f"{yr:.0f}" if float(yr).is_integer() else str(yr), size + 1, col, bold=True)
        lab = tx(label, size, WHITE)
        if lab.width > 3.0:
            lab.scale_to_fit_width(3.0)
        stack = VGroup(yl, lab).arrange(DOWN, buff=0.06)
        stack.next_to(d, UP if up else DOWN, buff=0.22)
        tick = Line([x, y, 0], [x, y + (0.18 if up else -0.18), 0], stroke_color=col, stroke_width=1.5)
        e = VGroup(d, tick, stack)
        e.is_marker = True
        g.add(e)
    out = VGroup(line, g)
    out.line, out.events = line, g
    return out


def flow(labels, colors=None, width: float = 12.4, h: float = 0.8, size: float = 15, y: float = 0.0) -> VGroup:
    """Boxes joined by arrows, left to right: a process.  Each step is VGroup(box, label, arrow-in)."""
    from manim import Arrow
    n = len(labels)
    gap = 0.45
    bw = (width - gap * (n - 1)) / n
    g = VGroup()
    for i, lab in enumerate(labels):
        col = colors[i] if colors else GREY_A
        x = -width / 2 + bw / 2 + i * (bw + gap)
        box = RoundedRectangle(corner_radius=0.08, width=bw, height=h, fill_color=PANEL, fill_opacity=1,
                               stroke_color=col, stroke_width=2).move_to([x, y, 0])
        t = tx(lab, size, col, bold=True)
        if t.width > bw - 0.2:
            t.scale_to_fit_width(bw - 0.2)
        t.move_to(box)
        parts = [box, t]
        if i:
            parts.append(Arrow([x - bw / 2 - gap + 0.02, y, 0], [x - bw / 2 - 0.02, y, 0], buff=0, stroke_width=3,
                               color=GREY_B, max_tip_length_to_length_ratio=0.5, tip_length=0.14))
        g.add(VGroup(*parts))
    return g


def sliver(total: float, part: float, total_text: str, part_text: str, color=GOOD, base_color=GREY_B, width: float = 10.0,
           h: float = 0.5, zoom: float = 2.6) -> VGroup:
    """A small part of a large whole: a long bar for the whole, the part as a sliver at its right end, and a magnified
    view of the sliver above it with its label, for a toll, a fee or a share too thin to see at true scale."""
    bar = Rectangle(width=width, height=h, stroke_width=0, fill_color=base_color, fill_opacity=0.35)
    w = max(width * part / total, 0.015)
    sl = Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=1).align_to(bar, RIGHT)
    sl.grow = RIGHT
    tl = tx(total_text, 15, GREY_A).next_to(bar, DOWN, buff=0.12).align_to(bar, LEFT)
    box = RoundedRectangle(corner_radius=0.06, width=zoom, height=h * 1.6, stroke_color=color, stroke_width=2,
                           fill_color=PANEL, fill_opacity=1)
    box.next_to(bar, UP, buff=0.55).align_to(bar, RIGHT)
    inner = Rectangle(width=min(zoom - 0.3, max(0.25, w * 60)), height=h, stroke_width=0, fill_color=color,
                      fill_opacity=1).move_to(box).align_to(box, RIGHT).shift(LEFT * 0.15)
    pl = tx(part_text, 16, color, bold=True).next_to(box, LEFT, buff=0.2)
    lines = VGroup(Line(sl.get_corner(UL), box.get_corner(DL), stroke_color=color, stroke_width=1.2),
                   Line(sl.get_corner(UR), box.get_corner(DR), stroke_color=color, stroke_width=1.2))
    g = VGroup(VGroup(bar, tl), sl, VGroup(lines, box, inner, pl))
    g.whole, g.part, g.zoomed = g[0], g[1], g[2]
    return g
