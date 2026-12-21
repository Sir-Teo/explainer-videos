from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ32.common import *  # noqa: F403


class Stabilizers(VoiceoverScene):
    def construct(self):
        card(self, 6, r"Automatic stabilizers", r"What does the budget do in a recession without anyone deciding "
             r"anything?", "Chapter six. Automatic stabilizers.", lit={2008: r"the rebates", 2020: r"the cheques"},
             scale=("household", "nation"), horizon=("a quarter", "a year"))
        self.series()
        self.cheques()

    def series(self):
        S = load("stabilizers")
        yrs = np.array(S["years"])
        ax = plane([1948, 2026], [-16, 10], center=LEFT * 1.6 + DOWN * 0.3, x_length=8.8, y_length=4.8,
                   xticks=[1950, 1970, 1990, 2010], yticks=[-15, -10, -5, 0, 5, 10], ylabel=r"percent",
                   xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:+.0f}" if v else "0", font_size=15)
        zero = seg(ax, 1948, 0, 2026, 0, GREY_C, 1.5)
        dline = path(ax, yrs, S["deficit"], DEBT, 3.2, smooth=False)
        uline = path(ax, yrs, S["unemp"], INFL, 3.2, smooth=False)
        side = VGroup(
            label(r"purple: \ the federal surplus, \\ \% of GDP \ (below zero: \ deficit)", font_size=18,
                  color=DEBT),
            label(r"red: \ unemployment, \ \%", font_size=18, color=INFL),
            label(rf"each point of unemployment: \\ the balance worsens about {abs(S['slope']):.1f} points",
                  font_size=18, color=E.ACCENT),
            label(rf"2009: \ {S['d2009']:.1f}\%; \ 2020: \ {S['d2020']:.1f}\%", font_size=18, color=DEBT),
            label(r"taxes fall and benefits rise \\ on their own: \ the stabilizers", font_size=19, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).to_edge(RIGHT, buff=0.3)
        tag = data_tag(r"OMB and BLS, \ via FRED", corner=DR, font_size=12)
        with self.voiceover(
            "Much of fiscal policy needs no decision at all. <bookmark mark='a'/> Here is the federal budget "
            "balance since 1948, as a share of GDP, <bookmark mark='b'/> and unemployment. They are close to mirror "
            "images. <bookmark mark='c'/> On average, each point of extra unemployment has come with a budget "
            f"balance about {abs(S['slope']):.1f} points worse in the same year. <bookmark mark='d'/> In 2009 the "
            f"deficit reached {abs(S['d2009']):.1f} percent of GDP, in 2020 {abs(S['d2020']):.1f}. Part of each was "
            "decided: stimulus laws. <bookmark mark='e'/> Part happened automatically: income and profit taxes "
            "fall when incomes fall, and unemployment benefits rise. Those automatic stabilizers cushion spending "
            "without waiting for Congress."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(zero), FadeIn(tag), run_time=0.6)
            vo.wait_until("a")
            self.play(Create(dline), FadeIn(side[0]), run_time=2)
            vo.wait_until("b")
            self.play(Create(uline), FadeIn(side[1]), run_time=2)
            for mk, s_ in zip("cde", side[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(s_))
        self.clear_scene()

    def cheques(self):
        tag = published_tag(r"Johnson, \ Parker and Souleles, \ \emph{AER} 96(5) (2006); \ Parker, \ Souleles, \ "
                            r"Johnson and McClelland, \ \emph{AER} 103(6) (2013); \ Part 22", corner=DR, font_size=16)
        with self.voiceover(
            "And then there are the cheques, from Part 22. <bookmark mark='a'/> In 2001 and in 2008, households "
            "spent a sizeable share of their rebates within months of receiving them. <bookmark mark='b'/> The "
            "dates of the payments were set by the last digits of social security numbers, effectively at random, "
            "so households who were paid early can be compared with those paid later. <bookmark mark='c'/> A "
            "cheque in a slump stimulates spending, <bookmark mark='d'/> which is evidence against the full "
            "Ricardian equivalence the next chapters examine."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.capitol(2.4), B.arrow(), D.note_bill(3.0), buff=0.9), r"the cheques, from Part 22", E.ACCENT),
                B.Panel(B.row(D.note_bill(2.6), B.arrow(), D.cart(2.6), buff=0.9), r"2001, 2008: a good share spent within months", SPEND),
                B.Panel(B.row(B.pic("dice", 2.2), B.named(D.note_bill(2.0), r"paid early", OUTPUT, 44), label(r"vs", font_size=60), B.named(D.note_bill(2.0), r"paid later", GREY_A, 44), buff=0.8), r"dates by the last digits: as good as a lottery", OUTPUT),
                B.Panel(B.row(D.note_bill(2.6), B.arrow(), D.shop(2.8), buff=0.9), r"a cheque in a slump does stimulate", OUTPUT),
                B.Panel(B.row(D.person(2.3, color=TAX), B.crossed(B.bubble(r"I'll save it all for the tax", TAX, 50)), buff=0.4), r"so people don't save it all, as theory had it", HOLD),
            ], tag=tag)
        self.clear_scene()
