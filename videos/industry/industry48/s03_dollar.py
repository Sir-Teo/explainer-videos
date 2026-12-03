from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Dollar(VoiceoverScene):
    def construct(self):
        card(self, 2, "A hundred-dollar purchase", "Who touches a card payment, and what does each of them keep?",
             "Chapter two. A hundred-dollar purchase: who touches it, and where the money goes.", lit=("dollar", "unit"))
        self.parties()
        self.authorize()
        self.split()
        self.fee()
        self.visa()
        self.paypal()
        self.lesson()

    def _party(self, mob, name, sub, col):
        return VGroup(mob, tx(name, 15, col, bold=True), tx(sub, 12, GREY_A)).arrange(DOWN, buff=0.07)

    def parties(self):
        you = self._party(draw.person(1.0, color=CARD), "the cardholder", "you", CARD)
        iss = self._party(draw.bank_building(1.3, color=ISSUER, sign="ISSUER"), "the issuer", "your bank", ISSUER)
        net = self._party(draw.pay_card(1.4, color="#3A4A66", brand="NETWORK"), "the network", "Visa, Mastercard", NET)
        acq = self._party(draw.bank_building(1.3, color=ACQ, sign="ACQUIRER"), "the acquirer", "the shop's bank", ACQ)
        shop = self._party(draw.shop(1.5, color=MERCH), "the merchant", "the shop", MERCH)
        row = VGroup(you, iss, net, acq, shop).arrange(RIGHT, buff=0.75).move_to([0, 0.2, 0])
        if row.width > 12.8:
            row.scale_to_fit_width(12.8)
        self.row = row
        tag = estimate_tag("this series' explanation of the 'four-party' card system", size=12)
        beat(self,
             "Five parties touch a card payment. <bookmark mark='a'/> You, the cardholder. <bookmark mark='b'/> Your bank, which "
             "issued the card and gives you the credit or holds your money: the issuer. <bookmark mark='c'/> The network, Visa or "
             "Mastercard, whose rules and wires connect every issuer to every shop. <bookmark mark='d'/> The shop's bank, which "
             "signs up the merchant and collects its card payments: the acquirer. <bookmark mark='e'/> And the merchant.",
             base=[tag], steps=list(row), clear=False)

    def authorize(self):
        row = self.row
        y = row.get_bottom()[1] - 0.45
        xs = [m.get_center()[0] for m in row]
        msg = VGroup(*[Arrow([xs[i], y, 0], [xs[i - 1], y, 0], buff=0.25, color=CARD, stroke_width=3) for i in (4, 3, 2)])
        ok = VGroup(*[Arrow([xs[i - 1], y - 0.45, 0], [xs[i], y - 0.45, 0], buff=0.25, color=IN, stroke_width=3) for i in (2, 3, 4)])
        l1 = tx("'can this card pay $100?'", 14, CARD).next_to(msg, DOWN, buff=0.02).shift(UP * 0.02)
        l1.move_to([(xs[1] + xs[4]) / 2, y + 0.3, 0])
        l2 = tx("'yes': approved in about a second", 14, IN).move_to([(xs[1] + xs[4]) / 2, y - 0.8, 0])
        money = tx("the money itself follows later, usually the next day: issuer to network to acquirer to merchant", 15, STOCK,
                   bold=True).to_edge(DOWN, buff=0.75)
        if money.width > 12.6:
            money.scale_to_fit_width(12.6)
        beat(self,
             "<bookmark mark='a'/> When you tap, the shop's terminal sends a question through its acquirer and the network to "
             "your bank: can this card pay a hundred dollars? <bookmark mark='b'/> Your bank checks the balance or the credit "
             "line and the fraud signals, and answers yes, back along the same path, in about a second. <bookmark mark='c'/> The "
             "money itself moves later, usually the next day, when the network settles up between the banks.",
             base=[row], steps=[VGroup(msg, l1), VGroup(ok, l2), money])

    def split(self):
        Pu = R["dollar"]["purchase"]
        items = [("the merchant keeps", Pu["merchant"], MERCH), ("fees", Pu["fee"], OUT)]
        bar = viz.bar_split(items, total=100, width=12.0, height=0.9).move_to([0, 1.2, 0])
        l1 = VGroup(tx("the merchant keeps", 16, MERCH, bold=True), tx(usd(Pu["merchant"]), 18, MERCH, bold=True)).arrange(DOWN, buff=0.05)
        l1.move_to([-0.2, 0.2, 0])
        l2 = VGroup(tx("the fee", 16, OUT, bold=True), tx(usd(Pu["fee"]), 18, OUT, bold=True)).arrange(DOWN, buff=0.05)
        l2.next_to(bar, DOWN, buff=0.15).align_to(bar, RIGHT)
        hd = tx("A $100 card purchase in the Works, at its best interchange", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"the fee is the 'merchant discount': {100 * Pu['fee'] / 100:.2f}% of the sale", 18, STOCK, bold=True).to_edge(DOWN, buff=1.3)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now the money. In the Works, at its best interchange, the shop selling a hundred-dollar item "
             f"receives {Pu['merchant']:.2f} dollars. <bookmark mark='b'/> The other {Pu['fee']:.2f} is the fee for taking the "
             "card, which the trade calls the merchant discount. <bookmark mark='c'/> About two per cent: small on one purchase, "
             "but paid on every card sale the shop makes, all year.",
             base=[hd, tag], steps=[VGroup(bar[0], l1), VGroup(bar[1], l2), note])

    def fee(self):
        Pu = R["dollar"]["purchase"]
        parts = [("rewards, to you", Pu["rewards"], REWARD), ("the issuer keeps", Pu["issuer_keeps"], ISSUER),
                 ("the acquirer", Pu["acquirer"], ACQ), ("the network", Pu["network"], NET)]
        tot = Pu["fee"]
        width = 12.0
        g = VGroup()
        x = -width / 2
        for i, (n, v, c) in enumerate(parts):
            w = width * v / tot
            r_ = Rectangle(width=w, height=1.0, stroke_color="#0E1117", stroke_width=2, fill_color=c, fill_opacity=0.9).move_to([x + w / 2, 0.9, 0])
            lab = VGroup(tx(n, 15, c, bold=True), tx(usd(v), 18, c, bold=True)).arrange(DOWN, buff=0.05)
            lab.move_to([x + w / 2, -0.25 - 0.75 * (i % 2), 0])
            g.add(VGroup(r_, lab))
            x += w
        brace = Brace(VGroup(g[0][0], g[1][0]), UP, color=ISSUER)
        bl = tx(f"interchange: {usd(Pu['interchange'])}", 16, ISSUER, bold=True).next_to(brace, UP, buff=0.08)
        hd = tx(f"Where the {usd(tot)} fee goes", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: the shares are this series' assumptions", size=12)
        beat(self,
             f"Open up those {tot:.2f} dollars. <bookmark mark='a'/> The biggest piece goes back to you, as points or cash "
             "back. <bookmark mark='b'/> Your bank keeps a smaller piece for fraud, credit losses and running the card; together "
             "those two are the interchange. <bookmark mark='c'/> The shop's bank takes a cut for signing up the shop and "
             "carrying its risk. <bookmark mark='d'/> And the network, the company everyone has heard of, takes the smallest "
             f"slice of all, {100 * Pu['network']:.0f} cents.",
             base=[hd, tag], steps=[VGroup(g[0], brace, bl), g[1], g[2], g[3]])

    def visa(self):
        D = R["dollar"]
        N_ = R["network"]
        c = stat_cards([(f"{D['visa_gross']:.2f}%", "Visa's revenue before client incentives, per dollar paid", NET),
                        (f"{D['visa_take']:.2f}%", "after the incentives it pays banks and merchants", STOCK),
                        (f"{N_['per_txn']:.1f} cents", "net revenue per transaction", CARD)], y=0.5, size=40, span=12.6)
        note = tx("Visa's fiscal 2026 revenue over its calendar 2025 payments: a rough ratio", 15, GREY_B).to_edge(DOWN, buff=1.2)
        src = source("Visa, Form 10-K for fiscal 2026: revenue, client incentives and the network table", size=12)
        beat(self,
             "Is the network's slice really that small? Take Visa's own numbers. <bookmark mark='a'/> Before the incentives it "
             f"pays to banks and big merchants to choose it, Visa's revenue comes to about {D['visa_gross']:.2f} cents per dollar "
             f"paid on its cards. <bookmark mark='b'/> After them, about a third of a cent. <bookmark mark='c'/> Per transaction, about "
             f"{N_['per_txn']:.0f} cents. <bookmark mark='d'/> These are rough ratios: a fiscal year's revenue "
             "over a calendar year's volume. But the point holds. The interchange is the banks'; the network lives on a thin "
             "slice of an enormous flow.",
             base=[src], steps=list(c) + [note])

    def paypal(self):
        D = R["dollar"]
        P_ = R["processors"]
        items = [("PayPal's revenue", D["pp_take"], A2A, f"{D['pp_take']:.2f}% of payment volume"),
                 ("its transaction expense", D["pp_exp"], OUT, f"{D['pp_exp']:.2f}%: paid to networks, banks and others")]
        rows = hbars(items, max_value=2.2, x0=-1.4, top=1.0, row=1.1, length=4.6, size=18, bar_h=0.6)
        hd = tx(f"PayPal, 2025: {tn(P_['tpv'], 2)} of payments", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("a wallet sits on top of the card system, and pays it", 18, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        src = source("PayPal Holdings, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> A wallet adds a layer. PayPal handled {P_['tpv']:.1f} trillion dollars of payments in 2025 "
             f"and took in revenue equal to about {D['pp_take']:.1f} per cent of it. <bookmark mark='b'/> But nearly half of that "
             "went straight out again as transaction expense: what PayPal pays the card networks, the banks and others to move "
             "the money. <bookmark mark='c'/> A wallet sits on top of the card system, and pays it.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def lesson(self):
        lines = [("five parties: you, your bank, the network, the shop's bank, the shop", CARD),
                 ("the shop pays about two per cent; most of it is interchange", MERCH),
                 ("interchange pays for your rewards and your bank's costs", REWARD),
                 ("the network keeps a thin slice of an enormous flow", NET)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "The hundred dollars, in short. <bookmark mark='a'/> Five parties touch every card payment. <bookmark mark='b'/> The shop pays about two per "
             "cent, most of it interchange. <bookmark mark='c'/> Interchange pays for your rewards and your bank's costs. "
             "<bookmark mark='d'/> And the network keeps a thin slice of an enormous flow.",
             base=[head("A hundred-dollar purchase"), tag], steps=list(g))
