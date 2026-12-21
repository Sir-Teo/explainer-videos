from __future__ import annotations

from explainer.industry.draw import bank_building, billing_clock, phone, price_tag, rating_stamp, umbrella
from videos.economics.econ26.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.thirty_six()
        self.weekly()
        self.question()
        self.title()
        self.advice()

    def thirty_six(self):
        """The run, to scale: one square is a billion dollars of deposits."""
        s = tables.SVB_2023.data
        total, out, asked = (round(s[k] / 1e9) for k in ("deposits_2022", "withdrawn_mar9", "requested_mar10"))
        money = money_squares(total, cols=16, side=0.27, gap=0.06, color=DEPOSIT).move_to(LEFT * 3.6 + DOWN * 0.25)
        bank = bank_building(3.0, sign="SVB").move_to(RIGHT * 3.5 + UP * 0.9)
        key = VGroup(Square(side_length=0.27, stroke_width=0, fill_color=DEPOSIT, fill_opacity=0.95),
                     label(r"= \$1 billion of deposits", font_size=28, color=DEPOSIT)).arrange(RIGHT, buff=0.18)
        key.next_to(money, UP, buff=0.3).align_to(money, LEFT)
        days = VGroup(*[label(d, font_size=34, color=GREY_B) for d in (r"Wed 8", r"Thu 9", r"overnight", r"Fri 10")])
        days.arrange(RIGHT, buff=0.75).move_to(RIGHT * 3.5 + UP * 3.1)
        tag = published_tag(r"Barr, Senate testimony, 28 March 2023; the Federal Reserve's review (April 2023); "
                            r"deposits at year-end 2022: SVB's Form 10-K", corner=DR, font_size=16)
        phones = VGroup(*[phone(1.0, screen="#1B2433") for _ in range(6)]).arrange(RIGHT, buff=0.32)
        phones.move_to(RIGHT * 3.5 + DOWN * 1.35)

        def big(tex, color):
            return label(tex, font_size=54, color=color).move_to(RIGHT * 3.5 + DOWN * 2.6)

        def today(k):
            return [d.animate.set_color(E.ACCENT if i == k else GREY_B) for i, d in enumerate(days)]

        units = money.units
        leaving, queue = units[total - out:], units[total - out - asked:total - out]
        sold = big(r"bonds sold at a loss", GREY_A)
        with self.voiceover(
            "In March 2023, Silicon Valley Bank was the sixteenth largest bank in America, banker to thousands of "
            "technology start-ups. <bookmark mark='a'/> On Wednesday the eighth it announced it had sold bonds at a "
            "loss and would raise new capital. <bookmark mark='b'/> On Thursday its customers withdrew forty-two "
            "billion dollars, in a single day, most of it from their phones. <bookmark mark='c'/> Overnight they asked "
            "for a hundred billion more, to be paid in the morning. <bookmark mark='d'/> On Friday morning the bank "
            "was closed by its regulator. <bookmark mark='e'/> About ninety-four percent of its deposits had been "
            "above the insured limit."
        ) as vo, self.wide():
            self.add(money.ghosts)
            self.play(FadeIn(bank, shift=UP * 0.2), FadeIn(tag),
                      LaggedStart(*[FadeIn(u, shift=DOWN * 0.25) for u in units], lag_ratio=0.012, run_time=3.0))
            self.play(FadeIn(key), LaggedStart(*[FadeIn(d) for d in days], lag_ratio=0.2))
            vo.wait_until("a")
            self.play(*today(0), FadeIn(sold, shift=UP * 0.1))
            vo.wait_until("b")
            n = big(rf"$-$\${out} billion in a day", RUN)
            self.play(*today(1), FadeOut(sold), FadeIn(phones, shift=UP * 0.2), leaving.animate.set_fill(RUN), run_time=0.9)
            fly = [u.animate(path_arc=-0.6).scale(0.35).move_to(phones[k % 6][1].get_center()
                   + RIGHT * 0.09 * (k // 6 % 3 - 1) + UP * (0.16 * (k // 18) - 0.2)) for k, u in enumerate(reversed(leaving))]
            self.play(LaggedStart(*fly, lag_ratio=0.05, run_time=3.6), FadeIn(n))
            vo.wait_until("c")
            m = big(rf"\${asked} billion more asked for", RUN)
            self.play(*today(2), FadeOut(n), FadeIn(m),
                      LaggedStart(*[u.animate.set_fill(RUN, opacity=0.55) for u in reversed(queue)], lag_ratio=0.02,
                                  run_time=2.6))
            vo.wait_until("d")
            shut = rating_stamp("CLOSED", 2.9, RUN).move_to(bank)
            self.play(*today(3), FadeOut(m), bank.animate.set_opacity(0.35), GrowFromCenter(shut), run_time=0.7)
            vo.wait_until("e")
            safe = round((1 - s["uninsured_share"]) * total)
            share = big(rf"about {100 * s['uninsured_share']:.0f}\% not insured", HOLD)
            self.play(FadeOut(phones), FadeOut(leaving), FadeIn(share),
                      *[g.animate.set_stroke(HOLD, width=2.2, opacity=1) for g in money.ghosts[safe:]],
                      units[:safe].animate.set_fill(EQUITY, opacity=0.95),
                      units[safe:total - out].animate.set_fill(opacity=0), run_time=1.6)
        self.clear_scene()

    def weekly(self):
        s = load("svb")
        sm = s["small"]
        ax = plane([2022.0, 2025.0], [4850, 5350], center=LEFT * 2.2 + DOWN * 0.1, x_length=7.8, y_length=5.0,
                   xticks=[2022, 2023, 2024, 2025], yticks=[4900, 5100, 5300], ylabel=r"deposits at small US banks, \ "
                   r"billions of dollars", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: commas(v), font_size=26)
        line_ = path(ax, sm["t"], sm["v"], color=DEPOSIT, width=5, smooth=False)
        k = sm["dates"].index("2023-03-15")
        mark = dot(ax, sm["t"][k], sm["v"][k], color=RUN, r=0.14)
        side = VGroup(
            label(rf"small banks \\ $-$\${s['small_drop']:.0f} billion", font_size=42, color=RUN),
            label(rf"large banks \\ $+$\${s['large_change']:.0f} billion", font_size=42, color=EQUITY),
            label(r"which is next?", font_size=42, color=E.ACCENT),
        ).arrange(DOWN, buff=0.7).move_to(RIGHT * 4.9)
        tag = data_tag(r"Federal Reserve, \ H.8: \ deposits of small domestically chartered banks, \ weekly, \ via "
                       r"FRED", corner=DR, font_size=16)
        with self.voiceover(
            "It did not stop at one bank. Here are deposits at America's small banks, week by week. "
            f"<bookmark mark='a'/> In the week to the fifteenth of March they fell by about {s['small_drop']:.0f} "
            f"billion dollars. <bookmark mark='b'/> Large banks gained about {s['large_change']:.0f} billion. "
            "<bookmark mark='c'/> Depositors everywhere were asking which bank would be next. Two more failed that "
            "spring. The model that explains all of this was written forty years earlier, and it explains a run on "
            "a London bank in 1866 just as well."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(line_), run_time=2)
            vo.wait_until("a")
            self.play(GrowFromCenter(mark), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
        self.clear_scene()

    def question(self):
        q = wrapped_label(ASK, 12.0, 40, E.ACCENT).to_edge(UP, buff=0.8)
        crowd = VGroup(*[person(0.62, color=RUN) for _ in range(5)]).arrange(RIGHT, buff=0.14)
        run_ = VGroup(crowd, bank_building(1.5)).arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
        stops = VGroup(billing_clock(1.25, accent=CB), umbrella(1.35, color=CB), bank_building(1.5, color=CB)
                       ).arrange(RIGHT, buff=0.4)
        cost = price_tag("?", 1.7, color=EQUITY)
        cards = VGroup()
        for art, words, col, x in ((run_, r"a sound bank fails", RUN, -4.6), (stops, r"suspend, insure, lend", CB, 0.0),
                                   (cost, r"at what cost?", EQUITY, 4.6)):
            box_ = RoundedRectangle(corner_radius=0.18, width=4.35, height=3.5, stroke_color=col, stroke_width=2,
                                    fill_color=CARD_FILL, fill_opacity=0.9)
            art.scale_to_fit_width(min(art.width, 3.8)).move_to(box_.get_center() + UP * 0.45)
            cards.add(VGroup(box_, art, label(words, font_size=34, color=col).move_to(box_.get_bottom() + UP * 0.55))
                      .move_to(RIGHT * x + DOWN * 0.7))
        with self.voiceover(
            "This part's question: why are banks fragile, and can they be made safe? <bookmark mark='a'/> Why can a "
            "bank that has done nothing wrong fail when its depositors panic? <bookmark mark='b'/> What stops a run: "
            "suspending payments, insuring deposits, or a lender of last resort? <bookmark mark='c'/> And what does "
            "each of those cost?"
        ) as vo:
            self.play(FadeIn(q, shift=DOWN * 0.2))
            for mk, c in zip("abc", cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.2))
        self.clear_scene()

    def title(self):
        d = load("dd")
        mini = plane([0, 0.85], [0, 2.0], x_length=4.2, y_length=1.6)
        logo = VGroup(path(mini, d["f"], d["stay"], STAY, width=3), seg(mini, 0, d["c1"], 0.85, d["c1"], RUN, width=3))
        t = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 26 \ $\cdot$ \ Banks and Runs", font_size=34, color=E.ACCENT)
        VGroup(logo, t, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part twenty-six: banks and runs."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(t), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()

    def advice(self):
        c = label(r"This part explains how banks work and fail. \ It is not financial advice about any bank or "
                  r"deposit.",
                  font_size=26, color=GREY_A)
        with self.voiceover("A note before we start: this part explains how banks work and why they fail. It is not "
                            "advice about any bank or any deposit."):
            self.play(FadeIn(c))
        self.clear_scene()
