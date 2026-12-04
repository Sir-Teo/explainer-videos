from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry25.common import *  # noqa: F403

OFFSET = {"Home Depot": UP, "Lowe's": UP, "Lennar": DOWN, "D.R. Horton": UP, "Builders FirstSource": DOWN, "NVR": UP,
          "PulteGroup": UP, "Toll Brothers": DOWN, "Invitation Homes": UP, "Opendoor": DOWN, "Compass": DOWN, "Zillow": UP,
          "UWM": DOWN}
CALLOUT = {"KB Home": (0.55, 0.115), "M/I Homes": (0.45, 0.15), "Century Communities": (0.4, 0.05), "Dream Finders": (0.8, 0.045),
           "LGI Homes": (0.05, 0.12), "Cavco": (0.15, 0.04), "Champion Homes": (0.3, 0.02),
           "Sekisui House": (1.72, 0.17), "China Overseas Land": (1.1, 0.185), "Barratt Redrow": (0.75, -0.035),
           "KE Holdings": (1.25, -0.06), "Lodha": (0.5, 0.2)}
FLOOR = -0.092   # margins below this (China Vanke's loss) are drawn at the floor with an arrow


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 8, "The landscape, November 2026", "Who builds, lends, sells and keeps the most?",
             "Chapter eight. The landscape, as of November 2026. The builders, the suppliers, the lenders and the brokers, "
             "by size and by what they keep.", lit=("moat", "change"))
        self.scatter()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]
        lx = np.log10
        pa = viz.plot_axes([0.0, 2.35], [-0.1, 0.22], x_length=10.0, y_length=4.9, xticks=[np.log10(2), 1, np.log10(30), 2],
                           yticks=[-0.1, -0.05, 0, 0.05, 0.1, 0.15, 0.2], xfmt=lambda v: f"${10 ** v:.0f}bn",
                           yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="net income per dollar of revenue: SEC filers, median of five years; others, latest year",
                           size=13).move_to([-0.3, -0.5, 0])
        zero = DashedLine(pa.ax.c2p(0, 0), pa.ax.c2p(2.35, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        xl = tx("revenue, latest fiscal year, US dollars (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.03 * np.sqrt(c["rev"] / 10)
            if c["margin"] < FLOOR:
                d = Dot(pa.ax.c2p(lx(c["rev"]), FLOOR), radius=r, color=col, fill_opacity=0.85)
                arr = Arrow(d.get_bottom() + UP * 0.02, d.get_bottom() + DOWN * 0.42, buff=0, stroke_color=col, stroke_width=4,
                            max_tip_length_to_length_ratio=0.4)
                lab = tx(f"{c['name']}: {100 * c['margin']:.0f}%, off the scale", 12, col, bold=True).next_to(d, RIGHT, buff=0.12)
                groups.setdefault(c["group"], VGroup()).add(VGroup(d, arr, lab))
                continue
            if c["name"] in CALLOUT:
                groups.setdefault(c["group"], VGroup()).add(callout(pa.ax, lx(c["rev"]), c["margin"], c["name"], col,
                                                                    CALLOUT[c["name"]], size=12, radius=r))
                continue
            d = Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=r, color=col, fill_opacity=0.85)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        key = VGroup(*[VGroup(Dot(radius=0.08, color=GROUP_COL[g]), tx(GROUP_NAME[g], 13, GROUP_COL[g])).arrange(RIGHT, buff=0.08)
                       for g in ("builder", "factory", "supply", "landlord", "mortgage", "broker", "world")]
                     ).arrange(RIGHT, buff=0.26).to_edge(UP, buff=0.95)
        if key.width > 13.4:
            key.scale_to_fit_width(13.4)
        hd = tx("Homes: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K and KE Holdings' 20-F via SEC company facts; China Vanke and China Overseas Land, 2025 results "
                     "(HKEX); Sekisui House, Barratt Redrow and Lodha, latest annual results; at 2025 FRED H.10 averages", size=11)
        g = {c["name"]: c for c in C}
        L = R["landscape"]
        beat(self,
             "The whole business on one chart: each company placed by its revenue, along the bottom, and by the share of "
             "it kept as profit, up the side. <bookmark mark='a'/> The American builders sit high: PulteGroup and NVR "
             f"kept about {100 * g['PulteGroup']['margin']:.0f} cents of each dollar over the last five years, D.R. Horton "
             "a little less, in years that began with a boom. <bookmark mark='b'/> The factory-built home makers, a "
             "little lower again. <bookmark mark='c'/> The suppliers and the stores, Home Depot the giant, with more "
             "revenue than all of America's listed builders on the chart put together. <bookmark mark='d'/> The landlord, Invitation "
             "Homes, keeps an owner's margin. <bookmark mark='e'/> A mortgage lender, UWM, about one cent. "
             "<bookmark mark='f'/> And the brokers and portals below zero. In America the money is with whoever holds "
             "the land, the shelves or the houses; the middlemen of the sale keep least. <bookmark mark='g'/> Now the rest "
             "of the world, where the same three forces, house, land and loan, play out with different weights. "
             "Britain's Barratt Redrow, which completed almost eighteen thousand homes in its latest year, keeps about "
             f"four cents. Japan's Sekisui House keeps five or six, and now makes about {100 * L['sekisui_abroad']:.0f} per "
             "cent of its sales abroad, much of it building houses in America, where in its latest year it, too, had to "
             "raise its incentives. India's "
             "Lodha, small by revenue but growing fast, keeps about a fifth. And China shows the loan at its most "
             "dangerous. China Overseas Land, which says its borrowing costs are among the lowest in its industry, kept about "
             "seven and a half cents. China Vanke lost thirty-eight cents on every yuan of revenue in 2025, and its "
             "auditor warned of 'material uncertainty' about whether it could carry on: debts falling due within the year "
             "were more than twice its cash. KE Holdings, which calls itself China's leading platform for housing "
             "transactions, keeps a broker's few cents. A builder that has borrowed against "
             "land it cannot sell is the Run it bust case on a national scale.",
             base=[pa, zero, xl, hd, key, src], steps=[groups["builder"], groups["factory"], groups["supply"], groups["landlord"],
                                                       groups["mortgage"], groups["broker"], groups["world"]])

    def map(self):
        cols = [("Builders", GROUP_COL["builder"], ["D.R. Horton", "Lennar", "PulteGroup", "NVR", "Barratt Redrow", "Sekisui House",
                                                    "Vanke", "China Overseas Land", "Lodha"]),
                ("Land and supplies", GROUP_COL["supply"], ["Forestar", "Millrose", "Builders FirstSource", "Home Depot", "Lowe's"]),
                ("Mortgages", GROUP_COL["mortgage"], ["Fannie Mae", "Freddie Mac", "Ginnie Mae", "Rocket", "UWM", "the banks"]),
                ("Brokers and portals", GROUP_COL["broker"], ["Compass", "Zillow", "eXp", "Rightmove", "KE Holdings"]),
                ("Landlords", GROUP_COL["landlord"], ["Invitation Homes", "American Homes 4 Rent", "Vonovia"]),
                ("Factory-built", GROUP_COL["factory"], ["Clayton (Berkshire)", "Cavco", "Champion"])]
        g = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            g.add(box)
        note = tx("Names only where this film has not measured them: Forestar, Millrose, Freddie Mac, Ginnie Mae, Rocket, the "
                  "banks, eXp, Rightmove, American Homes 4 Rent, Vonovia and Clayton", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "The same business sorted by what each firm does. <bookmark mark='a'/> The builders, American, British, "
             "Japanese, Chinese and Indian. <bookmark mark='b'/> The land companies, which turn fields into lots, and the "
             "suppliers. <bookmark mark='c'/> The mortgage system, with its three government-backed guarantors: Fannie "
             "Mae, Freddie Mac and Ginnie Mae. <bookmark mark='d'/> The brokers and the listing portals, in America and "
             "abroad. <bookmark mark='e'/> The landlords, from America's house-renting companies to Germany's Vonovia. "
             "<bookmark mark='f'/> And the factory-built home makers. Where a name has no numbers here, the company is "
             "private, part of a larger group, or reports nowhere this film reads.",
             base=[head("The map of the business"), note], steps=list(g))
