from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry30.common import *  # noqa: F403

OFFSET = {"Verizon": UP, "AT&T": DOWN, "Comcast": UL, "T-Mobile": DOWN, "Charter": UR, "Telefónica": UR, "Vodafone": DOWN,
          "BCE": LEFT, "Rogers": DOWN, "Telus": DOWN, "Nokia": DOWN, "Ericsson": UP, "EchoStar": DOWN, "Lumen": UP,
          "American Tower": UP, "Frontier": DOWN, "Millicom": UP, "Viasat": DOWN, "Crown Castle": UP, "SBA": UP,
          "Cable One": UP, "TDS": DOWN, "Iridium": DOWN, "América Móvil": DOWN, "KT": DOWN, "SK Telecom": LEFT,
          "China Mobile": RIGHT, "KDDI": UP, "Bharti Airtel": UP}
ASIA = ("China", "Japan", "India", "Korea")


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who carries the world's calls and data, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: carriers, cable companies, tower owners, satellite firms "
             "and equipment makers, in America and beyond it, by size and by what they keep.", lit=("moat", "change"))
        self.scatter()
        self.europe()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v) + 0.2
        pa = viz.plot_axes([0.0, 2.6], [-0.1, 0.3], x_length=10.0, y_length=4.9, xticks=[lx(1), lx(3), lx(10), lx(30), lx(100)],
                           yticks=[-0.1, 0, 0.1, 0.2, 0.3], xfmt=lambda v: f"{10 ** (v - 0.2):.0f}bn",
                           yfmt=lambda v: f"{100 * v:.0f}%", ylabel="net income per dollar of revenue, median of the last five years",
                           size=13).move_to([-0.3, -0.5, 0])
        zero = DashedLine(pa.ax.c2p(0, 0), pa.ax.c2p(2.6, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        xl = tx("revenue, latest year, $ at the Fed's 2025 average rates (log scale); rings: latest year only, from the "
                "company's own report", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        if xl.width > 12:
            xl.scale_to_fit_width(12)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.025 * np.sqrt(c["rev"] / 10)
            d = Dot(pa.ax.c2p(lx(c["rev"]), max(c["margin"], -0.1)), radius=r, color=col, fill_opacity=0.85)
            if c["report"]:
                d.set_fill(col, opacity=0.2).set_stroke(col, width=2.5, opacity=1)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            g = "asia" if c["region"] in ASIA else c["group"]
            groups.setdefault(g, VGroup()).add(VGroup(d, lab))
        order = ["wireless", "cable", "wireline", "towers", "satellite", "foreign", "equipment"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups or (g == "foreign" and "asia" in groups)]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Telecoms: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K, 20-F and 40-F via SEC company facts; China Mobile's, KDDI's and Bharti Airtel's own results "
                     "for 2025 or the year to March 2026", size=12)
        g = {c["name"]: c for c in C}
        L = R["landscape"]
        beat(self,
             "The whole industry in one picture, with every company's revenue turned into dollars at 2025's average "
             "exchange rates. Up the side is net profit per dollar of revenue: what is left after every cost, interest "
             "and tax included. Filled dots are a five-year median; rings are a single year, from companies that report "
             "outside America's filing system. <bookmark mark='a'/> America's carriers and cable companies are the "
             "giants, and each keeps about a dime on the dollar: Verizon a median of "
             f"{100 * g['Verizon']['margin']:.0f} cents, AT&T and Comcast about the same. <bookmark mark='b'/> The "
             "companies selling old copper lines, or trying to build a fourth network, lost money: Lumen, Frontier, "
             "EchoStar. The satellite operators barely broke even. <bookmark mark='c'/> The tower owners keep the most, "
             f"American Tower about {100 * g['American Tower']['margin']:.0f} cents, though they are among the smallest "
             "by revenue: they are landlords to all three carriers at once. <bookmark mark='d'/> Canada's BCE and "
             "Rogers keep about what America's carriers do. Europe's keep much less: Vodafone and Telefónica three or "
             "four cents, in a continent of national markets, each with its own networks and its own regulator. The "
             "equipment makers, Ericsson and Nokia, about seven. <bookmark mark='e'/> And Asia. China Mobile, the "
             f"largest company on this chart by revenue, with about {L['cmcc_mobile'] / 1e3:.0f} billion mobile "
             f"customers, kept about {100 * g['China Mobile']['margin']:.0f} cents in 2025, as much as Verizon. Japan's "
             "KDDI and India's Bharti Airtel kept about twelve or thirteen, Korea's SK Telecom and KT less. A billion "
             "customers or thirty million accounts, rich country or poor, the carriers that hold their markets keep "
             "about a tenth of what they take in, and those in crowded markets less. Only the landlords keep much more.",
             base=[pa, zero, xl, hd, key, src],
             steps=[VGroup(groups["wireless"], groups["cable"]), VGroup(groups["wireline"], groups["satellite"]), groups["towers"],
                    VGroup(groups["foreign"], groups["equipment"]), groups["asia"]])

    def europe(self):
        V = R["landscape"]["vod"]
        items = [(f"fiscal {y}", v, FOREIGN, f"EUR {v:.1f}bn") for y, v in V.items()]
        rows = hbars(items, max_value=55, x0=0.0, top=1.4, row=0.9, length=5.6, size=17, bar_h=0.45)
        lab = tx("Vodafone: revenue, years to March", 17, GREY_A).to_edge(UP, buff=0.8)
        src = source("Vodafone Group, Forms 20-F via SEC company facts", size=12)
        beat(self,
             "Europe shows where the American story could go. <bookmark mark='a'/> Vodafone, a British company with "
             "networks across the continent, took in about fifty billion euros in its year to March 2016. "
             "<bookmark mark='b'/> By its year to March 2025, about thirty-seven billion, and a loss. Europe's carriers "
             "sell into many small national markets, each with several networks of its own, and none has the scale "
             "the American three enjoy. Every country's licences are bought separately, and every country's network is "
             "built separately, so the pay-first cost is paid again and again.",
             base=[rows.axis, lab, src], steps=[rows[0], VGroup(*rows[1:])])

    def map(self):
        cols = [("United States", WIRELESS, ["Verizon", "AT&T", "T-Mobile", "Comcast", "Charter", "Lumen"]),
                ("Europe", FOREIGN, ["Deutsche Telekom", "Vodafone", "Orange", "Telefónica", "BT"]),
                ("Asia", CABLE, ["China Mobile", "NTT", "KDDI", "SoftBank", "SK Telecom", "KT", "Reliance Jio", "Bharti Airtel"]),
                ("Americas", GOOD, ["América Móvil", "BCE", "Rogers", "Telus", "Millicom"]),
                ("Towers", TOWER, ["American Tower", "Crown Castle", "SBA", "Cellnex", "China Tower", "Indus"]),
                ("Equipment and satellites", EQUIP, ["Huawei", "Ericsson", "Nokia", "Samsung", "SpaceX (Starlink)", "Iridium", "Viasat"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Deutsche Telekom, Orange, BT, NTT, SoftBank, Reliance Jio, "
                  "Cellnex, China Tower, Indus, Huawei, Samsung and SpaceX", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        L = R["landscape"]
        beat(self,
             "Who is who, then, country by country. <bookmark mark='a'/> In America, the three networks and the two big "
             "cable companies. <bookmark mark='b'/> In Europe, one or more carriers in every country, among them "
             f"Germany's Deutsche Telekom, which also holds about {L['dt']:.0f} per cent of T-Mobile in America. "
             "<bookmark mark='c'/> In Asia, the giants of China, Japan, Korea and India. <bookmark mark='d'/> In the "
             "rest of the Americas, Mexico's América Móvil and Canada's three. <bookmark mark='e'/> The tower owners, "
             "in America and abroad. <bookmark mark='f'/> And the equipment makers and satellite operators, among them "
             "China's Huawei, Sweden's Ericsson, Finland's Nokia, and the rocket company now buying airwaves.",
             base=[head("The map of the business"), note], steps=list(gr))
