from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Processors(VoiceoverScene):
    def construct(self):
        card(self, 6, "Acquirers, processors and wallets", "Who connects the shop to the network, and who sits on top?",
             "Chapter six. Acquirers, processors and wallets: the companies between the shop and the network.", lit=("make", "moat"))
        self.chain()
        self.revenue()
        self.square()
        self.block()
        self.wallet()
        self.paypal()
        self.lesson()

    def chain(self):
        term = VGroup(draw.terminal(1.5, screen=IN), tx("the terminal or checkout page", 14, MERCH, bold=True)).arrange(DOWN, buff=0.08)
        gate = VGroup(draw.server_rack(1.4, lit=0.8), tx("the processor", 14, ACQ, bold=True)).arrange(DOWN, buff=0.08)
        acq = VGroup(draw.bank_building(1.3, color=ACQ, sign="ACQUIRER"), tx("the acquiring bank", 14, ACQ, bold=True)).arrange(DOWN, buff=0.08)
        net = VGroup(draw.pay_card(1.4, color="#3A4A66", brand="NETWORK"), tx("the network", 14, NET, bold=True)).arrange(DOWN, buff=0.08)
        row = VGroup(term, gate, acq, net).arrange(RIGHT, buff=1.1).move_to([0, 0.5, 0])
        arrows = VGroup(*[Arrow(row[i].get_right(), row[i + 1].get_left(), buff=0.12, color=GREY_B, stroke_width=3) for i in range(3)])
        q = tx("Fiserv: 'merchant acquiring and processing; and the Clover cloud-based point-of-sale'", 15, GREY_A).to_edge(DOWN, buff=1.2)
        get("fi48.clover")
        tag = estimate_tag("this series' explanation; Fiserv, Form 10-K for 2025", size=12)
        beat(self,
             "Between the shop and the network sits a chain of companies. <bookmark mark='a'/> The terminal on the counter, or the "
             "checkout page online. <bookmark mark='b'/> A processor, which turns each tap into a message the network understands "
             "and keeps the shop's records. <bookmark mark='c'/> An acquiring bank, which holds the merchant's account and takes "
             "the risk if the merchant vanishes. <bookmark mark='d'/> Then the network. Often one company does several of these "
             "at once: Fiserv, the largest of the processors in this chapter, sells merchant acquiring, processing and its own "
             "Clover terminals.",
             base=[tag], steps=[term, VGroup(gate, arrows[0]), VGroup(acq, arrows[1]), VGroup(net, arrows[2], q)])

    def revenue(self):
        P_ = R["processors"]["rev"]
        cols = {"PayPal": A2A, "Block": A2A, "Fiserv": ACQ, "Global Payments": ACQ, "Toast": ACQ, "Shift4": ACQ}
        order = sorted(P_, key=P_.get, reverse=True)
        items = [(n, P_[n], cols[n], bn(P_[n])) for n in order]
        rows = hbars(items, max_value=36, x0=-1.0, top=1.9, row=0.75, length=6.0, size=17, bar_h=0.42)
        hd = tx("Revenue in the latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.55)
        key = VGroup(tx("pink: wallets and platforms", 14, A2A), tx("green: processors", 14, ACQ)).arrange(RIGHT, buff=0.6).to_edge(DOWN, buff=1.0)
        src = source("SEC company facts, fiscal 2025 (revenue as each company reports it)", size=12)
        beat(self,
             f"<bookmark mark='a'/> By revenue, PayPal is the largest of these companies, at {P_['PayPal']:.1f} billion dollars. "
             f"<bookmark mark='b'/> Block, the maker of Square and Cash App, {P_['Block']:.1f} billion. <bookmark mark='c'/> Fiserv, "
             f"{P_['Fiserv']:.1f} billion. <bookmark mark='d'/> Global Payments, {P_['Global Payments']:.1f}. <bookmark mark='e'/> "
             f"Toast, which sells its systems to restaurants, {P_['Toast']:.1f}. <bookmark mark='f'/> And Shift4, "
             f"{P_['Shift4']:.1f}.",
             base=[rows.axis, hd, key, src], steps=list(rows))

    def square(self):
        P_ = R["processors"]
        sq = VGroup(draw.terminal(1.8, color="#F2F2F2", screen=CARD), tx("Square", 18, A2A, bold=True)).arrange(DOWN, buff=0.1).move_to([-4.0, 0.3, 0])
        c = stat_cards([(bn(P_["gpv"], 0), "Square's payment volume, 2025", A2A), (f"{get('bk48.txns'):.1f}bn", "sales transactions", CARD),
                        (usd(P_["gpv"] / get("bk48.txns"), 2), "the average sale", STOCK)], y=0.3, size=38, span=8.4)
        c.shift(RIGHT * 1.8)
        src = source("Block, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Square is best known for its card readers and terminals for small sellers. "
             f"<bookmark mark='b'/> In 2025 sellers took {P_['gpv']:.0f} billion dollars through it, "
             f"<bookmark mark='c'/> in {get('bk48.txns'):.1f} billion sales: <bookmark mark='d'/> about {P_['gpv'] / get('bk48.txns'):.0f} dollars each. "
             "By this series' reading, sellers like Square because they pay one simple rate, and the interchange and network "
             "fees come out of it.",
             base=[src], steps=[sq] + list(c))

    def block(self):
        items = [("commerce enablement (Square, mostly)", get("bk48.commerce"), ACQ, bn(get("bk48.commerce"))),
                 ("financial solutions", get("bk48.fin"), ISSUER, bn(get("bk48.fin"))),
                 ("bitcoin sold through Cash App", get("bk48.btc"), STOCK, bn(get("bk48.btc"))),
                 ("gross profit, all of it", get("bk48.gp"), IN, bn(get("bk48.gp")))]
        rows = hbars(items, max_value=13, x0=0.6, top=1.5, row=0.85, length=5.0, size=17, bar_h=0.45)
        hd = tx("Block's revenue, 2025: $24.2bn", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("bitcoin is a third of the revenue and little of the profit", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("Block, Form 10-K for 2025", size=12)
        beat(self,
             "Revenue can mislead in payments, so look inside Block's. <bookmark mark='a'/> Commerce enablement, mostly Square: "
             f"{get('bk48.commerce'):.1f} billion. <bookmark mark='b'/> Financial solutions, lending and banking "
             f"among them: {get('bk48.fin'):.1f}. <bookmark mark='c'/> And {get('bk48.btc'):.1f} billion from bitcoin it sells to Cash "
             "App users, which costs it almost as much to buy. <bookmark mark='d'/> Block's gross profit, what is left after those "
             f"costs, was {get('bk48.gp'):.1f} billion.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def wallet(self):
        ph = draw.phone(2.6, screen="#1C2433").move_to([-3.6, 0.1, 0])
        c = draw.pay_card(1.3, color=CARD, brand="CARD").move_to(ph.get_center() + UP * 0.25)
        tok = tx("token  4•• 7781", 13, NET, bold=True).next_to(c, DOWN, buff=0.15)
        lines = VGroup(tx("a phone wallet stores a stand-in number (a token) for your card", 17, CARD, bold=True),
                       tx("the payment still runs on the card network, with interchange", 17, NET, bold=True),
                       tx("a wallet like PayPal can also hold a balance or pay from a bank", 17, A2A, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([2.4, 0.1, 0])
        for l_ in lines:
            if l_.width > 7.2:
                l_.scale_to_fit_width(7.2)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> Then the wallets. Most phone wallets do not replace the card; they hide it. "
             "<bookmark mark='b'/> The phone stores a stand-in number, a token, so the shop never sees your real card. "
             "<bookmark mark='c'/> The payment still runs over Visa or Mastercard, and interchange is still paid. "
             "<bookmark mark='d'/> A wallet such as PayPal can also hold a balance, or pull money straight from a bank account, "
             "which is cheaper for it when customers allow it.",
             base=[tag], steps=[ph, VGroup(c, tok), lines[0], VGroup(lines[1], lines[2])])

    def paypal(self):
        P_ = R["processors"]
        N_ = R["network"]
        m = 100 * P_["pp_op"] / P_["pp_rev"]
        items = [("Visa, operating margin", N_["v_margin"], NET, f"{N_['v_margin']:.0f}%"),
                 ("Mastercard", N_["ma_margin"], OUT, f"{N_['ma_margin']:.0f}%"),
                 ("PayPal", m, A2A, f"{m:.0f}%")]
        rows = hbars(items, max_value=70, x0=0.2, top=1.2, row=1.0, length=5.4, size=18, bar_h=0.55)
        hd = tx("The network and a wallet on top of it", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("the wallet pays the network for the card payments it carries", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("Visa, Mastercard and PayPal, Forms 10-K (fiscal 2026 and 2025)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Compare what they keep. Visa: {N_['v_margin']:.0f} per cent of revenue as operating income. "
             f"<bookmark mark='b'/> Mastercard: {N_['ma_margin']:.0f}. <bookmark mark='c'/> PayPal, with "
             f"{P_['tpv']:.2f} trillion dollars of payments: {m:.0f} per cent, {P_['pp_op']:.1f} billion of {P_['pp_rev']:.1f}. "
             "<bookmark mark='d'/> The wallet pays the networks on much of its volume; the networks pay out only the incentives "
             "they choose to.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def lesson(self):
        lines = [("a chain of firms connects the shop to the network", ACQ),
                 ("processors compete on price and software, for millions of shops", MERCH),
                 ("wallets mostly hide the card, and still pay interchange", A2A),
                 ("the further from the network, the thinner the margin", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> a chain of companies connects the shop to the network. <bookmark mark='b'/> The processors "
             "compete on price and software for millions of shops. <bookmark mark='c'/> Wallets mostly hide the card, and still "
             "pay interchange. <bookmark mark='d'/> And by this series' reading, the further from the network a company sits, "
             "the thinner its margin.",
             base=[head("Acquirers, processors and wallets"), tag], steps=list(g))
