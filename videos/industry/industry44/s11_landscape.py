from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry44.common import *  # noqa: F403

SIDE = {"Goldman Sachs": UP, "Morgan Stanley": UP, "Jefferies": DOWN, "Evercore": UR, "Lazard": DOWN, "PJT Partners": RIGHT,
        "Houlihan Lokey": UP, "Piper Sandler": DOWN, "Stifel": LEFT, "Raymond James": DR, "Virtu": RIGHT, "Interactive Brokers": DOWN,
        "Nomura": DOWN, "Deutsche Bank": LEFT, "CITIC Securities (2025)": UP}


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the firms, and who keeps the money: the staff or the owners?",
             "Chapter nine. The landscape, as of November 2026: the big securities firms, the boutiques, the mid-sized banks, the "
             "machines, and the largest firms of Japan, Germany and China.", lit=("moat", "change"))
        self.kinds()
        self.scatter()
        self.revenue()
        board_beat(self, PART)
        self.big()

    def kinds(self):
        text = {"bulge": "Goldman Sachs, Morgan Stanley, Jefferies, and the big banks' markets arms",
                "boutique": "Evercore, Lazard, PJT, Houlihan Lokey: advice only",
                "middle": "Piper Sandler, Stifel, Raymond James: smaller deals, brokers",
                "machine": "Virtu, Interactive Brokers: software instead of people",
                "foreign": "Nomura, Deutsche Bank, CITIC Securities: in yen, euros and yuan"}
        rows = VGroup()
        for g in ("bulge", "boutique", "middle", "machine", "foreign"):
            rows.add(VGroup(Dot(radius=0.12, color=GROUP_COL[g]), tx(GROUP_NAME[g], 19, GROUP_COL[g], bold=True), tx(text[g], 15, GREY_A)
                            ).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("our grouping; JPMorgan, Bank of America and Citigroup appear in Part 43", size=12)
        beat(self,
             "Five kinds of firm. <bookmark mark='a'/> The big securities firms, which do everything; the largest commercial "
             "banks have arms that do the same, and you met them in Part 43. <bookmark mark='b'/> The advisory boutiques, which "
             "sell only advice. <bookmark mark='c'/> Mid-sized banks and brokers, which do smaller deals for smaller companies. "
             "<bookmark mark='d'/> The machines: electronic market makers and brokers. <bookmark mark='e'/> And three from "
             "outside America: Nomura of Japan, Deutsche Bank of Germany, and CITIC Securities, which says it has led China's "
             "securities firms in income and profit for many years.",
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
            nm = c["name"] + (f" ({c['fy']})" if c.get("one_year") else "")
            lab = tx(nm, 12, col, bold=True).next_to(d, SIDE.get(nm, UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["bulge", "boutique", "middle", "machine", "foreign"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Who keeps the money: the staff, or the owners?", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K and 20-F via SEC company facts (revenue net of interest expense; Nomura's year to March 2026; Raymond "
                     "James's latest year with revenue tagged, 2023); CITIC Securities' 2025 results (HKEX), 2025 only", size=12)
        g = {c["name"]: c for c in C}
        p = lambda n, k: 100 * g[n][k]  # noqa: E731
        beat(self,
             "Here is each firm by how much of its revenue it pays its people, across, and how much is left as pre-tax profit, "
             f"up. <bookmark mark='a'/> Goldman pays {p('Goldman Sachs', 'comp_ratio'):.0f} per cent and keeps "
             f"{p('Goldman Sachs', 'margin'):.0f}; Morgan Stanley, with its army of advisers, pays more and keeps less. "
             "<bookmark mark='b'/> The boutiques pay about two-thirds and keep about a fifth. "
             "<bookmark mark='c'/> The mid-sized firms sit in between. <bookmark mark='d'/> And the machines pay almost nothing to "
             f"people: Interactive Brokers pays {p('Interactive Brokers', 'comp_ratio'):.0f} per cent and keeps "
             f"{p('Interactive Brokers', 'margin'):.0f}. <bookmark mark='e'/> The foreign firms differ. Nomura and Deutsche Bank "
             "sit low on both. CITIC Securities paid its staff about a quarter of its revenue and kept "
             "nearly half, in a year when, its report says, daily trading in China's shares and funds rose by about "
             f"{10 * round(g['CITIC Securities']['volume'] / 10):.0f} per cent: one year only, so read it as a good year, not a typical one.",
             base=[pa, xl, hd, key, src], steps=[groups[k] for k in order if k in groups])

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c.get("usd")], key=lambda c: -c["usd"])[:10]
        items = [(f"{c['name']}" + ("" if c["fy"] == 2025 else f" (FY{c['fy']})"), c["usd"], GROUP_COL[c["group"]],
                  bn(c["usd"], 1)) for c in C]
        rows = hbars(items, max_value=75, x0=0.6, top=2.3, row=0.48, length=5.6, size=15, bar_h=0.32)
        hd = tx("Revenue, latest fiscal year, in dollars", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Forms 10-K and 20-F via SEC company facts; CITIC Securities' 2025 results (HKEX); revenue net of interest expense; "
                     "euros, yen and yuan at 2025's average rates (Federal Reserve)", size=12)
        f = [c["name"] for c in C[2:5]]
        assert f == ["Deutsche Bank", "Nomura", "CITIC Securities"], f
        ct = next(c for c in C if c["name"] == "CITIC Securities")
        rest = max(c["usd"] for c in C[5:]) / C[0]["usd"]
        assert rest < 1 / 6 and ct["growth"] > 0.25   # 'less than a sixth', 'more than a quarter'
        beat(self,
             f"<bookmark mark='a'/> By size, two firms stand apart: Morgan Stanley, {C[0]['usd']:.0f} billion dollars "
             f"including its wealth business, and Goldman Sachs, {C[1]['usd']:.0f}. <bookmark mark='b'/> Then the three from "
             "abroad, in dollars: Deutsche Bank, counting the whole bank, Nomura, and CITIC Securities, whose revenue grew by "
             f"more than a quarter in 2025. <bookmark mark='c'/> Everyone else here is less than a sixth of Morgan Stanley's "
             "size, and specialises: smaller deals, advice only, or trading by machine.",
             base=[rows.axis, hd, src], steps=[rows[:2], rows[2:5], rows[5:]])

    def big(self):
        names = ["Goldman Sachs", "Morgan Stanley", "JPMorgan", "Bank of America", "Citigroup"]
        row = VGroup(*[VGroup(draw.bank_building(1.3, color=(GROUP_COL["bulge"] if i < 2 else ADV), sign=""), tx(n, 14, GREY_A))
                       .arrange(DOWN, buff=0.12) for i, n in enumerate(names)]).arrange(RIGHT, buff=0.45).move_to([0, 0.5, 0])
        note = tx("deals and markets also sit inside the largest commercial banks", 18, STOCK, bold=True).move_to([0, -1.6, 0])
        tag = estimate_tag("our reading; their segment figures are in their Forms 10-K", size=12)
        beat(self,
             "<bookmark mark='a'/> The two old investment banks are not alone at the top. JPMorgan, Bank of America and "
             "Citigroup each run investment banks and trading floors inside their commercial banks, funded by their deposits. "
             "<bookmark mark='b'/> So the work that needs a large balance sheet, underwriting and making markets in size, sits "
             "with a handful of very large firms; the boutiques and the machines take the slices that need none.",
             base=[tag], steps=[row, note])
