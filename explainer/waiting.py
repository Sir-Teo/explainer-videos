"""A chart with nothing plotted in it yet does not stand empty while its story is told.

Many a beat puts its axes up first and then talks for ten or thirty seconds before the first curve: who asked the question,
how the data were collected.  For that long the largest thing on the frame is an empty rectangle.  :func:`show`, called by
the camera director (``explainer/director.py``) when such a wait begins, stands a picture of what is being said inside the
empty chart: what the coming words name (:data:`THINGS`, then the series' words in ``explainer/chapter_art.py``), or else
the chapter's own picture.  When the talk moves on to another thing, so does the picture.  :func:`leaves` takes it away
as the first curve, dot or label arrives.  The scene's own drawing is neither moved nor delayed.

A page that holds one card or a line or two of words, the rest of the frame bare, is treated alike (:func:`spare`): the
picture stands in the largest empty part and is gone again when the wait is over (:func:`gone`).

Only a chart that is all there is to look at gets one: not beside another drawing or a chart with something in it, not
where words stand in the way, not on a frame a scene holds wide or drives with a tracker, and not in the films in ``alive.GRAVE``.
"""

from __future__ import annotations

import inspect
import os
import re
from functools import lru_cache

import numpy as np
from manim import Arc, Axes, Ellipse, FadeOut, Line, NumberLine, VMobject

LEAST = 3.6         # seconds of wait before a picture is worth bringing on
LEAST_SPARE = 5.0   # and on a page of a few words
FALL_BACK = 7.0     # and before the chapter's own picture stands there, when nothing that is said can be seen
FEW = 0.24          # how much of the frame the words may take for the page to count as one of a few
SPARE = (4.6, 2.5)  # the least room such a page must have left over, and how tall a picture stands in it
SPARE_TALL = 3.3
STAYS = 7.0         # a picture is up at least this long before another takes its place
IN, OUT = 0.7, 0.35
TALL = 0.58         # how much of the chart's height it takes, at most
BIGGEST = 2.6

# what a narrator can name that can be seen, in any series
THINGS = r"""
    squid\w*|axon|axons|neurons? = neuron
    dice|die is|six-sided = dice
    coins?\b(?! word)|heads and tails|coin toss\w* = coin_pound
    lotter\w+|raffle|tickets? = D.ticket
    letters? (?:to|from|home)|envelopes?(?! theorem| condition)|mail|e-?mails? = envelope
    telephones?|phoned|phone calls? = D.phone
    aeroplanes?|airplanes?|planes?(?= (?:landed|crash|took|fl))|flights?|airlines? = D.plane
    trains?(?= (?:left|leav|arriv|station|stop|driver|journey|ran))|railways?|railroads? = D.train
    bus|buses = bus
    taxis?|cabs? = taxi
    cars?|motorists?|traffic = D.car
    ships?|sailors?|shipping = D.ship
    bridges? = span
    rats? = rat
    dogs? = dog
    monkeys?|chimpan\w+|apes? = monkey
    pigeons? = pigeon
    fish|fishery|fisher\w* = fish
    bees? = bee
    cows?|cattle|milk = D.cow
    horses? = horse
    babies|baby|infants?|newborns? = family
    school\w*|classrooms?|pupils? = D.schoolhouse
    teachers?|lessons?|universit\w+|students? = D.mortarboard
    hospitals?|patients?|surgeons?|surgery = D.hospital
    doctors?|physicians?|nurses? = D.stethoscope
    vaccin\w+|inject\w+|syringes? = syringe
    drugs?|pills?|tablets?|placebo|medicines?|aspirin = D.pill_bottle
    bacteri\w+|virus\w*|infect\w+|epidemic\w* = cell_virus
    genes?|dna|genom\w+ = helix
    brains?|cortex|hippocamp\w+ = brain
    ears?|cochlea\w* = ear
    eyes?|retina\w*|saccad\w+ = eye
    radar = radar
    rain|rainfall|rainy = rain
    temperature\w*|degrees celsius|warming|thermomet\w+ = thermometer
    volcano\w*|eruption\w* = explosion
    stars?(?! rating)|astronom\w+|telescope\w* = star
    satellites? = D.satellite
    rockets?|launch\w*|challenger|shuttle = D.rocket
    wheat|harvests?|crops?|farmers?|fields? of (?:wheat|corn|grain|crops) = D.wheat
    coffee|tea\b|teacups? = teacup
    bread|bakery|loa(?:f|ves) = D.loaf
    restaurants?|hamburgers? = burger
    beers?|brew\w+|guinness = D.bottle
    cigarettes?|smok(?:e|ed|ers?|ing) = D.cigarette_pack
    houses?|homes?|households?|landlords? = D.house
    cit(?:y|ies)|towns?|neighbourhoods? = D.office_tower
    factor(?:y|ies)|workshops? = D.factory
    shops?|stores?|supermarkets? = D.shop
    banks?|bankers? = D.bank_building
    dollars?|pounds? a|wages?|salar\w+|income|pay = wallet
    prices?|expensive|cheap\w* = D.cart
    tax(?:es|ed)?|congress|parliament|governments? = D.capitol
    votes?|voters?|elections?|ballots? = ballot
    court|courts|judges?|trial by|jury|juries = D.gavel
    war|wars|soldiers?|army = army_tank
    insur\w+|umbrellas? = D.umbrella
    electric\w*|power cut|voltage = plug
    batter(?:y|ies) = D.battery
    oil|petrol|gasoline = fuel_pump
    (?:a|the|his|her|their|'s|famous) book|famous books|library|novels?|textbooks? = D.book
    newspapers?|headlines? = D.newspaper
    photograph\w*|photos?|pictures? of = photo
    cinema|movies? = D.film_roll
    songs?|orchestra|music\w* = D.headphones
    passwords?|secret\w*|encrypt\w+|cipher\w* = key
    locks?|mutex|deadlock\w* = lock
    browsers?|web ?pages?|website\w* = browser
    search engines?|google = D.magnifier
    servers?|data ?cent(?:er|re)s?|clusters? of machines = D.server_rack
    laptops? = D.laptop
    robots? = robot_head
    disks?|ssds? = disc
    processors?|cpus?|cache|caches|registers? = D.chip
    stock market|shares? of stock|investors? = D.certificate
    basketball|free throws? = basketball
    baseball|batters?|batting = baseball
    football\w*|penalty kicks? = D.soccer_ball
    runners?|marathon\w* = D.sneaker
    clocks?|stopwatch\w*|minutes?|midnight = clock
    birthdays?|calendar\w* = calendar
    questionnaires?|surveys?|survey\w+|respondents? = clipboard
    exams?|test scores?|sat scores? = exam
    laborator(?:y|ies)|chemist\w*|experiments? = D.flask
    urns? = urn_balls
    wason\w*|selection task = four_cards
    playing cards?|deck of = options
    guns?|bombs?|bombers? = bomber
    marriages?|married|husbands?|wi(?:fe|ves) = rings
    neighbours?|strangers|crowds? = two_crowds
    languages? = speech
"""
# words of a chapter's title that say little in the middle of a sentence
FAINT = set("""book books emotional time times run runs test tests testing tested people person everyone others group groups social look looks looking looked find
finds finding found measure measures measured measuring size scale scales line lines level report reports reported paper papers number numbers
data evidence compare compares compared versus choice choices choose choosing decision decisions decide decided decides goal goals learn learns
learned learning end built build machine machines world work works working job jobs least normal space place places top old cost costs money rich
distribution limit limits sample samples count counts tail tails light action potential will read see seen seeing item items built share play
history find detect detects dimension interval intervals safe balance order equal end ends wrong error errors mistake mistakes lies lie question
search treated treatment treat treats state states nation nations country countries risk market markets firm firms production trade growth
demand supply practice predictor predictors predicted predicts judge judged judges judging develop developed development chance probability future table tables model models step steps change changes program programs
launch launched launches launching lesson lessons game games cell decidable decidability workspace crowding line rent rents regression impossible weight weights rate rates efficient pitch match matching file files team teams review core source fail fails home play
""".split())
# drawings that are graphs or carry a number themselves: between real axes a viewer would take them for the data
PLOTTED = set("""betting blow_up conformal fan forest monopoly spaghetti sparse straight towers transport wedge
bars_cell bars_two bell bell_shift boxplot bump_dent bumps coins_up contour crash curves_race cycle_wave decay diff_in_diff dip
double_descent ecdf edgeworth ellipse_cloud field_plots floor_line funnel growth_line heights hist hockey hues impulse intervals item_curves km_steps
laffer likelihood logistic lorenz outage outcomes outlier payoff phillips plateau prospect random_walk rejection reversal river scatter scissors
separator shock shrink skew spectrum spike spikes steps tangent trojan two_humps two_trends u_curve wave waves_match fifteen
D.price_tag D.gauge D.nod D.spreadsheet D.scoreboard D.price_board""".split())
# words that mean another thing in one series than what they draw: a memory's bus, bank and store, a register of voters
SENSES = {"cs": set("tax taxes store stores bus buses bank banks traffic bridge bridges school language languages price prices expensive cheap cheaper cheapest cheaply".split()),
          "cs28": {"code", "codes", "source"},       # the codes that correct errors, not programs
          "stats": set("bank banks register registers registered cache student".split()),
          "econ": set("register registers registered cache memory secret".split()),
          "psych": set("register registers registered cache store stores bank banks bridge read reading reader readers".split())}
SURNAMES = {"Fisher", "Fish", "Baker", "Price", "Wolf", "Cook", "Student", "Bell", "Crow", "Train", "House", "Card", "Banks"}
# a tick or a cross under a sentence says that the sentence is right or wrong
JUDGES = {"reject", "shield_check", "seal", "stop_sign", "explosion", "D.certificate"}
NAMES = {"Gaussian", "Bayes", "Bayesian", "Markov", "Brownian", "Pavlov", "Newton", "Internet", "Web"}


def _vocabulary(film: str) -> list:
    from . import chapter_art

    return _things() + chapter_art._words(chapter_art.series_of(film))


@lru_cache(None)
def _things() -> list:
    from . import chapter_art

    return [(rx, v) for rx, v in chapter_art._lines(THINGS) if chapter_art._exists(v.removeprefix("D."))]


def named(film: str, said: str) -> list:
    """The pictures of what ``said`` names, in the order it names them."""
    from . import chapter_art

    hits, other = {}, set(SENSES.get(re.match("[a-z]*", film)[0], ())) | set(SENSES.get(film, ()))
    for rx, v in _vocabulary(film):
        for m in rx.finditer(said) if v not in chapter_art.LOOSE else ():
            if re.match(r"famil\w+ of\b", said[m.start():]) and not re.match(r"famil\w+ of (?:two|three|four|five|six|the)\b", said[m.start():]):
                continue        # a family of curves, of methods
            word, before = m[0].split()[0], said[:m.start()].strip()
            if ({word.lower(), word.lower().rstrip("'s")} & (FAINT | other) or word.rstrip("'s") in SURNAMES or word[0].isdigit()
                    or word[0].isupper() and before and before[-1] not in ".?!:" and word not in NAMES):
                continue        # a surname names nobody's trade, and every study has a year
            hits.setdefault(m.start(), v)
            break
    return list(dict.fromkeys(hits[k] for k in sorted(hits)))


def _straight(m) -> bool:
    """A guide line: straight, along an axis, dashed or not; one drawn thick is what the chart is about."""
    if type(m) is Line and m.get_stroke_width() >= 4:
        return False
    p = np.concatenate([x.points for x in m.get_family() if len(x.points)] or [np.zeros((1, 3))])
    return min(np.ptp(p[:, 0]), np.ptp(p[:, 1])) < 0.06


def charts(scene, coming=()) -> tuple[list, list, list]:
    """``(boxes of the charts, boxes of what is drawn, boxes of words)`` on screen; guide lines are neither."""
    from .director import _shown, box, is_text

    axes, marks, words, rules = [], [], [], []
    guest = getattr(scene, "_guest", None)

    def walk(m):
        if guest is not None and m is guest[0]:
            return
        if is_text(m):
            if (b := box(m)) and any(_shown(x) for x in m.family_members_with_points()[:4]):
                words.append(b)
            return
        if isinstance(m, Axes) and len(m.submobjects) >= 2:
            a, b = box(m[0]), box(m[1])
            if a and b and any(_shown(x) for x in m[0].family_members_with_points()[:2]):
                axes.append((min(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3])))
            for x in m.submobjects[2:]:
                walk(x)
            return
        if type(m).__name__ == "ImageMobject":
            marks.append(box(m) or (0, 0, 0, 0))
            return
        if type(m).__name__ in ("DashedLine", "DashedVMobject") and _straight(m):
            return
        if isinstance(m, VMobject) and len(m.points) and _shown(m) and (b := box(m)):
            (rules if isinstance(m, Line) and _straight(m) else marks).append(b)
        for x in m.submobjects:
            walk(x)

    pinned = {id(m) for m, _ in scene._pins()}
    for m in [*scene.mobjects, *coming]:
        if m is not scene._frame() and id(m) not in pinned:
            walk(m)
    lengths = [n for b in rules if (n := max(b[1] - b[0], b[3] - b[2])) > 0.05]
    if len(lengths) > 5 and np.std(lengths) > 0.15:         # lines of many lengths are bars, not a grid
        marks += rules
    return axes, marks, words


def _inside(b, c, slack=0.12) -> bool:
    """Whether ``b`` reaches into the chart ``c`` (its ticks and numbers do not)."""
    return b[1] > c[0] + slack and b[0] < c[1] - slack and b[3] > c[2] + slack and b[2] < c[3] - slack


def empty(scene, coming=()):
    """The box of the largest chart with nothing in it, if nothing else is drawn on the frame; else None."""
    axes, marks, words = charts(scene, coming)
    axes = [c for c in axes if c[1] - c[0] > 2.4 and c[3] - c[2] > 1.5]
    if not axes or len(axes) > 4:
        return None
    if any(_inside(m, c) for m in marks for c in axes):
        return None
    for m in marks:         # another drawing to look at; a frame round words, a bullet or a swatch is not one
        big = (m[1] - m[0]) * (m[3] - m[2])
        if big > 0.5 and not any(w[0] >= m[0] - 0.05 and w[1] <= m[1] + 0.05 and w[2] >= m[2] - 0.05 and w[3] <= m[3] + 0.05 for w in words):
            return None
    return max(axes, key=lambda c: (c[1] - c[0]) * (c[3] - c[2]))


def _boxes(scene) -> list | None:
    """The boxes of everything on a page of words and cards; None if there is a drawing on it."""
    from .director import _shown, box, is_text

    words, marks, solid = [], [], []

    def walk(m) -> bool:
        if getattr(m, "wide_shot", False) or type(m).__name__ == "ImageMobject" or getattr(m, "drawing", False) or isinstance(m, (Axes, NumberLine)):
            return False
        if is_text(m):
            if (b := box(m)) and any(_shown(x) for x in m.family_members_with_points()[:4]):
                words.append(b)
                return "PREDICT" not in str(getattr(m, "tex_string", "") or getattr(m, "text", "")).upper()
            return True
        if isinstance(m, VMobject) and len(m.points) and _shown(m) and (b := box(m)):
            if isinstance(m, (Line, Arc, Ellipse)) and max(b[1] - b[0], b[3] - b[2]) > 0.8:     # part of a figure, unless it is a rule
                if b[3] - b[2] > 0.1 or type(m).__name__ == "Arrow" or m.has_tip():
                    return False
            marks.append(b)
            if m.get_fill_opacity() > 0.45 and max(m.get_fill_color().to_rgb()) > 0.3 and (b[1] - b[0]) * (b[3] - b[2]) > 0.35:
                solid.append(b)     # a bar, though it has its number on it
        return all(walk(x) for x in m.submobjects)

    big, homes, gone = scene._big or (None, [], [])
    guest = getattr(scene, "_guest", None)
    if hasattr(big, "veil"):
        return None
    if not all(walk(m) for m in scene.mobjects if m is not scene._frame() and (guest is None or m is not guest[0])):
        return None

    def holds(a, b):
        return b[0] >= a[0] - 0.05 and b[1] <= a[1] + 0.05 and b[2] >= a[2] - 0.05 and b[3] <= a[3] + 0.05

    level = [round((w[2] + w[3]) / 2, 1) for w in words]
    if sum(level.count(y) >= 2 for y in set(level)) >= 3:       # a table: its empty cells are waiting for their numbers
        return None
    cards = [m for m in marks if m not in solid and any(holds(m, w) for w in words)]
    if len(cards) > 4:
        return None
    for m in marks:         # a card's own picture, a rule, a bullet: anything else is a drawing to look at
        if max(m[1] - m[0], 0.05) * max(m[3] - m[2], 0.05) > 0.35 and not any(holds(c, m) for c in cards):
            return None
    dots = [m for m in marks if m[1] - m[0] > 0.06 and m[3] - m[2] > 0.06 and not any(holds(c, m) for c in cards)]
    if len(dots) > 14 or len(dots) > 6 and np.ptp([m[0] for m in dots]) * np.ptp([m[2] for m in dots]) > 2.0:     # a field of dots, a figure in pieces
        return None
    return words + marks + [b for m in [*homes, *gone] if (b := box(m))]


def spare(scene):
    """``(x, y, w, h)`` for a picture in the largest empty part of a page of a few words; None if the page is full, or is
    a heading alone (``explainer/headline.py`` has those)."""
    from . import headline
    from .director import FRAME_H, FRAME_W
    from .spotlight import rooms

    if not scene._is_home() or (scene._big is None or not scene._big) and headline.alone(scene) is not None:
        return None
    boxes = _boxes(scene)
    if not boxes:
        return None
    grid = np.zeros((40, 72), bool)
    for a, b, c, d in boxes:
        i, j = [int(np.clip((v + FRAME_W / 2) / FRAME_W * 72, 0, 72)) for v in (a, b)], [int(np.clip((v + FRAME_H / 2) / FRAME_H * 40, 0, 40)) for v in (c, d)]
        grid[j[0]:j[1] + 1, i[0]:i[1] + 1] = True
    if grid.mean() > FEW:
        return None
    best = None
    for x0, x1, y0, y1 in rooms(boxes, *SPARE, top=3.7, foot=-3.6):
        h = min(0.78 * (y1 - y0), SPARE_TALL)
        w = min(0.8 * (x1 - x0), 1.8 * h)
        x = float(np.clip(0.0, x0 + w / 2 + 0.3, x1 - w / 2 - 0.3)) if x0 + w + 0.6 < x1 else (x0 + x1) / 2
        v = min(h, w / 1.3) - 0.12 * abs(x)
        if best is None or v > best[0]:
            best = (v, x, (y0 + y1) / 2, w, h)
    return best[1:] if best else None


def _room(c, words):
    """``(x, y, w, h)`` of a clear place for a picture inside the chart ``c``, as near its middle as there is one."""
    w, h = c[1] - c[0], c[3] - c[2]
    near = [b for b in words if _inside(b, c, 0.0)]
    for share in (1.0, 0.8, 0.62):
        ph = min(TALL * h, BIGGEST) * share
        pw = min(1.3 * ph, 0.8 * w)
        if ph < 0.85:
            break
        best = None
        for fx in (0.5, 0.4, 0.6, 0.3, 0.7):
            for fy in (0.52, 0.42, 0.62):
                x, y = c[0] + fx * w, c[2] + fy * h
                if x - pw / 2 < c[0] + 0.15 or x + pw / 2 > c[1] - 0.05 or y - ph / 2 < c[2] + 0.12 or y + ph / 2 > c[3]:
                    continue
                if any(x - pw / 2 - 0.12 < b[1] and x + pw / 2 + 0.12 > b[0] and y - ph / 2 - 0.12 < b[3] and y + ph / 2 + 0.12 > b[2] for b in near):
                    continue
                d = abs(fx - 0.5) + abs(fy - 0.52)
                if best is None or d < best[0]:
                    best = (d, x, y, pw, ph)
        if best:
            return best[1:]
    return None


def _film_of(scene) -> str | None:
    return next((p for p in type(scene).__module__.split(".") if re.fullmatch(r"(?:cs|stats|econ|psych)\d+", p)), None)


def _coming_words(scene, duration: float) -> str:
    """What is said from now until the wait is over."""
    tr = scene._saying
    now = scene.renderer.time
    a, b = now - 1.2 - tr.start, now + duration - tr.start
    if tr.said and not re.search("[a-z]", "".join(w.text for w in tr.utt.words)):     # another language: as far on in the English
        n = len(tr.said) / max(tr.duration, 0.1)
        return " ".join(tr.said[max(0, int(a * n)):int(b * n) + 1])
    return " ".join(w.text for w in tr.utt.words if a <= w.start <= b)


def _chapters(scene, film: str) -> str:
    from . import chapter_art

    return chapter_art.own(film, inspect.getsourcefile(type(scene)))


def choose(scene, duration: float, own: bool = True, never=frozenset()) -> str | None:
    """The name of the picture for the next ``duration`` seconds, not one this scene has had; None to leave what is up."""
    film = _film_of(scene)
    if film is None:
        return None
    had = [*scene.__dict__.setdefault("_guests", []), *never]
    names = [n for n in named(film, _coming_words(scene, duration)) if n not in PLOTTED]
    if getattr(scene, "_guest", None) is not None:
        return next((n for n in names if n not in had), None) if scene._guest[0].name not in names else None
    return next((n for n in [*names, *([_chapters(scene, film)] if own else [])] if n not in had and n not in PLOTTED), None)


def show(scene, duration: float) -> float:
    """Bring a picture into an empty chart at the start of a wait of ``duration``; returns the seconds that took."""
    guest = getattr(scene, "_guest", None)
    if (duration < LEAST or not scene.DIRECT or scene._by_hand or scene._wide or scene._saying is None or scene._frame() is None
            or os.environ.get("EXPLAINER_DIRECTOR", "1") == "0"):
        return 0.0
    from .alive import still

    if still(scene) or (guest is not None and scene.renderer.time - guest[2] < STAYS):
        return 0.0
    if any(m.get_family_updaters() for m in scene.mobjects if guest is None or m is not guest[0]):
        return 0.0
    c = empty(scene)
    if c is None:
        room = spare(scene) if duration >= LEAST_SPARE else None
        name = choose(scene, duration, own=duration >= FALL_BACK, never=JUDGES) if room else None
        return _stand(scene, name, room, True) if name else 0.0
    f = scene._frame()
    if c[0] < f.get_left()[0] - 0.1 or c[1] > f.get_right()[0] + 0.1 or c[2] < f.get_bottom()[1] - 0.1 or c[3] > f.get_top()[1] + 0.1:
        return 0.0
    big = [b for m in ([scene._big[0]] if scene._big else ()) for b in [_box(m)] if b]
    if any(_inside(b, c) for b in big):         # a sentence is said large over the chart
        return 0.0
    room = _room(c, charts(scene)[2])
    if room is None:
        return 0.0
    name = choose(scene, duration, never=JUDGES)
    return _stand(scene, name, room, False) if name else 0.0


def _stand(scene, name: str, room, alone: bool) -> float:
    """Bring the picture called ``name`` into ``room``; ``alone``: on a page of words, not in a chart."""
    from . import chapter_art
    from .storyboard import Life, enter, resize

    x, y, w, h = room
    try:
        pic = chapter_art.draw(name, h)
    except (KeyError, TypeError, AttributeError):
        return 0.0
    if pic.width > w:
        resize(pic, w / pic.width)
    pic.name, pic.guest, pic.alone = name, True, alone
    pic.move_to([x, y, 0])
    start, guest = scene.renderer.time, getattr(scene, "_guest", None)
    play = super(type(scene)._director, scene).play
    gone = [_away(scene)] if guest is not None else []
    play(enter(scene, pic, IN), *gone)
    scene.add(pic)
    scene._guests.append(name)
    life = Life(scene, pic)
    life.start()
    scene._guest = (pic, life, scene.renderer.time)
    scene.shots.append({"time": round(start, 2), "guest": name})
    scene._moved_last = scene.renderer.time
    return scene.renderer.time - start


def _box(m):
    from .director import box

    return box(m)


def _away(scene):
    pic, life, _ = scene._guest
    life.stop()
    scene._guest = None
    return FadeOut(pic, run_time=OUT)


def alone(scene) -> bool:
    """Whether a picture stands on a page of words now."""
    guest = getattr(scene, "_guest", None)
    return guest is not None and guest[0].alone


def gone(scene) -> None:
    """The picture on a page of words leaves, as its wait ends: the room is the scene's own again."""
    if alone(scene):
        super(type(scene)._director, scene).play(_away(scene))


def leaves(scene, anims):
    """The picture's exit, if ``anims`` put something into its chart or touch the chart itself; else None."""
    guest = getattr(scene, "_guest", None)
    if guest is None:
        return None
    if guest[0] not in scene.mobjects:
        guest[1].stop()
        scene._guest = None
        return None
    coming = [m for m in [*scene._coming(anims), *scene._becoming(anims)] if isinstance(m, VMobject)]
    moving = [m for m in scene._moving(anims)]
    if any(m is guest[0] for m in moving):      # the scene clears the frame, the picture with it
        guest[1].stop()
        scene._guest = None
        return None
    b = _box(guest[0])
    stays = (empty(scene, coming) is not None and not any(isinstance(x, Axes) for m in moving for x in m.get_family())
             and not any((k := _box(m)) and k[0] < b[1] and k[1] > b[0] and k[2] < b[3] and k[3] > b[2] for m in coming))
    return None if stays else _away(scene)


def drop(scene) -> None:
    """Forget the picture: the frame is being cleared."""
    if getattr(scene, "_guest", None) is not None:
        scene._guest[1].stop()
        scene._guest = None
