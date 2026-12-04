from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry43.common import *  # noqa: F403

OFFSET = {"ICBC": UP, "Agricultural Bank": DOWN, "China Construction Bank": UP, "Bank of China": DOWN, "JPMorgan Chase": UP,
          "Bank of America": UP, "BNP Paribas": DOWN, "HSBC": UP, "MUFG": DOWN, "Citigroup": DOWN, "Santander": UP,
          "Wells Fargo": UP, "Barclays": DOWN, "SMFG": DOWN, "Mizuho": UP, "UBS": DOWN, "ING": UP, "State Bank of India": DOWN,
          "HDFC Bank": UP, "KB Financial": UP, "Shinhan": DOWN, "Woori": DOWN, "ICICI Bank": UP}
SIDE = {"Agricultural Bank": RIGHT, "Bank of China": LEFT, "SMFG": LEFT, "Mizuho": RIGHT, "Barclays": RIGHT, "UBS": LEFT,
        "KB Financial": LEFT, "Shinhan": RIGHT}
ORDER = ("america", "china", "europe", "japan", "korea", "india")


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 13, "The landscape, December 2026", "Who are the world's biggest banks, and which earn the most on what they own?",
             "Chapter thirteen. The landscape, as of December 2026: the largest banks of five regions. America; China; Europe; "
             "Japan and Korea; and India.", lit=("moat", "change"))
        self.method()
        self.sizes()
        self.scatter()
        self.meaning()
        self.profits()
        self.tail()
        board_beat(self, PART)

    def method(self):
        L = R["landscape"]
        fx = L["fx"]
        c = stat_cards([(f"{fx['CNY']:.2f} yuan", "to the dollar, 31 Dec 2025", RCOL["china"]),
                        (f"${fx['EUR']:.2f}", "to the euro, 31 Dec 2025", RCOL["europe"]),
                        (f"{fx['JPY']:.0f} yen", "to the dollar, 31 Mar 2026", RCOL["japan"]),
                        (f"{fx['KRW']:,.0f} won", "to the dollar, 31 Dec 2025", RCOL["korea"]),
                        (f"{fx['INR']:.2f} rupees", "to the dollar, 31 Mar 2026", RCOL["india"])], y=0.7, size=28, span=12.8)
        note = tx("assets at the rate on the balance-sheet day; profits at the year's average; return on assets in each "
                  "bank's own currency", 15, GREY_A).move_to([0, -1.6, 0])
        if note.width > 12.6:
            note.scale_to_fit_width(12.6)
        src = source("Federal Reserve H.10 exchange rates via FRED; banks' annual reports and Forms 10-K and 20-F", size=12)
        beat(self,
             "Comparing banks across the world takes two adjustments. Each reports in its own currency, and the Japanese and "
             "Indian banks close their year in March. <bookmark mark='a'/> So every figure here is converted at the Federal "
             "Reserve's published exchange rates: <bookmark mark='b'/> a bank's assets at the rate on the day its balance sheet "
             "was drawn up, <bookmark mark='c'/> its profit at the average rate over its year. <bookmark mark='d'/> And the "
             "measure that matters most, return on assets, is worked out in each bank's own currency, <bookmark mark='e'/> so "
             "no swing in the exchange rate can flatter or punish it.",
             base=[head("Five currencies, one yardstick"), note, src], steps=list(c))

    def sizes(self):
        C = R["landscape"]["companies"][:15]
        items = [(c["name"], c["assets"] / 1e3, RCOL[c["region"]], f"${c['assets'] / 1e3:.1f}tn") for c in C]
        rows = hbars(items, max_value=8.0, x0=-1.4, top=2.6, row=0.37, length=6.6, size=14, bar_h=0.26)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=RCOL[g]), tx(RNAME[g], 13, RCOL[g])).arrange(RIGHT, buff=0.06)
                       for g in ORDER]).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.75)
        hd = tx("The fifteen largest banks by total assets, in US dollars", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("annual reports and Forms 10-K and 20-F for 2025 (years to March 2026 for Japan); H.10 rates", size=12)
        icbc, jpm = C[0], next(c for c in C if c["name"] == "JPMorgan Chase")
        beat(self,
             "<bookmark mark='a'/> The four largest banks in the world are Chinese, and all four are owned by the state. ICBC "
             f"holds about {icbc['assets'] / 1e3:.1f} trillion dollars of loans, bonds and cash: "
             f"{icbc['assets'] / jpm['assets']:.1f} times as much as JPMorgan. <bookmark mark='b'/> Then come the American and "
             "European giants, JPMorgan, Bank of America, BNP Paribas, HSBC and Citigroup, and Japan's largest, MUFG. "
             "<bookmark mark='c'/> Below them, Santander, Wells Fargo, Barclays and Japan's other two megabanks. Size follows the "
             "size of the economy a bank serves, and how much of that economy's credit runs through banks, as the last "
             "chapter showed.",
             base=[hd, rows.axis, key, src], steps=[rows[:4], rows[4:10], rows[10:]])

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([lx(250), lx(9000)], [0.2, 2.0], x_length=10.0, y_length=4.7,
                           xticks=[lx(300), lx(1000), lx(3000), lx(8000)], yticks=[0.4, 0.8, 1.2, 1.6, 2.0],
                           xfmt=lambda v: f"${10 ** v / 1000:g}tn" if 10 ** v >= 1000 else f"${10 ** v:.0f}bn", yfmt=lambda v: f"{v:.1f}%",
                           ylabel="profit over total assets, latest year", size=13).move_to([-0.3, -0.45, 0])
        xl = tx("total assets in US dollars (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = RCOL[c["region"]]
            r = 0.05 + 0.0035 * np.sqrt(c["assets"])
            d = Dot(pa.ax.c2p(lx(c["assets"]), 100 * c["roa"]), radius=min(r, 0.34), color=col, fill_opacity=0.85)
            lab = tx(c["name"], 11, col, bold=True).next_to(d, SIDE.get(c["name"], OFFSET.get(c["name"], UP)), buff=0.05)
            groups.setdefault(c["region"], VGroup()).add(VGroup(d, lab))
        key = VGroup(*[VGroup(Dot(radius=0.07, color=RCOL[g]), tx(RNAME[g], 12, RCOL[g])).arrange(RIGHT, buff=0.06)
                       for g in ORDER if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Size against what each bank earns on what it owns", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("annual reports and Forms 10-K and 20-F (profit attributable to shareholders over year-end total assets, "
                     "each in its own currency)", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["roa"]  # noqa: E731
        beat(self,
             "Now what they earn. Return on assets is a year's profit divided by everything the bank holds. "
             f"<bookmark mark='a'/> JPMorgan made about {pc('JPMorgan Chase'):.1f} dollars for every hundred it held; Citigroup "
             f"barely half a dollar. <bookmark mark='b'/> The Chinese giants made about {pc('ICBC'):.1f}: huge, and thin. "
             "<bookmark mark='c'/> Europe's banks spread from under half a dollar to nearly eighty cents. "
             f"<bookmark mark='d'/> Japan's three megabanks sit at the bottom, near {pc('MUFG'):.1f}. "
             "<bookmark mark='e'/> Korea's three, at around half a trillion dollars each, earn about what China's do. "
             f"<bookmark mark='f'/> And India's banks, smaller than the giants, earn the most: ICICI Bank about {pc('ICICI Bank'):.1f}.",
             base=[pa, xl, hd, key, src], steps=[groups[k] for k in ORDER if k in groups])

    def meaning(self):
        G = R["landscape"]["regions"]
        S = R["sheet"]
        lev = S["assets"] / S["equity"]
        items = [(RNAME[k], 100 * G[k]["roa"], RCOL[k], f"${100 * G[k]['roa']:.2f}") for k in sorted(G, key=lambda k: -G[k]["roa"])]
        bars = vbars(items, base_y=-2.3, height=3.6, width=1.1, gap=0.55, x0=-5.6, max_value=1.6)
        hd = head("Profit a year on each $100 a region's largest banks hold")
        note = VGroup(tx("owners put in about a tenth,", 17, EQUITY, bold=True),
                      tx(f"so their return is roughly {lev:.0f} times this", 17, EQUITY, bold=True)).arrange(DOWN, aligned_edge=LEFT,
                                                                                                         buff=0.1).move_to([4.6, 1.2, 0])
        src = source("annual reports and Forms 10-K and 20-F; H.10 rates; this film's calculation (profits over assets, all "
                     "the region's banks in this chapter)", size=12)
        beat(self,
             "What does a return of one per cent mean? <bookmark mark='a'/> Add up each region's banks, and for every hundred "
             "dollars they hold, India's largest banks made about "
             f"{100 * G['india']['roa']:.2f} dollars last year, and Japan's about {100 * G['japan']['roa']:.2f}. It sounds tiny, "
             "and it is: a bank lives on "
             "pennies per dollar. <bookmark mark='b'/> But its owners put in only about a tenth of the money, so each dollar of "
             f"their capital earns roughly {lev:.0f} times as much. One dollar on a hundred becomes ten per cent for the owners. "
             "Wide spreads, cheap deposits and rich fees push a region up the chart. Low rates, thin margins and old bad loans "
             "pull it down.",
             base=[hd, src], steps=[bars, note])

    def profits(self):
        C = sorted(R["landscape"]["companies"], key=lambda c: -c["profit"])[:10]
        G = R["landscape"]["regions"]
        items = [(c["name"], c["profit"], RCOL[c["region"]], bn(c["profit"], 1)) for c in C]
        rows = hbars(items, max_value=60, x0=0.2, top=2.3, row=0.48, length=5.6, size=15, bar_h=0.32)
        hd = tx("Profit for the year in US dollars, latest year", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("annual reports and Forms 10-K and 20-F; profits at the H.10 average rate for each bank's year", size=12)
        j = C[0]
        icbc = next(c for c in C if c["name"] == "ICBC")
        beat(self,
             f"<bookmark mark='a'/> In dollars, {j['name']} earned about {j['profit']:.0f} billion last year, a little more than "
             f"ICBC's {icbc['profit']:.0f} billion, on {100 * j['assets'] / icbc['assets']:.0f} per cent of ICBC's assets. "
             "<bookmark mark='b'/> Behind them come the other three Chinese giants, Bank of America, HSBC and Wells Fargo. "
             f"Together China's big four made about {G['china']['profit']:.0f} billion dollars, America's four largest about "
             f"{G['america']['profit']:.0f}: less profit for their size, but far more size.",
             base=[rows.axis, hd, src], steps=[rows[:2], rows[2:]])

    def tail(self):
        S = R["sheet"]
        big = draw.bank_building(2.4, color=RCOL["america"], sign="").move_to([-3.6, -0.2, 0])
        small = VGroup(*[draw.bank_building(0.5, color=GREY_B, sign="") for _ in range(40)]).arrange_in_grid(rows=4, cols=10, buff=0.12).move_to([2.6, -0.2, 0])
        a = tx("a few giants", 18, RCOL["america"], bold=True).next_to(big, DOWN, buff=0.3)
        b = tx(f"and {S['inst_last']:,.0f} insured institutions in all", 18, GREY_A, bold=True).next_to(small, DOWN, buff=0.3)
        src = source("FDIC Quarterly Banking Profile via FRED (number of institutions reporting)", size=12)
        beat(self,
             "<bookmark mark='a'/> America has one more peculiarity. Behind its handful of giants <bookmark mark='b'/> stand "
             f"thousands of small banks: {S['inst_last']:,.0f} insured institutions in all. "
             "The small ones survive where knowing the borrower in person is still worth something: a town, a county, a trade.",
             base=[src], steps=[VGroup(big, a), VGroup(small, b)])
