from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Edges(VoiceoverScene):
    def construct(self):
        card(self, 8, "Across borders, and buy now, pay later", "Where do payments still cost a lot, and who lends at the till?",
             "Chapter eight. Two edges of payments: sending money across borders, and buying now and paying later.",
             lit=("dollar", "change"))
        self.border()
        self.western()
        self.compare()
        self.bnpl()
        self.affirm_growth()
        self.affirm_money()
        self.lesson()

    def border(self):
        wm = draw.world_map(10.0, lon=(-130, 150), lat=(-40, 65)).move_to([0, 0.9, 0])
        p1, p2 = wm.p(-95, 38), wm.p(78, 21)
        a = ArcBetweenPoints(p1, p2, angle=-0.6, color=OUT, stroke_width=4)
        d1 = Dot(p1, color=OUT)
        d2 = Dot(p2, color=OUT)
        steps = VGroup(tx("change the currency", 16, STOCK, bold=True), tx("pass through banks in both countries", 16, ISSUER, bold=True),
                       tx("check both countries' rules on money laundering", 16, OUT, bold=True),
                       tx("often, hand out cash at the other end", 16, CASH, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.8)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> Sending money to another country is a different business. A worker abroad sends part of their "
             "pay home. <bookmark mark='b'/> On the way someone has to change the currency, pass the money between banks in two "
             "countries, check it against two sets of rules on money laundering and, often, hand it out as cash at the other end. "
             "Each step costs something.",
             base=[wm, tag], steps=[VGroup(a, d1, d2), steps])

    def western(self):
        E = R["edges"]
        c = stat_cards([(bn(E["wu_principal"], 1), "sent across borders through Western Union, 2025", OUT),
                        (bn(E["wu_cmt"], 2), "its consumer money transfer revenue", STOCK),
                        (f"{E['wu_rate']:.1f}%", "revenue over the money sent", CARD)], y=0.4, size=40, span=12.6)
        src = source("The Western Union Company, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Western Union's customers sent {E['wu_principal']:.0f} billion dollars across borders in 2025. "
             f"<bookmark mark='b'/> Its consumer money transfer business took in {E['wu_cmt']:.1f} billion of revenue, "
             f"<bookmark mark='c'/> about {E['wu_rate']:.1f} per cent of the money sent, in fees and in the margin on the "
             "exchange rate.",
             base=[src], steps=list(c))

    def compare(self):
        E = R["edges"]
        D = R["dollar"]
        items = [("Western Union: revenue over money sent abroad", E["wu_rate"], OUT, f"{E['wu_rate']:.2f}%"),
                 ("PayPal: revenue over payment volume", D["pp_take"], A2A, f"{D['pp_take']:.2f}%"),
                 ("Visa: net revenue over payment volume", D["visa_take"], NET, f"{D['visa_take']:.2f}%")]
        rows = hbars(items, max_value=3.6, x0=1.2, top=1.2, row=1.0, length=4.8, size=17, bar_h=0.55)
        hd = tx("What each company takes, per dollar it moves", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("rough ratios, from each company's accounts", 15, GREY_B).to_edge(DOWN, buff=1.1)
        src = source("Western Union, PayPal and Visa, Forms 10-K; this series' ratios", size=12)
        beat(self,
             f"<bookmark mark='a'/> Put them side by side. Western Union keeps about {E['wu_rate']:.1f} cents of each dollar it "
             f"sends abroad. <bookmark mark='b'/> PayPal, about {D['pp_take']:.1f} cents of each dollar it handles. "
             f"<bookmark mark='c'/> Visa, about {D['visa_take']:.1f}. The further a payment travels, and the more it needs cash "
             "and checks at either end, the more it costs.",
             base=[rows.axis, hd, src, note], steps=list(rows))

    def bnpl(self):
        price = tx("$400", 34, WHITE, bold=True).move_to([-4.6, 0.8, 0])
        item = draw.phone(1.6, screen="#29364A").next_to(price, DOWN, buff=0.25)
        parts = VGroup(*[VGroup(RoundedRectangle(width=1.5, height=0.9, corner_radius=0.1, stroke_color=A2A, stroke_width=2, fill_color=A2A,
                                                 fill_opacity=0.15), tx("$100", 18, A2A, bold=True), tx(w, 12, GREY_A))
                         for w in ("today", "2 weeks", "4 weeks", "6 weeks")])
        for p_ in parts:
            p_[1].move_to(p_[0].get_center() + UP * 0.12)
            p_[2].move_to(p_[0].get_center() + DOWN * 0.25)
        parts.arrange(RIGHT, buff=0.3).move_to([1.6, 0.8, 0])
        arr = Arrow(price.get_right(), parts.get_left(), buff=0.3, color=GREY_B, stroke_width=3)
        who = VGroup(tx("the merchant pays the lender a fee", 17, MERCH, bold=True),
                     tx("longer plans charge the shopper interest", 17, ISSUER, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.9)
        tag = estimate_tag("this series' explanation of a 'pay in four' plan", size=12)
        beat(self,
             "<bookmark mark='a'/> The other edge is credit at the till. Buy something for four hundred dollars, "
             "<bookmark mark='b'/> and a lender such as Affirm or Klarna pays the shop now and lets you pay in four parts over six "
             "weeks, often with no interest. <bookmark mark='c'/> The shop pays the lender a fee, because by this series' reading "
             "people who can spread the cost buy more and spend more; and longer plans charge the shopper interest.",
             base=[tag], steps=[VGroup(price, item), VGroup(arr, parts), who])

    def affirm_growth(self):
        E = R["edges"]
        lab = {2024: "to June 2024", 2025: "to June 2025", 2026: "to June 2026"}
        bars = vbars([(lab[y], v, A2A, bn(v, 1)) for y, v in E["af_hist"].items()], base_y=-2.3, height=3.8, width=1.7, gap=1.2, max_value=55, size=17)
        hd = tx("Affirm's gross merchandise volume", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"{get('af48.users'):.1f} million active consumers in June 2026", 18, STOCK, bold=True).to_edge(DOWN, buff=0.55)
        src = source("Affirm Holdings, Form 10-K for the fiscal year to June 2026", size=12)
        h = E["af_hist"]
        beat(self,
             f"<bookmark mark='a'/> Affirm financed {h[2024]:.1f} billion dollars of purchases in the year to June 2024, "
             f"<bookmark mark='b'/> {h[2025]:.1f} billion the next year <bookmark mark='c'/> and {h[2026]:.1f} billion in the year "
             f"to June 2026, for {get('af48.users'):.1f} million active consumers.",
             base=[hd, src], steps=list(bars[:2]) + [VGroup(bars[2], note)])

    def affirm_money(self):
        E = R["edges"]
        g = E["af_gmv"]
        items = [("merchants' fees", get("af48.merch"), MERCH, f"{bn(get('af48.merch'), 2)} ({100 * get('af48.merch') / g:.1f}% of volume)"),
                 ("interest from shoppers", get("af48.interest"), ISSUER, bn(get("af48.interest"), 2)),
                 ("loans sold to investors", get("af48.gain"), STOCK, bn(get("af48.gain"), 2) + " of gains"),
                 ("set aside for bad loans", -get("af48.prov"), OUT, "-" + bn(get("af48.prov"), 2)),
                 ("its own borrowing", -get("af48.funding"), OUT, "-" + bn(get("af48.funding"), 2))]
        rows = hbars(items, max_value=2.4, x0=0.4, top=1.8, row=0.8, length=4.6, size=16, bar_h=0.42)
        hd = tx(f"Affirm's revenue, {bn(E['af_rev'], 2)}, and two of its costs", 22, WHITE, bold=True).to_edge(UP, buff=0.55)
        note = tx(f"revenue {E['af_rate']:.1f}% of volume: a lender, not a network", 18, STOCK, bold=True).to_edge(DOWN, buff=0.8)
        src = source("Affirm Holdings, Form 10-K for the fiscal year to June 2026", size=12)
        beat(self,
             f"How does it earn? <bookmark mark='a'/> Merchants paid it {get('af48.merch'):.2f} billion dollars, about "
             f"{100 * get('af48.merch') / g:.1f} per cent of the volume. <bookmark mark='b'/> Shoppers on longer plans paid "
             f"{get('af48.interest'):.2f} billion of interest. <bookmark mark='c'/> Selling loans to investors brought gains of "
             f"{get('af48.gain'):.2f} billion. <bookmark mark='d'/> Against that it set aside {get('af48.prov'):.2f} billion for loans "
             f"that will not be repaid <bookmark mark='e'/> and paid {get('af48.funding'):.2f} billion on its own borrowing. In all "
             f"its revenue was {E['af_rate']:.1f} per cent of the volume: the arithmetic of a lender, with the risks of one.",
             base=[rows.axis, hd, src], steps=list(rows[:4]) + [VGroup(rows[4], note)])

    def lesson(self):
        lines = [("crossing a border means currency, two banks, two rule books", OUT),
                 ("Western Union keeps about three cents of each dollar sent", STOCK),
                 ("buy now, pay later is lending, paid for by merchants and borrowers", A2A),
                 ("Affirm's volume almost doubled in two years", ISSUER)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> crossing a border means a currency, two banks and two rule books. <bookmark mark='b'/> "
             "Western Union keeps about three cents of each dollar its customers send. <bookmark mark='c'/> Buy now, pay later is "
             "lending, paid for by merchants and by borrowers. <bookmark mark='d'/> And Affirm's volume almost doubled in two years.",
             base=[head("Across borders, and buy now, pay later"), tag], steps=list(g))
