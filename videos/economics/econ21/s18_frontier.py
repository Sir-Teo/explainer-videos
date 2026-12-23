from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ21.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 16, r"Frontier: \ growth with fewer people", r"If ideas come from people, \ what happens to growth "
             r"when the world's population starts to fall?", "Chapter sixteen. Frontier: growth with fewer people.",
             lit={2019: r"AI and growth", 2022: r"The End of Economic Growth?"}, scale=("world",),
             horizon=("a century",))
        self.empty()
        self.machines()
        self.open_()

    def empty(self):
        s = load("semi")
        tag = published_tag(r"Jones, AER 112(11) (2022): \ 3489--3527, \ abstract", corner=DR, font_size=16)
        with self.voiceover(
            "The semi-endogenous model ends with an unsettling implication. <bookmark mark='a'/> Long-run growth of "
            "ideas is proportional to the growth of the number of researchers, n. <bookmark mark='b'/> In the "
            "long run, that means the growth of population. <bookmark mark='c'/> Fertility in the rich countries is "
            "already below replacement, and the United Nations projects the world's population to peak this century "
            "and then decline, as part nineteen showed. <bookmark mark='d'/> If population shrinks, n turns "
            "negative, the stock of ideas stops growing, and living standards stagnate. "
            "<bookmark mark='e'/> Charles Jones worked this out in 2022: rather than continued exponential growth, "
            "living standards stagnate for a population that vanishes, and even an optimal policy can be caught in "
            "that trap if it begins too late."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.people(5, GREY_B, 1.5), B.pic("light_bulb", 2.0), label("?", font_size=140, color=HOLD), buff=0.8), r"an unsettling implication", E.ACCENT),
                B.Panel(B.row(B.people(6, RESEARCH, 1.2, 3), B.arrow(), B.pic("light_bulb", 2.6), buff=0.9), r"ideas grow as fast as researchers do", IDEA),
                B.Panel(B.row(B.people(24, GREY_B, 0.75, 8, buff=0.12), B.arrow(), B.people(4, RESEARCH, 1.3), buff=0.8), r"and so, in the end, as fast as people", GREY_A),
                B.Panel(B.plot((lambda x: 0.2 + 2.3 * x - 1.9 * x * x if x < 0.95 else 0.67, WHITE)), r"but population will peak, then decline (schematic)", HOLD),
                B.Panel(B.row(B.people(24, GREY_D, 0.75, 8, buff=0.12, lit=(3, 9, 12)), B.pic("light_bulb", 2.2).set_opacity(0.35), buff=1.0), r"then ideas stop, and living standards stall", HOLD),
                B.Panel(B.row(B.pic("hourglass", 2.6), label(r"2022", font_size=120, color=E.ACCENT), buff=1.0), r"Jones: even good policy can come too late", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def machines(self):
        tag = published_tag(r"Aghion, Jones and Jones, in Agrawal, Gans and Goldfarb (eds), \emph{The Economics of "
                            r"Artificial Intelligence} (2019)", corner=DR, font_size=16)
        with self.voiceover(
            "There is an escape, and it is the subject of a later part. <bookmark mark='a'/> The model needs "
            "researchers, not people. <bookmark mark='b'/> If machines can do part of the work of research, the "
            "effective number of researchers can grow even when the population does not. <bookmark mark='c'/> "
            "Philippe Aghion, Benjamin Jones and Charles Jones showed that automating the production of ideas could "
            "raise growth, in some versions without limit. <bookmark mark='d'/> Or growth could be held back by the "
            "tasks machines cannot do, as the slowest sectors set the pace in William Baumol's cost disease. "
            "<bookmark mark='e'/> Part sixty-five takes up the economics of artificial intelligence."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.door(3.2), r"there is an escape", E.ACCENT),
                B.Panel(B.row(D.flask(2.6), B.crossed(D.person(2.4, color=GREY_B)), buff=1.2), r"the model needs researchers, not people", RESEARCH),
                B.Panel(B.row(B.pic("robot_head", 2.4), D.flask(2.2), B.arrow(), B.pic("light_bulb", 2.4), buff=0.8), r"machines could do part of the work", OUTPUT),
                B.Panel(B.plot((lambda x: 0.08 + 0.05 * 2.72 ** (2.9 * x), IDEA)), r"growth could rise, even without limit (schematic)", IDEA),
                B.Panel(B.row(*[B.pic("robot_head", 1.5) for _ in range(3)], D.person(2.0, color=HOLD), B.pic("clock", 1.9), buff=0.5), r"or be held back by what they can't do", HOLD),
                B.Panel(B.row(B.pic("robot_head", 2.6), label(r"Part 65", font_size=100, color=GREY_B), buff=1.0), r"the economics of artificial intelligence", GREY_B),
            ], tag=tag)
        self.clear_scene()

    def open_(self):
        cards = point_cards([
            (r"research productivity", r"why ideas get harder: \\ fishing out, \ or burden of knowledge?", IDEA, "hourglass"),
            (r"misallocation", r"real, \ or measurement error?", WEDGE, "weights"),
            (r"institutions", r"how they change, \\ and how to change them", INST, "capitol"),
            (r"population and AI", r"who, \ or what, \\ will do the research?", RESEARCH, "robot_head"),
        ], width=12.6, cols=2, font_size=23, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"open questions", font_size=34, color=E.ACCENT).to_edge(UP, buff=0.6)
        with self.voiceover(
            "Four questions for a doctoral student. <bookmark mark='a'/> Why ideas get harder to find: the easy "
            "ones fished out, or a growing burden of knowledge that each new researcher must master. "
            "<bookmark mark='b'/> How much measured misallocation is real. <bookmark mark='c'/> How institutions "
            "change, and whether outsiders can help. <bookmark mark='d'/> And who, or what, will do the research of "
            "the next century."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
