from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry29.common import *  # noqa: F403

OFFSET = {"FedEx": DOWN, "UPS": UP, "ZTO Express": UP, "Union Pacific": UP, "BNSF": DOWN, "CPKC": UP, "CSX": RIGHT,
          "GXO": DOWN, "Norfolk Southern": DOWN, "J.B. Hunt": UP, "XPO": RIGHT, "TFI International": UP, "Knight-Swift": DOWN,
          "Schneider": UR, "RXO": DOWN, "Old Dominion": UP, "Landstar": UP, "ArcBest": UL, "Hub Group": DR, "Saia": UP,
          "Werner": DOWN, "Marten": UP, "Heartland": DOWN, "Deutsche Bahn": UP, "SF Express": UP, "Yamato": DOWN,
          "Delhivery": UP}
FLOOR = -0.045


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who carries the freight, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: railways, parcel networks, truckers, part-load carriers, "
             "brokers and warehouses, in America and beyond it, by size and by what they keep.", lit=("moat", "change"))
        self.scatter()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v) + 0.3
        pa = viz.plot_axes([0.0, 2.4], [-0.05, 0.35], x_length=10.0, y_length=4.9, xticks=[lx(1), lx(3), lx(10), lx(30), lx(100)],
                           yticks=[0, 0.1, 0.2, 0.3], xfmt=lambda v: f"{10 ** (v - 0.3):.0f}bn",
                           yfmt=lambda v: f"{100 * v:.0f}%", ylabel="net income per dollar of revenue, median of the last five years",
                           size=13).move_to([-0.3, -0.5, 0])
        zero = DashedLine(pa.ax.c2p(0, 0), pa.ax.c2p(2.4, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        xl = tx("revenue, latest year, $ at the Fed's 2025 average rates (log scale); rings: latest year only, from the "
                "company's own report", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.025 * np.sqrt(c["rev"] / 10)
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(c["rev"]), y), radius=r, color=col, fill_opacity=0.85)
            if c["report"]:
                d.set_fill(col, opacity=0.2).set_stroke(col, width=2.5, opacity=1)
            name = c["name"] if c["margin"] >= FLOOR else f"{c['name']} ({100 * c['margin']:.0f}%)"
            lab = tx(name, 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["rail", "parcel", "intermodal", "truckload", "ltl", "broker", "logistics"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Freight: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K, 40-F and 20-F via SEC company facts; Deutsche Bahn's, S.F. Holding's, Yamato's and "
                     "Delhivery's own reports for 2025 or the year to March 2026", size=12)
        g = {c["name"]: c for c in C}
        beat(self,
             "The whole industry in one picture, with every company's revenue turned into dollars. Filled dots are a "
             "five-year median of net profit per dollar of revenue; rings are a single year, from companies that report "
             "outside America's filing system. <bookmark mark='a'/> North America's railways sit at the top: Union "
             f"Pacific kept a median of {100 * g['Union Pacific']['margin']:.0f} cents in every dollar. Deutsche Bahn, "
             "Germany's state-owned railway, sits at the bottom: in 2025 it lost money on its "
             "continuing business, after writing down its long-distance trains, which it blames on years of track "
             "renovation and punctuality that has been slow to recover. Same steel wheels, opposite results: one owns "
             "dense freight lines and prices them freely, the other runs passenger trains on a network it is rebuilding. "
             "<bookmark mark='b'/> The parcel networks are the largest by revenue, and keep little: UPS and FedEx five to "
             "seven cents, SF Express, China's largest, about four, Yamato in Japan and Delhivery in India one or two. "
             "China's ZTO Express is the exception, with about "
             f"{100 * g['ZTO Express']['margin']:.0f} cents, because it runs the hubs and the trunk routes and leaves the "
             "doorsteps to thousands of local partners who own the outlets: it keeps the network and hands the last mile "
             "to others. <bookmark mark='c'/> The truckers and brokers crowd the bottom, between nothing and six cents, "
             "<bookmark mark='d'/> except the part-load carriers with their buildings, Old Dominion and Saia. Size alone "
             "buys little here: FedEx is the largest company on the chart and keeps a fraction of what railways a quarter "
             "its size keep. What pays is owning a network others cannot copy.",
             base=[pa, zero, xl, hd, key, src],
             steps=[groups["rail"], groups["parcel"], VGroup(groups["intermodal"], groups["truckload"], groups["broker"], groups["logistics"]),
                    groups["ltl"]])

    def map(self):
        cols = [("Railways", RAIL, ["Union Pacific", "BNSF", "CSX", "Norfolk Southern", "CN", "CPKC", "Deutsche Bahn",
                                    "JR Freight", "China Railway", "Indian Railways"]),
                ("Parcels and posts", PARCEL, ["UPS", "FedEx", "DHL", "Amazon Logistics", "USPS", "SF Express", "ZTO Express",
                                                "Yamato", "Delhivery"]),
                ("Truckload", TRUCK, ["Knight-Swift", "J.B. Hunt", "Schneider", "Werner", "Heartland", "half a million others"]),
                ("Less than truckload", LTL, ["Old Dominion", "FedEx Freight", "XPO", "Saia", "Estes", "ArcBest", "TFI"]),
                ("Brokers and logistics", FUEL, ["C.H. Robinson", "RXO", "Landstar", "Uber Freight", "GXO", "DSV", "Kuehne+Nagel"]),
                ("Driverless", SKY, ["Aurora", "Kodiak", "Waabi"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: CN, JR Freight, China Railway, Indian Railways, DHL, "
                  "Amazon Logistics, Estes, Uber Freight, DSV, Kuehne+Nagel, Kodiak and Waabi", 13,
                  GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Laid out by role, the business looks like this. <bookmark mark='a'/> Railways: in North America, private "
             "companies that carry freight; in Europe, China, Japan and India, mostly owned by the state now or until "
             "recently, carrying passengers and freight on the same lines. <bookmark mark='b'/> The parcel networks and "
             "the posts, among them Germany's DHL, which grew out of the German post office. <bookmark mark='c'/> The "
             "truckload carriers, a handful of big fleets on top of half a million small ones. <bookmark mark='d'/> The "
             "part-load networks, with their buildings. <bookmark mark='e'/> The brokers and freight forwarders, who own "
             "few trucks or none and sell the matching of loads, among them Europe's DSV and Kuehne+Nagel. "
             "<bookmark mark='f'/> And the companies trying to take the driver out, every one of them still small.",
             base=[head("The map of the business"), note], steps=list(gr))
