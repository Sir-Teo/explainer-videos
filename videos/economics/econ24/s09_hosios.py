from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ24.common import *  # noqa: F403


class Hosios(VoiceoverScene):
    def construct(self):
        card(self, 8, r"Efficiency: \ the Hosios condition", r"Does the market create the right number of jobs?",
             "Chapter eight. Efficiency: the Hosios condition.", lit={1982: r"Diamond", 1990: r"Hosios"},
             scale=("market",), horizon=("years",))
        self.externalities()
        self.curve()
        self.thick()

    def externalities(self):
        with self.voiceover(
            "Does this market create the right number of jobs? Think about one more vacancy. "
            "<bookmark mark='a'/> When a firm opens it, two things happen to other people. "
            "<bookmark mark='b'/> The unemployed find work a little faster. <bookmark mark='c'/> And other firms "
            "fill their own vacancies a little more slowly: congestion. <bookmark mark='d'/> The firm counts "
            "neither. It counts only the share of the match surplus it will keep, one minus beta. "
            "<bookmark mark='e'/> If workers' share is small, firms keep a lot, and they open too many vacancies "
            "that get in each other's way. <bookmark mark='f'/> If workers' share is large, firms open too few, "
            "and too many people wait unemployed. Somewhere between, the two effects cancel."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.shop(3.0), label("+1", font_size=140, color=JOB), buff=0.9), r"is one more vacancy good for everyone?", E.ACCENT),
                B.Panel(B.row(B.people(3, WORKER, 1.7), D.shop(2.6, color=JOB), B.many(lambda k: D.shop(1.4), 3, 3, 0.2), buff=1.0), r"it touches two other groups", JOB),
                B.Panel(B.then(B.people(3, WORKER, 1.7), D.briefcase(2.4)), r"the unemployed find work a little faster", MATCH),
                B.Panel(B.row(B.many(lambda k: D.shop(1.8), 3, 3, 0.3), B.pic("clock", 2.2), buff=1.0), r"other firms wait a little longer", SEP),
                B.Panel(B.row(D.shop(2.6), B.pic("eye_crossed", 2.6), buff=1.2), r"the firm counts neither", GREY_A),
                B.Panel(B.row(B.donut(0.15, WORKER, says=r"workers"), B.arrow(), B.many(lambda k: D.shop(1.0), 9, 3, 0.15), buff=1.0), r"small worker share: too many vacancies", JOB),
                B.Panel(B.row(B.donut(0.85, WORKER, says=r"workers"), B.arrow(), B.people(8, SEP, 1.1, 4), buff=1.0), r"large worker share: too many waiting", WORKER),
            ])
        self.clear_scene()

    def curve(self):
        h = load("hosios")
        d = load("dmp")
        ax = plane([0, 1], [0.90, 0.965], center=LEFT * 2.2 + DOWN * 0.3, x_length=7.2, y_length=5.0,
                   xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0.90, 0.92, 0.94, 0.96],
                   xlabel=r"the worker's bargaining share $\beta$", ylabel=r"net output a month \ (per member of the "
                   r"labour force)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.2f}", font_size=16)
        line_ = path(ax, h["beta"], h["net"], color=MATCH, width=4)
        k = int(np.argmax(h["net"]))
        peak = dot(ax, h["beta"][k], h["net"][k], color=E.ACCENT, r=0.1)
        drop = seg(ax, d["eta"], 0.90, d["eta"], h["net"][k], color=E.ACCENT, width=2, dashed=True)
        side = VGroup(
            label(r"net output: \\ $(1-u)\,p + u\,b - c\,v$", font_size=21, color=MATCH),
            label(rf"best at $\beta = {h['best']:.2f}$", font_size=24, color=E.ACCENT),
            label(rf"the matching elasticity \\ $\eta = {d['eta']:g}$", font_size=21, color=TIGHT),
            label(r"Hosios, \ 1990: \\ efficient if and only if $\beta = \eta$", font_size=22, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.35)
        tag = published_tag(r"Hosios, RES 57(2) (1990): \ 279--298", corner=DR, font_size=12)
        with self.voiceover(
            "Score the Island's market by what it produces, net of what it spends on searching: output from "
            "everyone employed, plus what the unemployed produce at home, which the benefit stands for, minus the "
            "cost of all the open vacancies. <bookmark mark='a'/> Now vary the worker's bargaining share, and "
            "solve the model again for each. <bookmark mark='b'/> Net output is highest when the share is "
            f"{h['best']:.2f}. <bookmark mark='c'/> That is exactly the elasticity of matches with respect to "
            "unemployment, eta, in the Island's matching function. <bookmark mark='d'/> Arthur Hosios proved in "
            "1990 that this is no coincidence: with constant returns in matching, the decentralized market is "
            "efficient exactly when workers' share of the surplus equals their share in producing matches. "
            "Nothing guarantees that bargaining delivers it."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), FadeIn(side[0]), Create(line_), run_time=2)
            vo.wait_until("a")
            self.play(Indicate(line_, color=WHITE))
            vo.wait_until("b")
            self.play(GrowFromCenter(peak), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Create(drop), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def thick(self):
        dm = load("diamond")
        tag = published_tag(r"Diamond, JPE 90(5) (1982); \ Cooper and John, QJE 103(3) (1988)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "Hosios's result needs constant returns in matching. <bookmark mark='a'/> Diamond's island does not "
            "have them. There, the more people climb, the easier each one finds a trading partner: a thick-market "
            "externality, with increasing returns. <bookmark mark='b'/> That is why it has several equilibria, "
            "and why the one where nobody climbs is a coordination failure. <bookmark mark='c'/> A slump that "
            "nobody chose, and that everyone's pessimism sustains: Russell Cooper and Andrew John showed in 1988 "
            "how many macroeconomic models share this structure. <bookmark mark='d'/> The estimates in chapter five "
            "find roughly constant returns in real labour markets, so most economists treat Diamond's slump as a "
            "possibility to keep in mind, not as the ordinary state of things."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(MathTex(r"2U,\; 2V \;\Rightarrow\; 2M", font_size=130, color=GREY_A), r"Hosios needs constant returns", GREY_A),
                B.Panel(B.row(B.people(2, JOB, 1.8, buff=0.9), B.arrow(), B.people(10, JOB, 1.2, 5, buff=0.12), buff=0.9), r"Diamond's island: the more, the easier", JOB),
                B.Panel(VGroup(Line(LEFT * 4.5, RIGHT * 4.5, stroke_width=8, color=GREY_C), *[VGroup(Dot(LEFT * 4.5 + RIGHT * 9 * e / 0.8, radius=0.22, color=c), label(f"{e:.2f}" if e else "0", font_size=52, color=c).move_to(LEFT * 4.5 + RIGHT * 9 * e / 0.8 + UP * 0.75)) for e, c in zip(dm["equilibria"], (SEP, HOLD, MATCH))]), r"three resting places, and the lowest is a trap", SEP),
                B.Panel(B.row(B.people(5, SEP, 1.7), B.bubble(r"no one's out there", SEP, 46), buff=0.4), r"a slump that pessimism keeps alive", E.ACCENT),
                B.Panel(B.row(D.magnifier(1.3), MathTex(r"2U,\; 2V \;\Rightarrow\; 2M", font_size=100, color=HOLD), buff=0.9), r"the data: a possibility, not the normal case", HOLD),
            ], tag=tag)
        self.clear_scene()
