from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ16.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ auction desks", r"Who designs auctions today, \ and what do they do all day?",
             "Chapter fourteen. In practice: auction desks.",
             lit={1993: r"Porter and Zona", 2000: r"Guerre, Perrigne and Vuong", 2015: r"Britain's first CfD round"},
             scale=("firm", "market", "nation"), horizon=("a year",))
        self.where()
        self.values()
        self.work()

    def where(self):
        rows = point_cards([
            (r"regulators", r"spectrum teams: \ lots, \ caps, \\ reserves, \ activity rules", SECOND, "capitol"),
            (r"bidders' advisers", r"game theorists hired \\ to plan the bidding", FIRST, "p2"),
            (r"treasuries, \ central banks", r"bond sales; \ the Bank of \\ England's product-mix auction",
             PRICE, "bank_building"),
            (r"the platforms", r"reserves, \ quality scores, \\ machines that bid", ALLPAY, "web_page"),
            (r"procurement", r"reverse auctions: \ roads, \\ wind and solar contracts", RESERVE, "hardhat"),
            (r"marketplaces", r"auction houses, \ online \\ sales, \ the fish market", VALUE, "fish"),
        ], width=12.6, cols=3, font_size=22, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"where auction economists work", font_size=32, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Auction design is now a trade. <bookmark mark='a'/> Regulators have spectrum teams who choose the lots, "
            "the caps on how much one company may win, the reserves and the activity rules. The companies hire their "
            "own game theorists to plan the bidding. Treasuries and central banks run auctions for bonds and loans, "
            "and the Bank of England uses a design of Paul Klemperer's, the product-mix auction, worked out during "
            "the financial crisis. The platforms employ auction teams who set reserves, weight bids by quality, and "
            "build the machines that bid on advertisers' behalf. Governments buy by reverse auction, from roads to "
            "wind and solar power: Britain has bought renewable electricity by auction since 2015. "
            "<bookmark mark='b'/> And the oldest marketplaces, the auction houses and the fish markets, are still "
            "there."
        ) as vo:
            self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(rows.cards[0], shift=UP * 0.1))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in rows.cards[1:5]], lag_ratio=0.9), run_time=14)
            vo.wait_until("b")
            self.play(FadeIn(rows.cards[5], shift=UP * 0.1))
        self.clear_scene()

    def values(self):
        tag = published_tag(r"Guerre, Perrigne and Vuong, Econometrica 68(3) (2000)", corner=DR, font_size=16)
        with self.voiceover(
            "The first thing an auction economist needs is the bidders' values, which nobody reveals. "
            "<bookmark mark='a'/> In a first-price auction, each bidder chooses its bid to maximize its value less "
            "its bid, times the chance that all rivals bid less. <bookmark mark='b'/> Turn that condition around, "
            "and the value behind each bid is the bid plus a markup, <bookmark mark='c'/> where the markup depends "
            "only on how rivals' bids are spread, which the data show. <bookmark mark='d'/> So each bid can be "
            "inverted into a value. <bookmark mark='e'/> Emmanuel Guerre, Isabelle Perrigne and Quang Vuong turned "
            "this into an estimator in 2000. With the values in hand, a seller can compute the best reserve, or "
            "simulate a different format, from bids alone."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.8, color=VALUE), label("?", font_size=150, color=VALUE), buff=0.8), r"what is it worth to each bidder?", E.ACCENT),
                B.Panel(MathTex(r"\max_b\;(v - b)\,G(b)^{\,n-1}", font_size=110), r"what each bidder solves", WHITE),
                B.Panel(MathTex(r"v = b + \frac{G(b)}{(n-1)\,g(b)}", font_size=110, color=FIRST), r"turned around: the value behind the bid", FIRST),
                B.Panel(B.row(*[Line(ORIGIN, UP * h, stroke_width=14, color=FIRST) for h in (0.6, 1.1, 1.9, 2.7, 3.0, 2.5, 1.6, 0.9, 0.4)], buff=0.4, edge=DOWN), r"the markup is read off the spread of bids", GREY_A),
                B.Panel(B.then(B.pic("envelope", 2.2), D.magnifier(0.9), D.price_tag("value", 2.4, color=VALUE)), r"every bid gives up its value", VALUE),
                B.Panel(B.row(B.table_(w=4.0, h=2.6), B.named(D.price_tag("?", 2.0, color=RESERVE), r"best reserve", RESERVE, 38), buff=1.4), r"Guerre, Perrigne and Vuong, 2000", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def work(self):
        tag = published_tag(r"Porter and Zona, JPE 101(3) (1993); \ Plott, J. Econ.\ Management Strategy 6(3) (1997)",
                            corner=DR, font_size=16)
        with self.voiceover(
            "The rest of the work is engineering. <bookmark mark='a'/> Simulate the design on many draws of values, "
            "as Agora did in this part, and measure revenue, efficiency and the risk of no sale. "
            "<bookmark mark='b'/> Test it on people first: Charles Plott and others ran laboratory wind tunnels for "
            "the spectrum auctions before billions of dollars were at stake. <bookmark mark='c'/> Write the rules "
            "that theory leaves out: what happens at a tie, how much each bid must rise, whether a bid can be "
            "withdrawn, how much deposit a bidder must put down. <bookmark mark='d'/> And watch for collusion. "
            "Robert Porter and Douglas Zona showed in 1993 how the bids of a ring rigging road contracts on Long "
            "Island differed from honest ones. <bookmark mark='e'/> Part seventeen designs markets where prices "
            "can't be used, and part sixty-one goes inside the platforms."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.wrench(2.0), D.gavel(2.6), buff=1.4), r"the rest is engineering", E.ACCENT),
                B.Panel(B.row(D.laptop(3.6), B.pic("dice", 2.2), buff=1.2), r"simulate it, many times over", GREY_A),
                B.Panel(B.row(D.flask(2.8), B.people(4, SECOND, 1.5), buff=1.4), r"try it on people first", SECOND),
                B.Panel(B.many(lambda k: B.note_((r"ties", r"increments", r"withdrawals", r"deposits")[k], FIRST, 44, 3.8), 4, 2, 0.4), r"write the rules that theory leaves out", FIRST),
                B.Panel(B.row(B.people(4, HOLD, 1.6, buff=0.04), D.magnifier(1.2), buff=0.9), r"and watch for a ring", HOLD),
                B.Panel(B.row(B.named(B.pic("matching", 2.2), r"part 17", E.ACCENT, 40), B.named(D.phone(2.2), r"part 61", E.ACCENT, 40), buff=2.6), r"markets without prices, and platforms", GREY_A),
            ], tag=tag)
        self.clear_scene()
