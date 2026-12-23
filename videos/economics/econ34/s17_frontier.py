from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ34.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ who sets exchange rates?", r"If not fundamentals, what moves currencies?",
             "Chapter fifteen. Frontier: who sets exchange rates?",
             lit={2015: r"Gabaix and Maggiori", 2021: r"Itskhoki and Mukhin"}, scale=("market", "world"),
             horizon=("a day", "a decade"))
        self.intermediaries()
        self.questions()

    def intermediaries(self):
        cards = point_cards([
            (r"financiers with limited balance sheets", r"Gabaix and Maggiori (2015): \\ currencies are priced by \\ "
                                                        r"intermediaries who must be \\ paid to hold the risk", USD, "bank_building"),
            (r"the disconnect", r"Itskhoki and Mukhin (2021): \\ a shock in financial markets, \\ not in goods, \\ "
                                r"explains why rates are \\ volatile and disconnected", GBP, "bolt"),
            (r"convenience", r"dollar bonds pay less \\ because they are useful: \\ the convenience yield \\ that "
                             r"moves the dollar", DEM, "note_bill"),
        ], width=12.6, cols=3, font_size=20).move_to(DOWN * 0.1)
        head = label(r"the exchange-rate disconnect: \ rates move a lot, \ and not with output, \ prices or money",
                     font_size=24, color=E.ACCENT).to_edge(UP, buff=0.5)
        tag = published_tag(r"Gabaix and Maggiori, \ \emph{QJE} 130(3) (2015); \ Itskhoki and Mukhin, \ \emph{JPE} "
                            r"129(8) (2021)", corner=DR, font_size=12)
        puzzles = VGroup(
            label(r"the random walk \ (chapter 5)", font_size=19, color=GREY_A),
            label(r"Fama's negative slopes \ (chapter 4)", font_size=19, color=GREY_A),
            label(r"parity's slow return \ (chapter 3)", font_size=19, color=GREY_A),
        ).arrange(RIGHT, buff=1.2).to_edge(DOWN, buff=0.9)
        with self.voiceover(
            "This part's evidence adds up to a puzzle with a name: the exchange-rate disconnect. Exchange rates move "
            "a lot, and their moves have little to do with output, prices or money. The frontier looks for what "
            "moves them in finance. <bookmark mark='a'/> Xavier Gabaix and Matteo Maggiori model currencies as "
            "priced by financiers whose balance sheets are limited, who must be paid to hold currency risk; when "
            "their capacity shrinks, exchange rates move with no change in fundamentals. <bookmark mark='b'/> Oleg "
            "Itskhoki and Dmitry Mukhin show that a single shock in financial markets, rather than in goods markets, "
            "reproduces the random walk, the forward premium puzzle and the slow return to parity all at once. "
            "<bookmark mark='c'/> And a growing literature traces the dollar's moves to the convenience of dollar "
            "assets, which investors accept lower returns to hold."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in puzzles], lag_ratio=0.5), run_time=2.0)
            for mk, c in zip("abc", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def questions(self):
        tag = published_tag(r"Rey (2013); \ Gopinath et al.\ (2020); \ Itskhoki and Mukhin (2021)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "The open questions. <bookmark mark='a'/> How long the dollar's dominance lasts, and what could replace "
            "it. <bookmark mark='b'/> Whether a floating exchange rate insulates anyone from the global financial "
            "cycle. <bookmark mark='c'/> When capital controls and large reserves are the right tools. "
            "<bookmark mark='d'/> What makes a currency union last, with the euro's design still unfinished. "
            "<bookmark mark='e'/> And why parity returns so slowly."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.6), label("?", font_size=190, color=E.ACCENT), buff=0.8), r"the open questions", E.ACCENT),
                B.Panel(B.row(D.note_bill(3.0), B.pic("hourglass", 2.2), buff=1.0), r"how long will the dollar rule?", USD),
                B.Panel(B.row(D.sailboat(2.2), B.pic("repeat", 2.0), D.world_map(3.4, color=GREY_C), buff=0.8), r"does floating shield anyone from the global cycle?", RES),
                B.Panel(B.row(B.pic("lock", 2.2), B.many(lambda j: D.gold_bar(1.0), 6, 3, 0.15), buff=1.0), r"when are controls and reserves right?", CALM),
                B.Panel(B.row(B.pic("ring", 2.4), B.pic("chain_break", 2.2), buff=1.0), r"what makes a currency union last?", DEM),
                B.Panel(B.plot((lambda x: 0.85 * 2.72 ** (-1.3 * x), PRICE), (lambda x: 0.08, GREY_B)), r"and why is parity so slow? (schematic)", PRICE),
            ], tag=tag)
        self.clear_scene()
