from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry48.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the companies, how large, and how profitable?",
             "Chapter nine. The landscape, as of November 2026: America's listed companies, the leaders abroad, and China's scale.",
             lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.abroad()
        self.china()
        board_beat(self, PART)
        self.names()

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

    def abroad(self):
        W = R["landscape"]["world"]
        N_ = R["network"]
        hdr = ["", "home", "revenue", "kept"]
        rows = [hdr, ["Visa, for scale", "America", f"${N_['rev']:.1f}bn", f"{N_['v_margin']:.0f}% operating"]]
        rows += [[c["name"], c["where"], f"${c['revenue']:.2f}bn", f"{c['margin']:.0f}% {c['measure']}"] for c in W]
        cl = [[None] * 4, [NET, None, None, None], [ACQ, None, None, None], [A2A, None, None, None], [A2A, None, None, None]]
        t = table(rows, col_x=[-5.0, -1.6, 1.2, 3.9], top=1.6, row_h=0.72, size=19, colors=cl)
        hd = tx("Leaders abroad, in dollars", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("Adyen: calendar 2025; PayPay and Paytm: years to March 2026; EBITDA is profit before interest, tax, "
                  "depreciation and amortization", 13, GREY_B).to_edge(DOWN, buff=0.95)
        src = source("Adyen, H2 2025 results; PayPay, Form 20-F for the year to March 2026; One 97 Communications (Paytm), Q4 FY2026 "
                     "results; Visa, Form 10-K; converted at 2025 average exchange rates (Federal Reserve, H.10)", size=11)
        W_ = {c["name"]: c for c in W}
        beat(self,
             "<bookmark mark='a'/> Outside America, the leaders report in their own currencies, and we convert at 2025's average "
             "rates. <bookmark mark='b'/> Visa is here for scale. <bookmark mark='c'/> Adyen, the Dutch processor for large "
             f"merchants, listed in Amsterdam, took {W_['Adyen']['revenue']:.1f} billion dollars of net revenue in 2025 and "
             "kept more than half of it before interest, tax and the wearing out of its equipment, the measure it reports. "
             "<bookmark mark='d'/> PayPay, a Japanese wallet paid by scanning a code, says nearly four in five of Japan's "
             f"smartphone users have signed up. It took {W_['PayPay']['revenue']:.1f} billion in the year to March 2026, kept a "
             "fifth as operating profit, and listed in New York that March. <bookmark mark='e'/> Paytm, one of the "
             "Indian apps that run on UPI, took about a billion and has just finished its first full year of profit. "
             "<bookmark mark='f'/> The measures differ, so read the last column as a rough guide: the processor for big "
             "merchants keeps the most, and the Indian app, on a rail where most payments carry no merchant fee, the least.",
             base=[hd, src], steps=list(t) + [note])

    def china(self):
        Z = R["landscape"]["china"]
        items = [("non-bank online payments, China", Z["nb_n"], A2A, f"{Z['nb_n']:,.0f}bn"),
                 ("UnionPay's interbank system, China", Z["unionpay"], NET, f"{Z['unionpay']:.0f}bn"),
                 ("Visa, worldwide", Z["visa_n"], NET, f"{Z['visa_n']:.0f}bn")]
        rows = hbars(items, max_value=1400, x0=0.4, top=1.3, row=1.0, length=5.6, size=17, bar_h=0.55)
        hd = tx("Payments processed in 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"China's banks had issued {Z['cards']:.1f} billion cards by the end of 2025, most of them debit cards",
                  17, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("People's Bank of China, Payment System Report (2025); Visa, Form 10-K for fiscal 2026. The counts are "
                     "defined differently", size=12)
        beat(self,
             "<bookmark mark='a'/> China's payments run largely on its own systems. Its central bank counts the "
             "online payments handled by non-bank payment firms, which include the companies behind the phone wallets: "
             f"{Z['nb_n']:,.0f} billion in 2025, transfers included. <bookmark mark='b'/> China's own card network, UnionPay, "
             f"ran {Z['unionpay']:.0f} billion transactions through its system between banks, <bookmark mark='c'/> more than "
             "Visa's count for the whole world. The measures are not alike, so read them as scale, not as shares. "
             "<bookmark mark='d'/> And the cards are there too: China's banks have issued about ten billion of them.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def names(self):
        names = [("Stripe", "payments for online businesses, privately held", ACQ),
                 ("Klarna, Afterpay (Block)", "buy now, pay later, with Affirm", ISSUER),
                 ("Wise, Remitly", "money sent across borders, online", OUT),
                 ("Apple Pay, Google Pay", "phone wallets that carry tokenized cards", A2A),
                 ("Alipay, WeChat Pay", "China's two big wallets, paid by scanning codes", A2A),
                 ("Wero (European Payments Initiative)", "European banks' own wallet", ISSUER)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("names only, no figures; the descriptions are ours", size=12)
        beat(self,
             "<bookmark mark='a'/> A few names the charts leave out. Stripe, which handles payments for online businesses, is "
             "privately held, so it publishes no full accounts for us to read. <bookmark mark='b'/> Klarna and Block's Afterpay "
             "compete with Affirm in buy now, pay later. <bookmark mark='c'/> Wise and Remitly take on Western Union online. "
             "<bookmark mark='d'/> The phone makers' wallets sit on top of the cards. <bookmark mark='e'/> China's two big "
             "wallets, Alipay and WeChat Pay, are paid by scanning a code. <bookmark mark='f'/> And Europe's banks are building "
             "Wero, partly to depend less on the American networks.",
             base=[tag], steps=list(g))
