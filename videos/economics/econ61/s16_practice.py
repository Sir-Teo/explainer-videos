from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ61.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ economists in tech", r"What does the job look like, \ and what does an "
             r"economist add to a room of engineers?", "Chapter fourteen. In practice: economists in tech.",
             lit={2019: r"Athey and Luca"}, scale=("firm",), horizon=("a day", "a year"))
        self.roles()
        self.questions()

    def roles(self):
        cards = point_cards([
            (r"market design", r"prices, \ fees, \ auctions, \ matching and ranking rules: \ chapters two to six",
             PLAT, "puzzle"),
            (r"measurement", r"experiments and their pitfalls, \ demand and supply estimated from the platform's "
             r"own records: \ chapters seven to ten", TEST, "ab"),
            (r"forecasting and planning", r"how many drivers next Friday, \ how much server capacity next year, \ "
             r"what a change will do before it ships", RIDER, "crystal"),
            (r"policy", r"antitrust, \ privacy, \ labour law: \ the economist who can say what a rule will do to "
             r"both sides", SURGE, "gavel"),
        ], width=12.6, cols=2, font_size=20, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"what economists do inside technology companies", font_size=30, color=E.ACCENT).to_edge(
            UP, buff=0.5)
        tag = published_tag(r"Athey and Luca, \ `Economists (and Economics) in Tech Companies', \ Journal of "
                            r"Economic Perspectives 33(1) (2019)", corner=DL, font_size=12)
        with self.voiceover(
            "Over the past two decades technology companies have become large employers of PhD economists. Susan "
            "Athey and Michael Luca, both of whom have done the work, describe what they do. <bookmark mark='a'/> "
            "Market design: the prices, fees, auctions, matching and ranking rules of chapters two to six. "
            "<bookmark mark='b'/> Measurement: experiments and their pitfalls, and demand and supply estimated "
            "from the platform's own records. <bookmark mark='c'/> Forecasting and planning: how many drivers "
            "next Friday, what a change will do before it ships. <bookmark mark='d'/> And policy: what an "
            "antitrust remedy, a privacy rule or a labour law will do to both sides of the market."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for k, mk in enumerate("abcd"):
                vo.wait_until(mk)
                self.play(FadeIn(cards.cards[k], shift=UP * 0.1))
        self.clear_scene()

    def questions(self):
        with self.voiceover(
            "What does an economist add to a room of engineers and data scientists, who can all run a regression? "
            "Three questions, asked of every number. <bookmark mark='a'/> Is it caused, or only correlated? The "
            "advertising dashboard of chapter seven was precise and wrong. <bookmark mark='b'/> What does the "
            "other side of the market do? The commission worked through drivers' waits, and the A/B test of "
            "chapter nine counted rides stolen from the control group. <bookmark mark='c'/> And whose welfare is "
            "it? The platform's take, the riders' surplus and the drivers' are different numbers, and so is the "
            "value of a service nobody pays for. <bookmark mark='d'/> Engineers are superb at optimizing a "
            "metric. The economist's job is to ask whether it is the right one."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[B.note_(str(k), E.ACCENT, 110, 2.0) for k in range(1, 4)], buff=0.8), r"three questions, asked of every number", E.ACCENT),
                B.Panel(B.row(B.pic("scatter", 2.0), label(r"$\neq$", font_size=140), B.named(B.row(D.newspaper(1.4), B.arrow(0.9), D.cart(1.4), buff=0.2), r"caused?", AD, 50), buff=0.9), r"1. caused, or only correlated?", AD),
                B.Panel(B.row(B.people(2, RIDER, 1.4), D.phone(1.9), D.car(2.5, color=DRIVER), B.pic("clock", 1.6), buff=0.7), r"2. what does the other side do?", DRIVER),
                B.Panel(B.row(*[B.named(m, t, c, 46) for m, t, c in ((D.phone(1.9), r"the platform", PLAT), (D.person(1.8, color=RIDER), r"riders", RIDER), (D.car(2.2, color=DRIVER), r"drivers", DRIVER))], buff=1.2), r"3. and whose welfare is it?", GAIN),
                B.Panel(B.row(B.pic("gauge_face", 2.2), D.magnifier(1.1), label("?", font_size=180, color=E.ACCENT), buff=0.9), r"others optimize the metric. is it the right one?", E.ACCENT),
            ])
        self.clear_scene()
