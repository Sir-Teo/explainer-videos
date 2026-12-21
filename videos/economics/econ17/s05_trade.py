from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ17.common import *  # noqa: F403


class Trade(VoiceoverScene):
    def construct(self):
        card(self, 4, r"Myerson and Satterthwaite: \ no perfect bargain", r"A buyer and a seller each know only their "
             r"own value. \ Can any rule get every good trade done?", "Chapter four. Myerson and Satterthwaite: no "
             "perfect bargain.", lit={1983: r"Myerson and Satterthwaite; \ Chatterjee and Samuelson"},
             scale=("person",), horizon=("a day",))
        self.square()
        self.subsidy()

    def square(self):
        t = load("trade")
        ax = plane([0, 1], [0, 1], center=LEFT * 2.9 + DOWN * 0.35, x_length=5.0, y_length=5.0,
                   xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.25, 0.5, 0.75, 1],
                   xlabel=r"the seller's cost $c$", ylabel=r"the buyer's value $v$", font_size=16,
                   xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
        a = ax.ax
        eff = Polygon(a.c2p(0, 0), a.c2p(1, 1), a.c2p(0, 1), stroke_width=0, fill_color=STABLE, fill_opacity=0.25)
        dbl = Polygon(a.c2p(0, 0.25), a.c2p(0.75, 1), a.c2p(0, 1), stroke_width=0, fill_color=HELD, fill_opacity=0.45)
        post = Polygon(a.c2p(0, 0.5), a.c2p(0.5, 0.5), a.c2p(0.5, 1), a.c2p(0, 1), stroke_width=2.5,
                       stroke_color=MONEY, fill_opacity=0)
        diag = DashedLine(a.c2p(0, 0), a.c2p(1, 1), color=GREY_B, stroke_width=2)
        ex, sh = t["exact"], t["share"]
        side = VGroup(
            label(r"values and costs: \ uniform from 0 to 1, \\ each known only to its owner", font_size=20,
                  color=GREY_A),
            label(rf"every trade with $v > c$: \ gains {ex['efficient']:.3f} \ (1/6)", font_size=22, color=STABLE),
            label(rf"a posted price of $\tfrac12$: \ {ex['posted']:.3f} \ ({sh['posted'] * 100:.0f}\%)", font_size=22,
                  color=MONEY),
            label(rf"the double auction: \ trade if $v \ge c + \tfrac14$: \\ {ex['double']:.4f} \ "
                  rf"({sh['double'] * 100:.0f}\%)", font_size=22, color=HELD),
            label(r"no voluntary rule that pays for itself, \\ with truthful reports, \ does better", font_size=22,
                  color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.35)
        tag = agora_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Now the simplest market of all: one buyer, one seller, one good. The seller's cost and the buyer's "
            "value are each somewhere between nothing and one, equally likely, and each knows only their own. "
            "<bookmark mark='a'/> Trade is worth doing whenever the value is above the cost: the green triangle. "
            "Done every time, the expected gains are one sixth. <bookmark mark='b'/> A posted price of one half "
            "trades only in the red square, where the cost is below a half and the value above it, and gets three "
            "quarters of the gains. <bookmark mark='c'/> In the double auction, where both name a price and trade "
            "happens at the midpoint if the buyer's is higher, each shades, and in equilibrium they trade only when "
            "the value beats the cost by a quarter: the yellow triangle, eighty-four percent of the gains. "
            "<bookmark mark='d'/> Roger Myerson and Mark Satterthwaite proved in 1983 that no voluntary rule that "
            "pays for itself does better, and none gets every good trade done."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(diag), FadeIn(side[0]), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(eff), FadeIn(side[1]))
            vo.wait_until("b")
            self.play(Create(post), FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(dbl), FadeIn(side[3]))
            vo.wait_until("d")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def subsidy(self):
        tag = published_tag(r"Myerson and Satterthwaite, JET 29(2) (1983); \ Chatterjee and Samuelson, Oper.\ Res.\ "
                            r"31(5) (1983)", corner=DR, font_size=16)
        with self.voiceover(
            "There is a short way to see why. <bookmark mark='a'/> Run Vickrey's rule on both sides at once. "
            "<bookmark mark='b'/> The buyer pays the seller's cost, and the seller receives the buyer's value. "
            "<bookmark mark='c'/> Each now gains the whole surplus of the trade, so the truth is safe for both, and "
            "every good trade happens. <bookmark mark='d'/> But each trade leaves a gap, the value less the cost, "
            "that someone outside must pay. On average that is one sixth: the entire surplus. "
            "<bookmark mark='e'/> By the envelope argument of part sixteen, any rule that gets every trade done "
            "with truthful reports costs the same. <bookmark mark='f'/> So when values are private, bargaining "
            "always wastes some good trades. It is a friction in the market itself, and no designer can remove it."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.person(2.6, color=BO), D.scales(3.0), D.person(2.6, color=DARA), buff=0.8), r"a short way to see why", MECH),
                B.Panel(B.row(B.named(D.person(2.2, color=BO), r"buyer", BO, 40), D.gavel(2.4), B.named(D.person(2.2, color=DARA), r"seller", DARA, 40), buff=1.2), r"Vickrey's rule, on both sides at once", MECH),
                B.Panel(B.bars([(0.35, r"$c$", r"the buyer pays", BO), (0.8, r"$v$", r"the seller receives", DARA)], width=1.8, buff=2.6), r"each faces the other's number", WHITE),
                B.Panel(B.row(B.people(2, STABLE, 2.4), B.pic("shield_check", 2.4), buff=1.2), r"truth is safe, and every good trade happens", STABLE),
                B.Panel(B.row(B.bars([(0.35, r"paid in", "", BO), (0.8, r"paid out", "", DARA)], width=1.5, buff=0.8), label(r"gap: $\frac{1}{6}$", font_size=110, color=MONEY), buff=1.6), r"someone outside must fill the gap", MONEY),
                B.Panel(B.row(*[B.note_(r"any such rule", GREY_B, 36) for _ in range(2)], label(r"$= \frac{1}{6}$", font_size=110, color=MONEY), buff=0.6), r"every efficient, truthful rule costs as much", GREY_A),
                B.Panel(B.row(B.named(D.person(2.0, color=BO), r"worth 60", BO, 40), B.crossed(B.arrow(2.6, GREY_B)), B.named(D.person(2.0, color=DARA), r"costs 50", DARA, 40), buff=0.8), r"so some good trades never happen (an example)", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
