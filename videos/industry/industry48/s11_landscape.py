from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the companies, how large, and how profitable?",
             "Chapter nine. The landscape, as of November 2026: the listed companies, the private ones, and the rest of the world.",
             lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.private()
        self.world()

    def revenue(self):
        C = sorted(R["landscape"]["companies"], key=lambda c: -c["revenue"])
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], bn(c["revenue"])) for c in C]
        rows = hbars(items, max_value=75, x0=-1.6, top=2.25, row=0.47, length=6.6, size=15, bar_h=0.3)
        hd = tx("Revenue in the latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[k]), tx(GROUP_NAME[k], 13, GROUP_COL[k])).arrange(RIGHT, buff=0.06)
                       for k in GROUP_COL]).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.75)
        src = source("SEC company facts; American Express from its Form 10-K (revenue net of interest expense)", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> By revenue, American Express is largest, at {g['AXP']['revenue']:.0f} billion dollars, because "
             f"it is a lender as well as a network; then Visa at {g['V']['revenue']:.0f}, PayPal, Mastercard, Block and Fiserv. "
             "<bookmark mark='b'/> Then a long tail: Global Payments, Toast, Affirm, Shift4 and Western Union, each with four to "
             "eight billion.",
             base=[rows.axis, hd, key, src], steps=[rows[:6], rows[6:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.0f}%") for c in C]
        rows = hbars(items, max_value=70, x0=-0.2, top=2.2, row=0.5, length=5.6, size=15, bar_h=0.32)
        hd = tx("Operating income over revenue, median of the last five fiscal years", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        note = tx("American Express does not report operating income; Block's revenue includes the bitcoin it sells", 13, GREY_B).to_edge(DOWN, buff=0.8)
        src = source("Forms 10-K via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> Margins sort the industry by position. The networks keep the most: Visa a median "
             f"{g['V']['margin']:.0f} per cent of revenue as operating income over five years, Mastercard {g['MA']['margin']:.0f}. "
             f"<bookmark mark='b'/> Fiserv, Western Union, Global Payments and PayPal keep between about a sixth and a quarter. "
             "<bookmark mark='c'/> The newer firms that sell to merchants and lend to shoppers, Shift4, Block, Toast and Affirm, "
             "have kept little or lost money over five years; but Block, Toast and Affirm each made an operating profit in its "
             "latest year.",
             base=[rows.axis, hd, note, src], steps=[rows[:2], rows[2:6], rows[6:]])

    def private(self):
        names = [("Stripe", "payments for online businesses, privately held", ACQ),
                 ("Adyen", "a Dutch processor for large merchants, listed in Amsterdam", ACQ),
                 ("Klarna, Afterpay (Block)", "buy now, pay later, with Affirm", ISSUER),
                 ("Wise, Remitly", "money sent across borders, online", OUT),
                 ("Apple Pay, Google Pay", "phone wallets that carry tokenized cards", A2A)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' map; descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Some of the biggest names are missing from those charts. Stripe, which handles payments for "
             "online businesses, is privately held. <bookmark mark='b'/> Adyen, which processes for large merchants, is listed in "
             "Amsterdam, outside the American filings this film reads. <bookmark mark='c'/> Klarna and Block's Afterpay compete "
             "with Affirm. <bookmark mark='d'/> Wise and Remitly compete with Western Union online. <bookmark mark='e'/> And the "
             "phone makers' wallets sit on top of the cards.",
             base=[tag], steps=list(g))

    def world(self):
        names = [("China UnionPay", "China's own card network", NET),
                 ("Alipay, WeChat Pay", "China's two big wallets, paid by scanning codes", A2A),
                 ("NPCI's UPI; PhonePe, Google Pay, Paytm", "India's public rail and the apps that use it", A2A),
                 ("Banco Central do Brasil's Pix; Nubank", "Brazil's public rail, and a digital bank", A2A),
                 ("Wero (European Payments Initiative)", "European banks' answer to the card networks", ISSUER)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' map: descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Outside America the map changes. China has its own card network, UnionPay, "
             "<bookmark mark='b'/> but by this series' reading much of its everyday spending goes through two wallets, Alipay and "
             "WeChat Pay, by scanning a code. <bookmark mark='c'/> India pays through UPI, in apps such as PhonePe, Google Pay and Paytm. "
             "<bookmark mark='d'/> Brazil has Pix, and digital banks such as Nubank. <bookmark mark='e'/> And Europe's banks are "
             "building Wero, partly to depend less on the American networks. In this series' reading, the further a country's "
             "state goes in building payments itself, the smaller the networks' share of its everyday spending.",
             base=[tag], steps=list(g))
