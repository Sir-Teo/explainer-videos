from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ30.common import *  # noqa: F403


class Markup(VoiceoverScene):
    def construct(self):
        card(self, 4, r"Monopolistic competition: \ the desired markup", r"Why would a firm sell more at a price "
             r"it did not choose?", "Chapter four. Monopolistic competition: the desired markup.",
             lit={1977: r"Dixit and Stiglitz"}, scale=("firm", "market"), horizon=("a quarter",))
        self.markup()
        self.erosion()

    def markup(self):
        M = load("menu")
        eps = M["eps"]
        tag = published_tag(r"Dixit and Stiglitz, \ \emph{AER} 67(3) (1977); \ Part 12", corner=DR, font_size=16)
        with self.voiceover(
            "Sticky prices need firms that set prices, so the model starts from Part twelve's monopolistic "
            "competition. <bookmark mark='a'/> Each firm sells its own variety, and its sales fall with its price "
            "relative to the average, with elasticity epsilon. <bookmark mark='b'/> Each firm sets its own price, "
            f"and the best price is a fixed markup on marginal cost. <bookmark mark='c'/> With epsilon at {eps:.0f}, "
            f"twenty percent. <bookmark mark='d'/> That markup does a quiet but essential job. Because price is "
            "above marginal cost, a firm is always glad to sell one more unit at its going price, so when demand "
            "rises and its price is stuck, it simply produces more."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.shop(2.4), D.price_tag("$ ?", 2.4), buff=0.9), r"sticky prices need firms that set prices", E.ACCENT),
                B.Panel(B.row(*[B.named(D.cereal_box(h, c), t, c, 42) for h, c, t in ((2.2, FLEX, r"cheaper"), (2.2, GREY_B, r"average"), (2.2, STICKY, r"dearer"))], VGroup(B.people(4, FLEX, 0.8), B.people(1, STICKY, 0.8)).arrange(DOWN, buff=0.4), buff=0.9), r"each sells its own variety; price above, sell less", PRICE),
                B.Panel(MathTex(r"p = \frac{\varepsilon}{\varepsilon - 1} \times \text{marginal cost}", font_size=130), r"the best price: a fixed markup", COST),
                B.Panel(B.stack([(r"cost", 1, GREY_B), (r"+20\%", eps / (eps - 1) - 1, COST)]), rf"with $\varepsilon = {eps:.0f}$", COST),
                B.Panel(B.row(B.people(5, OUTPUT, 1.1), B.arrow(), D.price_tag("$", 1.8), B.pic("lock", 1.3), B.arrow(), D.factory(2.2), buff=0.5), r"demand up, price stuck: it simply makes more", OUTPUT),
            ], tag=tag)
        self.clear_scene()

    def erosion(self):
        ax = plane([0, 10], [0, 2.0], center=LEFT * 2.2 + DOWN * 0.3, x_length=7.4, y_length=4.8,
                   xticks=[0, 5, 10], yticks=[0, 1, 2], xlabel=r"quantity", ylabel=r"price, \ cost",
                   xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=15)
        q = np.linspace(0.3, 10, 120)
        d0 = path(ax, q, 6 / q, GREY_B, 2.5, yr=(0, 2.0))
        d1 = path(ax, q, 8 / q, OUTPUT, 3, yr=(0, 2.0))
        mc = path(ax, q, 0.6 + 0.07 * q, COST, 3)
        p0 = 1.2 * (0.6 + 0.07 * 5.0)
        fixed = seg(ax, 0, p0, 10, p0, PRICE, 3, dashed=True)
        q0, q1 = 6 / p0, 8 / p0
        a0 = dot(ax, q0, p0, WHITE, 0.08)
        a1 = dot(ax, q1, p0, OUTPUT, 0.09)
        mc1 = 0.6 + 0.07 * q1
        gap0 = seg(ax, q0, 0.6 + 0.07 * q0, q0, p0, GREY_B, 4)
        gap = seg(ax, q1, mc1, q1, p0, E.ACCENT, 4)
        side = VGroup(
            label(r"grey: \ demand before; \ green: \ after it rises", font_size=19, color=OUTPUT),
            label(r"gold, \ dashed: \ the price, \ stuck", font_size=19, color=PRICE),
            label(r"purple: \ marginal cost, \ rising with output", font_size=19, color=COST),
            flush(r"the firm sells more at the old price; \\ its markup shrinks \ (grey to orange)", font_size=19,
                  color=E.ACCENT),
            flush(r"output is set by demand, \\ not by the price", font_size=20, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).to_edge(RIGHT, buff=0.35)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            "Here is that firm when demand rises. <bookmark mark='a'/> Demand moves out, from grey to green. "
            "<bookmark mark='b'/> The price is stuck at its old level. <bookmark mark='c'/> Marginal cost rises as "
            "the firm produces more, because it must pay more for overtime and materials. "
            "<bookmark mark='d'/> The firm sells more at the old price, and its markup shrinks, but it remains "
            "positive. <bookmark mark='e'/> So output is set by demand, not by the price: exactly Keynes's "
            "effective demand, now derived from firms that choose. And the gap between what the firm would like to "
            "charge and what it does charge drives the next chapter."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(d0), Create(mc), GrowFromCenter(a0), run_time=1.2)
            vo.wait_until("a")
            self.play(Create(d1), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(fixed), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), Indicate(mc, color=WHITE, scale_factor=1.0))
            vo.wait_until("d")
            self.play(Create(gap0), run_time=0.6)
            self.play(GrowFromCenter(a1), Create(gap), FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()
