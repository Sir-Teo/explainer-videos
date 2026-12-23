from __future__ import annotations

from explainer import storyboard as B

from explainer.industry import draw as D
from videos.economics.econ30.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.collectors()
        self.two()
        self.question()
        self.title()

    def collectors(self):
        """Prices as rows of months: how long each lasts before it changes."""
        tag = published_tag(r"BLS, \emph{Handbook of Methods}: the CPI; Bils and Klenow, \emph{JPE} 112(5) (2004); the rows are "
                            r"schematic", corner=DR, font_size=16)
        rng = np.random.default_rng(30)
        wall = VGroup(*[D.price_tag(f"${v:.2f}", 1.25, color=PRICE) for v in rng.uniform(0.8, 60, 40)])
        wall.arrange_in_grid(5, 8, buff=(0.32, 0.32)).move_to(UP * 0.75)
        lasts = [1, 2, 3, 4, 4, 6, 9]       # months each good's price lasts; the middle one is the median, four
        goods = [D.loaf(0.7), D.banana(0.55), D.bottle(0.6), D.can(0.55), D.tshirt(0.6), D.book(0.45), D.house_key(0.6)]
        rows, order = VGroup(), []
        for k, (n, g) in enumerate(zip(lasts, goods)):
            y = 3.1 - 0.75 * k
            g.move_to([-6.1, y, 0])
            cells, m, shade = VGroup(), 0, 0
            while m < 12:
                w = min(n, 12 - m)
                cells.add(RoundedRectangle(corner_radius=0.08, width=0.86 * w - 0.08, height=0.5, stroke_width=0,
                                           fill_color=(PRICE, STICKY)[shade % 2], fill_opacity=0.9)
                          .move_to([-5.2 + 0.86 * (m + w / 2), y, 0]))
                m, shade = m + w, shade + 1
            rows.add(VGroup(g, cells))
            order.append(cells)
        months = label(r"twelve months", font_size=28, color=GREY_A).move_to([-5.2 + 0.86 * 6, -2.2, 0])
        frame = SurroundingRectangle(rows[3], color=FLEX, stroke_width=5, buff=0.1, corner_radius=0.1)
        with self.voiceover(
            "Every month, the Bureau of Labor Statistics records about a hundred thousand prices, from about "
            "twenty-three thousand shops and service businesses across America, to build the consumer price index. "
            "<bookmark mark='a'/> In 2004, Mark Bils and Peter Klenow opened those records <bookmark mark='b'/> and "
            "did something simple: they counted how often each price changes. <bookmark mark='c'/> The median "
            "price lasted about four months, far less time than economists had been assuming. "
            "<bookmark mark='d'/> And yet, as this part will show, long enough for money to move the real economy."
        ) as vo, self.wide():
            self.play(LaggedStart(*[FadeIn(w, scale=0.8) for w in wall], lag_ratio=0.05, run_time=3.0), FadeIn(tag))
            self.play(*self.phrase(label(r"100,000 prices, every month", font_size=46, color=PRICE)))
            vo.wait_until("a")
            self.play(FadeOut(wall), LaggedStart(*[FadeIn(r_[0]) for r_ in rows], lag_ratio=0.1),
                      *self.phrase(label(r"how long does a price last?", font_size=46, color=PRICE)))
            vo.wait_until("b")
            self.play(FadeIn(months), LaggedStart(*[LaggedStart(*[GrowFromEdge(c, LEFT) for c in cells], lag_ratio=0.6)
                                                    for cells in order], lag_ratio=0.1, run_time=3.0))
            vo.wait_until("c")
            self.play(Create(frame), *[r_.animate.set_opacity(0.35) for k, r_ in enumerate(rows) if k != 3],
                      *self.phrase(label(r"the median: about four months", font_size=46, color=FLEX)))
            vo.wait_until("d")
            chain_ = VGroup(D.coin_stack(5, 0.6), Arrow(LEFT * 0.7, RIGHT * 0.7, stroke_width=7, color=WHITE), D.factory(1.9))
            chain_.arrange(RIGHT, buff=0.4).move_to(RIGHT * 0.2 + UP * 0.8)
            self.play(FadeOut(rows), FadeOut(frame), FadeOut(months), FadeIn(chain_),
                      *self.phrase(label(r"long enough for money to matter", font_size=46, color=STICKY)))
        self.clear_scene()

    def two(self):
        S = load("sticky")
        t = np.array(S["t"])
        ax = plane([1968, 2027], [-4, 20], center=LEFT * 1.6 + DOWN * 0.3, x_length=8.8, y_length=4.8,
                   xticks=[1970, 1980, 1990, 2000, 2010, 2020], yticks=[0, 5, 10, 15, 20],
                   ylabel=r"inflation over 12 months, \ \%", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}",
                   font_size=15)
        zero = seg(ax, 1968, 0, 2027, 0, GREY_D, 1.5)
        flex = path(ax, t, np.clip(S["flex"], -4, 20), FLEX, 2.2, smooth=False)
        stk = path(ax, t, np.clip(S["sticky"], -4, 20), STICKY, 3, smooth=False)
        side = VGroup(
            flush(r"orange: \ prices that change often \\ (petrol excluded: \ clothes, \\ cars, \ hotel rooms...)",
                  font_size=18, color=FLEX),
            flush(r"blue: \ prices that change rarely \\ (rents, \ haircuts, \\ insurance, \ fees...)", font_size=18,
                  color=STICKY),
            flush(rf"2022: \ the flexible ones rose {S['peak_flex_2022']:.0f}\%; \\ the sticky ones "
                  rf"{S['peak_sticky_2022']:.1f}\%", font_size=18, color=E.ACCENT),
            flush(r"two kinds of price, \\ two kinds of inflation", font_size=20, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).to_edge(RIGHT, buff=0.3)
        tag = data_tag(r"Federal Reserve Bank of Atlanta: \ sticky- and flexible-price CPIs less food and energy, \ "
                       r"via FRED", corner=DR, font_size=12)
        with self.voiceover(
            "Here is what that difference does. The Federal Reserve Bank of Atlanta splits the consumer price "
            "index, food and energy aside, into two groups by how often each item's price changes. "
            "<bookmark mark='a'/> In orange, the prices that change often: clothing, cars, hotel rooms. "
            "<bookmark mark='b'/> In blue, the prices that change rarely: rents, haircuts, insurance and fees. "
            f"<bookmark mark='c'/> In 2022 the flexible prices rose {S['peak_flex_2022']:.0f} percent in a year, the "
            f"sticky ones {S['peak_sticky_2022']:.1f}. <bookmark mark='d'/> The flexible line jumps with every shock; "
            "the sticky one moves slowly and carries the trend. If all prices behaved like the orange line, money "
            "would barely matter for output. Because so many behave like the blue one, it does."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(zero), FadeIn(tag), run_time=0.8)
            vo.wait_until("a")
            self.play(Create(flex), FadeIn(side[0]), run_time=2)
            vo.wait_until("b")
            self.play(Create(stk), FadeIn(side[1]), run_time=2)
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "This part's question: why does money move the real economy, and what is the best a central bank can "
            "do? <bookmark mark='a'/> How sticky are prices, and why? <bookmark mark='b'/> What do sticky prices do "
            "to the whole economy? The answer fits in three equations, which now sit inside every central bank. "
            "<bookmark mark='c'/> And what should a central bank do with them, including when interest rates "
            "cannot fall any further?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.note_bill(2.6), B.arrow(), D.factory(2.6), label("?", font_size=170, color=E.ACCENT), buff=0.8), r"why does money move the real economy?", E.ACCENT),
                B.Panel(B.row(D.price_tag("$", 2.6), B.pic("lock", 1.8), B.pic("clock", 1.9), buff=0.9), r"how sticky are prices, and why?", STICKY),
                B.Panel(B.row(*[B.note_(t, c, 60, 3.0) for t, c in ((r"prices", INFL), (r"spending", OUTPUT), (r"the rate", CB))], B.arrow(), D.bank_building(1.9), buff=0.4), r"three equations, inside every central bank", CB),
                B.Panel(B.row(D.bank_building(2.6), B.say_(r"0\% ?", RATE, 170), buff=1.0), r"what should it do, even at zero?", RATE),
            ])
        self.clear_scene()

    def title(self):
        S = load("sticky")
        t = np.array(S["t"])
        mini = plane([1968, 2027], [-4, 20], x_length=4.2, y_length=1.4)
        logo = VGroup(path(mini, t, np.clip(S["flex"], -4, 20), FLEX, 2, smooth=False),
                      path(mini, t, np.clip(S["sticky"], -4, 20), STICKY, 3, smooth=False))
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 30 \ $\cdot$ \ Sticky Prices", font_size=34, color=E.ACCENT)
        VGroup(logo, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part thirty: sticky prices."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
