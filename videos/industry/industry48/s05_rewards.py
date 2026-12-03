from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Rewards(VoiceoverScene):
    def construct(self):
        card(self, 4, "Rewards, and who pays for them", "Where do the points on your card come from?",
             "Chapter four. Rewards, and who pays for them.", lit=("dollar", "moat"))
        self.closed()
        self.amex_in()
        self.amex_out()
        self.who()
        self.capped()
        self.lesson()

    def closed(self):
        ax = VGroup(draw.bank_building(1.8, color=NET, sign="AMEX"), tx("issuer, network and acquirer at once", 15, NET, bold=True)
                    ).arrange(DOWN, buff=0.1).move_to([0, 0.5, 0])
        you = VGroup(draw.person(1.0, color=CARD), tx("the cardholder", 14, CARD, bold=True)).arrange(DOWN, buff=0.06).move_to([-4.6, 0.5, 0])
        shop = VGroup(draw.shop(1.5, color=MERCH), tx("the merchant", 14, MERCH, bold=True)).arrange(DOWN, buff=0.06).move_to([4.6, 0.5, 0])
        a1 = Arrow(you.get_right(), ax.get_left(), buff=0.2, color=CARD, stroke_width=3)
        a2 = Arrow(shop.get_left(), ax.get_right(), buff=0.2, color=MERCH, stroke_width=3)
        l1 = tx("annual fee, interest", 13, CARD).next_to(a1, UP, buff=0.06)
        l2 = tx("discount fee", 13, MERCH).next_to(a2, UP, buff=0.06)
        note = tx("a 'closed loop': the whole merchant fee stays in one company", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("this series' explanation; American Express, Form 10-K for 2025", size=12)
        beat(self,
             "The cleanest place to see rewards is American Express. <bookmark mark='a'/> Unlike Visa and Mastercard, it mostly "
             "issues its own cards, runs its own network and signs up its own merchants. <bookmark mark='b'/> It collects from "
             "cardholders, in annual fees and interest, <bookmark mark='c'/> and from merchants, in what it calls discount "
             "revenue. <bookmark mark='d'/> The whole merchant fee stays inside one company, so its accounts show plainly where "
             "the fee goes.",
             base=[tag], steps=[ax, VGroup(you, a1, l1), VGroup(shop, a2, l2), note])

    def amex_in(self):
        W = R["rewards"]
        other = W["rev"] - W["disc"] - W["cardfees"] - W["nii"]
        items = [("discount revenue\n(from merchants)", W["disc"], MERCH, bn(W["disc"])), ("card fees", W["cardfees"], CARD, bn(W["cardfees"])),
                 ("net interest", W["nii"], ISSUER, bn(W["nii"])), ("other", other, MARKET, bn(other))]
        bars = vbars([(n.replace("\n", " "), v, c, t) for n, v, c, t in items], base_y=-2.2, height=3.8, width=1.5, gap=0.8, max_value=40, size=16)
        hd = tx(f"American Express's revenue, 2025: {bn(W['rev'])}", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("American Express, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2025 American Express collected {W['disc']:.1f} billion dollars from merchants, more than "
             f"half its revenue. <bookmark mark='b'/> Cardholders paid {W['cardfees']:.1f} billion in annual fees, "
             f"<bookmark mark='c'/> and its lending earned {W['nii']:.1f} billion of net interest. <bookmark mark='d'/> The rest "
             "came from travel, foreign exchange and other services.",
             base=[hd, src], steps=list(bars))

    def amex_out(self):
        W = R["rewards"]
        items = [("discount revenue, from merchants", W["disc"], MERCH, bn(W["disc"])),
                 ("rewards expense, to cardholders", W["rewards"], REWARD, bn(W["rewards"])),
                 ("card member services: lounges, travel", W["services"], CARD, bn(W["services"]))]
        rows = hbars(items, max_value=40, x0=0.4, top=1.3, row=0.95, length=5.4, size=17, bar_h=0.5)
        hd = tx("What merchants pay American Express, and what it gives back", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        share = (W["rewards"] + W["services"]) / W["disc"]
        note = tx(f"rewards and services equal {100 * share:.0f}% of the merchants' fees", 19, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("American Express, Form 10-K for 2025", size=12)
        beat(self,
             f"Now set the merchants' {W['disc']:.1f} billion <bookmark mark='a'/> against what went back to cardholders. "
             f"<bookmark mark='b'/> Rewards cost {W['rewards']:.1f} billion: points, miles and cash back. <bookmark mark='c'/> "
             f"Lounges, travel credits and other card member services cost {W['services']:.1f} billion more. "
             f"<bookmark mark='d'/> Together that is {100 * share:.0f} per cent of what the merchants paid. In effect the shops "
             "fund the perks, and the cardholders' fees and interest fund much of the rest.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def who(self):
        Wh = R["rewards"]["who"]
        items = [("pays by rewards card", Wh["card_user"], CARD, usd(Wh["card_user"], 0) + " a year"),
                 ("pays cash", Wh["cash_user"], CASH, usd(Wh["cash_user"], 0) + " a year")]
        rows = hbars(items, max_value=160, x0=2.4, top=0.9, row=1.1, length=4.8, size=18, bar_h=0.6)
        hd = tx("Two households, each spending $10,000 a year at shops that take cards", 21, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = VGroup(tx(f"shops raise prices {100 * Wh['price_rise']:.2f}% to cover their card fees, for everyone", 17, MERCH, bold=True),
                      tx("the card user's rewards give most of it back; the cash payer's do not exist", 17, STOCK, bold=True)
                      ).arrange(DOWN, buff=0.1).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works: shops pass their card fees on in uniform prices", size=12)
        beat(self,
             "Who really pays? In the Works, shops pass their card fees on, and charge the same price whatever you pay with. "
             f"<bookmark mark='a'/> Prices end up about {100 * Wh['price_rise']:.1f} per cent higher. A household that pays by "
             f"rewards card loses that, gets most of it back in rewards, and ends {abs(Wh['card_user']):.0f} dollars a year worse "
             f"off. <bookmark mark='b'/> A household that pays cash pays the same higher prices and gets nothing back: "
             f"{abs(Wh['cash_user']):.0f} dollars a year. <bookmark mark='c'/> Cash payers help pay for card users' rewards.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def capped(self):
        W = R["rewards"]
        a, b = W["who"], W["who_capped"]
        items = [("card user", a["card_user"], b["card_user"]), ("cash user", a["cash_user"], b["cash_user"])]
        db = dumbbell(items, x=(-160, 0), center=(0.8, -0.4), width=8.0, height=2.8, xticks=[-150, -100, -50, 0], xfmt=lambda v: f"-${abs(int(v))}" if v < 0 else "$0")
        for row in db.rows:
            row[2].set_color(IN)
            row[3].set_color(IN)
        hd = tx("A year's cost of card fees, before and after a cap at 0.5%", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("the cap helps cash payers most, and costs card users their rewards", 18, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        # who each row is: a card, and a note
        for row, ic in zip(db.rows, (draw.pay_card(0.9), draw.note_bill(0.9))):
            ic.next_to(row, LEFT, buff=0.35)
            row.add(ic)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now cap interchange at half a per cent. The card user loses the rewards but pays lower prices: "
             f"their cost falls from {abs(a['card_user']):.0f} to {abs(b['card_user']):.0f} dollars a year, because in the Works "
             f"far fewer people use cards and prices rise less. <bookmark mark='b'/> The cash payer gains most: from "
             f"{abs(a['cash_user']):.0f} to {abs(b['cash_user']):.0f}. <bookmark mark='c'/> That is the whole argument over "
             "interchange in one picture, at least if shops pass their savings on, which is the part both sides dispute.",
             base=[db.frame, hd, tag], steps=list(db.rows) + [note])

    def lesson(self):
        lines = [("American Express gives back about two-thirds of its merchant fees", REWARD),
                 ("rewards are paid for by merchants, and so by prices", MERCH),
                 ("everyone pays the prices; only card users get the rewards", CASH),
                 ("rewards are how a network wins cardholders, one side of its market", NET)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> American Express gives back about two-thirds of what merchants pay it. <bookmark mark='b'/> "
             "Rewards are paid for by merchants, and so by prices. <bookmark mark='c'/> Everyone pays the prices; only card users "
             "get the rewards. <bookmark mark='d'/> And rewards are how a card wins the cardholder side of its market.",
             base=[head("Rewards, and who pays for them"), tag], steps=list(g))
