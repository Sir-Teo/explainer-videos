from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ11.common import *  # noqa: F403

GAMES = (
    ("coordination", r"coordination", (r"east quay", r"west quay"), r"which side of the road, \ which plug: \\ any "
     r"convention will do, \ if everyone keeps it", COOP),
    ("battle", r"the battle of the sexes", (r"regatta", r"market"), r"agree on something, \ but each prefers \\ a "
     r"different something", ANA),
    ("chicken", r"chicken", (r"dare", r"swerve"), r"two cars, \ one lane: \ each wants \\ the other to give way",
     DEFECT),
    ("stag", r"the stag hunt", (r"stag", r"hare"), r"the big prize needs both; \\ the safe one needs nobody", EQ),
)


class Grammar(VoiceoverScene):
    def construct(self):
        card(self, 4, r"Coordination, \ the battle of the sexes, \ chicken \ and the stag hunt", r"How much of social "
             r"life fits into a two-by-two table?", "Chapter four. Coordination, the battle of the sexes, chicken "
             "and the stag hunt.", lit={1755: r"Rousseau's stag hunt"}, scale=("person", "nation"))
        self.four()
        self.lessons()

    def four(self):
        gr = load("grammar")
        tiles = VGroup()
        for key, name, acts, gloss, col in GAMES:
            g = gr[key]
            mat = matrix(g["A"], g["B"], acts, acts, row_name="", col_name="", cell_w=1.45, cell_h=0.7,
                         font_size=22, labels_size=16, highlight=[tuple(c) for c in g["pure"]])
            title = label(name, font_size=22, color=col)
            gl = label(gloss, font_size=16, color=GREY_A)
            tile = VGroup(title, mat, gl).arrange(DOWN, buff=0.18)
            tiles.add(tile)
        tiles.arrange_in_grid(rows=2, cols=2, buff=(0.9, 0.35)).move_to(DOWN * 0.1)
        if tiles.height > 7.3:
            tiles.scale_to_fit_height(7.3)
        note_ = label(r"gold frames: \ the pure equilibria", font_size=17, color=EQ).to_corner(DR, buff=0.25)
        tag = island_tag(corner=DL, font_size=15)
        with self.voiceover(
            "Four small games describe a surprising amount of social life. In a coordination "
            "game, both players simply want to match. The Island's boats can tie up at the east quay or the west, and "
            "it matters only that everyone uses the same one. Which side of the road to drive on is the same game. "
            "There are two equilibria, and history picks between them. <bookmark mark='b'/> The battle of the sexes "
            "adds a quarrel: both want to match, but each prefers a different meeting place. "
            "<bookmark mark='c'/> In chicken, two drivers race toward each other in one lane. Each wants the other to "
            "swerve; if neither does, both crash. The equilibria are the outcomes where exactly one swerves. "
            "<bookmark mark='d'/> And in Rousseau's stag hunt, two hunters can catch a stag only together, while "
            "either can catch a hare alone. Both hunting the stag is an equilibrium, and so is both settling for "
            "hares."
        ) as vo:
            self.play(FadeIn(tag), FadeIn(note_), FadeIn(tiles[0], shift=UP * 0.1))
            for mk, t in zip("bcd", tiles[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(t, shift=UP * 0.1))
        self.clear_scene()

    def lessons(self):
        wheel = VGroup(Circle(radius=0.7, stroke_width=16, color=GREY_B), *[Line([0, 0, 0], [0.62 * np.cos(a), 0.62 * np.sin(a), 0], stroke_width=12, color=GREY_B) for a in (0.0, 2.1, 4.2)], Dot(radius=0.18, color=GREY_B))
        stag = VGroup(Ellipse(width=1.9, height=0.8, stroke_width=0, fill_color="#C48A4A", fill_opacity=1), Polygon([0.65, 0.1, 0], [1.05, 0.85, 0], [1.3, 0.8, 0], [0.98, -0.05, 0], stroke_width=0, fill_color="#C48A4A", fill_opacity=1), Ellipse(width=0.62, height=0.32, stroke_width=0, fill_color="#C48A4A", fill_opacity=1).move_to([1.35, 0.88, 0]), *[Line([x, -0.25, 0], [x, -1.05, 0], stroke_width=11, color="#A8733A") for x in (-0.7, -0.45, 0.45, 0.7)], *[Line(a, b, stroke_width=6, color="#F3EFE2") for a, b in (([1.2, 1.0, 0], [0.85, 1.7, 0]), ([1.02, 1.35, 0], [0.65, 1.4, 0]), ([1.3, 1.0, 0], [1.5, 1.75, 0]), ([1.4, 1.38, 0], [1.8, 1.5, 0]))])
        with self.voiceover(
            "Each teaches something. <bookmark mark='a'/> Most games worth studying have more than one equilibrium, "
            "and the theory says which outcomes are stable, not which one people will reach. "
            "<bookmark mark='b'/> In the stag hunt, the better equilibrium is the riskier one: hunt the stag and your "
            "partner wanders off, and you go hungry. It needs trust. <bookmark mark='c'/> In chicken, the player who "
            "can commit wins, if the commitment is visible: the classic image is a driver who throws the "
            "steering wheel out of the window. <bookmark mark='d'/> And conventions, standards, even money, are "
            "equilibria of coordination games that someone, or history, chose. <bookmark mark='e'/> How people find "
            "one equilibrium among many is the subject of chapters ten and eleven."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(*[B.note_(str(k), EQ, 90, 1.7) for k in range(1, 5)], buff=0.6), r"each game teaches something", E.ACCENT),
                B.Panel(B.row(B.pic("two_paths", 2.4), B.pic("lock", 1.6), B.pic("lock", 1.6), label("?", font_size=160, color=E.ACCENT), buff=0.8), r"most games have several stable outcomes. which one?", EQ),
                B.Panel(B.row(D.person(2.0, color=ANA), stag, D.person(2.0, color=BO), label("?", font_size=160, color=DEFECT), buff=0.7), r"stag hunt: the better outcome needs trust", COOP),
                B.Panel(B.row(D.car(2.8), wheel, B.arrow(1.4), D.car(2.8, "#E5534B").flip(), buff=0.6), r"chicken: throw the wheel out, where they can see it", DEFECT),
                B.Panel(B.row(D.note_bill(2.4), B.pic("matching", 1.9), B.pic("speech", 1.8), buff=0.9), r"conventions, standards, even money: all coordination", EQ),
                B.Panel(B.row(B.pic("maze", 2.4), B.people(6, LEVEL, 1.0, 3), buff=0.9), r"how do people find one? chapters 10 and 11", LEVEL),
            ])
        self.clear_scene()
