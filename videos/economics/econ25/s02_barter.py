from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ25.common import *  # noqa: F403


class Barter(VoiceoverScene):
    def construct(self):
        card(self, 1, r"Barter, \ and what money does", r"Why is trading without money so hard?",
             "Chapter one. Barter, and what money does.", lit={1875: r"Jevons", 1998: r"Kocherlakota"},
             scale=("person", "market"), horizon=("a day",))
        self.zelie()
        self.coincidence()
        self.functions()
        self.memory()

    def zelie(self):
        tag = published_tag(r"Jevons, \emph{Money and the Mechanism of Exchange} (1875), \ ch.\ 1", corner=DR,
                            font_size=16)
        with self.voiceover(
            "William Stanley Jevons opened his book on money, in 1875, with a story. "
            "<bookmark mark='a'/> Mademoiselle Zélie, a singer from a Paris theatre, gave a concert in the Society "
            "Islands, in the Pacific, for a third of the takings. <bookmark mark='b'/> Her share came to three pigs, "
            "twenty-three turkeys, forty-four chickens, five thousand coconuts, <bookmark mark='c'/> and quantities "
            "of bananas, lemons and oranges. <bookmark mark='d'/> Coins were scarce on the islands, she could eat "
            "very little of it herself, and there was nobody to sell it to. So, Jevons reports, the fruit went to "
            "feed the pigs and the poultry."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.book(2.4), label(r"1875", font_size=120, color=E.ACCENT), buff=1.0), r"Jevons opens his book with a story", E.ACCENT),
                B.Panel(B.row(D.person(2.8, color=MONEY), D.note_glyph(1.6, color=MONEY), B.people(6, GREY_B, 1.1, 3), buff=0.8), r"a singer from Paris, a concert in the Pacific", GREY_A),
                B.Panel(B.row(*[B.named(m, t, COCO, 40) for m, t in ((D.pig(1.9), r"3 pigs"), (D.chicken(1.4), r"23 turkeys"), (D.chicken(1.4), r"44 chickens"), (Circle(0.65, stroke_width=0, fill_color="#8B5A2B", fill_opacity=1), r"5{,}000 coconuts"))], buff=0.9), r"her share of the takings", WHITE),
                B.Panel(B.row(*[D.banana(1.6) for _ in range(3)], Circle(0.55, stroke_width=0, fill_color="#F2D04E", fill_opacity=1), Circle(0.6, stroke_width=0, fill_color="#F29A3E", fill_opacity=1), buff=0.6), r"and bananas, lemons and oranges", GREY_A),
                B.Panel(B.row(D.banana(1.5), D.banana(1.5), B.arrow(), D.pig(2.8), buff=0.7), r"nobody to sell to: the pigs ate well", PRICE),
            ], tag=tag)
        self.clear_scene()

    def coincidence(self):
        b = load("barter")
        ax = plane([2, 12], [0, 1.0], center=LEFT * 2.2 + DOWN * 0.3, x_length=7.2, y_length=4.8,
                   xticks=[2, 4, 6, 8, 10, 12], yticks=[0, 0.25, 0.5, 0.75, 1.0], xlabel=r"number of goods",
                   ylabel=r"chance a stranger will trade with you", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:g}", font_size=16)
        ns = np.linspace(2, 12, 200)
        bar = path(ax, ns, 1 / (ns - 1) ** 2, color=PRICE, width=4)
        mon = path(ax, ns, 1 / (ns - 1), color=MONEY, width=4)
        k = b["n"].index(10)
        side = VGroup(
            label(r"barter: \ they must have what \\ you want \emph{and} want what \\ you have: \ $1/(n-1)^2$",
                  font_size=20, color=PRICE),
            label(r"with money: \ only one side \\ has to match: \ $1/(n-1)$", font_size=20, color=MONEY),
            label(rf"ten goods: \ 1 in {1 / b['barter'][k]:.0f} \ against \ 1 in {1 / b['money'][k]:.0f}",
                  font_size=23, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).to_edge(RIGHT, buff=0.35)
        tag = agora_tag(corner=DR, font_size=14)
        with self.voiceover(
            "Jevons named the problem: the double coincidence of wants. Suppose there are n goods, you hold one and "
            "want another, and you meet a stranger at random. <bookmark mark='a'/> Under barter, the stranger "
            "must have exactly what you want and also want exactly what you have: a chance of one over n minus one, "
            "squared. <bookmark mark='b'/> If everyone accepts one good, money, in payment, only one side has to "
            "match: you can sell to anyone who wants what you have, and buy from anyone who has what you want. "
            f"<bookmark mark='c'/> With ten goods, that is one chance in {1 / b['barter'][k]:.0f} against one in "
            f"{1 / b['money'][k]:.0f}. The more goods an economy has, the more it needs money."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(bar), run_time=1.5)
            vo.wait_until("a")
            self.play(FadeIn(side[0]), Indicate(bar, color=WHITE))
            vo.wait_until("b")
            self.play(Create(mon), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
        self.clear_scene()

    def functions(self):
        n = 100
        with self.voiceover(
            "Textbooks give money three jobs. <bookmark mark='a'/> It is a medium of exchange: people accept it in "
            "payment though they do not want it for itself, only to pass it on. <bookmark mark='b'/> It is a unit "
            f"of account: with a hundred goods, prices in one unit need {n - 1} numbers, while every pair's rate of "
            f"exchange would need {n * (n - 1) // 2:,}. <bookmark mark='c'/> And it is a store of value, if its "
            "purchasing power is stable. <bookmark mark='d'/> Bonds and houses store value; any unit can be used to "
            "count. The first job, being accepted in payment, is what makes money money."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[B.note_(t, MONEY, 90, 1.8) for t in "123"], buff=1.0), r"money's three jobs", E.ACCENT),
                B.Panel(B.then(D.person(1.9, color=COCO), D.note_bill(1.8), D.person(1.9, color=FISH), D.note_bill(1.8), D.person(1.9, color=SALT)), r"1. it gets passed on", MONEY),
                B.Panel(B.bars([(n - 1, f"{n - 1}", r"prices, with money", COCO), (n * (n - 1) // 2, commas(n * (n - 1) // 2), r"prices, without", GREY_B)], width=1.8, buff=2.8), rf"2. it counts: {n} goods, one unit", COCO),
                B.Panel(B.row(D.note_bill(2.6), B.pic("clock", 2.4), D.cart(2.6), buff=1.0), r"3. it keeps, if prices are stable", CB),
                B.Panel(B.row(B.named(B.crossed(D.house(1.9)), r"stores value", GREY_B, 38), B.named(D.note_bill(2.8), r"is accepted", MONEY, 38), buff=2.0), r"being accepted is what makes it money", GREY_A),
            ])
        self.clear_scene()

    def memory(self):
        tag = published_tag(r"Kocherlakota, JET 81(2) (1998): \ 232--251", corner=DR, font_size=16)
        def stone(h=2.4):
            return VGroup(Circle(h / 2, stroke_width=0, fill_color="#9AA3B2", fill_opacity=1), Circle(h / 7, stroke_width=0, fill_color=BLACK, fill_opacity=1))
        with self.voiceover(
            "There is a deeper way to see it. <bookmark mark='a'/> Narayana Kocherlakota proved in 1998 that money is "
            "a kind of memory. <bookmark mark='b'/> If everyone could consult a complete public record of who had "
            "given what to whom, <bookmark mark='c'/> then credit and reputation could do everything that money "
            "does: you would be served because the record shows you have served others. "
            "<bookmark mark='d'/> Money is a crude substitute for that record. Holding it shows that at some point you "
            "gave something of value in exchange for it. <bookmark mark='e'/> Yap's stones, whose owners everyone "
            "remembered, were a public ledger. So is a bank's database, and so is a blockchain."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.note_bill(2.8), B.arrow(), D.book(2.2), buff=0.8), r"a deeper way to see it", E.ACCENT),
                B.Panel(B.row(B.pic("brain", 2.8), label("=", font_size=120), D.note_bill(3.0), buff=0.8), r"Kocherlakota, 1998: money is memory", E.ACCENT),
                B.Panel(B.row(B.people(5, GREY_B, 1.4), D.spreadsheet(w=3.6, h=2.6), buff=1.0), r"suppose everyone could see every past favour", GREY_A),
                B.Panel(B.row(D.person(2.2, color=BANK), B.bubble(r"you helped Ana; take one", BANK, 44), buff=0.4), r"then no money would be needed", BANK),
                B.Panel(B.then(D.person(2.2, color=COCO), D.cart(2.0), D.note_bill(2.6)), r"a note says: this person once gave", MONEY),
                B.Panel(B.row(B.named(stone(1.9), r"Yap", CB, 40), B.named(D.server_rack(2.0), r"a bank", CB, 40), B.named(B.row(*[D.container(0.9) for _ in range(3)], buff=0.1), r"a blockchain", CB, 40), buff=1.6), r"three public ledgers", CB),
            ], tag=tag)
        self.clear_scene()
