from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ28.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 16, r"Frontier: \ how people really form expectations", r"What do surveys say about the "
             r"expectations in the models?", "Chapter sixteen. Frontier: how people really form expectations.",
             lit={2018: r"Coibion, Gorodnichenko and Kumar", 2022: r"Weber and coauthors"},
             scale=("person", "firm"), horizon=("a year",))
        self.households()
        self.firms()
        self.open_()

    def households(self):
        X = load("expect")
        ax = plane([1978, 2027], [-3, 15], center=LEFT * 1.8 + DOWN * 0.3, x_length=8.4, y_length=4.8,
                   xticks=[1980, 1990, 2000, 2010, 2020], yticks=[0, 5, 10, 15], ylabel=r"percent",
                   xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=16)
        act = path(ax, X["t"], X["actual"], color=INFL, width=2, smooth=False)
        mi = path(ax, X["t"], X["mich"], color=EXPECT, width=3, smooth=False)
        side = VGroup(
            label(r"gold: \ households' median expectation \\ for the next 12 months", font_size=19, color=EXPECT),
            label(r"red: \ inflation over the past 12", font_size=19, color=INFL),
            label(rf"2010s: \ households expected {X['mich_mean_2010s']:.1f}\%; \\ inflation averaged "
                  rf"{X['cpi_mean_2010s']:.1f}\%", font_size=19, color=HOLD),
            label(r"expectations track recent prices, \\ especially of petrol and groceries", font_size=19,
                  color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.3)
        tag = data_tag(r"University of Michigan Surveys of Consumers; \ BLS: \ CPI; \ via FRED", corner=DR,
                       font_size=12)
        with self.voiceover(
            "The models of this part make strong assumptions about expectations. Since the 2010s, economists have "
            "asked people directly. <bookmark mark='a'/> In gold, the median American household's expectation of "
            "inflation over the next twelve months, from the University of Michigan's survey, since 1978. "
            "<bookmark mark='b'/> In red, inflation over the previous twelve. The gold line follows the red one, "
            "with a lag: households extrapolate. <bookmark mark='c'/> Through the 2010s, households expected about "
            f"{X['mich_mean_2010s']:.0f} percent, while inflation averaged under two. <bookmark mark='d'/> Michael "
            "Weber and his coauthors show that households' expectations are high, widely dispersed, and driven by "
            "the prices they see most often, at the petrol station and the supermarket."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), run_time=0.6)
            vo.wait_until("a")
            self.play(Create(mi), FadeIn(side[0]), run_time=1.5)
            vo.wait_until("b")
            self.play(Create(act), FadeIn(side[1]), run_time=1.5)
            for mk, r_ in zip("cd", side[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(r_))
        self.clear_scene()

    def firms(self):
        tag = published_tag(r"Coibion, \ Gorodnichenko and Kumar, \ AER 108(9) (2018); \ Weber, \ D'Acunto, \ "
                            r"Gorodnichenko and Coibion, \ JEP 36(3) (2022)", corner=DR, font_size=16)
        with self.voiceover(
            "And firms? <bookmark mark='a'/> Olivier Coibion, Yuriy Gorodnichenko and Saten Kumar surveyed firm "
            "managers in New Zealand, the first country to adopt an inflation target. <bookmark mark='b'/> Most "
            "could not say what the target was, and their forecasts of inflation were far apart. "
            "<bookmark mark='c'/> In calm times, keeping track of inflation is not worth the trouble; economists "
            "call it rational inattention. <bookmark mark='d'/> So what central banks announce reaches people "
            "slowly, unless inflation is high enough to notice, which is when it matters most."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.factory(3.0), label("?", font_size=170, color=EXPECT), buff=0.8), r"and firms?", E.ACCENT),
                B.Panel(B.row(B.pic("clipboard", 2.6), B.people(6, GREY_A, 1.2, 3), buff=1.0), r"ask managers in the first country with a target", GREY_A),
                B.Panel(B.row(*[VGroup(B.bubble(t, EXPECT, 46), D.person(1.6, color=GREY_B)).arrange(DOWN, buff=0.35) for t in (r"4\%?", r"no idea", r"8\%?")], buff=0.9), r"most didn't know it (an example)", EXPECT),
                B.Panel(B.row(D.newspaper(2.2), B.pic("eye_crossed", 2.2), D.person(2.2, color=GREY_B), buff=0.8), r"in calm times, why look? rational inattention", GREY_A),
                B.Panel(B.row(D.bank_building(2.4), B.pic("speech", 1.9), B.pic("hourglass", 2.0), B.people(4, GREY_B, 1.3), buff=0.6), r"so announcements reach people slowly", CB),
            ], tag=tag)
        self.clear_scene()

    def open_(self):
        with self.voiceover(
            "The questions still open. <bookmark mark='a'/> If expectations are not rational, which model of them "
            "should policy use? <bookmark mark='b'/> Could a central bank steer expectations by speaking to "
            "households in plain words? <bookmark mark='c'/> Is the Phillips curve flat, hidden or bent, and is the "
            "two percent anchor as safe after 2021 as it was before? <bookmark mark='d'/> And what is the natural "
            "rate of unemployment now, and how would anyone know?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.6), label("?", font_size=170, color=E.ACCENT), buff=0.8), r"still open", E.ACCENT),
                B.Panel(B.row(D.person(2.4, color=EXPECT), B.pic("maze", 2.4), buff=0.9), r"if not rational, then what?", EXPECT),
                B.Panel(B.row(D.bank_building(2.4), B.bubble(r"prices will calm", CB, 46), D.house(2.2), buff=0.5), r"could plain words steer households?", CB),
                B.Panel(B.row(B.named(B.plot((lambda x: 0.4, INFL), w=2.7, h=1.8), r"flat", INFL, 44), B.named(B.pic("eye_crossed", 1.7), r"hidden", INFL, 44), B.named(B.plot((lambda x: 0.12 + 0.75 * max(0, 0.35 - x) / 0.35, INFL), w=2.7, h=1.8), r"bent", INFL, 44), buff=1.0), r"which is the curve?", INFL),
                B.Panel(B.row(B.say_(r"$u^* =\ ?$", UNEMP, 150), D.magnifier(1.1), buff=0.8), r"and how would anyone know?", UNEMP),
            ])
        self.clear_scene()
