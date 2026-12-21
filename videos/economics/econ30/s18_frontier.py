from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ30.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 16, r"Frontier: \ the model after 2021", r"What did the surge of 2021--23 teach the New Keynesian "
             r"model?", "Chapter sixteen. Frontier: the model after 2021.",
             lit={2023: r"Benigno and Eggertsson", 2018: r"Kaplan, \ Moll and Violante"}, scale=("nation",),
             horizon=("a quarter", "three years"))
        self.surge()
        self.open_()

    def surge(self):
        S = load("sticky")
        tag = published_tag(r"Benigno and Eggertsson, \ NBER WP 31197 (2023); \ the Atlanta Fed's CPIs via FRED",
                            corner=DR, font_size=16)
        with self.voiceover(
            "The surge of 2021 to 2023 tested this model hard. <bookmark mark='a'/> Here is what it had to learn. "
            f"<bookmark mark='b'/> Flexible prices moved first, up {S['peak_flex_2022']:.0f} percent by February "
            f"2022, and sticky prices followed, peaking at {S['peak_sticky_2022']:.1f} percent that December. "
            "<bookmark mark='c'/> When many firms reprice at once, as they did, a fairy who visits a fixed share "
            "each quarter is wrong; pricing that depends on the state of the economy fits better. "
            "<bookmark mark='d'/> The Phillips curve may steepen when labour markets are very tight, Benigno and "
            "Eggertsson's bent curve from Part twenty-eight. <bookmark mark='e'/> Supply shocks travelled through "
            "networks of firms, not as one cost-push term. <bookmark mark='f'/> And long-run expectations stayed "
            "anchored, mostly, which helped inflation fall without a recession."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.flame(2.2), label(r"2021--23", font_size=140, color=INFL), buff=0.9), r"the surge tested this model hard", INFL),
                B.Panel(B.row(D.book(2.2), B.pic("light_bulb", 2.0), buff=1.0), r"what it had to learn", E.ACCENT),
                B.Panel(B.bars([(S["peak_flex_2022"], rf"{S['peak_flex_2022']:.0f}\%", r"flexible: February 2022", FLEX), (S["peak_sticky_2022"], rf"{S['peak_sticky_2022']:.1f}\%", r"sticky: December 2022", STICKY)], width=1.8, buff=3.4), r"flexible prices went first, sticky ones after", E.ACCENT),
                B.Panel(B.row(B.crossed(B.pic("dice", 2.0)), B.arrow(), B.many(lambda j: D.price_tag("$", 1.1), 8, 4, 0.2), buff=0.8), r"many repriced at once: no fixed share fits", PRICE),
                B.Panel(B.plot((lambda x: 0.15 + 0.12 * x if x < 0.65 else 0.228 + 1.8 * (x - 0.65), INFL), names=((r"tight labour markets", 0.75, -0.13, GREY_A),)), r"the curve may bend up when jobs are tight (schematic)", INFL),
                B.Panel(B.row(D.factory(1.6), B.arrow(1.2), D.factory(1.6), B.arrow(1.2), D.factory(1.6), B.arrow(1.2), D.price_tag("$", 1.7), buff=0.35), r"supply shocks ran from firm to firm", COST),
                B.Panel(B.row(B.pic("lock", 2.2), D.person(2.2, color=CB), buff=1.0), r"and expectations held, mostly: no recession", CB),
            ], tag=tag)
        self.clear_scene()

    def open_(self):
        tag = published_tag(r"Kaplan, \ Moll and Violante, \ \emph{AER} 108(3) (2018)", corner=DR, font_size=16)
        with self.voiceover(
            "The open questions follow. <bookmark mark='a'/> Is the frequency of price changes a constant, or a "
            "choice that rises when inflation does? <bookmark mark='b'/> How much does monetary policy work through "
            "people's incomes rather than through interest rates, as models with many households suggest? "
            "<bookmark mark='c'/> What does forward guidance really do, once the puzzle is fixed? "
            "<bookmark mark='d'/> And can models with many households and many firms be solved and estimated? The "
            "research tier of this series takes them up."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.6), label("?", font_size=190, color=E.ACCENT), buff=0.8), r"the open questions", E.ACCENT),
                B.Panel(B.row(B.named(B.pic("lock", 1.8), r"a constant?", STICKY, 48), label(r"or", font_size=60), B.named(B.pic("two_paths", 1.9), r"a choice?", PRICE, 48), buff=1.2), r"how often prices change", PRICE),
                B.Panel(B.row(B.named(D.note_bill(2.2), r"incomes?", OUTPUT, 48), label(r"or", font_size=60), B.named(B.say_(r"\%", RATE, 130), r"rates?", RATE, 48), buff=1.4), r"how does policy reach people?", CB),
                B.Panel(B.row(D.bank_building(2.2), B.bubble(r"low for long", CB, 62), label("?", font_size=160, color=E.ACCENT), buff=0.6), r"what do promises about rates really do?", CB),
                B.Panel(B.row(B.people(10, OUTPUT, 1.0, 5), B.many(lambda j: D.factory(1.2), 6, 3, 0.2), D.laptop(2.2), buff=0.7), r"can many households and firms be solved?", FLEX),
            ], tag=tag)
        self.clear_scene()
