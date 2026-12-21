from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ23.common import *  # noqa: F403

LETTERS = "ABCD"
CHIP = ("#F2C14E", "#7EC8F5", "#7BD88F", "#F2788F")


class PlayIt(VoiceoverScene):
    def construct(self):
        card(self, 5, r"Play it: \ price a coconut tree", r"What would you pay for a tree that fruits only in good "
             r"years?", "Chapter five. Play it: price a coconut tree.", lit={1978: r"Lucas"}, scale=("market",),
             horizon=("a year",))
        self.guess()
        self.reveal()

    def guess(self):
        p = load("playit")
        stage = game_stage(12.6, 6.4, center=DOWN * 0.1)
        rows = VGroup(
            label(r"next year is good or bad, \ each half the time", font_size=23, color=GREY_A),
            label(rf"a safe coconut next year costs one coconut today \ (the interest rate is "
                  rf"{100 * p['rf']:.0f})", font_size=21, color=BILL),
            label(rf"the tree: \ {p['pay_good']:.0f} coconuts in a good year, \ {p['pay_bad']:.0f} in a bad one",
                  font_size=24, color=STOCK),
            label(r"how many coconuts would the Island pay for it today?", font_size=27, color=E.ACCENT),
        ).arrange(DOWN, buff=0.28).move_to(stage.box.get_top() + DOWN * 1.6)
        chips = VGroup(*[VGroup(RoundedRectangle(width=2.4, height=1.0, corner_radius=0.12, stroke_color=c,
                                                 stroke_width=3, fill_color=c, fill_opacity=0.12),
                                label(rf"{LETTERS[i]}: \ {o:g}", font_size=26, color=c))
                         for i, (c, o) in enumerate(zip(CHIP, p["options"]))]).arrange(RIGHT, buff=0.35)
        for ch in chips:
            ch[1].move_to(ch[0])
        chips.next_to(rows, DOWN, buff=0.55)
        ring = countdown().next_to(chips, DOWN, buff=0.4)
        with self.voiceover(
            "Your turn. On the Island, next year will be good or bad, with equal chances. "
            "<bookmark mark='a'/> A coconut promised for next year, whatever happens, costs exactly one coconut "
            "today: the interest rate is zero. <bookmark mark='b'/> Now a tree. It will bear "
            f"{p['pay_good']:.0f} coconuts if the year is good, and {p['pay_bad']:.0f} if it is bad. On average, "
            f"{p['expected']:.0f}. <bookmark mark='c'/> How many coconuts would the Island pay for it today? "
            "<bookmark mark='d'/> A, six; B, eight; C, ten; or D, twelve. Pause, and choose."
        ) as vo:
            self.play(FadeIn(stage), FadeIn(rows[0]))
            for mk, r_ in zip("abc", rows[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(r_))
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in chips], lag_ratio=0.3), FadeIn(ring),
                      run_time=2.5)
        self.add(ring[1])
        self.play(ring.t.animate.set_value(0.0), run_time=8.0, rate_func=linear)
        self.clear_scene()

    def reveal(self):
        p = load("playit")
        tag = island_tag(corner=DR, font_size=16)
        with self.voiceover(
            "Here is how the Island prices it. <bookmark mark='a'/> A coconut delivered in a good year, when "
            "everyone has plenty, is worth less to people today than one delivered in a bad year, when they are "
            "hungry: 0.8 against 1.2. These two numbers are the Island's stochastic discount factor. "
            "<bookmark mark='b'/> The safe coconut pays one in both years: half of 0.8 plus half of 1.2, exactly "
            "one. <bookmark mark='c'/> The tree pays twenty only in the good year, when coconuts are worth 0.8: "
            f"half of sixteen, so {p['price']:.0f}. If you chose B, you were right. It is worth less than its "
            f"average harvest of {p['expected']:.0f}, because it pays when coconuts are least needed. "
            "<bookmark mark='d'/> A tree that paid twenty only in bad years would be worth "
            f"{p['insurance']:.0f}, more than its average: that is insurance. <bookmark mark='e'/> So the tree "
            f"returns {100 * p['return']:.0f} percent on average against the safe zero. That is a risk premium, and "
            "it comes from when the tree pays, not how much it varies."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(palm(3.0), D.price_tag("?", 2.4), buff=1.0), r"how the island prices it", E.ACCENT),
                B.Panel(B.bars([(p["m_good"], f"{p['m_good']:g}", r"in a good year", CONS), (p["m_bad"], f"{p['m_bad']:g}", r"in a bad year", HOLD)], width=1.8, buff=2.6), r"what one coconut is worth today", SDF),
                B.Panel(B.say_(rf"$\tfrac12 \times {p['m_good']:g} + \tfrac12 \times {p['m_bad']:g} = 1$", BILL, 110), r"the safe coconut: exactly one", BILL),
                B.Panel(B.bars([(p["expected"], f"{p['expected']:.0f}", r"average harvest", GREY_B), (p["price"], f"{p['price']:.0f}", r"what it's worth", STOCK)], width=1.8, buff=2.6), r"20, only in good years: worth less (it was B)", STOCK),
                B.Panel(B.bars([(p["expected"], f"{p['expected']:.0f}", r"average harvest", GREY_B), (p["insurance"], f"{p['insurance']:.0f}", r"what it's worth", RISK)], width=1.8, buff=2.6), r"20, only in bad years: that's insurance", RISK),
                B.Panel(B.bars([(100 * p["return"], rf"{100 * p['return']:.0f}\%", r"the tree", STOCK), (0.3, rf"{100 * p['rf']:.0f}\%", r"the safe coconut", BILL)], width=1.8, buff=2.6), r"a premium for when it pays, not how it varies", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
