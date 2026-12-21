from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ29.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ beyond one household and one shock", r"Where does this method go next?",
             "Chapter fifteen. Frontier: beyond one household and one shock.",
             lit={1998: r"Krusell and Smith", 2018: r"Kaplan, \ Moll and Violante"}, scale=("person", "nation"),
             horizon=("a quarter", "a decade"))
        self.limits()
        self.many()
        self.compute()

    def limits(self):
        tag = island_tag(corner=DR, font_size=16)
        with self.voiceover(
            "This part's model made three assumptions to stay solvable. <bookmark mark='a'/> One household stands "
            "for everyone. <bookmark mark='b'/> The economy stays close to its steady state, so a straight-line "
            "approximation will do. <bookmark mark='c'/> And there are only a few state variables. "
            "<bookmark mark='d'/> The frontier is dropping each of them."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[B.note_(t, E.ACCENT, 90, 1.8) for t in "123"], buff=1.2), r"three assumptions keep it solvable", E.ACCENT),
                B.Panel(B.row(D.person(2.6, color=CONS), label("=", font_size=130), B.people(12, GREY_B, 0.9, 6, buff=0.12), buff=0.8), r"1. one household stands for all", CONS),
                B.Panel(B.plot((lambda x: 0.1 + 0.8 * x ** 0.5, GREY_B), (lambda x: 0.1 + 0.8 * (0.63 + 0.79 * (x - 0.4)), TECH)), r"2. near normal, a straight line will do", TECH),
                B.Panel(B.row(*[B.pic("gauge_face", 1.8) for _ in range(2)], buff=0.8), r"3. only a few state variables", VALUE),
                B.Panel(B.row(*[B.crossed(B.note_(t, GREY_B, 90, 1.8)) for t in "123"], buff=1.2), r"the frontier: drop each one", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def many(self):
        tag = published_tag(r"Krusell and Smith, \ \emph{JPE} 106(5) (1998); \ Kaplan, \ Moll and Violante, \ "
                            r"\emph{AER} 108(3) (2018)", corner=DR, font_size=16)
        with self.voiceover(
            "First, many households. <bookmark mark='a'/> In 1998, Per Krusell and Anthony Smith put a whole "
            "distribution of wealth inside the growth model, with households facing their own risks. "
            "<bookmark mark='b'/> To general relief, the aggregate behaved almost as if there were one household. "
            "<bookmark mark='c'/> Twenty years later, Greg Kaplan, Benjamin Moll and Giovanni Violante gave the "
            "model realistic wealth, including the many households who spend what they earn, and found that how "
            "monetary policy works changes: most of its effect runs through income, not interest rates. "
            "<bookmark mark='d'/> Part fifty-two builds these economies."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.people(24, CONS, 0.95, 8, buff=0.16), r"first: many households", CONS),
                B.Panel(B.bars([(v, "", "", CONS) for v in (3.6, 4.4, 3.2, 2.1, 1.3, 0.8, 0.5, 0.3)], width=0.7, buff=0.15), r"1998: a whole distribution of wealth inside (schematic)", CONS),
                B.Panel(B.row(B.people(12, GREY_B, 0.9, 6, buff=0.12), B.say_(r"$\approx$", E.ACCENT, 140), D.person(2.4, color=CONS), buff=0.8), r"to general relief: almost like one", GREY_A),
                B.Panel(B.row(D.bank_building(2.2), VGroup(B.row(B.arrow(2.6, OUTPUT), B.say_(r"income", OUTPUT, 56), buff=0.3), B.row(Arrow(ORIGIN, RIGHT * 1.6, buff=0, stroke_width=5, color=GREY_B), B.say_(r"interest rates", GREY_B, 44), buff=0.3)).arrange(DOWN, buff=0.6, aligned_edge=LEFT), buff=0.8), r"twenty years on: policy works another way", OUTPUT),
                B.Panel(B.row(B.people(12, CONS, 0.9, 6, buff=0.12), B.say_(r"Part 52", GREY_B, 90), buff=1.0), r"builds these economies", GREY_B),
            ], tag=tag)
        self.clear_scene()

    def compute(self):
        tag = published_tag(r"Judd, \ \emph{Numerical Methods in Economics} (1998); \ Den Haan and Marcet (1994)",
                            corner=DR, font_size=16)
        with self.voiceover(
            "Second, solving what has no formula. <bookmark mark='a'/> Global methods find the whole policy "
            "function, not a straight line near the steady state, which matters when the economy is far from "
            "normal. <bookmark mark='b'/> Some limits bind only sometimes, like the zero lower bound on interest "
            "rates or a borrowing limit, and a linear solution cannot see them. <bookmark mark='c'/> New tools, "
            "continuous time, sparse grids, and neural networks trained to be policy functions, handle models with "
            "many states. <bookmark mark='d'/> And every method faces the cake's question: is the answer right? "
            "Part fifty-one answers with Euler-equation errors. <bookmark mark='e'/> That part, Computing "
            "Economies, takes this chapter's tools to their limits."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.laptop(3.2), label("?", font_size=170, color=TECH), buff=0.8), r"second: solving what has no formula", TECH),
                B.Panel(B.plot((lambda x: 0.08 + 0.85 * x ** 0.4, POLICY), (lambda x: 0.08 + 0.85 * (0.69 + 0.69 * (x - 0.4)), GREY_D)), r"the whole function, not a line near normal", POLICY),
                B.Panel(B.plot((lambda x: max(0.12, 0.8 - 1.3 * x), HOLD), names=((r"zero", 1.0, 0.12, GREY_A),)), r"some limits bind only sometimes", HOLD),
                B.Panel(B.row(*[B.named(m, t, TECH, 40) for m, t in ((B.pic("clock", 1.9), r"continuous time"), (B.many(lambda j: Dot(radius=0.09, color=TECH), 25, 5, 0.3), r"sparse grids"), (D.neural_net(2.4), r"neural networks"))], buff=1.2), r"new tools for many states", TECH),
                B.Panel(B.row(D.magnifier(1.3), B.say_(r"right?", E.ACCENT, 110), buff=0.8), r"every method faces the cake's question", E.ACCENT),
                B.Panel(B.row(D.laptop(2.8), B.say_(r"Part 51", GREY_B, 90), buff=1.0), r"computing economies", GREY_B),
            ], tag=tag)
        self.clear_scene()
