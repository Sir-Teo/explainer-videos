from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403

OFFSET = {"JPMorgan Chase": UP, "Bank of America": UP, "HSBC": DOWN, "Citigroup": DOWN, "Wells Fargo": UP, "UBS": DOWN,
          "U.S. Bancorp": DOWN, "Capital One": UP, "PNC": UP, "Truist": DOWN, "Citizens": DOWN, "Huntington": UP, "Fifth Third": UP,
          "M&T": UP, "Ally": DOWN, "KeyCorp": DOWN, "Regions": UP}
SIDE = {"Huntington": DOWN, "Fifth Third": RIGHT, "M&T": LEFT, "KeyCorp": LEFT, "Citizens": RIGHT, "Capital One": RIGHT}


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the banks, and which of them earn the most on what they own?",
             "Chapter nine. The landscape, as of November 2026: America's largest banks, and two foreign giants for comparison.",
             lit=("moat", "change"))
        self.kinds()
        self.scatter()
        self.profits()
        self.tail()

    def kinds(self):
        cards_ = []
        text = {"universal": "deposits, cards, mortgages and an investment bank", "regional": "deposits and loans to a region's firms and families",
                "cards": "credit cards, car loans and online deposits", "foreign": "global banks reporting in dollars"}
        for g in ("universal", "regional", "cards", "foreign"):
            b = draw.bank_building(1.5, color=GROUP_COL[g], sign="")
            t = VGroup(tx(GROUP_NAME[g], 18, GROUP_COL[g], bold=True), tx(text[g], 13, GREY_A)).arrange(DOWN, buff=0.1)
            cards_.append(VGroup(b, t).arrange(DOWN, buff=0.25))
        row = VGroup(*cards_).arrange(RIGHT, buff=0.55).move_to([0, -0.1, 0])
        for c in row:
            if c.width > 3.2:
                c.scale_to_fit_width(3.2)
        tag = estimate_tag("this series' grouping", size=12)
        beat(self,
             "Four kinds of bank. <bookmark mark='a'/> The four largest American banks do everything: deposits, cards, "
             "mortgages, and an investment bank, the subject of the next film. <bookmark mark='b'/> Regional banks take deposits "
             "and lend to the companies and families of their part of the country. <bookmark mark='c'/> Card and online lenders "
             "live on credit cards, car loans and deposits gathered on the internet. <bookmark mark='d'/> And for comparison, two "
             "foreign giants that report in dollars: HSBC and UBS.",
             base=[tag], steps=list(row))

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([lx(100), lx(6000)], [0.3, 1.5], x_length=10.0, y_length=4.9,
                           xticks=[lx(100), lx(300), lx(1000), lx(3000)], yticks=[0.4, 0.6, 0.8, 1.0, 1.2, 1.4],
                           xfmt=lambda v: f"${10 ** v / 1000:g}tn" if 10 ** v >= 1000 else f"${10 ** v:.0f}bn", yfmt=lambda v: f"{v:.1f}%",
                           ylabel="profit per dollar of assets, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("total assets at the end of 2025 (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.004 * np.sqrt(c["assets"])
            d = Dot(pa.ax.c2p(lx(c["assets"]), 100 * c["roa"]), radius=min(r, 0.32), color=col, fill_opacity=0.85)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, SIDE.get(c["name"], OFFSET.get(c["name"], UP)), buff=0.05)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["universal", "regional", "cards", "foreign"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Banks: size against what each earns on its assets", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K and 20-F via SEC company facts (net income over total assets, each year, median of 2021-2025)", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["roa"]  # noqa: E731
        beat(self,
             "Here they are by size and by what they earn on each dollar they own. <bookmark mark='a'/> JPMorgan, the largest, "
             f"is also among the most profitable, at {pc('JPMorgan Chase'):.2f} per cent; Bank of America "
             f"{pc('Bank of America'):.2f}, Wells Fargo {pc('Wells Fargo'):.2f}, and Citigroup only "
             f"{pc('Citigroup'):.2f}. <bookmark mark='b'/> The regional banks cluster around one per cent, with "
             f"Regions at {pc('Regions'):.2f} and M&T at {pc('M&T'):.2f}. <bookmark mark='c'/> The card lenders: Capital One "
             f"{pc('Capital One'):.2f}, Ally {pc('Ally'):.2f}. <bookmark mark='d'/> And HSBC and UBS, each with trillions of "
             "dollars of assets, earn less on each dollar than the best American banks.",
             base=[pa, xl, hd, key, src], steps=[groups[k] for k in order if k in groups])

    def profits(self):
        C = sorted(R["landscape"]["companies"], key=lambda c: -(c["profit"] or 0))[:10]
        items = [(c["name"], c["profit"], GROUP_COL[c["group"]], bn(c["profit"], 1)) for c in C]
        rows = hbars(items, max_value=60, x0=0.2, top=2.3, row=0.48, length=5.6, size=15, bar_h=0.32)
        hd = tx("Net income, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Forms 10-K and 20-F via SEC company facts", size=12)
        j, b = C[0], C[1]
        beat(self,
             f"<bookmark mark='a'/> In dollars, {j['name']} earned {j['profit']:.0f} billion last year, nearly twice the "
             f"next, {b['name']}, at {b['profit']:.0f}. <bookmark mark='b'/> The rest of the top "
             "ten earn between a few billion and twenty-odd. In this series' reading, a bank with the cheapest deposits, the "
             "most customers and the lowest cost per customer pulls further ahead each year.",
             base=[rows.axis, hd, src], steps=[rows[:2], rows[2:]])

    def tail(self):
        S = R["sheet"]
        big = draw.bank_building(2.4, color=GROUP_COL["universal"], sign="").move_to([-3.6, -0.2, 0])
        small = VGroup(*[draw.bank_building(0.5, color=GREY_B, sign="") for _ in range(40)]).arrange_in_grid(rows=4, cols=10, buff=0.12).move_to([2.6, -0.2, 0])
        a = tx("a few giants", 18, GROUP_COL["universal"], bold=True).next_to(big, DOWN, buff=0.3)
        b = tx(f"and {S['inst_last']:,.0f} insured institutions in all", 18, GREY_A, bold=True).next_to(small, DOWN, buff=0.3)
        src = source("FDIC Quarterly Banking Profile via FRED (number of institutions reporting)", size=12)
        beat(self,
             "<bookmark mark='a'/> Behind a handful of giants <bookmark mark='b'/> stand thousands of small banks: "
             f"{S['inst_last']:,.0f} insured institutions in all. In this series' reading, the small ones survive where "
             "knowing the borrower in person is still worth something: a town, a county, a trade.",
             base=[src], steps=[VGroup(big, a), VGroup(small, b)])
