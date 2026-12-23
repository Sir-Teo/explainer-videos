from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ4.common import *  # noqa: F403


class Haavelmo(VoiceoverScene):
    def construct(self):
        card(self, 4, r"Haavelmo: \ identification", r"When can a system of equations be learned from data at all?",
             "Chapter four. Haavelmo: identification.", scale=("market", "nation"), horizon=("decades",))
        self.probability()
        self.counting()

    def probability(self):
        who = history_card(r"1944", r"Trygve Haavelmo, \emph{The Probability Approach in Econometrics}",
                           r"economic data come from a system of equations with random shocks; ask first which of "
                           r"its parameters the data could ever reveal", color=E.ACCENT, width=7.6, font_size=25, pic="dice")
        who.to_corner(UL, buff=0.5)
        cowles = history_card(r"1940s--50s", r"the Cowles Commission, Chicago",
                              r"Koopmans, Marschak, Klein and others: \ systems of equations, \ the rules of "
                              r"identification, \ early models of whole economies", color=E.WORLD, width=7.0,
                              font_size=23, pic="scissors")
        cowles.to_corner(DR, buff=0.5).shift(UP * 0.4)
        nobel = label(r"Nobel prize: \ Haavelmo, 1989", font_size=26, color=E.ACCENT).to_corner(DL, buff=0.6)
        chain = flow_chain([(r"a system of equations with random shocks", E.ACCENT), (r"the data we see", GREY_A),
                            (r"which parameters could the data reveal?", E.ACCENT)], box_w=3.4, box_h=1.2,
                           buff=0.8, font_size=25,
                           pics=["dice", "table", "?"])
        chain.move_to(DOWN * 0.15)
        with self.voiceover(
            "In 1944 a Norwegian economist, Trygve Haavelmo, turned Working's and Wright's insight into a "
            "programme. <bookmark mark='a'/> Economic data, he argued, are produced by a system of equations, each "
            "with random shocks: demand and supply, consumption and investment. Before estimating anything, ask "
            "which of the system's parameters the data could reveal even in principle. That question has a name: "
            "identification. <bookmark mark='b'/> A group of economists at the Cowles Commission in Chicago worked "
            "out its rules, and built some of the first statistical models of whole economies. <bookmark mark='c'/> "
            "Haavelmo received the Nobel prize for it in 1989."
        ) as vo:
            self.play(FadeIn(who, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(chain.boxes[0]))
            self.play(GrowArrow(chain.arrows[0]), FadeIn(chain.boxes[1]))
            self.play(GrowArrow(chain.arrows[1]), FadeIn(chain.boxes[2]))
            vo.wait_until("b")
            self.play(FadeIn(cowles, shift=LEFT * 0.2))
            vo.wait_until("c")
            self.play(FadeIn(nobel))
        self.clear_scene()

    def counting(self):
        with self.voiceover(
            "On the Island the rules are easy to see. <bookmark mark='a'/> Write the two curves with everything "
            "that moves them. <bookmark mark='b'/> The storm appears in supply and is left out of demand, so "
            "demand is identified: the storm can trace it. <bookmark mark='c'/> The feast appears in demand and is "
            "left out of supply, so supply is identified. <bookmark mark='d'/> In a bigger system the rule becomes "
            "a count: each equation needs at least as many variables left out of it as it has variables "
            "determined inside the system, less one. <bookmark mark='e'/> But every exclusion is an assumption: "
            "that storms don't change appetite, that feasts don't change the catch. The data can't confirm them. "
            "The argument of the next forty years was about which assumptions to believe."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.2), B.pic("fish", 2.0), D.magnifier(1.1), buff=0.9), r"what lets data reveal a curve?", E.ACCENT),
                B.Panel(B.row(B.named(D.price_tag("$", 1.6), r"demand: price, feasts", FEAST, 50), B.named(B.pic("fish", 1.6), r"supply: price, storms", STORM, 50), buff=1.8), r"write down everything that moves each", E.ACCENT),
                B.Panel(B.row(D.storm(2.2), B.arrow(), B.plot((lambda x: 0.85 - 0.7 * x, FEAST), w=3.6, h=2.3, names=((r"demand", 0.75, 0.62, FEAST),)), buff=0.9), r"storms move only supply, so they trace demand", FEAST),
                B.Panel(B.row(B.people(5, FEAST, 1.2, 3), B.arrow(), B.plot((lambda x: 0.15 + 0.7 * x, STORM), w=3.6, h=2.3, names=((r"supply", 0.3, 0.72, STORM),)), buff=0.9), r"feasts move only demand, so they trace supply", STORM),
                B.Panel(B.row(B.named(B.many(lambda j: B.crossed(B.note_(r"\quad", GREY_B, 40, 0.9)), 3, 3, 0.25), r"left out of it", GREY_A, 46), label(r"$\geq$", font_size=130), B.named(B.row(B.many(lambda j: B.note_(r"\quad", IVC, 40, 0.9), 3, 3, 0.25), label(r"$-\,1$", font_size=90), buff=0.3), r"determined inside", IVC, 46), buff=0.8), r"in a bigger system, count, for each equation", IVC),
                B.Panel(B.row(B.crossed(B.pic("scatter", 2.0)), B.pic("two_paths", 2.2), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"but what's left out is assumed. data can't confirm it", E.MISS),
            ])
        self.clear_scene()
