from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ55.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.puzzle()
        self.question()
        self.title()

    def puzzle(self):
        P = load("puzzle")
        h = np.arange(P["h"] + 1)
        ax = plane([0, 48], [-1.4, 0.5], center=LEFT * 1.6 + DOWN * 0.45, x_length=7.8, y_length=4.8,
                   xticks=[0, 12, 24, 36, 48], yticks=[-1.0, -0.5, 0, 0.5], xlabel=r"months after the rise",
                   ylabel=r"consumer prices, \ \% change", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:+.1f}".replace("-", "{-}") if v else "0", font_size=14)
        zero = DashedLine(ax.ax.c2p(0, 0), ax.ax.c2p(48, 0), color=GREY_C, stroke_width=1.2)
        pl, cm = P["plain"]["cpi"], P["commod"]["cpi"]
        b1 = band(ax, h, pl["lo"], pl["hi"], INFL, 0.2)
        c1 = path(ax, h, pl["point"], INFL, 3.0)
        b2 = band(ax, h, cm["lo"], cm["hi"], THEORY, 0.2)
        c2 = path(ax, h, cm["point"], THEORY, 3.0)
        head = label(rf"American data, \ {P['first'][:4]}--{P['last'][:4]}: \ the Federal Reserve raises its rate one "
                     r"point", font_size=24, color=E.ACCENT).to_edge(UP, buff=0.45)
        side = VGroup(
            flush(r"a vector autoregression: \\ production, \ prices, \\ the funds rate, \ 12 months of lags",
                  font_size=18, color=GREY_A),
            flush(rf"orange: \ prices rise, \\ for {P['months_above_zero']} months", font_size=19, color=INFL),
            flush(r"the bank raised rates \\ when it saw inflation coming", font_size=19, color=E.ACCENT),
            flush(r"green: \ add commodity prices, \\ a sign of what the bank saw", font_size=19, color=THEORY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.35)
        tag = data_tag(r"FRED: \ industrial production, \ CPI, \ funds rate, \ PPI all commodities; \ this film's VARs",
                       corner=DR, font_size=12)
        with self.voiceover(
            "In 1992 Christopher Sims ran the most careful vector autoregressions of the day, for five countries, "
            "asking what happens after a central bank raises its rate. We can repeat his American exercise with "
            f"the data in our Data Room: industrial production, consumer prices and the federal funds rate, month by "
            f"month from {P['first'][:4]} to {P['last'][:4]}. <bookmark mark='a'/> Here is what consumer prices do "
            "after a one-point rise in the funds rate. They rise. For "
            f"{P['months_above_zero']} months the price level is higher than it would have been, by up to "
            f"{P['peak_rise']:.2f} percent, and the band around the estimate does not include a fall for more than "
            "a year. <bookmark mark='b'/> Raising rates to fight inflation, it seems, raises inflation. It came to "
            "be called the price puzzle. <bookmark mark='c'/> Sims's own diagnosis was that the Federal Reserve "
            "raised rates when it saw inflation coming, using information the model did not have, so the model "
            "mistook the bank's foresight for the effect of its policy. <bookmark mark='d'/> Give the model a "
            "piece of what the bank saw, commodity prices, which move before consumer prices do, and the puzzle "
            f"shrinks: after {P['commod_cross']} months prices are lower, and after four years "
            f"{abs(P['commod_48']):.1f} percent lower. The data had not changed. The assumption had."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ax), Create(zero), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(FadeIn(b1), Create(c1), FadeIn(side[1]), run_time=2.0)
            vo.wait_until("b")
            self.play(Indicate(c1, color=WHITE, scale_factor=1.0))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(b2), Create(c2), FadeIn(side[3]), run_time=2.0)
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "The question: with one history and no control group, how can anyone say what a policy did? <bookmark "
            "mark='a'/> What can a history of a few series say on its own? <bookmark mark='b'/> What assumptions "
            "turn its correlations into the effect of a policy? <bookmark mark='c'/> How are whole models of the "
            "economy estimated? <bookmark mark='d'/> And which answers survive, whatever the method?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.bank_building(2.2), B.pic("two_paths", 2.2), B.crossed(B.people(3, GREY_B, 1.1)), label("?", font_size=160, color=E.ACCENT), buff=0.7), r"one history, no control group. what did policy do?", E.ACCENT),
                B.Panel(B.plot((lambda x: 0.6 + 0.18 * np.sin(15 * x), OUT), (lambda x: 0.35 + 0.14 * np.sin(12 * x + 2), INFL), (lambda x: 0.2 + 0.1 * np.sin(10 * x + 4), RATE)), r"what can a few series say on their own? (schematic)", DATA),
                B.Panel(B.row(B.pic("scatter", 2.0), label("+", font_size=110), B.pic("key", 1.6), B.arrow(), D.bank_building(1.9), buff=0.7), r"what assumption turns correlation into effect?", E.ACCENT),
                B.Panel(B.row(D.gear(1.0), D.gear(0.65), D.calculator(1.8), label("?", font_size=160, color=E.ACCENT), buff=0.6), r"how are whole models of an economy estimated?", MODEL),
                B.Panel(B.row(*[D.magnifier(0.75) for _ in range(4)], B.arrow(), B.pic("shield_check", 1.8), buff=0.5), r"and which answers survive every method?", TRUTHC),
            ])
        self.clear_scene()

    def title(self):
        F = load("film")
        mini = plane([F["t"][0], F["t"][-1]], [0, 1], x_length=4.2, y_length=1.4)
        v = np.array(F["spread"])
        v = (v - v.min()) / (v.max() - v.min())
        logo = path(mini, F["t"], v, RATE, 2.2, smooth=False)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 55 \ $\cdot$ \ Identifying Macro", font_size=34, color=E.ACCENT)
        VGroup(logo, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part fifty-five: identifying macro."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
