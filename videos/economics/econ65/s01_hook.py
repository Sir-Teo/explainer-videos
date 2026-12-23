from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ65.common import *  # noqa: F403

NAMES = {"GBR": "Britain", "USA": "United States", "FRA": "France", "NLD": "Netherlands", "SWE": "Sweden",
         "DEU": "Germany", "JPN": "Japan", "KOR": "South Korea"}


class Hook(VoiceoverScene):
    def construct(self):
        self.story()
        self.scorecard()
        self.question()
        self.title()

    def story(self):
        cards = VGroup(
            history_card(r"1930", r"Keynes writes to his grandchildren", r"in the first year of the Depression, \ an "
                         r"essay: \ \emph{Economic Possibilities for our Grandchildren}", color=E.ACCENT, width=11.2,
                         font_size=21, pic="quill"),
            history_card(r"forecast one", r"four to eight times richer", r"in a hundred years, \ the standard of life "
                         r"in progressive countries will be four to eight times as high", color=GAIN, width=11.2,
                         font_size=21, pic="coins_up"),
            history_card(r"forecast two", r"a fifteen-hour week", r"three-hour shifts, \ the economic problem solved, "
                         r"\ and the real problem: \ how to use the freedom", color=WORK, width=11.2, font_size=21, pic="clock"),
            history_card(r"on the way", r"technological unemployment", r"our discovery of means of economising the use "
                         r"of labour outrunning the pace at which we can find new uses for labour", color=MACH,
                         width=11.2, font_size=21, pic="robot_arm"),
        ).arrange(DOWN, buff=0.28).move_to(UP * 0.1)
        tag = published_tag(r"Keynes, \ \emph{Economic Possibilities for our Grandchildren}, \ The Nation and "
                            r"Athenaeum (1930)", corner=DL, font_size=12)
        with self.voiceover(
            "In 1930, in the first year of the Great Depression, John Maynard Keynes wrote an essay for his "
            "grandchildren. We are suffering just now, he wrote, from a bad attack of economic pessimism. He "
            "looked a hundred years ahead instead. <bookmark mark='a'/> In a hundred years, he wrote, the standard "
            "of life in the progressive countries will be between four and eight times as high as it is today. "
            "<bookmark mark='b'/> And people will work perhaps fifteen hours a week, in three-hour shifts, because the "
            "economic problem will be close to solved. The real problem will be how to use the freedom. <bookmark "
            "mark='c'/> On the way, he warned of a new disease, technological unemployment: unemployment due to "
            "our discovery of ways to economise on labour, outrunning the pace at which we find new uses for "
            "labour. The hundred years are up in 2030."
        ) as vo:
            self.play(FadeIn(cards[0], shift=UP * 0.1), FadeIn(tag))
            for mk, c in zip("abc", cards[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def scorecard(self):
        K = load("keynes")
        ratio = sorted(K["ratio"].items(), key=lambda kv: kv[1])
        axl = plane([-0.6, len(ratio) - 0.4], [0, 9], center=LEFT * 3.5 + DOWN * 0.5, x_length=5.6, y_length=4.4,
                    xticks=[], yticks=[0, 2, 4, 6, 8], ylabel=r"GDP per head, \ 2022 against 1930",
                    yfmt=lambda v: rf"{v:.0f}\times", font_size=14)
        bl = bars(axl, range(len(ratio)), [v for _, v in ratio], [GAIN] * len(ratio), width=0.62)
        band_ = shade(axl, [(-0.6, len(ratio) - 0.4)], 4, 8, GAIN, 0.12)
        names = VGroup(*[label(NAMES[c], font_size=13, color=GREY_A).rotate(PI / 6).next_to(
            axl.ax.c2p(k, 0), DOWN, buff=0.25) for k, (c, _) in enumerate(ratio)])
        vals = VGroup(*[label(f"{v:.1f}", font_size=14, color=GAIN).next_to(b, UP, buff=0.06)
                        for b, (_, v) in zip(bl, ratio)])
        kn = label(r"Keynes: \ 4 to 8 times", font_size=16, color=GAIN).move_to(axl.ax.c2p(1.0, 8.6))
        H = K["hours"]
        order = sorted(H, key=lambda c: H[c]["last"])
        axr = plane([-0.6, len(order) - 0.4], [0, 2600], center=RIGHT * 3.3 + DOWN * 0.5, x_length=5.6,
                    y_length=4.4, xticks=[], yticks=[0, 500, 1000, 1500, 2000, 2500],
                    ylabel=r"hours worked a year, \ per worker", yfmt=lambda v: f"{v:,.0f}".replace(",", "{,}"),
                    font_size=14)
        first = bars(axr, [k - 0.17 for k in range(len(order))], [H[c]["first"] for c in order],
                     [GREY_C] * len(order), width=0.32)
        last = bars(axr, [k + 0.17 for k in range(len(order))], [H[c]["last"] for c in order],
                    [WORK] * len(order), width=0.32)
        names_r = VGroup(*[label(NAMES[c], font_size=13, color=GREY_A).rotate(PI / 6).next_to(
            axr.ax.c2p(k, 0), DOWN, buff=0.25) for k, c in enumerate(order)])
        kline = seg(axr, -0.6, K["keynes_hours"], len(order) - 0.4, K["keynes_hours"], E.ACCENT, 2.4, dashed=True)
        klab = label(rf"Keynes: \ 15 hours a week $\approx$ {K['keynes_hours']} a year", font_size=15,
                     color=E.ACCENT).next_to(axr.ax.c2p(2.5, K["keynes_hours"]), UP, buff=0.1)
        klab.add_background_rectangle(color=BACKGROUND, opacity=0.85, buff=0.05)
        key = legend_rows([(GREY_C, f"{H['USA']['first_year']}"), (WORK, f"{H['USA']['last_year']}")],
                          font_size=14).arrange(RIGHT, buff=0.35).next_to(axr.ax, UP, buff=0.1).align_to(axr.ax, RIGHT)
        tag = data_tag(r"Maddison Project Database 2023; \ Penn World Table 11.0 (avh)", corner=DL, font_size=12)
        lo, hi = K["ratio_min"], K["ratio_max"]
        low = H[K["lowest"]]
        with self.voiceover(
            "How did he do? <bookmark mark='a'/> On the first forecast, very well. In six of the countries he would "
            f"have called progressive, GDP per head in 2022 was between {lo:.1f} and {hi:.1f} times its level of "
            "1930. Inside his range, and with eight years to spare. <bookmark mark='b'/> On the second, not at all. "
            "Fifteen hours a week is about seven hundred and eighty hours a year. <bookmark mark='c'/> Hours did "
            f"fall: in {NAMES[K['lowest']]} from about {low['first']:,.0f} a year in {low['first_year']} to "
            f"{low['last']:,.0f}. But nowhere is close to Keynes's line, and in the United States hours have hardly "
            "moved since the nineteen-eighties. We took most of our riches as more things, not more time."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(axl), FadeIn(band_), FadeIn(names), FadeIn(tag))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bl], lag_ratio=0.15), FadeIn(vals), FadeIn(kn),
                      run_time=1.8)
            vo.wait_until("b")
            self.play(FadeIn(axr), FadeIn(names_r), Create(kline), FadeIn(klab))
            vo.wait_until("c")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in first], lag_ratio=0.1), run_time=1.2)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in last], lag_ratio=0.1), FadeIn(key), run_time=1.2)
            self.bring_to_front(kline, klab)
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "Now the machines are learning to do more than the economising Keynes imagined. The question of this "
            "part: what happens to work, growth and incomes if machines can do most tasks? <bookmark mark='a'/> "
            "Which tasks do machines take, and which new ones appear? <bookmark mark='b'/> Why do general-purpose "
            "technologies take decades to show up in productivity? <bookmark mark='c'/> What do the experiments "
            "with AI assistants find, and for whom? <bookmark mark='d'/> How do task-level gains add up, and what "
            "happens to wages? <bookmark mark='e'/> And could automating research itself make growth explode?"
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("robot_head", 2.6), B.arrow(), D.briefcase(2.4), label("?", font_size=180, color=E.ACCENT), buff=0.8), r"what if machines can do most tasks?", E.ACCENT),
                B.Panel(B.row(B.named(B.crossed(D.calculator(1.7)), r"taken", MACH, 48), B.named(B.pic("light_bulb", 1.8), r"new", WORK, 48), buff=2.2), r"which tasks go, and which appear?", WORK),
                B.Panel(B.row(D.engine(2.2), B.pic("hourglass", 2.0), B.plot((lambda x: 0.12 if x < 0.6 else 0.12 + 1.8 * (x - 0.6), PROD), w=3.4, h=2.1), buff=0.8), r"why does productivity take decades to show it? (schematic)", PROD),
                B.Panel(B.row(D.laptop(2.6), D.headset(1.8), D.magnifier(1.0), buff=0.9), r"what do the experiments find, and for whom?", TEXT),
                B.Panel(B.row(B.many(lambda j: Square(0.36, stroke_width=0, fill_color=MACH if j % 4 == 0 else GREY_D, fill_opacity=0.95), 20, 5, 0.08), B.arrow(), D.note_bill(2.2), label("?", font_size=160, color=E.ACCENT), buff=0.8), r"how do small gains add up, and what of wages?", GDP),
                B.Panel(B.row(B.pic("robot_head", 1.9), VGroup(B.arrow(2.0), B.arrow(2.0).flip()).arrange(DOWN, buff=0.4), B.pic("light_bulb", 1.9), D.rocket(2.4), buff=0.8), r"and could machines that invent make growth explode?", IDEA),
            ])
        self.clear_scene()

    def title(self):
        dots_ = VGroup(*[Circle(radius=0.16, stroke_color=WORK if k % 3 else MACH, stroke_width=2,
                                fill_color=WORK if k % 3 else MACH, fill_opacity=0.35) for k in range(12)])
        dots_.arrange(RIGHT, buff=0.18)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 65 \ $\cdot$ \ The Economics of AI", font_size=34, color=E.ACCENT)
        VGroup(dots_, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part sixty-five: the economics of AI."):
            self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in dots_], lag_ratio=0.08), run_time=1.4)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
