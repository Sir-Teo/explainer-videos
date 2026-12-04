from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry26.common import *  # noqa: F403

OFFSET = {"CBRE": UP, "JLL": UP, "Blackstone": UP, "Welltower": DOWN, "American Tower": UP, "Equinix": UP, "Prologis": UP,
          "Simon": UP, "Public Storage": UP, "Realty Income": DOWN, "BXP": DOWN, "Macerich": RIGHT, "SL Green": RIGHT,
          "Hudson Pacific": LEFT, "Cushman & Wakefield": DOWN, "Ventas": DOWN, "Digital Realty": UP, "AvalonBay": UP,
          "Crown Castle": DOWN, "Alexandria": UP, "Vornado": DOWN, "EastGroup": UP}
UNLABELLED = ("Rexford", "Regency", "Federal Realty", "Kilroy", "Douglas Emmett", "Kimco", "MAA", "Starwood Property", "SBA",
              "Equity Residential", "Extra Space")


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who owns, lends and earns the most?",
             "Chapter nine. The landscape, as of November 2026. America's owners of each kind of building, its managers, "
             "services firms and a lender, by size and by what they keep; then the largest owners and builders in China, "
             "Hong Kong, Japan, India and Europe, and a lesson in how differently they count.", lit=("moat", "change"))
        self.scatter()
        self.world()
        self.revalue()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]
        def lx(v):
            return np.log10(v) + 0.3
        pa = viz.plot_axes([0.0, 2.0], [-0.25, 0.5], x_length=10.0, y_length=4.9, xticks=[lx(1), lx(3), lx(10), lx(30)],
                           yticks=[-0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5], xfmt=lambda v: f"${10 ** (v - 0.3):.0f}bn",
                           yfmt=lambda v: f"{100 * v:.0f}%", ylabel="net income per dollar of revenue, median of the last five years",
                           size=13).move_to([-0.3, -0.5, 0])
        zero = DashedLine(pa.ax.c2p(0, 0), pa.ax.c2p(2.0, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        xl = tx("revenue, 2025 (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        order = ["industrial", "storage", "retail", "homes", "towers", "data", "health", "office", "manager", "services", "lender"]
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.03 * np.sqrt(c["rev"] / 10)
            if c["name"] in UNLABELLED:
                groups.setdefault(c["group"], VGroup()).add(Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=r, color=col,
                                                                fill_opacity=0.55))
                continue
            d = Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=r, color=col, fill_opacity=0.85)
            lab = tx(c["name"], 11, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order]).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.95)
        if key.width > 13.2:
            key.scale_to_fit_width(13.2)
        hd = tx("Property in America: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K via SEC company facts", size=12)
        un = tx("Unlabelled: " + ", ".join(UNLABELLED), 11, GREY_B).to_edge(DOWN, buff=0.08)
        if un.width > 13:
            un.scale_to_fit_width(13)
        g = {c["name"]: c for c in C}
        steps = [VGroup(groups["industrial"], groups["storage"]), VGroup(groups["retail"], groups["homes"]),
                 VGroup(groups["towers"], groups["data"], groups["health"]), groups["office"],
                 VGroup(groups["manager"], groups["services"], groups["lender"])]
        beat(self,
             "Here is America's side of the industry in one picture: each company's revenue against what it kept of each "
             "dollar over five years. <bookmark mark='a'/> The warehouse and storage landlords sit at the top, keeping almost "
             "half of every dollar: their buildings are cheap to run, and their tenants pay many of the costs. "
             "<bookmark mark='b'/> Shops and flats lower, mostly in the twenties and thirties, Simon higher with gains on "
             "what it sold. <bookmark mark='c'/> Towers about twenty; data centres and senior housing lower, because they "
             "run businesses inside their buildings. <bookmark mark='d'/> The offices spread from about twenty cents down "
             f"to well below zero: Hudson Pacific lost {abs(100 * g['Hudson Pacific']['margin']):.0f} cents of each dollar. "
             "<bookmark mark='e'/> And at the right, the biggest by revenue and the thinnest: CBRE and JLL keep about three "
             "cents, because most of what they bill is the cost of people working in other owners' buildings. Blackstone, "
             "which earns fees for managing other people's money, keeps about a fifth.",
             base=[pa, zero, xl, hd, key, src, un], steps=steps)

    def world(self):
        W = R["landscape"]["world"]

        def c(v):
            return f"{100 * v:.0f}¢"
        rows = [["Owner", "Home", "Mostly", "Revenue", "Kept", "Core"]]
        for w in W:
            core = c(w["core"]) if w["core"] is not None else ("at cost" if w["name"] == "Mitsui Fudosan" else "–")
            rows.append([w["name"], w["home"], w["what"], f"${w['rev']:.1f}bn" if w["rev"] >= 1 else f"${w['rev']:.2f}bn",
                         c(w["margin"]), core])
        t = table(rows, [-6.6, -3.3, -1.2, 2.65, 4.2, 5.45], top=2.0, row_h=0.66, size=17)
        if t.width > 13.2:
            t.scale_to_fit_width(13.2)
        hd = tx("Beyond America: the largest owners and builders, latest full year", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        foot = tx("Kept: profit per dollar of revenue, as reported.  Core: the company's own profit figure without "
                  "revaluations of its buildings.  Latest year: 2025, or to March 2026 (Mitsui Fudosan, DLF) or June 2026 "
                  "(Sun Hung Kai).  Dollars at 2025 average rates.", 12, GREY_B).move_to([0, -2.45, 0])
        if foot.width > 13:
            foot.scale_to_fit_width(13)
        src = source("Annual results of China Resources Land and Sun Hung Kai Properties (HKEX), Mitsui Fudosan, DLF, "
                     "Vonovia and SEGRO; Federal Reserve H.10 via FRED", size=12)
        by = {w["name"]: i + 1 for i, w in enumerate(W)}
        steps = [[t[0], t[by["China Resources Land"]], t[by["Sun Hung Kai Properties"]]], t[by["Mitsui Fudosan"]],
                 t[by["DLF"]], [t[by["Vonovia"]], t[by["SEGRO"]]]]
        beat(self,
             "Now the rest of the world, from each company's own annual report. <bookmark mark='a'/> The largest are in "
             "China and Hong Kong, and most of their revenue comes from building homes to sell; letting is the smaller, "
             "steadier part. China Resources Land took in almost forty billion dollars, about as much as CBRE, and runs "
             "ninety-eight shopping malls besides. Sun Hung Kai Properties, which builds flats and lets offices and malls in "
             "Hong Kong, kept more than a fifth of each dollar. <bookmark mark='b'/> In Japan, Mitsui Fudosan owns offices, "
             "malls and warehouses, and about a third of its revenue is rent. <bookmark mark='c'/> In India, DLF builds homes to sell. Its offices and shops sit in a company it owns "
             "two thirds of, with Singapore's sovereign wealth fund holding the rest, so its revenue leaves out their rent "
             "but its profit includes its share of theirs, which is why its margin looks so high. <bookmark mark='d'/> And "
             "in Europe, Vonovia lets more than half a million flats, and SEGRO lets warehouses in Britain and across the "
             "continent. On paper the two Europeans keep more than half of each euro or pound. They do not, quite, and the "
             "reason is worth a minute.",
             base=[hd, foot, src], steps=steps)

    def revalue(self):
        V = R["landscape"]["vonovia"]
        ch = line_chart({"revaluation of its buildings": (V["fv"], BAD), "profit for the year": (V["profit"], VALUE),
                         "rental business's earnings": (V["rental"], INCOME)},
                        x=(2021, 2025), y=(-12, 8), xticks=[2021, 2022, 2023, 2024, 2025], yticks=[-12, -8, -4, 0, 4, 8],
                        yfmt=lambda v: ("-" if v < 0 else "") + f"€{abs(v):.0f}bn", ylabel="Vonovia, billions of euros a year",
                        width=8.2, height=4.4, center=(-1.6, -0.45),
                        nudge={"profit for the year": 0.15, "revaluation of its buildings": -0.15})
        zero = DashedLine(ch.ax.c2p(2021, 0), ch.ax.c2p(2025, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        m = marker(ch.ax, 2023, V["profit"][2023], f"2023: a loss of €{abs(V['profit'][2023]):.1f}bn", VALUE, side=RIGHT)
        hd = tx("Vonovia: steady rents, swinging profits", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Vonovia SE, Annual Report 2025, key figures 2021-2025 (rental business: adjusted EBITDA of the Rental "
                     "segment)", size=12)
        beat(self,
             "Vonovia, SEGRO, Sun Hung Kai and China Resources Land value the buildings they let at least once a year, and "
             "the change in value runs through profit. American landlords carry buildings at what they cost, less depreciation, and so does Mitsui Fudosan. "
             "Watch what revaluing does to Vonovia. <bookmark mark='a'/> The earnings of its rental business, the rent less "
             "the cost of running the flats, rose gently, to about two and a half billion euros a year. "
             "<bookmark mark='b'/> But the valuers' figures swung: in 2021 its buildings were marked up by more than seven "
             "billion euros, and in 2023, as interest rates rose, marked down by more than ten. <bookmark mark='c'/> So its "
             "profit went from a loss of almost seven billion euros in 2023 to a profit of more than four billion in 2025, on "
             "much the same rents. That is why the table's last column takes each company's own profit without the "
             "revaluations: on that measure Vonovia kept about twenty-three cents of each euro, not fifty-five. For these "
             "owners, a building's price moving while the building stands still is printed in the profit itself.",
             base=[ch.frame, zero, hd, src],
             steps=[[ch.lines["rental business's earnings"], ch.labels["rental business's earnings"]],
                    [ch.lines["revaluation of its buildings"], ch.labels["revaluation of its buildings"]],
                    [ch.lines["profit for the year"], ch.labels["profit for the year"], m]])

    def map(self):
        cols = [("Warehouses", GROUP_COL["industrial"], ["Prologis", "Rexford", "EastGroup", "Goodman", "GLP", "Segro"]),
                ("Offices", GROUP_COL["office"], ["BXP", "Vornado", "SL Green", "Mitsui Fudosan", "Mitsubishi Estate", "Brookfield"]),
                ("Shops", GROUP_COL["retail"], ["Simon", "Realty Income", "Kimco", "Unibail-Rodamco-Westfield", "Link REIT", "Scentre"]),
                ("Towers and data", GROUP_COL["data"], ["American Tower", "Crown Castle", "Equinix", "Digital Realty", "Cellnex"]),
                ("Homes, storage, care", GROUP_COL["homes"], ["AvalonBay", "Equity Residential", "Public Storage", "Welltower",
                                                              "Vonovia", "Sun Hung Kai"]),
                ("Money and services", GROUP_COL["manager"], ["Blackstone", "Brookfield", "Starwood", "CBRE", "JLL",
                                                              "Cushman & Wakefield"])]
        g = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            g.add(box)
        note = tx("Names only where this film has not measured them: Goodman, GLP, Mitsubishi Estate, Brookfield, "
                  "Unibail-Rodamco-Westfield, Link REIT, Scentre and Cellnex", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Last, where the big names sit, by kind of building. <bookmark mark='a'/> Warehouse owners from America, "
             "Australia, Asia and Britain. <bookmark mark='b'/> Office owners in New York, Tokyo and Toronto. "
             "<bookmark mark='c'/> Shopping centres, from Simon to Westfield and Hong Kong's Link. <bookmark mark='d'/> The "
             "masts and the server halls. <bookmark mark='e'/> Flats, storage "
             "and care homes, with Vonovia's flats and Sun Hung Kai's towers. <bookmark mark='f'/> And the money and the "
             "services around all of them. The names at the foot of the screen are ones this film has not measured.",
             base=[head("The map of the business"), note], steps=list(g))
