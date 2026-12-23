from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ57.common import *  # noqa: F403

ORD = {"1": "first", "2": "second", "3": "third", "4": "fourth"}


class Uncertainty(VoiceoverScene):
    def construct(self):
        card(self, 12, r"Telling people about uncertainty", r"How should a forecaster tell people who want a "
             r"number?", "Chapter twelve. Telling people about uncertainty.",
             lit={1996: r"the Bank of England's fan chart"}, scale=("person", "nation"), horizon=("a year",))
        self.fan()
        self.words()

    def fan(self):
        S = load("score")
        rows = S["rows"]
        f = np.array(S["latest_forecast"], float)
        h = np.arange(len(f))
        q = np.array([r["q"] for r in rows])             # error quantiles: 5, 25, 50, 75, 95
        # the outcome is the forecast minus the error, so the error's upper tail is the outcome's lower tail
        lo95, lo50 = f - q[:, 4], f - q[:, 3]
        hi50, hi95 = f - q[:, 1], f - q[:, 0]
        ax = plane([-0.3, 4.3], [-6, 9], center=LEFT * 2.0 + DOWN * 0.3, x_length=7.6, y_length=5.2,
                   xticks=[0, 1, 2, 3, 4], yticks=[-4, 0, 4, 8], xlabel=r"quarters after the survey",
                   ylabel=r"real GDP growth, \ \% a year", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:+.0f}".replace("-", "{-}") if v else "0", font_size=14)
        z = DashedLine(ax.ax.c2p(-0.3, 0), ax.ax.c2p(4.3, 0), color=GREY_C, stroke_width=1.2)
        b95 = band(ax, h, lo95, hi95, SPF, 0.2)
        b50 = band(ax, h, lo50, hi50, SPF, 0.45)
        cen = path(ax, h, f, WHITE, 3.0, smooth=False)
        side = VGroup(
            flush(rf"white: \ the professional forecasters, \\ {S['latest_survey']} survey", font_size=18,
                  color=WHITE),
            label(r"dark band: \ half of past errors", font_size=18, color=SPF),
            label(r"light band: \ nine in ten", font_size=18, color=SPF),
            flush(r"the bands come from the record, \\ not from a model", font_size=18, color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.35)
        p_neg = []
        for k in range(len(f)):
            e = np.array(rows[k]["fc"]) - np.array(rows[k]["act"])
            p_neg.append(float(np.mean(f[k] - e < 0)))
        tag = data_tag(r"Philadelphia Fed: \ SPF; \ errors against first estimates, \ 1968--2026", corner=DR,
                       font_size=12)
        with self.voiceover(
            "A forecast without its uncertainty invites false confidence. <bookmark mark='a'/> Here is the latest "
            f"professional forecast, from the survey of the {ORD[S['latest_survey'][-1]]} quarter of "
            f"{S['latest_survey'][:4]}: growth of about {f[0]:.1f} percent a year, and about {f[-1]:.1f} a year on. "
            "<bookmark "
            "mark='b'/> Around it, the forecasters' own record: the band holding half of their past errors at each "
            "horizon, <bookmark mark='c'/> and the band holding nine in ten. A year ahead the wider band runs from "
            f"{say_num(lo95[-1], 1)} to {say_num(hi95[-1], 1)} percent. <bookmark mark='d'/> Read that way, the "
            f"record says there is about a {100 * p_neg[-1]:.0f} percent chance that growth a year ahead will be "
            "negative, though the forecast itself will never say so. The Bank of England has drawn its forecasts "
            "this way since 1996, as a fan."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(z), FadeIn(tag))
            vo.wait_until("a")
            self.play(Create(cen), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(b50), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(b95), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def words(self):
        with self.voiceover(
            "How to say it in words? <bookmark mark='a'/> The climate scientists of the IPCC tie their words to "
            "numbers: 'likely' means a probability of at least two in three. <bookmark mark='b'/> Fan charts have "
            "a known weakness: readers look at the centre and ignore the edges; Bernanke judged that they conveyed "
            "little useful information, and recommended scenarios instead. <bookmark mark='c'/> Scenarios have "
            "the opposite weakness: they tell "
            "stories without saying which is likeliest. <bookmark mark='d'/> The practical rule is simple: give the "
            "number, the range, and what would change your mind."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.bubble(r"probably\ldots", GREY_B, 80), label("?", font_size=180, color=E.ACCENT), buff=0.8), r"how do you say it in words?", E.ACCENT),
                B.Panel(B.row(B.bubble(r"likely", NOW, 90), label("=", font_size=130), B.people(3, NOW, 1.5, 3, lit=(0, 1), other=GREY_D), buff=0.8), r"the IPCC's word means at least two in three", NOW),
                B.Panel(B.row(VGroup(*[Polygon([-2.4, 0, 0], [2.4, h, 0], [2.4, -h, 0], stroke_width=0, fill_color=SPF, fill_opacity=0.28) for h in (0.5, 1.0, 1.5)], Line([-2.4, 0, 0], [2.4, 0, 0], color=WHITE, stroke_width=6)), B.pic("eye", 1.4), buff=0.9), r"a fan chart: readers see the middle, and miss the edges (schematic)", SPF),
                B.Panel(B.row(D.sun(0.7), D.storm(1.9), B.pic("cloud", 1.8), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"scenarios: stories, but which is likeliest?", LATEST),
                B.Panel(B.row(*[B.named(m, t, c, 46) for m, t, c in ((label(r"2\%", font_size=110, color=NOW), r"the number", NOW), (label(r"1--3\%", font_size=110, color=SPF), r"the range", SPF), (B.pic("two_paths", 1.7), r"what would change it", E.ACCENT))], buff=1.0), r"say all three (an example)", E.ACCENT),
            ])
        self.clear_scene()
