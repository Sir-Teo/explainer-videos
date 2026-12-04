from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class After(VoiceoverScene):
    def construct(self):
        card(self, 7, "After 2008: leverage, returns and pay", "What changed when the investment banks became banks?",
             "Chapter seven. After 2008: how much the firms borrow, what they earn, and what they pay their people.",
             lit=("dollar", "moat", "change"))
        self.leverage()
        self.returns()
        self.revenue()
        self.ratio()
        self.head_()
        self.lesson()

    def leverage(self):
        A = R["after"]
        items = [(str(y), v, (LOSS if y < 2008 else PROFIT), f"{v:.1f} to 1") for y, v in A["lev"].items()]
        bars = vbars(items, base_y=-2.1, height=3.6, width=1.6, gap=1.2, size=18, max_value=36)
        bars.move_to([0, -0.4, 0])
        hd = tx("Goldman Sachs: assets for each dollar of its owners' money", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("The Goldman Sachs Group, prospectus of 3 May 1999 (assets over partners' capital); Forms 10-K for 2007, 2008 and 2025",
                     size=12)
        get("gs44.bhc")
        beat(self,
             f"<bookmark mark='a'/> As a partnership in 1998, Goldman held about {A['lev'][1998]:.0f} dollars of assets for each "
             f"dollar of its partners' capital. <bookmark mark='b'/> At the end of 2007, as a listed company, "
             f"{A['lev'][2007]:.0f}. In September 2008, in the crisis, it became a bank holding company, regulated by the "
             f"Federal Reserve under the capital rules of Part 43. <bookmark mark='c'/> At the end of 2025 it held {A['lev'][2025]:.1f} dollars of "
             "assets for each dollar of equity.",
             base=[hd, src], steps=list(bars))

    def returns(self):
        A = R["after"]
        items = [("2007", A["roe"][2007], LOSS, f"{A['roe'][2007]:.1f}%"), ("2025", A["roe"][2025], PROFIT, f"{A['roe'][2025]:.1f}%"),
                 ("2026, 9 months", A["roe9m26"], PROFIT, f"{A['roe9m26']:.1f}%")]
        bars = vbars(items, base_y=-2.1, height=3.6, width=1.6, gap=1.2, size=18, max_value=36)
        bars.move_to([0, -0.4, 0])
        hd = tx("Goldman Sachs: return on common equity", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("The Goldman Sachs Group, Forms 10-K for 2007 and 2025 and 10-Q to September 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Less leverage means lower returns on the same business. The return on equity is the year's "
             f"profit per dollar of the shareholders' money: in 2007 Goldman's was about {A['roe'][2007]:.0f} per cent. "
             f"<bookmark mark='b'/> In 2025, {A['roe'][2025]:.0f}. <bookmark mark='c'/> In the first nine months of 2026, in a boom for trading "
             f"and deals, {A['roe9m26']:.0f}. Safer and less spectacular: that is what the new rules were for.",
             base=[hd, src], steps=list(bars))

    def revenue(self):
        A = R["after"]
        rv = {y: v for y, v in A["rev"].items() if y >= 2011}
        ch = line_chart({"Goldman Sachs: net revenues": (rv, STAFF)}, x=(2006, 2026), y=(0, 70), xticks=[2007, 2011, 2015, 2019, 2023],
                        yticks=[0, 20, 40, 60], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="$ billion, fiscal years (2008-2010 not shown)", width=8.6, height=4.3, center=(-1.2, -0.45))
        m = marker(ch.ax, 2007, A["rev"][2007], f"2007: ${A['rev'][2007]:.0f}bn", LOSS)
        src = source("The Goldman Sachs Group, Form 10-K for 2007; Forms 10-K via SEC company facts (revenues net of interest expense)", size=12)
        L, Lb = ch.lines, ch.labels
        first = min(y for y, v in rv.items() if v > A["rev"][2007])
        assert all(rv[y] < 0.8 * A["rev"][2007] for y in range(2011, 2020) if y in rv)   # 'well below that'
        beat(self,
             f"<bookmark mark='a'/> In 2007 Goldman took in {A['rev'][2007]:.0f} billion dollars. <bookmark mark='b'/> After the "
             "crisis its revenue settled well below that for most of a decade, and did not pass it again until the boom of "
             f"{first}, with inflation in between.",
             base=[ch.frame, src], steps=[m, VGroup(L["Goldman Sachs: net revenues"], Lb["Goldman Sachs: net revenues"])])

    def ratio(self):
        A = R["after"]
        items = [("Goldman Sachs, 1998 (as if a corporation)", A["comp"][1998], STAFF, f"{A['comp'][1998]:.0f}%"),
                 ("Goldman Sachs, 2007", A["comp"][2007], STAFF, f"{A['comp'][2007]:.0f}%"),
                 ("Goldman Sachs, 2025", A["comp"][2025], PROFIT, f"{A['comp'][2025]:.0f}%"),
                 ("Morgan Stanley, 2025", A["ms_comp"], GROUP_COL["bulge"], f"{A['ms_comp']:.0f}%")]
        rows = hbars(items, max_value=60, x0=1.0, top=1.6, row=0.9, length=5.0, size=17, bar_h=0.5)
        hd = tx("Pay as a share of net revenues", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("The Goldman Sachs Group, prospectus of 3 May 1999 (pro forma) and Forms 10-K for 2007 and 2025; Morgan Stanley, Form 10-K "
                     "for 2025", size=12)
        assert A["ms_comp"] > A["comp"][2025]   # 'a larger share'
        beat(self,
             "Then the bonus pool. <bookmark mark='a'/> Had the partners of 1998 been paid as employees, pay would have taken "
             "close to half of Goldman's revenue. "
             f"<bookmark mark='b'/> In 2007, {A['comp'][2007]:.0f} per cent. <bookmark mark='c'/> In 2025, "
             f"{A['comp'][2025]:.0f}. <bookmark mark='d'/> Morgan Stanley, with its army of financial advisers, pays "
             "a larger share.",
             base=[rows.axis, hd, src], steps=list(rows))

    def head_(self):
        A = R["after"]
        c = stat_cards([(f"${A['per_head'][2007]:,.0f}k", "Goldman's pay and benefits per employee, 2007", STAFF),
                        (f"${A['per_head'][2025]:,.0f}k", "per employee, 2025, in dollars of the day", PROFIT),
                        (f"{A['staff'][2025]:,}", "employees, against 30,522 in 2007", GREY_A)], y=0.4, size=40, span=12)
        src = source("The Goldman Sachs Group, Forms 10-K for 2007 and 2025; this series' division", size=12)
        beat(self,
             f"<bookmark mark='a'/> Per person, Goldman spent about {A['per_head'][2007]:,.0f} thousand dollars on pay and "
             f"benefits in 2007. <bookmark mark='b'/> In 2025, about {A['per_head'][2025]:,.0f} thousand, before any "
             "allowance for eighteen years of inflation. <bookmark mark='c'/> It has many more people: about forty-seven thousand, "
             "against about thirty thousand in 2007. As we read these numbers, the shareholders and the regulators have taken "
             "back much of what the old partnership used to pay itself.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("leverage fell from over 25 to about 15 to one", FICC),
                 ("returns on equity fell from over 30 per cent to about 15", PROFIT),
                 ("pay fell from about half of revenue to a third", STAFF),
                 ("the firms became banks: safer, steadier, less spectacular", ADV)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "After 2008, in four lines. <bookmark mark='a'/> Leverage fell from over twenty-five to about fifteen to one. <bookmark mark='b'/> Returns "
             "fell from over thirty per cent to about fifteen, rising again in good years. <bookmark mark='c'/> Pay fell from "
             "about half of revenue to a third. <bookmark mark='d'/> The firms became banks: safer, steadier and less spectacular.",
             base=[head("After 2008"), tag], steps=list(g))
