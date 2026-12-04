from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Index(VoiceoverScene):
    def construct(self):
        card(self, 5, "Index providers: a list, licensed", "How do you earn billions from a list of companies?",
             "Chapter five. Index providers: a list of companies, licensed to the funds that copy it.", lit=("unit", "dollar", "moat"))
        self.idea()
        self.sp()
        self.msci()
        self.rate()
        self.toll()
        self.lesson()

    def idea(self):
        b = draw.basket(2.6, color=INDEX).move_to([-4.0, 0.3, 0])
        lines = VGroup(tx("an index is a list of companies, with rules for joining and leaving", 18, INDEX, bold=True),
                       tx("funds copy the list, and say so in their names", 18, EXCH, bold=True),
                       tx("each pays the list's owner a sliver of its assets every year", 18, STOCK, bold=True),
                       tx("investors compare every manager with the list", 18, DATA, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([2.0, 0.3, 0])
        for l_ in lines:
            if l_.width > 8.0:
                l_.scale_to_fit_width(8.0)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> An index is a list of companies, with rules for who joins and who leaves: the S&P 500, the MSCI "
             "World. <bookmark mark='b'/> Funds that copy the list, which Part 46 followed, put its name on their own. "
             "<bookmark mark='c'/> Each pays the list's owner a small share of its assets every year. <bookmark mark='d'/> And "
             "every other manager is judged against the list, so its owner sells it to them too.",
             base=[tag], steps=[b] + list(lines))

    def sp(self):
        I_ = R["index"]
        items = [("asset-linked fees", I_["sp_asset"], INDEX, bn(I_["sp_asset"], 2)),
                 ("subscriptions and usage royalties", I_["sp"] - I_["sp_asset"], DATA, bn(I_["sp"] - I_["sp_asset"], 2)),
                 ("operating profit", I_["sp_op"], IN, f"{bn(I_['sp_op'], 2)}: {I_['sp_margin']:.0f}% of revenue")]
        rows = hbars(items, max_value=1.6, x0=0.2, top=1.2, row=1.0, length=5.0, size=17, bar_h=0.55)
        hd = tx(f"S&P Dow Jones Indices, 2025: revenue {bn(I_['sp'], 2)}", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        q = tx("asset-linked fees: 'royalties payments based on the value of assets under management' in ETFs and mutual funds", 14, GREY_A).to_edge(DOWN, buff=1.1)
        src = source("S&P Global, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> S&P Global's index business took in {I_['sp']:.1f} billion dollars in 2025, and nearly two "
             "thirds of it was royalties set by the assets in funds that track its indexes. "
             "<bookmark mark='b'/> The rest came from subscriptions and licences for futures and other products. "
             f"<bookmark mark='c'/> It kept {I_['sp_margin']:.0f} per cent as operating profit.",
             base=[rows.axis, hd, src], steps=list(rows[:2]) + [VGroup(rows[2], q)])

    def msci(self):
        I_ = R["index"]
        items = [("end of 2024", I_["etf24"] / 1000, INDEX, tn(I_["etf24"] / 1000, 2)), ("end of 2025", I_["etf"] / 1000, INDEX, tn(I_["etf"] / 1000, 2))]
        rows = hbars(items, max_value=2.6, x0=-0.6, top=1.4, row=1.0, length=5.6, size=18, bar_h=0.55)
        hd = tx("Assets in ETFs linked to MSCI's equity indexes", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = VGroup(tx(f"MSCI's index revenue, 2025: {bn(I_['msci'], 2)}", 18, INDEX, bold=True),
                      tx(f"of which asset-based fees: {bn(I_['msci_abf'], 2)}", 18, STOCK, bold=True)).arrange(DOWN, buff=0.1).to_edge(DOWN, buff=1.0)
        src = source("MSCI, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> MSCI, the other giant, counts the money in exchange-traded funds that track its stock indexes: "
             f"{I_['etf24'] / 1000:.1f} trillion dollars at the end of 2024, <bookmark mark='b'/> {I_['etf'] / 1000:.1f} trillion a year "
             f"later. <bookmark mark='c'/> Its index revenue was about {I_['msci']:.1f} billion, and more than two fifths of it "
             "came as fees on those funds' assets and others like them.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def rate(self):
        r24 = 10_000 * get("ms49.abf24") / get("ms49.etf_avg24")
        r25 = 10_000 * get("ms49.abf") / get("ms49.etf_avg")
        items = [("average linked ETF assets", 100 * (get("ms49.etf_avg") / get("ms49.etf_avg24") - 1), INDEX, f"+{100 * (get('ms49.etf_avg') / get('ms49.etf_avg24') - 1):.0f}%"),
                 ("asset-based fees", 100 * (get("ms49.abf") / get("ms49.abf24") - 1), STOCK, f"+{100 * (get('ms49.abf') / get('ms49.abf24') - 1):.0f}%")]
        rows = hbars(items, max_value=30, x0=0.4, top=1.0, row=1.1, length=4.8, size=18, bar_h=0.6)
        hd = tx("MSCI, 2025 against 2024", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"fees per dollar of linked ETF assets: about {r24 / 100:.3f}% in 2024, {r25 / 100:.3f}% in 2025 (an upper bound)", 16, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        q = tx("MSCI: growth 'partially offset by a decrease in average basis points'", 15, GREY_A).next_to(note, DOWN, buff=0.1)
        get("ms49.bps")
        src = source("MSCI, Form 10-K for 2025; this series' ratios", size=12)
        beat(self,
             f"<bookmark mark='a'/> The rate is drifting down, though. The average money in ETFs linked to MSCI rose "
             f"{100 * (get('ms49.etf_avg') / get('ms49.etf_avg24') - 1):.0f} per cent in 2025, <bookmark mark='b'/> but its asset-based "
             f"fees rose {100 * (get('ms49.abf') / get('ms49.abf24') - 1):.0f} per cent. <bookmark mark='c'/> MSCI itself says fewer basis "
             "points per dollar partly offset its growth: the fund managers of Part 46, cutting their own fees, push back on the "
             "list's owner too.",
             base=[rows.axis, hd, src], steps=list(rows) + [VGroup(note, q)])

    def toll(self):
        I_ = R["index"]
        per = 10_000 * I_["ceiling_bps"] / 10_000
        eq = VGroup(tx(f"{bn(I_['msci_abf'], 2)} of asset-based fees", 22, STOCK, bold=True), tx("/", 22, GREY_B),
                    tx(f"{tn(I_['etf_avg'] / 1000, 2)} of linked ETF assets on average", 22, INDEX, bold=True)).arrange(RIGHT, buff=0.3).move_to([0, 2.3, 0])
        if eq.width > 12.8:
            eq.scale_to_fit_width(12.8)
        res = tx(f"= at most {I_['ceiling_bps'] / 100:.3f}% a year: about ${per:.2f} on every $10,000", 24, IN, bold=True).move_to([0, 1.4, 0])
        sv = sliver(10_000, per, "$10,000 invested in an ETF that tracks an MSCI index", f"${per:.2f} a year to MSCI", color=IN,
                    width=10.5).move_to([0, -0.9, 0])
        note = tx("an upper bound: the fees also come from funds that are not ETFs", 16, GREY_A).to_edge(DOWN, buff=0.85)
        src = source("MSCI, Form 10-K for 2025; this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> How big is the toll on each investor? Divide MSCI's asset-based fees by the average money in the "
             f"ETFs that track it. <bookmark mark='b'/> It comes to at most about {per:.0f} dollars a year on every ten thousand "
             "invested, and less in truth, because some of those fees come from other funds. <bookmark mark='c'/> A tiny toll, on "
             "trillions, that grows by itself whenever markets rise.",
             base=[src, sv.whole], steps=[eq, [res, sv.part, sv.zoomed], note])

    def lesson(self):
        lines = [("an index is a list, and funds pay to copy it", INDEX),
                 ("the fee is a sliver of the assets, every year", STOCK),
                 ("it grows when markets rise, with no extra work", IN),
                 ("a fund that names an index cannot easily switch", DATA)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Why is a list worth so much? <bookmark mark='a'/> Because funds pay to copy it, <bookmark mark='b'/> and they pay "
             "a sliver of their assets, every year, <bookmark mark='c'/> so the toll grows whenever markets rise, with no extra "
             "work. <bookmark mark='d'/> And a fund that carries an index's name in its own cannot easily switch to a cheaper "
             "list: its investors bought that name.",
             base=[head("Index providers: a list, licensed"), tag], steps=list(g))
