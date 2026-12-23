from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ10.common import *  # noqa: F403

CRUSOE = island.CAST["crusoe"].color


class Durable(VoiceoverScene):
    def construct(self):
        card(self, 9, r"Durable goods and the Coase conjecture", r"Can a monopolist of a good that lasts charge a "
             r"monopoly price?", "Chapter nine. Durable goods and the Coase conjecture.", lit={1972: r"Coase on durability"},
             horizon=("a year", "a decade"))
        self.temptation()
        self.prices()
        self.remedies()

    def temptation(self):
        tag = published_tag(r"Coase, Journal of Law and Economics 15(1) (1972)", corner=DR, font_size=16)
        with self.voiceover(
            "In 1972 Ronald Coase noticed a problem for any monopolist of something that lasts. "
            "<bookmark mark='a'/> Crusoe now sells boats, which last for years. Buyers value one at anything from "
            "nothing to a thousand dollars, evenly spread. <bookmark mark='b'/> Selling once, his best price would "
            "be five hundred dollars, to the top half. <bookmark mark='c'/> But next season the buyers who valued a "
            "boat at less than five hundred are still there, and selling to them at a lower price would earn him "
            "more. <bookmark mark='d'/> The buyers know it. So even buyers who would pay five hundred wait for the "
            "cut. <bookmark mark='e'/> Crusoe is competing with his own future self, and the faster he can cut his "
            "price, the fiercer that competition is."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.4, color=GREY_A), D.sailboat(2.2), B.pic("hourglass", 2.2), buff=0.8), r"Coase, 1972: what if it lasts?", E.ACCENT),
                B.Panel(B.plot((lambda x: 0.9 * (1 - x), BO), names=((r"\$1{,}000", 0.14, 1.0, BO), (r"\$0", 1.0, 0.03, BO))), r"what buyers would pay for a boat", BO),
                B.Panel(B.row(D.price_tag("$500", 2.6), B.arrow(), B.people(8, PROFIT, 1.2, 8, lit=(0, 1, 2, 3), other=GREY_D), buff=0.7), r"sold once: the top half buys", PROFIT),
                B.Panel(B.row(B.people(4, GREY_B, 1.4), B.arrow().flip(), D.price_tag("$250", 2.4), buff=0.8), r"next season the rest still want one (an example)", GREY_A),
                B.Panel(B.row(D.person(2.4, color=TOWN), B.bubble(r"I'll wait for the cut", TOWN, 52), buff=0.4), r"and the buyers know it", TOWN),
                B.Panel(B.row(B.named(D.person(2.2, color=HOLD), r"now", GREY_A, 44), label(r"vs", font_size=70), B.named(D.person(2.2, color=HOLD), r"next season", GREY_A, 44), buff=1.2), r"competing with your future self", HOLD),
            ], tag=tag)
        self.clear_scene()

    def prices(self):
        d = load("durable")
        rows = d["rows"]
        ax = plane([-0.6, 4.6], [0, 0.55], center=LEFT * 2.9 + DOWN * 0.3, x_length=6.4, y_length=5.0,
                   xticks=[0, 1, 2, 3, 4], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], xlabel=r"price changes a year",
                   ylabel=r"first price, \ \$ thousands", font_size=17,
                   xfmt=lambda v: {0: "1", 1: "4", 2: "12", 3: "52", 4: "365"}.get(int(round(v)), ""))
        a = ax.ax
        static = DashedLine(a.c2p(-0.6, 0.5), a.c2p(4.6, 0.5), color=PROFIT, stroke_width=2)
        sl = label(r"monopoly price, \ selling once", font_size=18, color=PROFIT).next_to(a.c2p(2.0, 0.5), UP,
                                                                                         buff=0.08)
        bars = VGroup(*[Rectangle(width=0.5, height=max(a.c2p(0, r["first_price"])[1] - a.c2p(0, 0)[1], 1e-3),
                                  stroke_width=0, fill_color=CRUSOE, fill_opacity=0.85).move_to(a.c2p(k, 0),
                                                                                              aligned_edge=DOWN)
                        for k, r in enumerate(rows)])
        nums = VGroup(*[label(rf"\${1000 * r['first_price']:.0f}", font_size=18, color=CRUSOE).next_to(b, UP,
                                                                                                    buff=0.06)
                        for b, r in zip(bars, rows)])
        side = VGroup(
            flush(r"Agora: \ buyers who can wait, \ a seller who can't commit, \\ 10\% a year discounting, \ thirty "
                  r"years of selling", font_size=21),
            label(rf"one price change a year: \ the first price is \${1000 * rows[0]['first_price']:.0f}", font_size=22,
                  color=CRUSOE),
            label(rf"daily: \ \${1000 * rows[-1]['first_price']:.0f}", font_size=22, color=CRUSOE),
            flush(r"as price changes come faster, \ the price falls toward cost: \\ the Coase conjecture", font_size=22,
                  color=E.ACCENT),
            flush(r"proved in versions by Stokey (1981), \ Bulow (1982), \\ and Gul, Sonnenschein and Wilson (1986)",
                  font_size=19, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        tag = agora_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Agora solves the game: buyers who can wait, a seller who can't promise not to cut, money discounted at "
            "ten percent a year, and thirty years of selling. <bookmark mark='a'/> If Crusoe can change his price "
            "only once a year, his first price is two hundred and thirty-nine dollars, less than half the one-off "
            "monopoly price. <bookmark mark='b'/> Quarterly, a hundred and thirty-nine; monthly, eighty-eight; "
            "weekly, forty-nine; daily, thirty. <bookmark mark='c'/> The more often he can cut, the lower his "
            "price starts, heading toward his cost. Coase conjectured that in the limit a monopolist of a durable "
            "good has no power at all, <bookmark mark='d'/> and versions of the conjecture were proved by Nancy "
            "Stokey, Jeremy Bulow, and Faruk Gul, Hugo Sonnenschein and Robert Wilson."
        ) as vo:
            self.play(FadeIn(ax), Create(static), FadeIn(sl), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(GrowFromEdge(bars[0], DOWN), FadeIn(nums[0]), FadeIn(side[1]))
            vo.wait_until("b")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars[1:]], lag_ratio=0.4),
                      LaggedStart(*[FadeIn(n_) for n_ in nums[1:]], lag_ratio=0.4), FadeIn(side[2]), run_time=3)
            vo.wait_until("c")
            self.play(FadeIn(side[3]))
            vo.wait_until("d")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def remedies(self):
        with self.voiceover(
            "So a monopolist of something durable looks for ways to tie its own hands. <bookmark mark='a'/> It can "
            "rent instead of selling: a firm that rents has no future self to compete with. <bookmark mark='b'/> It "
            "can commit: limited editions, moulds destroyed after a print run, a promise to refund the difference to "
            "earlier buyers if the price falls. <bookmark mark='c'/> It can make the good last less, as Jeremy Bulow "
            "argued in 1986. <bookmark mark='d'/> Or it can build a reputation for never cutting. "
            "<bookmark mark='e'/> The general lesson: market power needs commitment, and time erodes it."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.6, color=HOLD), B.pic("lock", 2.2), buff=0.9), r"so tie your own hands", E.ACCENT),
                B.Panel(B.row(D.sailboat(2.2), D.price_tag("RENT", 2.6), buff=0.9), r"rent, don't sell", BO),
                B.Panel(B.row(*[B.named(m, t, MR, 42) for m, t in ((D.certificate(2.2, title="1 OF 100"), r"limited editions"), (B.crossed(D.press(1.8)), r"moulds destroyed"), (D.invoice(1.6), r"refunds if it falls"))], buff=1.2), r"commit", MR),
                B.Panel(B.row(B.crossed(D.sailboat(2.2)), B.pic("hourglass", 2.2), buff=1.0), r"make it last less", DWL),
                B.Panel(B.row(D.price_tag("$500", 2.6), B.pic("shield_check", 2.2), buff=0.9), r"or never cut: a reputation", PROFIT),
                B.Panel(B.row(B.note_(r"market power", PROFIT, 54), B.pic("hourglass", 2.0), buff=0.8), r"time erodes it", HOLD),
            ])
        self.clear_scene()
