"""The picture on a chapter card: a drawing for each of the 3,300 chapters of the four series, chosen by the words of its title.

:data:`OWN` and :data:`ANY` map what a chapter's title names to a picture that shows that thing; the first line that matches wins,
and a series can read a word its own way (a computer's memory is a chip, a person's a brain).  A chapter whose
title names nothing that can be drawn, or only what another chapter of the film already shows, gets a picture its question
names, or one its own scene draws, or else the film's own, the one on its thumbnail
(``videos/release/<series>.txt``): :func:`plan`.  ``explainer/chapter_pics.txt`` has the ones picked by hand, for
chapters where all that repeats a picture or finds none.  ``python -m explainer.chapter_art stats9`` lists a film's.
"""

from __future__ import annotations

import inspect
import re
import sys
from functools import lru_cache

HUES = ("#FFD166", "#5AC8FA", "#FF7A7A", "#4CD98A", "#B79CFF", "#FF9F43", "#48D6C8", "#FF7AC6")

# words of a title -> a picture: a name in explainer/thumbs.py, or "D.name" in explainer/industry/draw.py
OWN = {
    "cs": """
        memory|cache|caches|ram|dram = D.chip
        compiler|compile|compiling|parser|parsing|syntax|source|code|program|programs = code_page
        thread|threads|concurren\\w+ = threads
        lock|locks|mutex|deadlock\\w* = lock
        crypto\\w*|cipher\\w*|encrypt\\w*|secret|secrets|signature\\w* = key
        packet\\w*|internet|routing|router = envelope
        web|browser\\w* = browser
        server\\w*|datacenter\\w*|cloud = D.server_rack
        tree|trees|b-tree\\w* = btree
        graph|graphs|network|networks = graph
        hash\\w* = hash
        quantum|qubit\\w* = qubit
        gate|gates|circuit|circuits|adder\\w* = gate
        pipeline\\w* = pipeline
        processor\\w*|cpu|core|cores|pebble|hardware = D.chip
        robot\\w*|agent|agents|learned|learning|neural = robot_head
        sort|sorting|sorted|merge = steps
        attack\\w*|malware|exploit\\w*|overflow = trojan
        security|safe|safety|protect\\w* = shield_check
        crash\\w*|failure\\w*|fault\\w*|fail|fails = explosion
        bug|bugs|test|tests|testing|verif\\w+|proof|proofs|prove = shield_check
        disk\\w*|storage|file|files|database\\w*|transaction\\w* = disc
        team|teams|people|review\\w* = two_docs
    """,
    "stats": """
        network\\w*|graph|graphs|dag|dags = causal_graph
        causal\\w*|cause|causes|confound\\w* = causal_graph
        bootstrap\\w*|resampl\\w+|permutation\\w*|shuffl\\w+ = shuffle
        likelihood\\w* = likelihood
        interval|intervals|confidence|coverage = intervals
        regression|line|residual\\w*|least|leverage = scatter
        normal|gaussian|bell|central = bell
        tail|tails|extreme\\w*|p-value\\w* = bell_shift
        test|tests|testing|significan\\w+|hypothes\\w+ = clipboard
        tree|trees|forest|forests = forest
        cluster\\w*|mixture\\w* = two_humps
        bayes\\w*|prior|priors|posterior\\w* = shrink
        shrink\\w*|ridge|lasso|stein = shrink
        walk|walks|brownian|martingale\\w* = random_walk
        chain|chains|markov|mcmc = links
        kernel\\w*|density|densities|smooth\\w* = bumps
        sphere\\w*|dimension\\w*|geometry = sphere
        matrix|matrices|eigen\\w* = matrix
        survey\\w*|sampling|sample|samples = urn_balls
        experiment\\w*|trial|trials|randomi\\w+ = D.flask
        series|season\\w*|spectr\\w+|autocorrel\\w* = wave
        histogram\\w*|distribution|distributions = hist
        missing = puzzle
        map|maps|spatial|place|places = map_dots
        optimi\\w+|newton|gradient\\w*|descent = contour
        convergence|limit|limits = funnel
        outlier\\w*|contaminat\\w+|gross = outlier
        privacy|private = lock
        fair|fairness = D.scales
        counting|count|counts = dice
    """,
    "economics": """
        drugs|despair|death|deaths = D.hospital
        bank|banks|banking = D.bank_building
        run|runs|panic|panics = two_crowds
        money|currency|cash|dollar = D.note_bill
        inflation|hyperinflation = blow_up
        price|prices|pricing|markup\\w* = D.price_tag
        market|markets|shop\\w*|retail\\w*|store\\w* = D.shop
        firm|firms|factory|factories|production|manufactur\\w+|plant|plants = D.factory
        trade|tariff\\w*|import\\w*|export\\w*|shipping = D.ship
        tax|taxes|taxation|government|state|congress|budget\\w* = D.capitol
        auction\\w*|court|courts|judge\\w*|antitrust = D.gavel
        house|houses|housing|household\\w*|rent|rents|home = D.house
        city|cities|town|towns = D.skyline
        farm\\w*|harvest\\w*|crop\\w*|village\\w*|malthus\\w* = D.wheat
        school\\w*|education|college = D.schoolhouse
        health\\w*|hospital\\w*|doctor\\w* = D.hospital
        insurance|insur\\w+ = D.umbrella
        climate|carbon|emission\\w*|pollut\\w+ = D.coal_plant
        fish\\w*|commons = fish
        inequal\\w+|rich|top|distribution = lorenz
        growth|solow|convergence = hockey
        crisis|crises|crash\\w*|bubble\\w* = crash
        fairness|efficien\\w+|equity|weigh\\w* = D.scales
        game|games|equilibrium|equilibria|nash = payoff
        risk\\w*|uncertain\\w+|gambl\\w+|lotter\\w+ = dice
        wage|wages|labou?r|job|jobs|work|worker\\w*|unemploy\\w* = D.briefcase
        robot\\w*|automation|ai|algorithm\\w* = robot_head
        elasticit\\w+|demand|supply = scissors
        network|networks|platform\\w* = hubs
        merger\\w*|monopol\\w+|cartel\\w* = monopoly
        contract\\w*|promise\\w* = D.certificate
        idea|ideas|innovation|invent\\w+|patent\\w* = light_bulb
        saving\\w*|save|retire\\w*|pension\\w* = D.fund_jar
        car|cars|congestion|toll\\w*|traffic = D.car
        stock|stocks|asset\\w*|bond\\w* = random_walk
        vote\\w*|voting|voter\\w*|election\\w*|politic\\w* = clipboard
        world|global\\w*|countr\\w+|nation\\w* = world
        war|wars = army_tank
        family|families|child\\w*|marriage\\w* = heart
    """,
    "psychology": """
        memory|memories|remember\\w*|forget\\w*|recall = brain
        neuron\\w*|cell|cells|action|potential = neuron
        synap\\w+|transmitter\\w*|dopamine|drug\\w* = synapse
        brain\\w*|cortex|cortical|lesion\\w*|scan|scans|scanner|fmri|imaging = brain
        gene|genes|genetic\\w*|heritab\\w+|twin|twins = helix
        see|seeing|sight|vision|visual|light|eye|eyes|retina = eye
        hear|hearing|sound\\w*|pitch|ear|music = wave
        attention|blind\\w*|unseen = spike
        conditioning|pavlov|reflex\\w*|reward\\w*|reinforce\\w* = bell_ring
        habit\\w* = repeat
        sleep\\w*|dream\\w* = D.moon
        hunger|eat\\w*|food|thirst = teacup
        emotion\\w*|feeling\\w*|love|attach\\w+|empathy = heart
        fear|anxiety = bell_ring
        stress\\w* = D.storm
        face|faces = mask
        language\\w*|word|words|speech|talk\\w*|speak\\w*|grammar|sentence\\w* = speech
        read|reading = D.book
        child\\w*|infant\\w*|bab(?:y|ies)|develop\\w* = D.schoolhouse
        reason\\w*|logic|puzzle\\w*|insight = puzzle
        decision\\w*|choice|choices|choose|choosing = two_paths
        intelligence|iq = exam
        personality|trait|traits = big_five
        group|groups|crowd\\w*|conform\\w*|obedien\\w*|social|others|bystander\\w* = two_crowds
        prejudice|stereotyp\\w*|bias|biases = hollow_mask
        therap\\w+|treat\\w*|depress\\w*|clinic\\w* = two_chairs
        test|tests|questionnaire\\w*|item|items|scale|scales = clipboard
        replicat\\w+ = two_docs
        machine|machines = robot_head
        reaction|speed|chronometr\\w+|timing = clock
        work\\w*|job|jobs = D.briefcase
        illusion\\w* = two_squares
        sex|hormone\\w* = helix
        culture\\w*|world = world
        effort|motiv\\w+|will|goal|goals = dumbbell
        consciousness|conscious|aware\\w* = light_bulb
        ageing|aging|lifespan|old = hourglass
    """,
}
ANY = """
    the frontier|frontier = crystal
    in practice|on the job|at work = D.briefcase
    ledger|findings|what stands|scoreboard = clipboard
    exam|quiz|qualifying|problems = exam
    time|clock|clocks|hour|hours|wait|waiting|delay\\w* = clock
    history|18\\d\\d|17\\d\\d|19[0-4]\\d = quill
    lie|lies|fraud|wrong|mistake\\w*|error|errors|fallac\\w+ = reject
    open question\\w*|unknown|unsolved = maze
    search\\w*|find\\w*|look\\w*|detect\\w* = D.magnifier
    measure\\w*|size|scale|scales = ruler
    luck|chance|random\\w*|probabilit\\w+|odds = dice
    predict\\w*|forecast\\w*|future = crystal
    balance|weigh\\w*|compare|versus|trade-off\\w* = D.scales
    cost|costs|dollar\\w*|money|pay|pays = coins_up
    people|person|everyone|strangers = two_crowds
    network|networks = graph
    game|games = four_cards
    learn\\w* = light_bulb
    number\\w*|arithmetic|calculat\\w+ = D.calculator
    paper|papers|report\\w*|publish\\w* = two_docs
    data|table|evidence = scatter
    target|aim|goal = target
    machine|machines|build|built|making = D.gear
    limit|limits|impossib\\w+ = door
    danger\\w*|risk\\w* = explosion
    book|books|textbook\\w* = D.book
    choice\\w*|choose|choosing|decid\\w+|decision\\w* = two_paths
"""


def _lines(text: str) -> list:
    return [(re.compile(rf"\b(?:{k.strip()})\b", re.I), v.strip()) for k, v in
            (ln.rsplit(" = ", 1) for ln in text.strip().splitlines() if " = " in ln)]


@lru_cache(None)
def _words(series: str) -> list:
    return _lines(ANY)[:2] + _lines(OWN.get(series, "")) + _lines(ANY)[2:]


def series_of(film: str) -> str:
    return {"econ": "economics", "psych": "psychology"}.get(p := re.match(r"[a-z]+", film)[0], p)


@lru_cache(None)
def own_picture(film: str) -> str:
    """The film's thumbnail picture."""
    from videos.release import rows

    return rows(series_of(film))[int(re.search(r"\d+", film)[0])].picture


def _plain(s: str) -> str:
    s = re.sub(r"\\begin\{.*?\}(\{[^}]*\})?|\\end\{.*?\}|\\\\|\\[a-zA-Z]+|\\ |[${}~]", " ", s or "")
    return " ".join(s.split())


def _named(film: str, text: str) -> list:
    """The pictures the words of ``text`` name, the best first."""
    return [v for rx, v in _words(series_of(film)) if rx.search(_plain(text))]


# pictures that fit a chapter's title better than one line of its lesson: a red cross for every "error"
LOOSE = set("reject door spike spikes hollow_mask".split())


def named(film: str, text: str) -> list:
    """The pictures the words of ``text`` name (a heading's: ``explainer/headline.py``), the best first."""
    said = _plain(text)
    return [n for n in _named(film, text) if n not in LOOSE and (n != "qubit" or re.search("qubit|quantum c", said, re.I))
            and (n != "trojan" or "attack" in said.lower())]


def own(film: str, file: str) -> str:
    """The picture of the chapter that the scene written in ``file`` films, or the film's own."""
    from pathlib import Path

    text = Path(file).read_text()
    return next((plan(film)[t] for t, _, src in chapters(film) if src == text), own_picture(film))


TOO_PLAIN = set("reject check check_mark question arrow_right pic person people face two_docs text dot".split())


def _exists(name: str) -> bool:
    from . import thumbs
    from .industry import draw as D

    if name in thumbs.PICTURES:
        return True
    f = getattr(D, name, None)
    return callable(f) and all(p.default is not p.empty for p in inspect.signature(f).parameters.values())


def _filed(name: str) -> str:
    """A drawing as this module writes it: ``D.name`` when only the drawing library has it."""
    from . import thumbs

    return name if name in thumbs.PICTURES else "D." + name


def _drawn(source: str) -> list:
    """The pictures a chapter's own scene draws, in the order it draws them: they are about what it says."""
    out = []
    for m in re.finditer(r'B\.pic\("(\w+)"|\bD\.([a-z]\w*)\(|pics=\[([^\]]*)\]|pic="(\w+)"|^ +\("([^"\\]+)", r"', source, re.M):
        if m[3] is not None:
            out += re.findall(r'"(\w+)"', m[3])
        elif m[5] is not None:      # a panel of a board_section: a line of names, numbers and signs
            out += [_filed(w) for w in re.findall(r"(?<![\w!:/])([a-z]\w{3,})", m[5])]
        else:
            out.append(m[1] or m[4] or "D." + m[2])
    return [n for n in dict.fromkeys(out) if n.removeprefix("D.") not in TOO_PLAIN and _exists(n.removeprefix("D."))]


CARDS = ("chapter", "chapter_card", "card", "card_section", "card_voiceover")       # what opens a chapter: number, title, question


@lru_cache(None)
def chapters(film: str) -> list:
    """``[(title, question, source of its scene), ...]`` of a film, read from its scenes."""
    import ast
    from pathlib import Path

    from .paths import video_dir

    out = []
    for f in sorted(Path(video_dir(film)).glob("s[0-9]*.py")):
        text = f.read_text()
        for c in ast.walk(ast.parse(text)):
            if isinstance(c, ast.Call) and (name := getattr(c.func, "attr", getattr(c.func, "id", ""))) in CARDS:
                said = [a.value for a in c.args if isinstance(a, ast.Constant) and isinstance(a.value, str)]
                said = said[1:] if name == "card_voiceover" else said       # its first words are the narrator's
                if said:
                    out.append((_plain(said[0]), " ".join(said[1:2]), text))
                    break
    return out


@lru_cache(None)
def _picked() -> dict:
    """``{film: [(the title's first words, picture), ...]}`` from ``explainer/chapter_pics.txt``."""
    from pathlib import Path

    rows = [ln.split(" | ") for ln in (Path(__file__).parent / "chapter_pics.txt").read_text().splitlines() if ln and ln[0] != "#"]
    out = {}
    for film, *cells in rows:
        out.setdefault(film.strip(), []).extend(tuple(p.strip() for p in cell.rsplit(" = ", 1)) for cell in cells)
    return out


def by_hand(film: str, title: str) -> str | None:
    """The picture picked by hand for a chapter, if there is one."""
    rows = _picked().get(film, [])
    v = next((v for t, v in rows if t == title), None) or next((v for t, v in rows if title.startswith(t)), None)
    return v and _filed(v)


@lru_cache(None)
def plan(film: str) -> dict:
    """A picture for every chapter of a film, no two alike as far as there is a choice: the one picked by hand
    (``explainer/chapter_pics.txt``), else what the title names, else what its question names, else what its
    own scene draws and the fewest others do, else the film's picture."""
    out, taken = {}, set()
    kinds = {t: (_named(film, t), _named(film, q)[:2], _drawn(src)) for t, q, src in chapters(film)}
    for t in kinds:
        if v := by_hand(film, t):
            out[t] = v
            taken.add(v.removeprefix("D."))
    for t, (title, _, _) in kinds.items():      # a title's own word comes first, whatever the order of the chapters
        if t not in out and title and title[0].removeprefix("D.") not in taken:
            out[t] = title[0]
            taken.add(title[0].removeprefix("D."))
    for t, (title, question, drawn) in kinds.items():
        if t not in out:
            own = sorted(drawn, key=lambda n: sum(n in d for _, _, d in kinds.values()))
            free = [n for n in (*title[1:], *question, *own, own_picture(film)) if n.removeprefix("D.") not in taken]
            out[t] = (free or title or question or own or [own_picture(film)])[0]
            taken.add(out[t].removeprefix("D."))
    return out


def picture_for(film: str, title: str) -> str:
    """The name of the picture for a chapter of ``film``."""
    return plan(film).get(_plain(title)) or next(iter(_named(film, title)), None) or own_picture(film)


BRIGHT = {"D.skyline": "towers", "D.world_map": "world", "D.wheat": "field"}       # those are backdrops, too dark or thin
DARK = {"server_rack", "desk_phone", "cell_tower", "spreadsheet"}                                  # drawn lighter on a card


def draw(name: str, h: float = 2.0):
    """The picture, ``h`` tall and no wider than half as much again."""
    from manim import WHITE, interpolate_color

    from . import thumbs
    from .industry import draw as D
    from .storyboard import resize

    name = BRIGHT.get(name, name)
    bare = name.removeprefix("D.")
    m = thumbs.PICTURES[bare]() if bare == name and bare in thumbs.PICTURES else getattr(D, bare)()
    if bare in DARK:
        for x in m.family_members_with_points():
            x.set_fill(interpolate_color(x.get_fill_color(), WHITE, 0.4)).set_stroke(interpolate_color(x.get_stroke_color(), WHITE, 0.4))
    m.what = bare
    return resize(m, min(h / m.height, 1.5 * h / m.width))


def hue(number) -> str:
    return HUES[(int(number) - 1) % len(HUES)] if str(number).isdigit() else HUES[0]


def crown(card_text, film: str, title: str, number=1, low: float | None = None, top: float = 3.7):
    """Set a chapter's picture above its words: ``card_text`` (the VGroup of the card's lines) comes down so that it ends at
    ``low``, and the picture stands over it on a disc of the chapter's colour.  Returns the picture, or None if there is
    no room."""
    from manim import UP

    from .alive import GRAVE, still

    if low is not None:
        card_text.shift(UP * (low - card_text.get_bottom()[1]))
    room = top - card_text.get_top()[1] - 0.3
    if room < 1.3 or still() or film in GRAVE:
        return None
    h, col = min(room, 2.3), hue(number)
    card_text[0].set_color(col)
    m = medal(picture_for(film, title), h, col).next_to(card_text, UP, buff=0.25)
    m.wide_shot = True      # the card is one picture: going in on its small words would cut the disc in half
    return m


def medal(name: str, h: float, colour: str):
    """The picture on a disc ``h`` across.  It pops up when a scene fades it in, and then lives (``explainer/entrances.py``)."""
    from manim import Circle, GrowFromCenter, VGroup, rate_functions

    disc = Circle(radius=h / 2, stroke_width=3, stroke_color=colour, stroke_opacity=0.8, fill_color=colour, fill_opacity=0.13)
    art = draw(name, 0.62 * h)
    if art.width > 0.76 * h:
        art.scale(0.76 * h / art.width)
    m = VGroup(disc, art.move_to(disc))
    m.entrance = lambda m, **kw: GrowFromCenter(m, **{**kw, "rate_func": rate_functions.ease_out_back})
    return m


def title_art(film: str, words, buff: float = 0.25, h: float = 2.2):
    """Arrange a title card's lines down the page, under the film's own picture (its thumbnail's)."""
    from manim import DOWN

    from .alive import GRAVE, still

    if not still() and film not in GRAVE:
        words.add_to_back(medal(own_picture(film), h, hue(int(re.search(r"\d+", film)[0]))))
    return words.arrange(DOWN, buff=buff)


def main(films) -> None:
    """List the pictures of ``films``."""
    for film in films:
        for title, name in plan(film).items():
            print(f"{film}  {name:18} {title}")


if __name__ == "__main__":
    main(sys.argv[1:])
