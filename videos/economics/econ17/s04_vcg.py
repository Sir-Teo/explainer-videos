from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ17.common import *  # noqa: F403

WHO = ("ana", "bo", "chidi", "dara")


class VCG(VoiceoverScene):
    def construct(self):
        card(self, 3, r"Vickrey, \ Clarke and Groves: \ pay for the harm you do", r"Can a rule make everyone tell the "
             r"truth about what a shared project is worth to them?", "Chapter three. Vickrey, Clarke and Groves: pay "
             "for the harm you do.", lit={1961: r"Vickrey", 1971: r"Clarke", 1973: r"Groves"},
             scale=("person", "community"), horizon=("a year",))
        self.bridge()
        self.pivot()
        self.flaws()

    def bars(self, b, ax, values, color_fn):
        a = ax.ax
        g = VGroup()
        for i, v in enumerate(values):
            lo, hi = a.c2p(i - 0.3, min(0, v)), a.c2p(i + 0.3, max(0, v))
            r = Rectangle(width=hi[0] - lo[0], height=max(hi[1] - lo[1], 0.02), stroke_width=0,
                          fill_color=color_fn(i, v), fill_opacity=0.85).move_to((lo + hi) / 2)
            g.add(r)
        return g

    def bridge(self):
        b = load("bridge")
        ax = plane([-0.6, 3.6], [-25, 45], center=LEFT * 2.4 + DOWN * 0.4, x_length=6.6, y_length=5.0, xticks=[],
                   yticks=[-20, 0, 20, 40], ylabel=r"value of the bridge, \ less a quarter of its cost", font_size=16,
                   yfmt=lambda v: f"{v:.0f}")
        a = ax.ax
        zero = Line(a.c2p(-0.6, 0), a.c2p(3.6, 0), color=GREY_B, stroke_width=2)
        net = b["net"]
        bars = self.bars(b, ax, net, lambda i, v: color_of(WHO[i]))
        who = VGroup(*[who_chip(k, 0.45, 16).move_to(a.c2p(i, -21)) for i, k in enumerate(WHO)])
        vals = VGroup(*[label(rf"{v:+.0f}", font_size=18, color=color_of(WHO[i])).next_to(
            bars[i], UP if v >= 0 else DOWN, buff=0.08) for i, v in enumerate(net)])
        side = VGroup(
            flush(rf"a footbridge costs {b['share'] * 4:.0f} shells, \\ {b['share']:.0f} from each of four", font_size=21),
            label(r"worth to them: \ " + r", \ ".join(f"{v:.0f}" for v in b["values"]), font_size=21, color=GREY_A),
            flush(rf"net values add up to {sum(net):+.0f}: \\ build it", font_size=22, color=STABLE),
            flush(r"but ask them, \ and each has a reason to lie: \\ shout if you want it, \ hide if you don't",
                  font_size=20, color=REJECT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.4)
        tag = island_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Back to the island. A footbridge across the creek would cost a hundred shells, twenty-five from each of "
            "four islanders. <bookmark mark='a'/> It is worth sixty to Ana, ten each to Bo and Chidi, and forty to "
            "Dara. Take away each one's share, and this is what the bridge is worth to them, net. "
            "<bookmark mark='b'/> The net values add up to plus twenty, so the bridge is worth building. "
            "<bookmark mark='c'/> But ask them, and each has a reason to lie. Ana, who wants it, should exaggerate; "
            "Bo and Chidi, who would rather keep their shells, should play their values down. Part fifteen's free "
            "riders are back."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(zero), FadeIn(who), FadeIn(side[0]), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(side[1]), *[GrowFromEdge(r, DOWN if v >= 0 else UP) for r, v in zip(bars, net)],
                      FadeIn(vals), run_time=1.8)
            vo.wait_until("b")
            self.play(FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def pivot(self):
        b = load("bridge")
        net = b["net"]
        tag = published_tag(r"Vickrey, J. Finance (1961); \ Clarke, Public Choice 11 (1971); \ Groves, Econometrica "
                            r"41(4) (1973)", corner=DR, font_size=16)
        with self.voiceover(
            "Edward Clarke in 1971 and Theodore Groves in 1973 found a way to make the truth pay, extending "
            "Vickrey's idea. <bookmark mark='a'/> Ask each person what the bridge is worth, and build it if the "
            "reported net values add up to zero or more. <bookmark mark='b'/> Then charge anyone whose report "
            "changes the decision the net loss that change causes everyone else. <bookmark mark='c'/> Without Ana, "
            "the others' net values add up to minus fifteen, and no bridge would be built. <bookmark mark='d'/> So "
            "Ana is pivotal, and pays fifteen shells on top of her share: the harm her wish does to the others. "
            "<bookmark mark='e'/> Nobody else changes the decision, so nobody else pays anything extra. "
            "<bookmark mark='f'/> With this charge, each person's payoff moves one for one with everyone's total net "
            "value, so the best report is the truth, whatever the others say. It is Vickrey's second-price auction "
            "again: pay for the harm you do."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.bubble(r"the truth?", MONEY, 50), B.coins(5, 2.4, color=MONEY), buff=1.0), r"a way to make the truth pay", MECH),
                B.Panel(B.then(B.people(4, MECH, 1.3), label(r"total $\geq 0$?", font_size=64, color=MECH), D.bridge(3.0)), r"build if the values add up", MECH),
                B.Panel(B.row(D.person(2.6, color=MONEY), B.arrow(), B.people(3, REJECT, 1.6), buff=0.8), r"changed the decision? pay for the harm", MONEY),
                B.Panel(B.row(label(rf"${sum(net) - net[0]:+.0f}$", font_size=150, color=REJECT), B.crossed(D.bridge(3.4)), buff=1.4), r"without Ana: no bridge", REJECT),
                B.Panel(B.row(D.person(2.6, color=ANA), B.coins(5, 2.6, color=MONEY), label(rf"{b['tax'][0]:.0f}", font_size=130, color=MONEY), buff=0.8), r"so Ana is pivotal, and pays", MONEY),
                B.Panel(B.row(*[D.person(2.2, color=c) for c in (BO, DARA, FRIDAY)], label(r"0", font_size=130, color=GREY_B), buff=0.7), r"nobody else pays anything extra", GREY_A),
                B.Panel(B.row(D.person(2.4, color=STABLE), label("=", font_size=110), B.people(4, STABLE, 1.5), buff=0.8), r"your gain is everyone's gain: tell the truth", STABLE),
            ], tag=tag)
        self.clear_scene()

    def flaws(self):
        b = load("bridge")
        rows = point_cards([
            (r"the budget", rf"Ana's {b['tax'][0]:.0f} shells can't go back \\ to the islanders, \ or truth fails",
             MONEY, "can"),
            (r"collusion", r"two who lie together \\ can beat the rule", REJECT, "p2"),
            (r"tiny revenue", r"in some auctions, \\ near nothing at all", HELD, "coin"),
            (r"complexity", r"everyone must report \\ every value", GREY_A, "maze"),
        ], width=12.0, cols=2, font_size=23, fill=5.5).move_to(DOWN * 0.3)
        head = label(r"lovely, \ but rarely used", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.5)
        tag = published_tag(r"Green and Laffont, Econometrica 45(2) (1977); \ Ausubel and Milgrom, in \emph{Combinatorial "
                            r"Auctions} (2006)", corner=DR, font_size=12)
        with self.voiceover(
            "The rule is beautiful, and rarely used. Lawrence Ausubel and Paul Milgrom called it lovely but lonely. "
            "<bookmark mark='a'/> The fifteen shells Ana pays cannot be handed back to the islanders, because if "
            "they expected a refund, their reports would change it, and the truth would no longer be best. The "
            "money must be thrown away, or given to someone outside. Jerry Green and Jean-Jacques Laffont proved in "
            "1977 that no rule of this kind can always balance its books. Two islanders who lie together can beat it, and in some "
            "auctions it raises next to nothing. <bookmark mark='b'/> And it asks everyone to report every value, "
            "which in a market with many goods is a great deal to ask."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rows.cards[0], shift=UP * 0.1), FadeIn(tag))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in rows.cards[1:3]], lag_ratio=0.8), run_time=5)
            vo.wait_until("b")
            self.play(FadeIn(rows.cards[3], shift=UP * 0.1))
        self.clear_scene()
