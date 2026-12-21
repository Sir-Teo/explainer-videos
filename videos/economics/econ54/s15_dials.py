from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ7.s15_dials import dial_rows, status_head
from videos.economics.econ54.common import *  # noqa: F403


class Dials(VoiceoverScene):
    def construct(self):
        card(self, 13, r"The Dials: \ how averse to risk?", r"Why do careful methods disagree about one number?",
             "Chapter thirteen. The Dials: how averse to risk?",
             lit={2002: r"Holt and Laury", 2006: r"Chetty", 2025: r"Elminejad, Havranek and Irsova"},
             scale=("person", "household"), horizon=("a year", "a century"))
        self.risk()
        self.why()
        self.patience()

    def risk(self):
        dial = dials.DIALS["risk_aversion"]
        head = status_head(dial, r"relative risk aversion \ (from Parts 7, 22 and 23)")
        frame, rows = dial_rows(dial, -1, np.log10(20), [0.1, 0.3, 1, 3, 10], r"$\gamma$ \ (log scale)", top=2.45,
                                step=0.41, log=True, fmt="{:.1f}")
        tag = published_tag(r"the dial's record: \ explainer/economics/dials.py", corner=DR, font_size=12)
        with self.voiceover(
            "Chapter nine borrowed a number from the Dial of relative risk aversion. Here is the Dial. <bookmark "
            "mark='a'/> Laboratory gambles over a few dollars give a fraction of one. Consumption and labour supply "
            "give about one. Finance's Euler equations give two to seven. Surveys of gambles over lifetime income "
            "give four. The calibrations that fit asset prices need ten or more. <bookmark mark='b'/> The status is "
            "contested, and after this part we can say why."
        ) as vo:
            self.play(FadeIn(head), FadeIn(frame), FadeIn(tag))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.2), run_time=3.5)
            vo.wait_until("b")
            self.play(Indicate(head[1], color=WHITE))
        self.clear_scene()

    def why(self):
        with self.voiceover(
            "Each method leans on different facts, exactly as the sensitivity matrix showed for one estimate. "
            "<bookmark mark='a'/> The laboratory uses small gambles, where any smooth utility function should be "
            "nearly indifferent to risk, so whatever aversion people show there cannot be the curvature of "
            "utility over wealth, which is Matthew Rabin's point from Part seven. <bookmark mark='b'/> Labour "
            "supply and consumption use how hours and spending respond to wages and windfalls. <bookmark mark='c'/> "
            "Finance uses how returns move with consumption. <bookmark mark='d'/> Surveys use gambles over a "
            "lifetime's income that nobody is actually offered. <bookmark mark='e'/> Put one parameter, gamma, "
            "into a model that is not quite right, and each set of facts asks for its own value. <bookmark "
            "mark='f'/> It is the J-test's rejection from Chapter four, at the scale of a whole field: the "
            "conditions cannot all hold with a single number."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("gauge_face", 2.8), B.say_(r"$\gamma$", CAUTION, 190), buff=1.0), r"each method leans on different facts", E.ACCENT),
                B.Panel(B.row(B.pic("dice", 2.0), B.coins(2, 0.9), B.arrow(), B.crossed(B.plot((lambda x: 0.9 * x ** 0.4, CAUTION), w=2.6, h=1.8)), buff=0.7), r"small gambles: not the curve of utility", CAUTION),
                B.Panel(B.row(B.pic("clock", 1.9), D.note_bill(2.4), D.cart(2.0), buff=1.0), r"work and spending, after a raise or a windfall", GAIN),
                B.Panel(B.row(D.certificate(2.6, title="SHARE"), D.cart(2.0), buff=1.0), r"finance: returns that move with consumption", MODEL),
                B.Panel(B.row(B.pic("clipboard", 2.2), B.pic("dice", 2.0), B.many(lambda j: B.coins(5, 1.1), 3, 3, 0.2), buff=0.8), r"surveys: a lifetime's income, never truly at stake", DATA),
                B.Panel(B.row(*[B.say_(r"$\gamma$", c, 90 + 40 * k) for k, c in enumerate((GAIN, DATA, MODEL, CAUTION))], buff=1.0, edge=DOWN), r"a model not quite right: a value for each", CAUTION),
                B.Panel(B.row(B.say_(r"$J$", ERR, 190), B.crossed(B.say_(r"one $\gamma$", GREY_B, 100)), buff=1.2), r"chapter 4's rejection, for a whole field", ERR),
            ])
        self.clear_scene()

    def patience(self):
        dial = dials.DIALS["dynamic_beta"]
        head = status_head(dial, r"the discount factor of a dynamic decision maker \ (from Part 44)")
        frame, rows = dial_rows(dial, 0.9, 1.0, [0.9, 0.925, 0.95, 0.975, 1.0], r"monthly discount factor", top=1.2,
                                step=0.9, fmt="{:.4f}")
        meaning = wrapped_label(tex_safe(dial.meaning), 12.0, 18, GREY_A).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "The other dial this part speaks to has a status of its own. <bookmark mark='a'/> When Part forty-four "
            "estimated Rust's buses, the likelihood barely moved among patient discount factors: it could rule out "
            "myopia, and little else. <bookmark mark='b'/> Not identified is a status a dial can have, and an honest "
            "one. The usual practice is to fix the discount factor by assumption and say so, which is calibration, "
            "chosen because estimation could not do better."
        ) as vo:
            self.play(FadeIn(head), FadeIn(frame), FadeIn(rows))
            vo.wait_until("a")
            self.play(Indicate(rows[0], color=WHITE, scale_factor=1.02))
            vo.wait_until("b")
            self.play(FadeIn(meaning), Indicate(head[1], color=WHITE))
        self.clear_scene()
