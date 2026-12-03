from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Instant(VoiceoverScene):
    def construct(self):
        card(self, 7, "Account to account: UPI and Pix", "What happens when a central bank builds the rails itself?",
             "Chapter seven. Account to account: India's UPI and Brazil's Pix, payments that skip the card altogether.",
             lit=("change", "moat"))
        self.how()
        self.month()
        self.years()
        self.pix()
        self.fee()
        self.threat()
        self.lesson()

    def how(self):
        ph = draw.phone(2.4, screen="#1C2433").move_to([-4.6, 0.3, 0])
        code = draw.qr(1.5, seed=7).move_to([-0.4, 0.3, 0])
        b1 = VGroup(draw.bank_building(1.2, color=A2A, sign="YOUR BANK"), tx("your bank account", 13, A2A, bold=True)).arrange(DOWN, buff=0.06).move_to([3.0, 1.4, 0])
        b2 = VGroup(draw.bank_building(1.2, color=MERCH, sign="SHOP'S BANK"), tx("the shop's account", 13, MERCH, bold=True)).arrange(DOWN, buff=0.06).move_to([3.0, -1.3, 0])
        scan = Arrow(ph.get_right(), code.get_left(), buff=0.2, color=GREY_B, stroke_width=3)
        sl = tx("scan", 13, GREY_A).next_to(scan, UP, buff=0.05)
        move = Arrow(b1.get_bottom(), b2.get_top(), buff=0.12, color=IN, stroke_width=4)
        ml = tx("money moves in seconds, bank to bank", 14, IN, bold=True).next_to(move, RIGHT, buff=0.12)
        note = tx("no card, no issuer's rewards, and in most cases no merchant fee", 18, STOCK, bold=True).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' explanation of an instant account-to-account payment", size=12)
        beat(self,
             "There is another way to pay, and it is growing fastest of all. <bookmark mark='a'/> You open an app on your phone, "
             "<bookmark mark='b'/> scan the shop's printed code, <bookmark mark='c'/> and the money moves from your bank account "
             "to the shop's in a few seconds, through a public switch rather than a card network. <bookmark mark='d'/> There is "
             "no card, no issuer paying rewards, and in most cases no fee for the merchant.",
             base=[tag], steps=[ph, VGroup(code, scan, sl), VGroup(b1, b2, move, ml), note])

    def month(self):
        I = R["instant"]
        items = [("UPI, India, October 2026", I["upi_oct"], A2A, f"{I['upi_oct']:.1f}bn"),
                 ("Visa, worldwide, average month of 2025", I["visa_month"], NET, f"{I['visa_month']:.0f}bn"),
                 ("Mastercard, average month of 2025", I["ma_month"], OUT, f"{I['ma_month']:.1f}bn")]
        rows = hbars(items, max_value=30, x0=0.6, top=1.2, row=1.0, length=5.4, size=17, bar_h=0.55)
        hd = tx("Payments in a month", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("one country's public system, near the scale of the largest card network", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("NPCI's monthly UPI statistics, as reported; Visa, Form 10-K for fiscal 2026 (yearly transactions over twelve)", size=12)
        beat(self,
             f"<bookmark mark='a'/> In October 2026 Indians made {I['upi_oct']:.2f} billion payments through UPI, the Unified "
             "Payments Interface, by the operator's monthly count as reported in the press. <bookmark mark='b'/> Visa's cards, "
             f"all over the world, carried about {I['visa_month']:.0f} billion a month in 2025. <bookmark mark='c'/> Mastercard's, "
             f"about {I['ma_month']:.0f} billion. <bookmark mark='d'/> One country's public system is close to the largest card "
             "network on earth, counted in payments. Most UPI payments are small, so in dollars it is far smaller.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def years(self):
        I = R["instant"]
        fy = I["upi_fy"]
        lab = {2023: "2022-23", 2024: "2023-24", 2025: "2024-25", 2026: "2025-26"}
        bars = vbars([(lab[y], v, A2A, f"{v:.0f}bn") for y, v in fy.items()], base_y=-2.3, height=3.9, width=1.4, gap=0.9, max_value=260, size=17)
        hd = tx("UPI payments a year (India's fiscal years, April to March)", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("NPCI, the RBI and India's Ministry of Finance, as reported in the press", size=12)
        beat(self,
             f"<bookmark mark='a'/> Year by year, from {fy[2023]:.0f} billion payments in the year to March 2023, "
             "<bookmark mark='b'/> through each year after, <bookmark mark='c'/> the count kept climbing, <bookmark mark='d'/> "
             f"to {fy[2026]:.0f} billion in the year to March 2026: almost three times as many in three years. The Reserve Bank's "
             "own report counts the calendar years: UPI grew by more than half every year, on average, from 2021 to 2025.",
             base=[hd, src], steps=list(bars))

    def pix(self):
        I = R["instant"]
        items = [("December 2021", I["pix_dec21"], A2A, f"{I['pix_dec21']:.2f}bn"), ("December 2025", I["pix_dec25"], A2A, f"{I['pix_dec25']:.2f}bn")]
        rows = hbars(items, max_value=8, x0=-0.4, top=1.3, row=1.1, length=5.8, size=18, bar_h=0.6)
        hd = tx("Brazil's Pix: payments between banks in a month", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"R${I['pix_value']:.2f} trillion moved through it in 2025", 19, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("Banco Central do Brasil, annual report of the instant payment system (SPI), 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Brazil's central bank built its own, Pix, and runs the system that settles it. In December "
             f"2021, {I['pix_dec21']:.2f} billion Pix payments passed between banks. <bookmark mark='b'/> In "
             f"December 2025, {I['pix_dec25']:.1f} billion. <bookmark mark='c'/> Over 2025 the system settled "
             f"{I['pix_value']:.1f} trillion reais. Payments within the same bank are not even in that count.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def fee(self):
        get("up48.mdr")
        lines = VGroup(tx("most UPI payments carry no merchant fee", 18, A2A, bold=True),
                       tx("the banks and apps that run it earn little or nothing from each payment", 18, ISSUER, bold=True),
                       tx("a fee on some UPI payments was due on 15 October 2026, then deferred", 18, OUT, bold=True),
                       tx("who pays for a public rail is a political choice", 18, STOCK, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, 0.0, 0])
        src = source("press reports of the UPI fee's deferral, October 2026; this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> The catch is money. Most UPI payments carry no fee for the merchant at all, <bookmark mark='b'/> "
             "so whatever the banks and the apps that run them earn from UPI, it does not come from the shop. "
             "<bookmark mark='c'/> A fee on some UPI payments was due to start on the fifteenth of October 2026, and was put off "
             "until after Diwali, as reported. <bookmark mark='d'/> Who pays for a public payment system is a political choice, "
             "not a market price.",
             base=[src], steps=list(lines))

    def threat(self):
        left = VGroup(tx("cards", 22, NET, bold=True), tx("merchant pays about 2%", 16, MERCH), tx("rewards and credit for the cardholder", 16, REWARD),
                      tx("works in almost every country", 16, CARD)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([-3.2, 0.2, 0])
        right = VGroup(tx("account to account", 22, A2A, bold=True), tx("merchant pays little or nothing", 16, MERCH),
                       tx("no rewards, no credit, money must be in the account", 16, REWARD), tx("works at home, rarely abroad", 16, CARD)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([3.2, 0.2, 0])
        div = Line([0, 2.0, 0], [0, -1.6, 0], stroke_color=GREY_B, stroke_width=2)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> So what does it mean for the card networks? Set the two side by side. Cards cost the merchant "
             "about two per cent, and offer the cardholder rewards, credit and acceptance in almost every country. "
             "<bookmark mark='b'/> Account-to-account payments cost the merchant little or nothing, but give the shopper no "
             "rewards and no credit, and mostly work only at home. Where the state builds the rail and keeps it free, as in India "
             "and Brazil, the cards lose the everyday small payment; where it does not, the cards' two-sided machine is hard to "
             "displace.",
             base=[div, tag], steps=[left, right])

    def lesson(self):
        lines = [("a phone, a code and two bank accounts: no card at all", A2A),
                 ("UPI carries nearly as many payments a month as Visa worldwide", STOCK),
                 ("Pix grew almost six times in four years", A2A),
                 ("cheap for merchants, because the state decided so", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Account to account, then: <bookmark mark='a'/> a phone, a printed code and two bank accounts, and no card at all. <bookmark mark='b'/> "
             "India's UPI carries nearly as many payments a month as Visa does worldwide. <bookmark mark='c'/> Brazil's Pix grew "
             "almost six times in four years. <bookmark mark='d'/> And both are cheap for merchants because the state decided "
             "they should be.",
             base=[head("Account to account: UPI and Pix"), tag], steps=list(g))
