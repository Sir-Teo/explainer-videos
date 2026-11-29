from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403

SIDE = {"Goldman Sachs": UP, "Morgan Stanley": UP, "Jefferies": DOWN, "Evercore": UR, "Lazard": DOWN, "PJT Partners": RIGHT,
        "Houlihan Lokey": UP, "Piper Sandler": DOWN, "Stifel": LEFT, "Raymond James": DR, "Virtu": RIGHT, "Interactive Brokers": DOWN,
        "Nomura": DOWN, "Deutsche Bank": LEFT}


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the firms, and who keeps the money: the staff or the owners?",
             "Chapter nine. The landscape, as of November 2026: the big securities firms, the boutiques, the mid-sized banks, the "
             "machines, and three foreign firms.", lit=("moat", "change"))
        self.kinds()
        self.scatter()
        self.revenue()
        self.big()

    def kinds(self):
        text = {"bulge": "Goldman Sachs, Morgan Stanley, Jefferies, and the big banks' markets arms",
                "boutique": "Evercore, Lazard, PJT, Houlihan Lokey: advice only",
                "middle": "Piper Sandler, Stifel, Raymond James: smaller deals, brokers",
                "machine": "Virtu, Interactive Brokers: software instead of people",
                "foreign": "Nomura, Deutsche Bank: in yen and euros"}
        rows = VGroup()
        for g in ("bulge", "boutique", "middle", "machine", "foreign"):
            rows.add(VGroup(Dot(radius=0.12, color=GROUP_COL[g]), tx(GROUP_NAME[g], 19, GROUP_COL[g], bold=True), tx(text[g], 15, GREY_A)
                            ).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' grouping; JPMorgan, Bank of America and Citigroup appear in Part 43", size=12)
        beat(self,
             "Five kinds of firm. <bookmark mark='a'/> The big securities firms, which do everything; the largest commercial "
             "banks have arms that do the same, and you met them in Part 43. <bookmark mark='b'/> The advisory boutiques, which "
             "sell only advice. <bookmark mark='c'/> Mid-sized banks and brokers, which do smaller deals for smaller companies. "
             "<bookmark mark='d'/> The machines: electronic market makers and brokers. <bookmark mark='e'/> And for comparison, "
             "Japan's largest broker and Germany's largest bank.",
             base=[tag], steps=list(rows))

    def scatter(self):
        C = [c for c in R["landscape"]["companies"] if c["comp_ratio"]]
        pa = viz.plot_axes([0.0, 0.8], [0.0, 0.8], x_length=9.6, y_length=4.9, xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 0.2, 0.4, 0.6, 0.8],
                           xfmt=lambda v: f"{100 * v:.0f}%", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="pre-tax profit per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("pay as a share of revenue, latest fiscal year", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            d = Dot(pa.ax.c2p(c["comp_ratio"], c["margin"]), radius=0.11, color=col, fill_opacity=0.9)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, SIDE.get(c["name"], UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["bulge", "boutique", "middle", "machine", "foreign"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Who keeps the money: the staff, or the owners?", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K and 20-F via SEC company facts (revenue net of interest expense; Nomura's year to March 2026; Raymond "
                     "James's latest year with revenue tagged, 2023)", size=12)
        g = {c["name"]: c for c in C}
        p = lambda n, k: 100 * g[n][k]  # noqa: E731
        beat(self,
             "Here is each firm by how much of its revenue it pays its people, across, and how much is left as pre-tax profit, "
             f"up. <bookmark mark='a'/> Goldman pays {p('Goldman Sachs', 'comp_ratio'):.0f} per cent and keeps "
             f"{p('Goldman Sachs', 'margin'):.0f}; Morgan Stanley pays {p('Morgan Stanley', 'comp_ratio'):.0f} and keeps "
             f"{p('Morgan Stanley', 'margin'):.0f}. <bookmark mark='b'/> The boutiques pay about two-thirds and keep about a fifth. "
             "<bookmark mark='c'/> The mid-sized firms sit in between. <bookmark mark='d'/> And the machines pay almost nothing to "
             f"people: Interactive Brokers pays {p('Interactive Brokers', 'comp_ratio'):.0f} per cent and keeps "
             f"{p('Interactive Brokers', 'margin'):.0f}. <bookmark mark='e'/> Nomura and Deutsche Bank sit low on both.",
             base=[pa, xl, hd, key, src], steps=[groups[k] for k in order if k in groups])

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["currency"] == "USD"], key=lambda c: -c["revenue"])[:10]
        items = [(f"{c['name']}" + ("" if c["fy"] == 2025 else f" (FY{c['fy']})"), c["revenue"], GROUP_COL[c["group"]],
                  bn(c["revenue"], 1)) for c in C]
        rows = hbars(items, max_value=75, x0=0.6, top=2.3, row=0.48, length=5.6, size=15, bar_h=0.32)
        hd = tx("Revenue, latest fiscal year (American firms)", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Forms 10-K via SEC company facts (revenue net of interest expense where reported)", size=12)
        beat(self,
             f"<bookmark mark='a'/> By size, two firms stand apart: Morgan Stanley, {C[0]['revenue']:.0f} billion dollars "
             f"including its wealth business, and Goldman Sachs, {C[1]['revenue']:.0f}. <bookmark mark='b'/> Everyone else here "
             "is a tenth of their size or less, and specialises: smaller deals, advice only, or trading by machine.",
             base=[rows.axis, hd, src], steps=[rows[:2], rows[2:]])

    def big(self):
        names = ["Goldman Sachs", "Morgan Stanley", "JPMorgan", "Bank of America", "Citigroup"]
        row = VGroup(*[VGroup(draw.bank_building(1.3, color=(GROUP_COL["bulge"] if i < 2 else ADV), sign=""), tx(n, 14, GREY_A))
                       .arrange(DOWN, buff=0.12) for i, n in enumerate(names)]).arrange(RIGHT, buff=0.45).move_to([0, 0.5, 0])
        note = tx("deals and markets also sit inside the largest commercial banks", 18, STOCK, bold=True).move_to([0, -1.6, 0])
        tag = estimate_tag("this series' reading; their segment figures are in their Forms 10-K", size=12)
        beat(self,
             "<bookmark mark='a'/> The two old investment banks are not alone at the top. JPMorgan, Bank of America and "
             "Citigroup each run investment banks and trading floors inside their commercial banks, funded by their deposits. "
             "<bookmark mark='b'/> In this series' reading, the top of the industry is five American firms, with the Europeans "
             "and the Japanese a step behind and the boutiques and the machines taking the slices that need no balance sheet.",
             base=[tag], steps=[row, note])
