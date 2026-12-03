from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.room()
        self.target()
        self.headline()
        self.missing()
        self.units()
        self.title()

    def room(self):
        names = [("Financials", NEW), ("Customers", CHECK), ("Contracts", CASH), ("Product", LIVE), ("People", BET),
                 ("Legal", OLD)]
        fs = VGroup(*[draw.folder(1.25, c, n) for n, c in names]).arrange_in_grid(2, 3, buff=(0.45, 0.4)).move_to([-3.4, 0.2, 0])
        deck_ = draw.slide(3.2, "Management presentation").move_to([3.4, 0.9, 0])
        clock = VGroup(tx("6 weeks", 34, FOUND, bold=True), tx("to a binding bid", 17, WHITE)).arrange(DOWN, buff=0.12)
        clock.move_to([3.4, -1.5, 0])
        tag = estimate_tag("our sketch of a sale process", size=12)
        beat(self,
             "<bookmark mark='a'/> A buyer is invited to look at a company that is for sale. It is given a data room: "
             "folders of financial statements, customer lists, contracts, product plans, staff and legal papers. "
             "<bookmark mark='b'/> It is given a management presentation, written with the seller's bankers, in which "
             "every chart rises to the right. <bookmark mark='c'/> And it is given a deadline: about six weeks to make a "
             "binding offer.",
             base=[tag], steps=[fs, deck_, clock])

    def target(self):
        M = R["market"]
        icon = draw.laptop(2.2).move_to([-4.2, 0.4, 0])
        lines = VGroup(tx("Cusp Software: an invented company", 22, NEW, bold=True),
                       tx("practice-management software for dental offices, by subscription", 17, WHITE),
                       tx("its truth is known to the Works, and something has been left out", 17, FOUND),
                       tx(f"its market is real: {M['dental']['estab']:,} dental offices in America (2022)", 17, CHECK)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([1.4, 0.3, 0])
        for x in lines:
            fit(x, 8.6)
        src = source("US Census Bureau, Statistics of US Businesses 2022; the Works (works/diligence.py)", size=12)
        beat(self,
             "<bookmark mark='a'/> The company in this part is invented: Cusp Software, which sells practice-management "
             "software to dental offices by subscription, the system a practice uses for its appointments, records and "
             "bills. <bookmark mark='b'/> It is one of the Works, the model companies these films build in code, so its whole "
             "truth is known: every customer, every contract, every dollar. The seller's presentation is generated from "
             "that truth, with something left out. <bookmark mark='c'/> Its market is "
             f"real: in 2022 the Census Bureau counted {M['dental']['estab']:,} dental offices in America.",
             base=[src, icon], steps=[VGroup(lines[0], lines[1]), lines[2], lines[3]])

    def headline(self):
        d, Dd = R["deck"], R["deal"]
        c1 = stat_cards([(m(d["revenue"]), f"revenue in 2025, up {d['growth']:.0f}%", SELLER),
                         (m(d["adjusted_ebitda"]), f"adjusted EBITDA, a {d['adjusted_margin']:.0f}% margin", SELLER),
                         (f"{d['nrr']:.0f}%", "net revenue retention", SELLER)], y=1.2, size=32, span=12.0)
        c2 = stat_cards([(f"{d['churn']:.0f}%", "customer churn a year", SELLER),
                         (f"${d['market']:.1f}bn", "addressable market", SELLER),
                         (f"${Dd['ask']:,.0f}m", f"the asking price: {get('wk63.ask'):.0f} times adjusted EBITDA", CASH)],
                        y=-1.1, size=32, span=12.0)
        hd = tx("The deck, page one", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works: the seller's presentation, generated from the truth", size=12)
        beat(self,
             f"<bookmark mark='a'/> Page one of the deck. Revenue of {d['revenue']:.0f} million dollars in 2025, growing "
             "fast. Adjusted EBITDA, the earnings before interest, tax, depreciation and amortization, a rough measure of "
             f"the cash a business makes before paying for its debt, of {d['adjusted_ebitda']:.0f} million. Last year's "
             "customers, taken together, spend more this year. <bookmark mark='b'/> Churn, the share of customers who "
             f"leave each year, of only {d['churn']:.0f} per cent. A market said to be worth {d['market']:.0f} billion "
             f"dollars. And an asking price of about {Dd['ask']:,.0f} million: {get('wk63.ask'):.0f} times that adjusted "
             "EBITDA.",
             base=[hd, tag], steps=[c1, c2])

    def missing(self):
        lines = VGroup(tx("every number on that page is true", 22, SELLER, bold=True),
                       tx("each is defined to flatter", 22, CASH, bold=True),
                       tx("and three things are not on it", 22, FOUND, bold=True)).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Every number on that page is true. <bookmark mark='b'/> Each is defined in the way that "
             "flatters most. <bookmark mark='c'/> And three things that would change the price are not on it at all. The "
             "buyer has six weeks to find them. So does the viewer.",
             base=[tag], steps=list(lines))

    def units(self):
        lines = [("one deal, and what must be true for its price", NEW),
                 ("the money: the price, the debt, and the cash to pay it", CASH),
                 ("the checks: the ledger, the customers, the market, a model", CHECK),
                 ("and real deals whose checks missed", FOUND)]
        lines_beat(self,
                   "<bookmark mark='a'/> So this film follows one deal, and the question behind it: what must be true for "
                   "the price to be right? <bookmark mark='b'/> It follows the money too: the price, the debt borrowed to pay "
                   "it, and the cash the business must earn to pay that debt. <bookmark mark='c'/> The checks are the "
                   "buyer's: the ledger, the customers, the market and a model. <bookmark mark='d'/> And it ends with real "
                   "deals whose checks missed, on the public record.",
                   lines, "the film's plan")

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part sixty-three: due diligence. Six weeks to decide whether to buy a company: "
                            "what do you check?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
