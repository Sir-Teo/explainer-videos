from __future__ import annotations

from explainer import storyboard as B

from explainer.industry import draw as D
from videos.economics.econ27.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.coop()
        self.island()
        self.question()
        self.title()

    def coop(self):
        """The co-op as two streets of houses paying each other in coupons, until every couple stays in."""
        tag = published_tag(r"Sweeney and Sweeney, JMCB 9(1) (1977): 86--89; retold by Krugman (1998)", corner=DR,
                            font_size=16)
        ring = [np.array([x, y, 0]) for y in (2.75, -0.55) for x in np.linspace(-5.4, 5.4, 5)]
        homes = VGroup(*[D.house(1.05).move_to(x) for x in ring])
        couples = VGroup(*[VGroup(person(0.42, color=SPEND), person(0.42, color=SPEND)).arrange(RIGHT, buff=0.05)
                           .next_to(h, DOWN, buff=0.08) for h in homes])

        def coupon():
            return RoundedRectangle(corner_radius=0.04, width=0.42, height=0.25, stroke_width=2, stroke_color="#0E1117",
                                    fill_color=COUPON, fill_opacity=1)

        trips = [(0, 4), (7, 2), (5, 9), (3, 8), (6, 1)]
        with self.voiceover(
            "On Capitol Hill in Washington, in the 1970s, about a hundred and fifty young couples ran a "
            "babysitting co-operative. <bookmark mark='a'/> Instead of paying each other in dollars, they paid in "
            "coupons, the co-op's own money: sit for another couple's children, and you earn coupons; go out for an "
            "evening, and you pay them. <bookmark mark='b'/> Couples liked to keep a reserve of coupons for the "
            "evenings they would need later. <bookmark mark='c'/> So, to build up their reserves, they stayed in "
            "and offered to sit. <bookmark mark='d'/> But if everyone wants to sit, nobody is going out, and "
            "nobody can earn anything. The co-op had a recession: a whole economy with willing workers, willing "
            "customers and nothing broken, except that hardly anyone was buying."
        ) as vo, self.wide():
            self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.15) for h in homes], lag_ratio=0.12, run_time=2.2), FadeIn(tag))
            self.play(LaggedStart(*[FadeIn(c) for c in couples], lag_ratio=0.1),
                      *self.phrase(label(r"150 couples, sitting for each other", font_size=44, color=SPEND)))
            vo.wait_until("a")
            self.play(*self.phrase(label(r"an evening out costs coupons", font_size=44, color=COUPON)), run_time=0.8)
            for i, j in trips:
                c = coupon().move_to(homes[i])
                back = couples[i].get_center()
                self.play(couples[i].animate(path_arc=0.4).move_to(UP * 0.95 + RIGHT * 1.35), run_time=0.7)
                self.play(c.animate(path_arc=-0.5).move_to(homes[j]), run_time=0.8)
                self.play(FadeOut(c), couples[i].animate(path_arc=0.4).move_to(back), run_time=0.6)
                if vo.elapsed() > vo.mark_time("b") - 2.4:
                    break
            vo.wait_until("b")
            piles = VGroup(*[VGroup(*[coupon() for _ in range(3)]).arrange(UP, buff=-0.12).next_to(h, RIGHT, buff=0.06)
                             for h in homes])
            self.play(*self.phrase(label(r"keep some for later", font_size=44, color=SAVE)),
                      LaggedStart(*[FadeIn(q, shift=DOWN * 0.15) for q in piles], lag_ratio=0.08))
            vo.wait_until("c")
            self.play(*self.phrase(label(r"so stay in, and offer to sit", font_size=44, color=SAVE)),
                      *[c.animate.set_color(SAVE).move_to(h.get_center() + DOWN * 0.05) for c, h in zip(couples, homes)])
            vo.wait_until("d")
            self.play(*self.phrase(label(r"everyone selling, nobody buying", font_size=48, color=PRICE)),
                      homes.animate.set_opacity(0.3), run_time=1.6)
            self.play(LaggedStart(*[Indicate(c, color=PRICE, scale_factor=1.15) for c in couples], lag_ratio=0.12, run_time=3))
        self.clear_scene()

    def island(self):
        c = load("coop_path")
        ax = plane([0, c["weeks"]], [0, 0.3], center=LEFT * 1.8 + DOWN * 0.3, x_length=8.4, y_length=4.8,
                   xticks=[0, 50, 100, 150, 200], yticks=[0, 0.1, 0.2, 0.3], xlabel=r"week",
                   ylabel=r"evenings out, \ per couple per week", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:.1f}", font_size=16)
        ax.wide_shot = True         # before and after are read on one axis
        pot = seg(ax, 0, c["potential"], c["weeks"], c["potential"], color=OUTPUT, width=2, dashed=True)
        before = path(ax, c["weeks_"][:c["print_at"]], c["smooth"][:c["print_at"]], color=PRICE, width=3,
                      smooth=False)
        after = path(ax, c["weeks_"][c["print_at"] - 1:], c["smooth"][c["print_at"] - 1:], color=OUTPUT, width=3,
                     smooth=False)
        printed = seg(ax, c["print_at"], 0, c["print_at"], 0.3, color=COUPON, width=2, dashed=True)
        side = VGroup(
            label(rf"the Island's co-op: \ {c['n']} couples, \\ each wanting {c['target']:.0f} coupons in reserve",
                  font_size=19, color=GREY_A),
            label(rf"with {c['start']:.0f} coupons a couple: \\ {c['before']:.2f} evenings a week", font_size=20,
                  color=PRICE),
            label(rf"week {c['print_at']}: \ the board prints, \\ to {c['print_to']:.0f} a couple", font_size=20,
                  color=COUPON),
            label(rf"then: \ {c['after']:.2f}, \\ close to the most it can do", font_size=20, color=OUTPUT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).to_edge(RIGHT, buff=0.35)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            "The Island has a co-op too, and Agora can run it. <bookmark mark='a'/> A hundred and fifty couples, "
            f"each wanting {c['target']:.0f} coupons in reserve. The dashed line is how many evenings out it could "
            f"manage if everyone were happy with their reserve. <bookmark mark='b'/> It starts with only "
            f"{c['start']:.0f} coupons a couple, and it manages about {c['before']:.2f} evenings a couple each week, "
            f"barely half of what it could. <bookmark mark='c'/> In week {c['print_at']}, the board prints more "
            f"coupons, up to {c['print_to']:.0f} a couple. <bookmark mark='d'/> Evenings out rise to about "
            f"{c['after']:.2f}. Nobody became more skilful or more willing. The co-op simply had too little money "
            "for what its members wanted to hold, and more money cured it."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(pot), FadeIn(side[0]), run_time=1.2)
            vo.wait_until("b")
            self.play(Create(before), FadeIn(side[1]), run_time=2)
            vo.wait_until("c")
            self.play(Create(printed), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(Create(after), FadeIn(side[3]), run_time=2)
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "In the 1930s the whole world asked the co-op's question. How can a whole economy be short of buyers? "
            "<bookmark mark='a'/> Why does output fall when no war or flood has destroyed the capacity to produce "
            "it? <bookmark mark='b'/> Why do prices and wages not simply fall until everyone who wants work has it? "
            "<bookmark mark='c'/> And what, if anything, can a government or a central bank do about it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.people(12, GREY_B, 0.9, 4, buff=0.12), B.crossed(D.cart(2.6)), buff=1.2), r"a whole economy, short of buyers?", E.ACCENT),
                B.Panel(B.row(D.factory(3.4), B.crossed(D.flame(1.8)), B.pic("lock", 2.0), buff=1.0), r"nothing was destroyed, so why does output fall?", OUTPUT),
                B.Panel(B.row(D.price_tag("$2", 2.2), B.arrow(), D.price_tag("$1", 2.2), label("?", font_size=150, color=PRICE), buff=0.6), r"why don't prices and wages just fall?", PRICE),
                B.Panel(B.row(D.capitol(2.8), D.bank_building(2.8, sign="FED"), buff=1.4), r"and can anyone do anything about it?", GOV),
            ])
        self.clear_scene()

    def title(self):
        c = load("coop_curve")
        mini = plane([0, 24], [0, 0.25], x_length=4.2, y_length=1.6)
        logo = VGroup(path(mini, c["coupons"], c["evenings"], COUPON, width=3),
                      path(mini, c["coupons"], c["sitters"], SAVE, width=2))
        t = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 27 \ $\cdot$ \ The Keynesian Revolution", font_size=34, color=E.ACCENT)
        VGroup(logo, t, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part twenty-seven: the Keynesian revolution."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(t), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
