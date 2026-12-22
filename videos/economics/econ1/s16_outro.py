from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ1.common import *  # noqa: F403

PROBLEMS = [
    r"Crusoe catches $F = 3\sqrt{h}$ fish and gathers $C = 4\sqrt{10-h}$ coconuts. \ Show that a fish costs "
    r"$\tfrac{4}{3}\sqrt{h/(10-h)}$ coconuts; \ evaluate it at $h = 5$, and say why it rises with $h$.",
    r"Ana needs 2 hours per fish and 3 per coconut; \ Bo needs 4 and 4. \ Who has an absolute advantage in what, \ "
    r"who a comparative advantage, \ and at what prices (coconuts per fish) do both gain from trade?",
    r"Buyers' cards: \$5, \$4, \$3, \$2, \$1. \ Sellers' cards: \$1.50, \$2.50, \$3.50, \$4.50, \$5.50. \ Find the "
    r"competitive quantity, the price band and the largest total gain. \ A sixth seller arrives with a \$1.00 card: "
    r"what changes?",
    r"In Haifa the fined centres averaged 8.0, 16.4 and 18.7 late pick-ups a week before, during and after the "
    r"fine; \ the others 10.0, 9.2 and 8.25. \ Compute the difference in differences for each period, \ and state "
    r"the assumption it rests on.",
    r"Derive the rule of 70. \ How long does income take to double at 0.164\% a year, \ and at 1.334\%? \ By what "
    r"factor does it rise in a century at 2\%?",
    r"A city fines littering, \ and complaints about litter rise. \ Give two explanations other than ``the fine "
    r"caused more littering'', \ and a design that would tell them apart.",
    r"$\star$ \ Simon's Martian, measured: \ for one country, \ estimate how much economic activity is coordinated "
    r"inside firms rather than between them through markets. \ What data would you need, \ and what would mislead you?",
]


class Outro(VoiceoverScene):
    def construct(self):
        self.answer()
        self.recap()
        self.problems()
        self.references()
        self.next_part()
        end_screen(self)

    def answer(self):
        with self.voiceover(
            "So: who feeds Paris? <bookmark mark='a'/> Nobody, and millions of people. <bookmark mark='b'/> Each of them knows one small "
            "thing, <bookmark mark='c'/> and they are coordinated by prices that carry what nobody knows in full. <bookmark mark='d'/> And the same order "
            "can fail, in ways that very clever people did not see coming."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.city(3.6), label("?", font_size=200, color=E.ACCENT), buff=1.0), r"who feeds Paris?", E.ACCENT),
                B.Panel(B.row(B.people(40, CRUSOE, 0.7, 10), buff=1), r"nobody, and millions of people", CRUSOE),
                B.Panel(B.row(*[B.named(m, t, c, 42) for m, t, c in ((B.row(D.person(1.4, color=CRUSOE), D.wheat(1.3), buff=0.1), r"a harvest", CRUSOE), (B.row(D.person(1.4, color=TIN), D.van(1.5), buff=0.1), r"a road", TIN), (B.row(D.person(1.4, color=FRIDAY), D.shop(1.3), buff=0.1), r"a street", FRIDAY))], buff=1.0), r"each knows one small thing", TIN),
                B.Panel(B.row(D.wheat(1.7), D.van(1.9), D.price_tag("$", 2.0), D.shop(1.7), D.house(1.5), buff=0.6), r"prices carry what no one knows in full", E.ACCENT),
                B.Panel(B.row(B.plot((lambda x: 0.35 + 0.8 * x if x < 0.6 else 0.83 - 1.7 * (x - 0.6), E.MISS), w=4.6, h=2.6), B.people(3, GREY_B, 1.3), buff=1.0), r"and it can fail, in ways clever people miss (schematic)", E.MISS),
            ])
        self.clear_scene()

    def recap(self):
        pit, ric, pins, tin, fine, lr, c = (load(k) for k in ("pit", "ricardo", "pins", "tin", "fine", "longrun", "collapses"))
        items = [
            (B.row(label(dollars(pit["p_lo"]), font_size=46, color=E.DEMAND), label(r"to", font_size=32), label(dollars(pit["p_hi"]), font_size=46, color=E.DEMAND), buff=0.2), r"strangers found the price", E.DEMAND),
            (B.pic("two_paths", 1.4), r"cost is what you give up", CRUSOE),
            (B.row(D.person(1.3, color=CRUSOE), D.person(1.3, color=FRIDAY), buff=0.3), r"both gain, whoever's better", FRIDAY),
            (B.say_(rf"{pins['per_person']:,}".replace(",", "{,}"), E.FIRMS, 70), r"pins a man, by sharing the work", E.FIRMS),
            (D.price_tag("TIN", 1.7), r"one price told sixty users", TIN),
            (B.say_(rf"$+{fine['did']:.0f}$", FINE, 80), r"late pick-ups a week, once fined", FINE),
            (B.say_(rf"$\times{lr['world_ratio']:.0f}$", WHITE, 80), r"richer, since 1820", WHITE),
            (D.world_map(2.4, color=E.OUGHT), r"a model is a map, wrong on purpose", E.OUGHT),
            (B.say_(rf"$-{100 - c['gdp29_min']:.0f}\%$", E.MISS, 76), r"1929: the order can fail", E.MISS),
            (D.wrench(1.4), r"and the series has its tools", E.ACCENT),
        ]
        head = label(r"Part 1, \ in ten pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part one in ten lines. <bookmark mark='r1'/> Strangers holding private cards found the competitive "
            "price in three periods. <bookmark mark='r2'/> Cost is what you give up, and it rises as you do more of one thing. <bookmark mark='r3'/> Two "
            "people gain from trade whenever their costs differ, even if one is better at everything. <bookmark mark='r4'/> A pin factory "
            "multiplies what each worker makes, if there's a market for the pins. <bookmark mark='r5'/> One price told sixty users of tin "
            "what none of them knew. <bookmark mark='r6'/> A fine became a price, and late pick-ups rose. <bookmark mark='r7'/> Income was nearly flat for "
            "centuries, and has risen fifteenfold since 1820. <bookmark mark='r8'/> A model is a map, wrong on purpose, and what is must "
            "be kept apart from what ought to be. <bookmark mark='r9'/> The order can fail: in 1929 badly, and in 2008 unforeseen. <bookmark mark='r10'/> And "
            "the series has its tools: the Tableau, Agora, the Island, the Facts and the Dials."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=36.0, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=22, width=13.0)
        with self.voiceover(
            "The problems. A derivation of Crusoe's opportunity cost; a comparative advantage puzzle; a pit market "
            "to solve by hand; the Haifa data, as a difference in differences; the arithmetic of compound growth; "
            "a design critique; and a research problem, marked with a star, on Simon's Martian. Full solutions are "
            "in the part's notes."
        ):
            self.play(FadeIn(ps.head))
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in ps.rows], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"Adam Smith, \emph{The Wealth of Nations} (1776), Book I, chs 1--3",
             r"David Ricardo, \emph{Principles of Political Economy and Taxation} (1817), ch. 7",
             r"Fr\'ed\'eric Bastiat, \emph{Economic Sophisms} (1845)",
             r"The CORE Team, \emph{The Economy}, units 1--2; \ N. Gregory Mankiw, \emph{Principles of Economics}, chs "
             r"1--3",
             r"Robert Heilbroner, \emph{The Worldly Philosophers}; \ Dani Rodrik, \emph{Economics Rules} (2015)"],
            [r"Hayek (1945), ``The Use of Knowledge in Society'', \emph{AER} 35",
             r"Coase (1937), ``The Nature of the Firm'', \emph{Economica} 4; \ Simon (1991), \emph{JEP} 5(2)",
             r"Chamberlin (1948), \emph{JPE} 56; \ Smith (1962), \emph{JPE} 70; \ Gode and Sunder (1993), \emph{JPE} "
             r"101; \ Cliff (1997)",
             r"Gneezy and Rustichini (2000), ``A Fine Is a Price'', \emph{Journal of Legal Studies} 29",
             r"Friedman (1953), ``The Methodology of Positive Economics''; \ Read (1958), ``I, Pencil''",
             r"Bolt and van Zanden (2024), the Maddison Project Database 2023; \ Besley and Hennessy (2009)"])
        with self.voiceover(
            "The reading for this part: Smith, Ricardo and Bastiat in the original; the first chapters of any "
            "principles textbook, such as the CORE team's free one, or Mankiw's; and the papers by Hayek, Coase, "
            "Simon, Smith, and Gneezy and Rustichini. Each is short, and each is still worth reading."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        isl = island_shape(8.0, 3.8).move_to(DOWN * 0.4)
        old = VGroup(islander("crusoe", 0.7, name=True, font_size=16), islander("friday", 0.7, name=True,
                                                                                font_size=16))
        old.arrange(RIGHT, buff=0.4).move_to(isl.get_center() + LEFT * 2.0)
        new = VGroup(*[islander(k, 0.7, name=True, font_size=16) for k in ("ana", "bo", "chidi", "dara")])
        new.arrange(RIGHT, buff=0.35).move_to(isl.get_center() + RIGHT * 1.6)
        boat = VGroup(Polygon([-0.8, 0, 0], [0.8, 0, 0], [0.55, -0.32, 0], [-0.55, -0.32, 0], stroke_width=0,
                              fill_color="#8A6A3B", fill_opacity=1),
                      Line([0, 0, 0], [0, 0.9, 0], color=GREY_A, stroke_width=3),
                      Polygon([0.05, 0.85, 0], [0.05, 0.15, 0], [0.6, 0.2, 0], stroke_width=0, fill_color=GREY_A,
                              fill_opacity=0.9)).move_to([6.2, -2.6, 0])
        stall = VGroup(fish_glyph(0.5), label(r"fish: \ \$?", font_size=24, color=E.ACCENT)).arrange(RIGHT, buff=0.15)
        stall.next_to(new, UP, buff=0.4)
        nxt = VGroup(label(r"Next: \ Part 2", font_size=30, color=GREY_B),
                     label(r"The Scissors", font_size=56, color=WHITE),
                     label(r"what sets a price? \ demand and supply, \ built from the cards", font_size=26,
                           color=GREY_A)).arrange(DOWN, buff=0.15).to_edge(UP, buff=0.35)
        logo = scissors_logo(0.9).next_to(nxt[1], LEFT, buff=0.4)
        with self.voiceover(
            "And here's the problem the next part opens with. <bookmark mark='a'/> A boat comes ashore, and four "
            "more people step off it: Ana, Bo, Chidi and Dara. <bookmark mark='b'/> Ana fishes. Bo would like to buy. "
            "Soon there is a fish market on the Island, with buyers and sellers on both sides, and a question: what "
            "will a fish cost? "
            "<bookmark mark='c'/> Part two: the scissors. Why water is cheap and diamonds are dear, how demand and "
            "supply are built from the cards in the pit, and who really pays a tax."
        ) as vo:
            self.play(FadeIn(isl), FadeIn(old))
            vo.wait_until("a")
            self.play(boat.animate.move_to([3.8, -2.2, 0]), run_time=2)
            self.play(LaggedStart(*[FadeIn(n, shift=LEFT * 0.3) for n in new], lag_ratio=0.3))
            vo.wait_until("b")
            self.play(FadeIn(stall, shift=UP * 0.1))
            vo.wait_until("c")
            self.play(FadeIn(nxt), FadeIn(logo))
        self.wait(3.0)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.5)
