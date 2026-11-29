from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Firms(VoiceoverScene):
    def construct(self):
        card(self, 6, "The firms themselves", "How does a buyout firm itself make money?",
             "Chapter six. The firms themselves: fees, carry, and capital that never has to be given back.", lit=("dollar", "moat"))
        self.revenue()
        self.fre()
        self.perpetual()
        self.drift()
        self.insurers()
        self.lesson()

    def revenue(self):
        Fm = R["firms"]
        cols = {"management fees": FEE, "incentive fees": STOCK, "carry realized": CARRY, "carry unrealized": "#8A6AD0",
                "investment income and other": MARKET}
        bar = viz.bar_split([(k, v, cols[k]) for k, v in Fm["mix"].items()], total=Fm["rev"], width=12.0, height=0.9).move_to([0, 0.6, 0])
        labs = VGroup()
        x = -6.0
        for i, (k, v) in enumerate(Fm["mix"].items()):
            w = 12.0 * v / Fm["rev"]
            labs.add(VGroup(tx(k, 15, cols[k], bold=True), tx(bn(v, 2), 16, cols[k], bold=True)).arrange(DOWN, buff=0.05).move_to(
                [x + w / 2, -0.5 if i % 2 == 0 else -1.4, 0]))
            x += w
        hd = tx(f"Blackstone's {bn(Fm['rev'], 1)} of revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Blackstone, Form 10-K for 2025 (consolidated statement of operations)", size=12)
        beat(self,
             f"Take Blackstone's {Fm['rev']:.1f} billion dollars of revenue in 2025. <bookmark mark='a'/> More than half was "
             f"management fees, {Fm['mix']['management fees']:.1f} billion, charged on its funds' assets whatever they earn. "
             f"<bookmark mark='b'/> Carried interest on profits it had realized was {Fm['mix']['carry realized']:.1f} billion, "
             "with more on paper not yet realized, plus incentive fees and its own investments.",
             base=[hd, src], steps=[bar, labs])

    def fre(self):
        Fm = R["firms"]
        c = stat_cards([(bn(Fm["fre"], 2), "fee-related earnings: profit from fees alone", FEE),
                        (bn(Fm["de"], 2), "distributable earnings: fees plus realized carry and gains", CARRY),
                        (bn(Fm["perf_comp"], 2), "of the carry paid to its people", STOCK)], y=0.5, size=40, span=12.4)
        note = tx("investors in the firm prize the fee earnings: steadier than the carry", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("Blackstone, Form 10-K for 2025 (the company's non-GAAP measures)", size=12)
        beat(self,
             "The firm reports two profits of its own devising. <bookmark mark='a'/> Fee-related earnings, the profit from fees "
             f"alone: {Fm['fre']:.1f} billion dollars. <bookmark mark='b'/> Distributable earnings, which add the carry and gains "
             f"it has actually received: {Fm['de']:.1f} billion. <bookmark mark='c'/> Much of the carry goes to its people: "
             f"{Fm['perf_comp']:.1f} billion in 2025. <bookmark mark='d'/> In this series' reading, the stock market values the "
             "fee stream more highly, because it does not depend on selling anything.",
             base=[src], steps=list(c) + [note])

    def perpetual(self):
        Fm = R["firms"]
        tot = Fm["aum"]
        items = [("perpetual capital", Fm["perp"], CARRY), ("funds with an end date, and other", tot - Fm["perp"], LP)]
        bar = viz.bar_split(items, total=tot, width=11.0, height=0.9).move_to([0.4, 0.4, 0])
        labs = VGroup(tx(f"perpetual capital: {bn(Fm['perp'], 0)}", 17, CARRY, bold=True).next_to(bar[0], DOWN, buff=0.2),
                      tx(f"the rest: {bn(tot - Fm['perp'], 0)}", 17, LP, bold=True).next_to(bar[1], DOWN, buff=0.2))
        hd = tx(f"Blackstone's {tn(tot / 1000, 2)} of assets under management, end of 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("'an indefinite term ... no requirement to return capital' (Blackstone's definition)", 16, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("Blackstone, Form 10-K for 2025", size=12)
        get("bx47.perp_def")
        beat(self,
             "<bookmark mark='a'/> A classic fund ends after ten years and hands the money back, so the firm must raise the next "
             f"one. <bookmark mark='b'/> But {Fm['perp']:.0f} billion dollars of Blackstone's assets, two fifths, was what it calls "
             "perpetual capital: money with an indefinite term, which investors cannot ask back except in limited amounts. In "
             "this series' reading, it comes mostly from funds sold to wealthy individuals and from insurers. Fees on it never "
             "stop.",
             base=[hd, src], steps=[bar, VGroup(labs, note)])

    def drift(self):
        Fm = R["firms"]
        items = [("2010", Fm["pe2010"], EQUITY, f"over {Fm['pe2010']}%"), ("2025", Fm["pe2025"], EQUITY, f"under {Fm['pe2025']}%")]
        bars = vbars(items, base_y=-2.2, height=3.6, width=1.6, gap=1.4, size=20, max_value=80, x0=-4.0)
        note = VGroup(tx("KKR: traditional private equity's", 18, EQUITY, bold=True), tx("share of its assets under management", 18, EQUITY, bold=True),
                      tx(f"total assets under management, 2025: {bn(Fm['kkr'], 0)}", 16, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.6, 0.4, 0])
        src = source("KKR & Co., Form 10-K for 2025", size=12)
        beat(self,
             "The buyout firms are no longer mostly about buyouts. <bookmark mark='a'/> In 2010, by KKR's own account, "
             f"traditional private equity was more than {Fm['pe2010']} per cent of its assets. <bookmark mark='b'/> By 2025 it "
             f"was less than {Fm['pe2025']} per cent of {Fm['kkr']:.0f} billion dollars. The rest is lending, infrastructure, "
             "property and, above all, insurance.",
             base=[src], steps=[VGroup(bars[0], note), bars[1]])

    def insurers(self):
        Fm = R["firms"]
        items = [("KKR: from Global Atlantic", Fm["ga"], CARRY, bn(Fm["ga"], 0)), ("Apollo: for Athene", Fm["athene"], CARRY, bn(Fm["athene"], 0))]
        rows = hbars(items, max_value=450, x0=0.4, top=1.0, row=1.1, length=5.6, size=19, bar_h=0.6)
        hd = tx("Assets the firms manage for the insurers they own, end of 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("annuity premiums become long-term money to lend: Part 45's float, in private hands", 17, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("KKR & Co. and Apollo Global Management, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> KKR owns an insurer, Global Atlantic, which supplies {Fm['ga']:.0f} billion dollars of its "
             f"assets. <bookmark mark='b'/> Apollo manages {Fm['athene']:.0f} billion for its own insurer, Athene. "
             "<bookmark mark='c'/> In this series' reading, this is Part 45's float in private hands: people buy annuities, the "
             "insurer must invest the premiums for decades, and the firm lends them out through its credit funds.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def lesson(self):
        lines = [("management fees are most of the revenue, earned every year", FEE),
                 ("carry comes when funds sell, and much of it goes to staff", CARRY),
                 ("perpetual capital means fees that never stop", LP),
                 ("the firms now own insurers and lend their money", CREDIT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> management fees are most of the revenue, earned every year. <bookmark mark='b'/> Carry "
             "comes when funds sell, and much of it goes to staff. <bookmark mark='c'/> Perpetual capital means fees that never "
             "stop. <bookmark mark='d'/> And the firms now own insurers and lend their money.",
             base=[head("The firms themselves"), tag], steps=list(g))
