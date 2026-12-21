from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ27.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ supply shocks that cut demand", r"Can a shutdown cause a demand shortage "
             r"bigger than itself?", "Chapter fifteen. Frontier: supply shocks that cut demand.",
             lit={2022: r"Guerrieri, Lorenzoni, Straub and Werning"}, scale=("market", "nation"),
             horizon=("a quarter",))
        self.question()
        self.mechanism()
        self.open_()

    def question(self):
        tag = published_tag(r"Guerrieri, \ Lorenzoni, \ Straub and Werning, \ AER 112(5) (2022): \ 1437--1474",
                            corner=DR, font_size=16)
        with self.voiceover(
            "The frontier starts in the spring of 2020. <bookmark mark='a'/> Restaurants, cinemas and airlines were "
            "shut, by law. <bookmark mark='b'/> That is a supply shock: those things simply could not be bought. "
            "<bookmark mark='c'/> In the picture of chapter ten, a supply shock raises prices. But that spring, "
            "prices across the economy fell, and so did spending on things that were still open. "
            "<bookmark mark='d'/> Veronica Guerrieri, Guido Lorenzoni, Ludwig Straub and Ivan Werning explained it "
            "in 2022. <bookmark mark='e'/> A supply shock can be Keynesian: it can cut demand by more than it cuts "
            "supply."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("cell_virus", 2.6), label(r"spring 2020", font_size=100, color=E.ACCENT), buff=1.0), r"the frontier starts here", E.ACCENT),
                B.Panel(B.row(B.crossed(D.restaurant(2.4)), B.crossed(D.film_roll(1.9)), B.crossed(D.plane(3.0)), buff=1.0), r"shut, by law", GREY_A),
                B.Panel(B.row(D.cart(2.6), B.crossed(D.shop(2.8)), buff=1.0), r"a supply shock: it can't be bought", OUTPUT),
                B.Panel(B.row(B.named(Arrow(DOWN, UP, buff=0, stroke_width=16, color=GREY_B), r"textbook: prices up", GREY_B, 40), B.named(Arrow(UP, DOWN, buff=0, stroke_width=16, color=PRICE), r"that spring: down", PRICE, 40), buff=2.2), r"but prices fell, even where shops were open", PRICE),
                B.Panel(B.row(B.people(4, E.ACCENT, 1.8), label(r"2022", font_size=110, color=E.ACCENT), buff=1.0), r"four economists explained it", GREY_A),
                B.Panel(B.bars([(2, "", r"supply falls", OUTPUT), (3, "", r"demand falls", SPEND)], width=1.8, buff=2.6), r"a Keynesian supply shock (schematic)", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def mechanism(self):
        with self.voiceover(
            "How? <bookmark mark='a'/> In an economy with one good, it cannot happen: if supply falls, there is "
            "always too much demand, not too little. <bookmark mark='b'/> With two sectors it can. A waiter in a "
            "closed restaurant loses income, and stops spending in the sectors that are still open. "
            "<bookmark mark='c'/> If households cannot borrow against the better times to come, the lost income "
            "spills over in full. <bookmark mark='d'/> And if the goods are poor substitutes, money not spent on "
            "dinners is saved, not spent on books. Then demand falls by more than supply. "
            "<bookmark mark='e'/> Their conclusions cut against the textbook. Ordinary fiscal stimulus is weaker "
            "than usual, because the multiplier has to run through shops that are shut. "
            "<bookmark mark='f'/> And monetary policy, as long as it is not stuck at zero, can do more, by keeping "
            "firms alive until they can reopen."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(label("?", font_size=260, color=E.ACCENT), r"how?", E.ACCENT),
                B.Panel(B.row(D.shop(3.0), B.many(lambda k: D.person(1.1, color=SPEND), 5, 5, 0.15), buff=1.0), r"one good: too many buyers, never too few", GREY_A),
                B.Panel(B.then(B.crossed(D.restaurant(2.2)), D.person(2.0, color=PRICE), B.crossed(D.book(1.5))), r"the waiter stops buying books", PRICE),
                B.Panel(B.row(D.person(2.4, color=PRICE), B.crossed(D.pay_card(2.8)), buff=1.0), r"no borrowing, so the loss spills over", PRICE),
                B.Panel(B.row(B.crossed(D.burger(2.0)), B.arrow(), B.coins(5, 2.2, color=SAVE), buff=0.9), r"dinner money is saved, not spent on books", SAVE),
                B.Panel(B.row(D.note_bill(2.6), B.arrow(), B.crossed(D.restaurant(2.6)), buff=0.9), r"stimulus can't run through shut shops", GOV),
                B.Panel(B.row(D.bank_building(2.8), B.arrow(), D.shop(2.8), B.pic("clock", 1.9), buff=0.7), r"but easy money can keep them alive", RATE),
            ])
        self.clear_scene()

    def open_(self):
        with self.voiceover(
            "The questions still open. <bookmark mark='a'/> How much of any slump is a shortage of demand, and how "
            "much a loss of supply? The answer decides the policy. <bookmark mark='b'/> How long is the short run, "
            "and does a long slump leave scars on what the economy can produce, so that demand shapes supply? "
            "<bookmark mark='c'/> How big are multipliers when interest rates are at zero, or when the slump hits "
            "one region and not the rest? <bookmark mark='d'/> And can a central bank stuck at zero escape by "
            "promises alone?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pic("light_bulb", 3.0), r"still open", E.ACCENT),
                B.Panel(B.row(D.cart(2.6), D.scales(2.8), D.factory(2.8), buff=1.0), r"a shortage of demand, or a loss of supply?", SPEND),
                B.Panel(B.plot((lambda x: 0.2 + 0.7 * x, GREY_B), (lambda x: 0.2 + 0.7 * x if x < 0.35 else 0.12 + 0.62 * x, PRICE)), r"does a long slump leave scars? (schematic)", OUTPUT),
                B.Panel(B.row(D.capitol(2.8), label(r"$\times\, ?$", font_size=170, color=GOV), buff=0.9), r"how big are multipliers, and when?", GOV),
                B.Panel(B.row(D.bank_building(2.8), B.bubble(r"I promise", RATE, 54), buff=0.4), r"can promises alone lift an economy off zero?", RATE),
            ])
        self.clear_scene()
