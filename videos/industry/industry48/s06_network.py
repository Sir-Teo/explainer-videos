from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Network(VoiceoverScene):
    def construct(self):
        card(self, 5, "The network", "What does Visa actually sell, and why is it so profitable?",
             "Chapter five. The network: what Visa and Mastercard sell, and why it pays so well.", lit=("moat", "make"))
        self.volume()
        self.cards()
        self.lines()
        self.margins()
        self.moat()
        self.lesson()

    def volume(self):
        N_ = R["network"]["nets"]
        cols = {"Visa": NET, "Mastercard": OUT, "American Express": CARD, "JCB": ACQ, "Diners Club / Discover": ISSUER}
        items = [(n, v["payments"] / 1000, cols[n], tn(v["payments"] / 1000, 2)) for n, v in N_.items()]
        get("vi48.capone")
        share = 100 * (N_["Visa"]["payments"] + N_["Mastercard"]["payments"]) / sum(v["payments"] for v in N_.values())
        rows = hbars(items, max_value=16, x0=-1.2, top=1.8, row=0.8, length=6.0, size=17, bar_h=0.45)
        hd = tx("Payments on each card network, calendar 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Visa, Form 10-K for fiscal 2026 (rivals' figures from The Nilson Report; UnionPay is not in Visa's chart)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Visa's cards paid for {N_['Visa']['payments'] / 1000:.1f} trillion dollars of goods and "
             f"services in 2025. <bookmark mark='b'/> Mastercard's, {N_['Mastercard']['payments'] / 1000:.1f} trillion. "
             f"<bookmark mark='c'/> American Express, {N_['American Express']['payments'] / 1000:.1f} trillion. <bookmark mark='d'/> "
             "Japan's JCB <bookmark mark='e'/> and Diners Club with Discover, now owned by Capital One, are far smaller. Of the "
             f"payments in Visa's comparison, which leaves out China's UnionPay, Visa and Mastercard carry {share:.0f} per cent.",
             base=[rows.axis, hd, src], steps=list(rows))

    def cards(self):
        N_ = R["network"]["nets"]
        hdr = ["", "cards", "transactions", "payments per card"]
        rows = [hdr]
        for n in ("Visa", "Mastercard", "American Express"):
            v = N_[n]
            rows.append([n, f"{v['cards'] / 1000:.2f}bn", f"{v['transactions']}bn", f"${1000 * 1000 * v['payments'] / v['cards'] / 1000:,.0f}"])
        cl = [[None] * 4, [NET, None, None, None], [OUT, None, None, None], [CARD, None, None, None]]
        t = table(rows, col_x=[-5.6, -1.6, 1.0, 3.8], top=1.4, row_h=0.75, size=19, colors=cl)
        hd = tx("Cards and their use, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("American Express: few cards, each used for big spending", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("Visa, Form 10-K for fiscal 2026 (network comparison)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Count the cards. <bookmark mark='b'/> Visa: {N_['Visa']['cards'] / 1000:.1f} billion, used "
             f"{N_['Visa']['transactions']} billion times. <bookmark mark='c'/> Mastercard: {N_['Mastercard']['cards'] / 1000:.1f} "
             f"billion. <bookmark mark='d'/> American Express: only {N_['American Express']['cards']} million cards, but each one "
             f"carries far more spending: about {1000 * N_['American Express']['payments'] / N_['American Express']['cards']:,.0f} "
             "dollars a year, against a few thousand on a Visa card. <bookmark mark='e'/> A premium card for big spenders is the "
             "other way to build a network.",
             base=[hd, src], steps=list(t) + [note])

    def lines(self):
        N_ = R["network"]
        L = N_["lines"]
        steps = [("service", L["service"], NET, "delta"), ("data processing", L["data processing"], NET, "delta"),
                 ("international", L["international"], NET, "delta"), ("other", L["other"], NET, "delta"),
                 ("client incentives", -N_["incent"], OUT, "delta"), ("net revenue", N_["rev"], STOCK, "total")]
        w = waterfall(steps, lo=0, hi=70, width=11.0, height=4.0, base_y=-2.4, size=15, fmt=lambda v: f"${v:.1f}bn")
        hd = tx("Visa's revenue, fiscal 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Visa, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "What does Visa charge for? <bookmark mark='a'/> Service fees, set mainly on the dollar volume its cards carry: "
             f"{L['service']:.1f} billion. <bookmark mark='b'/> Data processing, a fee on each transaction it authorizes, clears "
             f"and settles: {L['data processing']:.1f} billion. <bookmark mark='c'/> International fees, on payments across borders "
             f"and currencies: {L['international']:.1f} billion. <bookmark mark='d'/> Other services, {L['other']:.1f}. "
             f"<bookmark mark='e'/> Then it pays {N_['incent']:.1f} billion back to banks and merchants as incentives to choose "
             f"Visa. <bookmark mark='f'/> That leaves {N_['rev']:.1f} billion of net revenue.",
             base=[hd, src], steps=list(w))

    def margins(self):
        N_ = R["network"]
        ser = {"Visa": (N_["v_hist"], NET), "Mastercard": (N_["ma_hist"], OUT)}
        ch = line_chart(ser, x=(2016, 2026), y=(0, 80), xticks=[2016, 2018, 2020, 2022, 2024, 2026], yticks=[0, 20, 40, 60, 80],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="operating income over revenue", width=8.6, height=4.2,
                        center=(-1.0, -0.4), nudge={"Visa": 0.2, "Mastercard": -0.2})
        L, Lb = ch.lines, ch.labels
        src = source("SEC company facts (Visa's fiscal years to September; Mastercard's calendar years)", size=12)
        beat(self,
             f"<bookmark mark='a'/> And Visa keeps most of it. Its operating income has been around sixty per cent of revenue or "
             f"more in most years since 2017: {N_['v_margin']:.0f} per cent in fiscal 2026. <bookmark mark='b'/> Mastercard's has been in the "
             f"fifties: {N_['ma_margin']:.1f} per cent in 2025. By this series' reading, few large companies keep so much of each "
             "dollar.",
             base=[ch.frame, src], steps=[VGroup(L["Visa"], Lb["Visa"]), VGroup(L["Mastercard"], Lb["Mastercard"])])

    def moat(self):
        lines = VGroup(tx("every bank's cards work at every shop that takes the brand", 18, NET, bold=True),
                       tx("a new network starts with no shops and no cardholders", 18, OUT, bold=True),
                       tx("the network lends nothing: the banks carry the credit risk", 18, ISSUER, bold=True),
                       tx("one more transaction costs it almost nothing to process", 18, STOCK, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.0, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Why so profitable? By this series' reading, four reasons. <bookmark mark='a'/> Every bank's Visa card works at every "
             "shop that takes Visa: the network is the meeting point of both sides. <bookmark mark='b'/> A rival starts with no "
             "shops and no cardholders, the chicken and the egg again. <bookmark mark='c'/> The network lends nothing; the banks "
             "carry the credit risk and the fraud losses. <bookmark mark='d'/> And one more transaction through data centres "
             "already built costs almost nothing.",
             base=[tag], steps=list(lines))

    def lesson(self):
        lines = [("two networks carry nine-tenths of the payments in Visa's comparison", NET),
                 ("they charge on volume and on each transaction, then pay incentives back", STOCK),
                 ("they keep around sixty cents of each dollar as operating profit", IN),
                 ("both sides of the market make the network hard to copy", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> two networks carry nine-tenths of the card payments in Visa's comparison. <bookmark mark='b'/> They charge on "
             "volume and on each transaction, and pay part of it back to win banks and merchants. <bookmark mark='c'/> They keep "
             "around sixty cents of each dollar of revenue as operating profit. <bookmark mark='d'/> And the two sides of the "
             "market make the network very hard to copy.",
             base=[head("The network"), tag], steps=list(g))
