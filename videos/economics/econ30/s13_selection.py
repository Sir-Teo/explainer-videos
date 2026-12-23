from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ30.common import *  # noqa: F403


class Selection(VoiceoverScene):
    def construct(self):
        card(self, 11, r"Menu costs and the selection effect", r"Does it matter which prices change?", "Chapter "
             "eleven. Menu costs and the selection effect.", lit={2007: r"Golosov and Lucas"}, scale=("firm",),
             horizon=("a month", "two years"))
        self.idea()
        self.race()

    def idea(self):
        tag = published_tag(r"Golosov and Lucas, \ \emph{JPE} 115(2) (2007); \ Caplin and Spulber, \ \emph{QJE} "
                            r"102(4) (1987)", corner=DR, font_size=16)
        with self.voiceover(
            "Calvo's fairy has a hidden cost. <bookmark mark='a'/> It picks firms at random. "
            "<bookmark mark='b'/> With a real menu cost, a firm reprices when its price has drifted far enough "
            "from where it should be. <bookmark mark='c'/> After a rise in the money supply, the firms that "
            "reprice are the ones furthest below their best price, <bookmark mark='d'/> so the price changes that "
            "happen are large ones, and they do most of the adjusting. <bookmark mark='e'/> Mikhail Golosov and "
            "Robert Lucas called this the selection effect, in 2007. It can make money far less powerful than "
            "Calvo's model says, even with the same number of price changes."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("dice", 2.2), *[D.price_tag("$", 1.5) for _ in range(3)], buff=0.6), r"Calvo's fairy has a hidden cost", E.ACCENT),
                B.Panel(B.row(B.people(10, GREY_B, 1.1, 5, lit=(1, 5, 8), other=GREY_D), buff=1), r"it picks firms at random", STICKY),
                B.Panel(VGroup(B.plot((lambda x: 0.8, GREY_D), (lambda x: 0.2, GREY_D), (lambda x: 0.5 - 0.3 * x if x < 0.98 else 0.5, PRICE)), ), r"a real menu cost: change once you've drifted too far (schematic)", PRICE),
                B.Panel(B.row(D.note_bill(2.0), B.arrow(), B.bars([(1, "", "", GREY_D), (1.6, "", "", GREY_D), (2.6, "", "", GREY_D), (3.8, "", r"furthest behind", PRICE)], width=0.9, buff=0.7), buff=0.8), r"more money: the furthest behind move first", PRICE),
                B.Panel(B.row(B.named(D.price_tag("$", 1.4), r"was", GREY_A, 46), B.arrow(), B.named(D.price_tag("$", 3.0), r"is", PRICE, 46), buff=1.0), r"so the changes are large, and do most of the work", PRICE),
                B.Panel(B.row(B.named(D.note_bill(2.8), r"Calvo", STICKY, 48), label(r"$>$", font_size=120), B.named(D.note_bill(1.4), r"menu costs", PRICE, 48), buff=1.2), r"the selection effect: money may be far weaker (schematic)", PRICE),
            ], tag=tag)
        self.clear_scene()

    def race(self):
        S = load("setters")
        T = island.truths(30)["setters"]
        c, m = np.array(S["calvo"]["pass_through"]), np.array(S["menu"]["pass_through"])
        months = np.arange(1, len(c) + 1)
        ax = plane([0, 24], [0, 1.1], center=LEFT * 2.0 + DOWN * 0.3, x_length=8.0, y_length=4.8,
                   xticks=[0, 6, 12, 18, 24], yticks=[0, 0.25, 0.5, 0.75, 1.0], xlabel=r"months after money rises",
                   ylabel=r"share of the rise passed into prices", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{100 * v:.0f}\\%", font_size=15)
        full = seg(ax, 0, 1, 24, 1, GREY_C, 1.5, dashed=True)
        cl = path(ax, np.concatenate([[0], months]), np.concatenate([[0], c]), CB, 3.5, smooth=False)
        ml = path(ax, np.concatenate([[0], months]), np.concatenate([[0], np.minimum(m, 1.05)]), PRICE, 3.5,
                  smooth=False)
        side = VGroup(
            flush(rf"{T['n']:,} firms; \ {100 * T['freq']:.0f}\% reprice \\ in a normal month, \ in both"
                  .replace(",", "{,}"), font_size=19, color=GREY_A),
            label(rf"money rises {100 * T['shock']:.0f}\%", font_size=19, color=E.ACCENT),
            flush(rf"green: \ Calvo: \ half passed through \\ after {S['half_calvo']} months", font_size=19,
                  color=CB),
            label(rf"gold: \ menu costs: \ after {S['half_menu']} month{'s' if S['half_menu'] != 1 else ''}",
                  font_size=19, color=PRICE),
            flush(rf"output lost: \ {S['real_calvo']:.0f} against {S['real_menu']:.0f} \\ percent-months",
                  font_size=19, color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).to_edge(RIGHT, buff=0.35)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            f"Here is a race between the two, on the Island, with {T['n']:,} firms whose best prices drift "
            "randomly from month to month. <bookmark mark='a'/> In both economies a tenth of firms reprice in a "
            f"normal month. <bookmark mark='b'/> Then money rises by {100 * T['shock']:.0f} percent. "
            "<bookmark mark='c'/> Under Calvo, prices follow slowly: half of the rise has passed into prices after "
            f"{S['half_calvo']} months. <bookmark mark='d'/> Under menu costs, the firms that were already close to "
            "repricing jump at once, and half has passed through within the first month. "
            "<bookmark mark='e'/> Measured as output, or real money, lost along the way, Calvo gives "
            f"{S['real_calvo']:.0f} percent-months, menu costs {S['real_menu']:.0f}. The frequency of price changes "
            "is not enough to know how much money matters; which prices change matters too. Later work, with sales "
            "and multi-product firms, restores much of the effect, and the size of the selection effect is still "
            "argued."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(full), FadeIn(tag), run_time=0.6)
            for mk, r_ in zip("ab", side[:2]):
                vo.wait_until(mk)
                self.play(FadeIn(r_))
            vo.wait_until("c")
            self.play(Create(cl), FadeIn(side[2]), run_time=2)
            vo.wait_until("d")
            self.play(Create(ml), FadeIn(side[3]), run_time=2)
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()
