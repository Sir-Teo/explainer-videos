from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych46.common import *  # noqa: F403


class Utility(VoiceoverScene):
    def construct(self):
        self.card()
        self.gumbel()
        self.mcfadden()

    def card(self):
        card = chapter_card(4, r"Random utility", r"Where does the logit come from?", lit={1974: r"McFadden"},
                            part=PART, scale=("person", "society"), marr=("what", "how"))
        with self.voiceover("Chapter four. Random utility."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def gumbel(self):
        d = load("gumbel")
        head = heading(r"Gumbel noise gives the logit")
        eqs = VGroup(
            MathTex(r"U_j = V_j + \varepsilon_j, \qquad \varepsilon_j \sim \text{Gumbel, independent}", font_size=34,
                    color=WHITE),
            MathTex(r"P(j \text{ chosen}) = P(U_j > U_k \ \forall k) = \frac{e^{V_j}}{\sum_k e^{V_k}}", font_size=36,
                    color=MODEL),
        ).arrange(DOWN, buff=0.4).move_to([-3.1, 1.4, 0])
        A = axes([0.3, 3.7], [0, 0.6], x_length=4.6, y_length=2.4, xticks=None, yticks=[0, 0.25, 0.5],
                 yfmt=lambda v: f"{v:g}", ylabel=r"share chosen", center=[-3.4, -1.6, 0], font_size=13)
        xs = np.array([1, 2, 3])
        b1 = bars(A.ax, xs - 0.17, d["sim"], [PERSON] * 3, width=0.3)
        b2 = bars(A.ax, xs + 0.17, d["logit"], [MODEL] * 3, width=0.3)
        names = VGroup(*[label(rf"$V = {v:g}$", font_size=13, color=GREY_A).next_to(A.ax.c2p(i + 1, 0), DOWN, buff=0.1)
                         for i, v in enumerate(d["V"])])
        key = VGroup(label(r"400{,}000 simulated choices", font_size=18, color=PERSON),
                     label(r"logit formula", font_size=18, color=MODEL)).arrange(RIGHT, buff=0.3).next_to(A, UP, buff=0.05)
        rows = rows_of([
            (r"each option's utility is a systematic part, \ from its attributes, \ plus a random part", WHITE),
            (r"if the random parts are independent Gumbel (the law of the largest of many shocks), \ the chance of "
             r"being best is exactly the logit", MODEL),
            (rf"Psyche checks it: \ shares {d['sim'][0]:.3f}, \ {d['sim'][1]:.3f}, \ {d['sim'][2]:.3f} against "
             rf"{d['logit'][0]:.3f}, \ {d['logit'][1]:.3f}, \ {d['logit'][2]:.3f}", PERSON),
            (r"so Luce's axiom and random utility meet: \ the same formula from a mechanism", GOOD),
        ], 6.0, 19, 0.38).move_to([3.4, -0.1, 0])
        tag = psyche_tag(r"\texttt{scaling.gumbel\_choice\_shares}")
        with self.voiceover(
            "Economists reached the same formula by another road. <bookmark mark='a'/> Each option's utility is a "
            "systematic part, from its attributes, plus a random part. <bookmark mark='b'/> If the random parts are "
            "independent and follow the Gumbel distribution, the law of the largest of many shocks, then the chance "
            "that an option is best is exactly the logit. <bookmark mark='c'/> Psyche checks it with four hundred "
            "thousand simulated choices. The shares match the formula to the third decimal. <bookmark mark='d'/> So "
            "Luce's axiom and random utility meet. The same formula, from a mechanism."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(eqs[0]))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]), FadeIn(eqs[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), FadeIn(A), FadeIn(names), FadeIn(key), FadeIn(b1), FadeIn(b2))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def mcfadden(self):
        tag = published_tag(r"McFadden (1974)")
        with self.voiceover(
            "Daniel McFadden made the model a tool. <bookmark mark='a'/> In the conditional logit, utility is a "
            "weighted sum of an option's attributes, such as travel time, cost and walking, with the weights fitted "
            "from people's observed choices. <bookmark mark='b'/> Before the Bay Area's BART rail system opened, his "
            "model of commuters predicted its share of trips. <bookmark mark='c'/> The forecast came close to the "
            "share actually observed, while the engineering forecasts were far too high. <bookmark mark='d'/> The "
            "method spread to transport planning, marketing, energy and health economics, and won him the Nobel "
            "Prize in 2000."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.gear(), D.scales(), h=2.6, w=3.6, buff=0.7), r"the model becomes a tool"),
                B.Panel(B.pair(B.pic("clock"), B.say_(r"$+$", "#FF7A7A"), D.coin_stack(4), B.say_(r"$+$", "#FF7A7A"), B.people(1, "#FF7A7A"), h=1.9, w=2.4), r"time, cost and walking, added up"),
                B.Panel(B.pair(D.locomotive(3.0), B.pic("crystal"), h=2.6, w=3.6, buff=0.7), r"a forecast, before the railway opened"),
                B.Panel(B.pair(B.pic("target"), B.say_(r"vs", "#B79CFF"), B.pic("growth_line"), h=2.2, w=3.0, buff=0.6), r"it came close; the engineers were far too high"),
                B.Panel(B.pair(B.pic("seal"), B.say_(r"2000", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"and it won a Nobel Prize"),
            ], tag=tag)
        self.clear_scene()
