from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry34.common import *  # noqa: F403

OFFSET = {"Starbucks": UP, "McDonald's": UP, "DoorDash": DOWN, "Darden": DOWN, "Chipotle": UP, "Yum China": UP, "Restaurant Brands": UP,
          "Yum! Brands": DOWN, "Texas Roadhouse": UP, "Brinker": RIGHT, "Domino's": UP, "Arcos Dorados": UP, "Bloomin' Brands": DOWN,
          "Cheesecake Factory": LEFT, "Cracker Barrel": RIGHT, "Wendy's": UP, "Papa John's": RIGHT, "Dutch Bros": RIGHT,
          "Jack in the Box": UP, "Krispy Kreme": DOWN, "Shake Shack": DOWN, "Cava": UP, "First Watch": DOWN, "Dine Brands": UP,
          "Wingstop": UP, "Sweetgreen": RIGHT, "Portillo's": LEFT, "El Pollo Loco": LEFT, "Luckin Coffee": DOWN}
FLOOR = -0.08


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who runs the restaurants, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: franchisors, chains that run their own restaurants, sit-down "
             "groups, master franchisees and the delivery apps, in America and beyond it, by size and by what they keep.",
             lit=("moat", "change"))
        self.scatter()
        self.profits()
        self.beyond()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([-0.4, 1.7], [FLOOR - 0.01, 0.35], x_length=10.0, y_length=4.9,
                           xticks=[lx(0.5), lx(1), lx(2), lx(5), lx(10), lx(20), lx(50)], yticks=[0, 0.1, 0.2, 0.3],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="net income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest fiscal year (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.02 * np.sqrt(c["rev"] / 2)
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(c["rev"]), y), radius=r, color=col, fill_opacity=0.85)
            name = c["name"] if c["margin"] >= FLOOR else f"{c['name']} ({100 * c['margin']:.0f}%)"
            lab = tx(name, 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["franchisor", "operator", "full", "master", "delivery"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Restaurants: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(-0.4, 0), pa.ax.c2p(1.7, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K and 20-F via SEC company facts", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        MC = "McDonald's"
        beat(self,
             "The whole industry in one picture: each company's size along the bottom, and up the side what it kept of each "
             "dollar of revenue as profit, the middle of its last five years. <bookmark mark='a'/> The franchisors sit on top. "
             f"McDonald's kept about {pc(MC):.0f} cents of each dollar, a level no chain that cooks for its own customers comes "
             "near. <bookmark mark='b'/> The chains that run their own restaurants keep less: Chipotle about "
             f"{pc('Chipotle'):.0f} cents, China's Luckin Coffee a little less, and the young fast-casual chains next to nothing. "
             "<bookmark mark='c'/> The sit-down groups, with their waiters and big dining rooms, a few cents. "
             "<bookmark mark='d'/> The master franchisees, who run other companies' brands in whole countries, a few cents more. "
             "<bookmark mark='e'/> And DoorDash, below the line over five years and only now crossing it. Owning the brand and "
             "the land beats running the kitchen.",
             base=[pa, xl, hd, key, zero, src],
             steps=[groups["franchisor"], groups["operator"], groups["full"], groups["master"], groups["delivery"]])

    def map(self):
        cols = [("Franchisors", FR, ["McDonald's", "Yum! Brands", "Restaurant Brands", "Domino's", "Wingstop", "Wendy's", "Papa John's"]),
                ("Run their own", OP, ["Starbucks", "Chipotle", "Shake Shack", "Cava", "Luckin (China)", "Haidilao (China)", "Zensho (Japan)"]),
                ("Sit-down", FULL, ["Darden", "Texas Roadhouse", "Brinker", "Bloomin' Brands", "Cheesecake Factory"]),
                ("Master franchisees", MASTER, ["Arcos Dorados", "Yum China", "Westlife (India)", "Jubilant FoodWorks (India)", "Jollibee"]),
                ("Delivery", APPS, ["DoorDash", "Uber Eats", "Meituan (China)", "Zomato (India)", "Swiggy (India)"]),
                ("Contract catering", ALL, ["Compass (Britain)", "Sodexo (France)", "Aramark"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Haidilao, Jubilant FoodWorks, Jollibee, Uber Eats, Zomato, Compass "
                  "and Aramark", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Put every name on one page and the business sorts itself into six kinds of company. <bookmark mark='a'/> "
             "Franchisors, who own the brands and often the land. <bookmark mark='b'/> Chains that run their own restaurants, "
             "including China's Luckin coffee and Haidilao hot pot. <bookmark mark='c'/> Sit-down groups. "
             "<bookmark mark='d'/> Master franchisees, who carry an American brand into a country or a continent. "
             "<bookmark mark='e'/> Delivery apps, from DoorDash to China's Meituan and India's Zomato and Swiggy. "
             "<bookmark mark='f'/> And the contract caterers, who run the canteens of offices, schools and hospitals, and are "
             "Europe's largest food-service companies.",
             base=[head("The map of the business"), note], steps=list(gr))

    def profits(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["McDonald's", "Starbucks", "Chipotle", "Yum! Brands", "Darden", "Restaurant Brands", "DoorDash"]
        items = []
        for n in names:
            c = C[n]
            v = c["rev"] * c["margin"]
            items.append((n, v, GROUP_COL[c["group"]], f"{'-' if v < 0 else ''}${abs(v):.1f}bn"))
        rows = hbars(items, max_value=9, x0=-0.4, top=2.2, row=0.62, length=6.2, size=16, bar_h=0.36)
        hd = tx("Revenue times its five-year median margin, $bn: a typical year's profit", 20, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Forms 10-K via SEC company facts; this series' calculation", size=12)
        beat(self,
             "Count it in dollars. <bookmark mark='a'/> On a typical year's margin, McDonald's earns about "
             f"{items[0][1]:.1f} billion dollars, <bookmark mark='b'/> Starbucks, with more revenue, about {items[1][1]:.1f} "
             f"billion, and Chipotle {items[2][1]:.1f}. <bookmark mark='c'/> The franchisors and sit-down groups follow. "
             "One burger brand that mostly collects rent earns more than the whole of the next two chains that cook for "
             "their customers themselves.",
             base=[rows.axis, hd, src], steps=[rows[0], VGroup(rows[1], rows[2]), VGroup(*rows[3:])])

    def beyond(self):
        B = R["beyond"]
        col = {"master": MASTER, "operator": OP, "delivery": APPS, "catering": ALL}
        rows = [["", "home", "what it does", "revenue", "profit per $"]]
        cols = [None]
        for b in B:
            c = col[b["group"]]
            rows.append([b["name"], b["home"], b["what"], f"${b['rev']:.1f}bn", f"{100 * b['margin']:.1f}c"])
            cols.append([c, GREY_A, GREY_A, c, GOOD if b["margin"] > 0 else BAD])
        t = table(rows, col_x=[-6.7, -3.4, -1.25, 3.2, 5.0], top=2.35, row_h=0.56, size=15, colors=cols)
        hd = head("Beyond America: the leaders, latest fiscal year, in dollars", 20)
        src = source("Forms 10-K and 20-F via SEC company facts; Meituan's 2025 results; Zensho's financial highlights; Sodexo's fiscal 2026 "
                     "results; Westlife's and Swiggy's FY26 results; converted at H.10 average rates", size=11)
        by = {b["name"]: b for b in B}
        idx = {b["name"]: i + 1 for i, b in enumerate(B)}
        china = VGroup(*[t[idx[n]] for n in ("Yum China", "Luckin Coffee", "Meituan")])
        india = VGroup(t[idx["Westlife Foodworld"]], t[idx["Swiggy"]])
        mt0, mt1 = R["westlife"]["mt_swing"]
        beat(self,
             "Outside America the same kinds of company appear, beside champions of their own; this table puts each one's latest "
             "year in dollars. <bookmark mark='a'/> In China, KFC and Pizza Hut belong to Yum China. A homegrown coffee chain, "
             "Luckin, has grown to the size of a large American chain. And Meituan, a delivery app with nearly four times "
             f"DoorDash's revenue, swung from a profit of {mt0:.0f} billion yuan in 2024 to a loss in 2025, in what it called "
             "intensified industry competition, paying out discounts to diners and incentives to couriers to keep them. "
             f"<bookmark mark='b'/> In Japan, Zensho runs nearly {round(R['westlife']['zs_stores'], -3) / 1e3:.0f} thousand "
             "restaurants, from Sukiya's beef bowls to Hama-sushi, and keeps a few cents of each dollar. "
             "<bookmark mark='c'/> Europe's biggest food-service companies run canteens under contract; France's Sodexo kept "
             "about a cent. <bookmark mark='d'/> In India, McDonald's runs through local franchisees such as Westlife, and "
             "Swiggy, a delivery app, is still losing money: its restaurant deliveries pay their way, its fast grocery "
             "deliveries do not yet. <bookmark mark='e'/> And Arcos Dorados runs McDonald's across Latin America. The pattern "
             "from America holds everywhere: the brand's owner keeps the most, and those who cook, deliver or serve under "
             "contract keep a few cents, or lose them.",
             base=[t[0], hd, src], steps=[china, t[idx["Zensho"]], t[idx["Sodexo"]], india, t[idx["Arcos Dorados"]]])
