from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ28.common import *  # noqa: F403


class Rational(VoiceoverScene):
    def construct(self):
        card(self, 6, r"Rational expectations", r"What if people forecast with the true model?", "Chapter six. "
             r"Rational expectations.", lit={1961: r"Muth", 1972: r"Lucas"}, scale=("person", "nation"),
             horizon=("a year",))
        self.idea()
        self.claims()

    def idea(self):
        tag = published_tag(r"Muth, \ Econometrica 29(3) (1961): \ 315--335", corner=DR, font_size=16)
        with self.voiceover(
            "In 1961 John Muth proposed a different idea, which waited a decade to catch on. "
            "<bookmark mark='a'/> Suppose people's forecasts are the same as the model's own forecasts, given "
            "whatever they know. <bookmark mark='b'/> Expected inflation is then the true conditional expectation "
            "of inflation, using the information available. <bookmark mark='c'/> It follows that forecast errors "
            "are unpredictable. If they ran in a pattern, a smart forecaster would spot it and correct for it. "
            "<bookmark mark='d'/> That is exactly the opposite of the errors of the last chapter, which ran the same "
            "way for fifteen years."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.person(2.6, color=EXPECT), label(r"1961", font_size=130, color=E.ACCENT), buff=1.0), r"John Muth's idea waited a decade", E.ACCENT),
                B.Panel(B.row(D.person(2.2, color=EXPECT), label("=", font_size=130), D.calculator(1.7), buff=0.9), r"suppose people forecast as well as the model", EXPECT),
                B.Panel(MathTex(r"\pi^e_t = \mathbb{E}\,[\pi_t \mid \text{what you know}]", font_size=130, color=EXPECT), r"the best guess, given what you know", EXPECT),
                B.Panel(B.row(B.pic("dice", 2.4), B.crossed(B.plot((lambda x: 0.2 + 0.6 * x, SURPRISE), w=4.0, h=2.4)), buff=1.0), r"so errors have no pattern left in them", SURPRISE),
                B.Panel(B.row(B.bars([(v, "", "", HOLD) for v in (1.2, 2, 1.5, 2.6, 1.8, 2.2)], width=0.6, buff=0.2), B.say_(r"15 years", HOLD, 90), buff=0.9), r"the last chapter's errors all ran one way (schematic)", HOLD),
            ], tag=tag)
        self.clear_scene()

    def claims(self):
        cards = point_cards([
            (r"it does claim", r"no systematic, \ exploitable \\ errors, \ on average", OUTPUT, "crystal"),
            (r"it does not claim", r"that people know everything, \\ or never make mistakes", HOLD, "!brain"),
            (r"its power", r"a policy everyone can foresee \\ is built into expectations", EXPECT, "eye"),
            (r"its weakness", r"how did people learn the model? \\ which model? \ (chapter 16)", INFL, "?"),
        ], width=12.6, cols=2, font_size=22, fill=5.5).move_to(DOWN * 0.1)
        head = label(r"what it claims, \ and what it does not", font_size=32, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Rational expectations is easy to caricature, so be precise. <bookmark mark='a'/> It does claim that "
            "people make no systematic, exploitable errors on average. <bookmark mark='b'/> It does not claim that "
            "people know everything, or that they are never wrong; only that their mistakes are not predictable "
            "from what they already know. <bookmark mark='c'/> Its power is this: a policy that everyone can "
            "foresee is already built into their expectations, and so cannot surprise them. "
            "<bookmark mark='d'/> Its weakness is the question of how people came to know the model, and which "
            "model they believe. The last chapter of this part looks at what surveys say."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
