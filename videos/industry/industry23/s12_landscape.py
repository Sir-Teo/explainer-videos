from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry23.common import *  # noqa: F403

OFFSET = {"NIKE": UP, "TJX": UP, "LVMH": UP, "Hermès": UP, "Inditex (Zara)": UP, "Ross": DOWN, "Macy's": RIGHT,
          "Lululemon": RIGHT, "Deckers (HOKA, UGG)": UP, "Tapestry (Coach)": UP, "Birkenstock": UP, "Under Armour": DOWN,
          "PVH (Calvin Klein, Tommy Hilfiger)": LEFT, "Fast Retailing (Uniqlo)": DOWN}
SHORT = {"VF (The North Face, Vans)": "VF", "PVH (Calvin Klein, Tommy Hilfiger)": "PVH", "Deckers (HOKA, UGG)": "Deckers",
         "Tapestry (Coach)": "Tapestry", "Fast Retailing (Uniqlo)": "Fast Retailing", "Shenzhou (maker)": "Shenzhou",
         "Anta Sports": "Anta", "Titan (Tanishq)": "Titan"}
CALLOUT = {"Gap": (1.25, 0.065), "Kohl's": (1.32, -0.027), "Kering (Gucci)": (1.1, -0.035), "Burlington": (1.03, 0.078),
           "VF (The North Face, Vans)": (0.9, -0.03), "Ralph Lauren": (1.14, 0.112), "Levi Strauss": (0.6, 0.115),
           "Anta Sports": (1.2, 0.215), "Shenzhou (maker)": (0.5, 0.235), "Titan (Tanishq)": (0.62, 0.017)}
UNLABELLED = ("Abercrombie & Fitch", "American Eagle", "Urban Outfitters", "Signet", "Columbia", "On", "Capri (Michael Kors)")


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 10, "The landscape, November 2026", "Who sells the world's clothes, and who keeps the most?",
             "Chapter ten. The landscape, as of November 2026. Who sells the world's clothes, shoes and bags, and who keeps "
             "the most of what they charge?", lit=("moat", "change"))
        self.scatter()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]
        lx = np.log10
        pa = viz.plot_axes([0.3, 2.05], [-0.05, 0.32], x_length=10.0, y_length=4.9, xticks=[np.log10(3), 1, np.log10(30), 2],
                           yticks=[0, 0.1, 0.2, 0.3], xfmt=lambda v: f"${10 ** v:.0f}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="net income per dollar of revenue (US: median of last five years; elsewhere: latest year)", size=13).move_to([-0.3, -0.5, 0])
        zero = DashedLine(pa.ax.c2p(0.3, 0), pa.ax.c2p(2.05, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        xl = tx("revenue, latest fiscal year, US dollars (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.03 * np.sqrt(c["rev"] / 10)
            nm = SHORT.get(c["name"], c["name"])
            if c["name"] in UNLABELLED:
                groups.setdefault(c["group"], VGroup()).add(Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=r, color=col,
                                                                fill_opacity=0.6))
                continue
            if c["name"] in CALLOUT:
                groups.setdefault(c["group"], VGroup()).add(callout(pa.ax, lx(c["rev"]), c["margin"], nm, col, CALLOUT[c["name"]],
                                                                    size=12, radius=r))
                continue
            d = Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=r, color=col, fill_opacity=0.85)
            lab = tx(nm, 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        key = VGroup(*[VGroup(Dot(radius=0.08, color=GROUP_COL[g]), tx(n, 13, GROUP_COL[g])).arrange(RIGHT, buff=0.08)
                       for g, n in (("store", "fast fashion and chains"), ("off", "off-price"), ("dept", "department stores"),
                                    ("sport", "sport"), ("brand", "brands"), ("luxury", "luxury"), ("maker", "maker"))]
                   ).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.95)
        hd = tx("Fashion and luxury: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        unl = tx("unlabelled: Abercrombie & Fitch, American Eagle, Urban Outfitters, Signet, Columbia, On, Capri", 11, GREY_B
                 ).move_to(pa.ax.c2p(0.33, 0.29), aligned_edge=LEFT)
        src = source("Forms 10-K and 20-F via SEC company facts; Inditex, Hermès, LVMH, Kering, Fast Retailing, Anta, Shenzhou "
                     "and Titan's own results, converted at 2025's average dollar rates (Federal Reserve H.10 via FRED)", size=12)
        g = {c["name"]: c for c in C}
        beat(self,
             "Here is the industry in one picture: each company by its sales, along the bottom, and by how much of each "
             "dollar it kept as profit, up the side. <bookmark mark='a'/> The chains first. Inditex, the largest, kept about "
             f"{100 * g['Inditex (Zara)']['margin']:.0f} cents in its last year, and Japan's Fast Retailing, the owner of "
             "Uniqlo, a little less. Gap, the American chain, a few cents. <bookmark mark='b'/> The off-price shops, TJX and Ross, keep high single "
             "figures, on very large sales. <bookmark mark='c'/> The department stores, Macy's and Kohl's, about two. "
             "<bookmark mark='d'/> The sports brands spread widely, from Deckers near the top to Under Armour at nothing. "
             f"China's Anta Sports, which owns its own brand and several bought ones, kept about "
             f"{100 * g['Anta Sports']['margin']:.0f} cents, more than NIKE. <bookmark mark='e'/> The brands, from Ralph "
             "Lauren's ten cents to VF's one. <bookmark mark='f'/> And luxury, the widest of all: Hermès "
             f"{100 * g['Hermès']['margin']:.0f} cents, LVMH about half that, and Kering, with Gucci falling, almost nothing "
             "in 2025. India's Titan, which sells mostly gold jewellery under the Tanishq name, kept about six cents: "
             "much of the price of a gold necklace is the gold. <bookmark mark='g'/> And one maker, China's Shenzhou, "
             "which knits clothes, two thirds of them sportswear, for brands abroad. It kept more of each dollar than most "
             "of the brands it sews for, but out of a much thinner layer: only about a quarter of its sales was left after "
             f"the cost of making them, and three customers bought {get('sz.top3'):.0f} per cent of everything it made. "
             "The highest margins and the lowest sit in the same corner of the industry: luxury pays very well while the "
             "name holds, and very badly when it does not.",
             base=[pa, zero, xl, hd, key, src, unl], steps=[groups["store"], groups["off"], groups["dept"], groups["sport"],
                                                       groups["brand"], groups["luxury"], groups["maker"]])

    def map(self):
        cols = [("Fast fashion", FAST, ["Inditex (Zara)", "H&M", "Fast Retailing (Uniqlo)", "Shein", "Primark", "Gap", "Trent (Zudio)"]),
                ("Luxury", LUX, ["LVMH", "Hermès", "Chanel", "Kering (Gucci)", "Richemont", "Prada", "Tapestry", "Titan"]),
                ("Sport", SPORT, ["NIKE", "adidas", "Anta", "Lululemon", "Puma", "Deckers", "On"]),
                ("Off-price", OFF, ["TJX", "Ross", "Burlington"]),
                ("Department stores", DEPT, ["Macy's", "Kohl's", "Nordstrom", "Selfridges"]),
                ("The makers", BAD, ["Shenzhou", "Pou Chen", "Crystal", "Arvind", "and thousands of others"])]
        g = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            g.add(box)
        note = tx("Names only where this film has not measured them: H&M, Shein, Primark, Trent, Chanel, Richemont, Prada, "
                  "adidas, Puma, Nordstrom, Selfridges, and the makers other than Shenzhou", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Now the same industry sorted by the kind of business, and by where it comes from. <bookmark mark='a'/> The "
             "fast-fashion chains come from Spain, Sweden, Ireland, Japan and India, and Shein began in China. "
             "<bookmark mark='b'/> The great luxury houses are almost all European, French and Italian above all, and "
             "they sell all over the world. "
             "<bookmark mark='c'/> The sports brands are American, German and, increasingly, Chinese. "
             "<bookmark mark='d'/> The off-price shops <bookmark mark='e'/> and the department stores are mostly "
             "American and British. <bookmark mark='f'/> And the makers are Asian: a few large contract manufacturers in "
             "China, Taiwan and India that make for many brands at once, and thousands of smaller ones. Some of these "
             "companies are private, like Shein and Chanel, or publish too little to measure, so they appear by name only.",
             base=[head("The map of the business"), note], steps=list(g))
