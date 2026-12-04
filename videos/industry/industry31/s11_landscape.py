from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry31.common import *  # noqa: F403

OFFSET = {"Amazon": UP, "Walmart": DOWN, "Costco": UP, "Kroger": DOWN, "Target": UP, "Albertsons": DOWN, "Dollar General": UP,
          "BJ's": DOWN, "Dollar Tree": UP, "Casey's": UP, "Sprouts": RIGHT, "PriceSmart": UP, "Ingles": RIGHT, "Weis": LEFT,
          "Five Below": UP, "Grocery Outlet": DOWN, "Ollie's": UP, "Village": DOWN, "Natural Grocers": DOWN,
          "Ahold Delhaize": RIGHT, "Aeon": DOWN, "Sun Art": UP, "DMart": LEFT}
WORLD = ("Europe", "Japan", "China", "India")


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who sells the groceries, in America and beyond, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: mass merchants, clubs, supermarkets, dollar stores, "
             "convenience chains and the online giant, in America and in four of the world's other big markets, by size "
             "and by what they keep.", lit=("moat", "change"))
        self.scatter()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]
        L = R["landscape"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([0.0, 3.0], [0, 0.10], x_length=10.0, y_length=4.9, xticks=[lx(1), lx(3), lx(10), lx(30), lx(100), lx(300), lx(1000)],
                           yticks=[0, 0.02, 0.04, 0.06, 0.08, 0.10], xfmt=lambda v: f"${10 ** v:.0f}bn",
                           yfmt=lambda v: f"{100 * v:.0f}%", ylabel="net income per dollar of revenue, median of the last five years",
                           size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest year, $ at the Fed's 2025 average rates (log scale); rings: latest year only, from the "
                "company's own report", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        if xl.width > 12:
            xl.scale_to_fit_width(12)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.02 * np.sqrt(c["rev"] / 10)
            d = Dot(pa.ax.c2p(lx(c["rev"]), max(c["margin"], 0)), radius=r, color=col, fill_opacity=0.85)
            name = c["name"]
            if c["report"]:
                d.set_fill(col, opacity=0.2).set_stroke(col, width=2.5, opacity=1)
            if c["margin"] < 0:
                name = f"{name} ({100 * c['margin']:.1f}%)".replace("-", "−")
            lab = tx(name, 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            g = "world" if c["region"] in WORLD else c["group"]
            groups.setdefault(g, VGroup()).add(VGroup(d, lab))
        order = ["mass", "club", "grocer", "dollar", "convenience", "online"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Grocery and mass retail: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K via SEC company facts; Ahold Delhaize's, Aeon's, Sun Art's and DMart's own results for 2025 or "
                     "the year to February or March 2026", size=12)
        g = {c["name"]: c for c in C}
        bj = 100 * g["BJ's"]["margin"]
        s0, s1 = L["sunart"]
        beat(self,
             "The whole industry in one picture, every company's revenue in dollars, the few that report in other "
             "currencies turned into dollars at 2025's average exchange rates. Up the side is net profit per dollar of "
             "revenue, what is left after every cost, interest and tax included. Filled dots are a five-year median; "
             "rings are a single year, from companies that report outside America's filing system. And notice the "
             "vertical scale: it stops at ten per cent, where the telecoms chart in Part 30 ran to thirty. "
             f"<bookmark mark='a'/> Walmart kept a median {100 * g['Walmart']['margin']:.1f} cents per dollar over five "
             f"years, Target {100 * g['Target']['margin']:.1f}. <bookmark mark='b'/> Costco {100 * g['Costco']['margin']:.1f}, "
             f"BJ's {bj:.1f}. <bookmark mark='c'/> The supermarkets, one to four cents: "
             f"Kroger {100 * g['Kroger']['margin']:.1f}, Albertsons {100 * g['Albertsons']['margin']:.1f}, Sprouts "
             f"{100 * g['Sprouts']['margin']:.1f}. <bookmark mark='d'/> The discounters a little more, up to nine for "
             f"Ollie's. <bookmark mark='e'/> And Amazon, the largest by revenue, {100 * g['Amazon']['margin']:.1f}; Part 32 "
             "looks at where that profit comes from. <bookmark mark='f'/> Beyond America the band is the same. Ahold "
             "Delhaize, a Dutch group that makes more than half of its sales in America through Food Lion, Stop and Shop "
             f"and three other chains, kept {100 * g['Ahold Delhaize']['margin']:.1f} cents in 2025. Japan's Aeon, a retailer "
             "whose financial-services arm holds about half of its assets, kept less than one "
             f"cent. India's DMart, run by Avenue Supermarts, about {100 * g['DMart']['margin']:.0f}. And China's Sun Art, with "
             f"{get('sunart31.hyper'):.0f} hypermarkets, lost a little: its sales have fallen by more than a quarter in four "
             "years.",
             base=[pa, xl, hd, key, src],
             steps=[groups["mass"], groups["club"], groups["grocer"], VGroup(groups["dollar"], groups["convenience"]), groups["online"],
                    groups["world"]])

    def map(self):
        cols = [("United States", MASS, ["Walmart", "Costco", "Kroger", "Albertsons", "Target", "Publix", "H-E-B", "Aldi US"]),
                ("Discount and dollar", DOLLAR, ["Dollar General", "Dollar Tree", "Aldi", "Lidl", "Five Below", "Ollie's"]),
                ("Europe", GROCER, ["Schwarz (Lidl, Kaufland)", "Aldi", "Tesco", "Carrefour", "Ahold Delhaize", "Edeka", "Rewe"]),
                ("Asia", ONLINE, ["Seven & i", "Aeon", "Sun Art", "CR Vanguard", "Reliance Retail", "DMart", "Coupang"]),
                ("Clubs", CLUB, ["Costco", "Sam's Club", "BJ's", "PriceSmart"]),
                ("Online", ONLINE, ["Amazon", "Instacart", "Ocado", "Walmart.com"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Publix, H-E-B, Aldi, Lidl, Schwarz, Tesco, Carrefour, "
                  "Edeka, Rewe, Seven & i, CR Vanguard, Reliance Retail, Coupang, Instacart and Ocado", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Who sells the groceries, then, market by market. <bookmark mark='a'/> In America, the national chains, and "
             "regional ones such as Publix and H-E-B. <bookmark mark='b'/> The discounters, among them the two German "
             "chains, Aldi and Lidl. <bookmark mark='c'/> In Europe, Britain's Tesco, France's Carrefour, Germany's Edeka "
             "and Rewe, and Lidl's owner, the Schwarz group. <bookmark mark='d'/> In Asia, Japan's Seven and i and Aeon, "
             "China's Sun Art and CR Vanguard, India's Reliance Retail and DMart, and Coupang, the Korean online "
             "retailer. <bookmark mark='e'/> The warehouse clubs. <bookmark mark='f'/> And the online grocers and "
             "delivery platforms, which Part 32 takes up.",
             base=[head("The map of the business"), note], steps=list(gr))
