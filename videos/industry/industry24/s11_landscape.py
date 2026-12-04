from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry24.common import *  # noqa: F403

OFFSET = {"Quanta Services": UP, "CRH": UP, "United Rentals": UP, "EMCOR": DOWN, "Jacobs": UP, "Eagle Materials": UP,
          "Martin Marietta": UP, "Vulcan Materials": UP, "Tutor Perini": DOWN, "Herc": RIGHT, "Argan": UP, "Sterling": UP}
CALLOUT = {"Fluor": (1.42, -0.03), "MasTec": (1.12, -0.035), "AECOM": (1.42, 0.012), "Ferrovial": (1.1, 0.095),
           "Comfort Systems": (0.98, 0.084), "KBR": (1.03, 0.04), "Primoris": (0.84, -0.022), "APi Group": (1.0, 0.008),
           "Tetra Tech": (0.53, 0.09), "Dycom": (0.6, 0.053), "MYR Group": (0.4, 0.014), "Granite": (0.5, -0.022),
           "Construction Partners": (0.33, 0.045), "China Railway Group": (1.93, 0.07),
           "China Railway Construction": (2.02, -0.045), "Kajima": (1.62, 0.135), "Larsen & Toubro": (1.86, 0.035)}


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who builds, who supplies, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026. The builders, the engineers, the suppliers and the "
             "owners, by size and by what they keep.", lit=("moat", "change"))
        self.scatter()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]
        lx = np.log10
        pa = viz.plot_axes([-0.2, 2.35], [-0.06, 0.22], x_length=10.6, y_length=4.9,
                           xticks=[0, np.log10(3), 1, np.log10(30), 2], yticks=[-0.05, 0, 0.05, 0.1, 0.15, 0.2],
                           xfmt=lambda v: f"${10 ** v:.0f}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="net income per dollar of revenue: SEC filers, median of five years; Asia, latest year",
                           size=13).move_to([-0.2, -0.5, 0])
        zero = DashedLine(pa.ax.c2p(-0.2, 0), pa.ax.c2p(2.35, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        xl = tx("revenue, latest fiscal year, US dollars (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.03 * np.sqrt(c["rev"] / 10)
            if c["name"] in CALLOUT:
                groups.setdefault(c["group"], VGroup()).add(callout(pa.ax, lx(c["rev"]), c["margin"], c["name"], col,
                                                                    CALLOUT[c["name"]], size=12, radius=r))
                continue
            d = Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=r, color=col, fill_opacity=0.85)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        key = VGroup(*[VGroup(Dot(radius=0.08, color=GROUP_COL[g]), tx(GROUP_NAME[g], 13, GROUP_COL[g])).arrange(RIGHT, buff=0.08)
                       for g in ("general", "trade", "engineer", "materials", "rental", "concession", "asia")]
                     ).arrange(RIGHT, buff=0.26).to_edge(UP, buff=0.95)
        if key.width > 13.4:
            key.scale_to_fit_width(13.4)
        hd = tx("Construction: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K and 20-F via SEC company facts; China Railway Group and CRCC, annual results 2025 (HKEX); "
                     "Kajima and Larsen & Toubro, results to March 2026; converted at 2025 FRED H.10 averages", size=11)
        g = {c["name"]: c for c in C}
        L = R["landscape"]
        beat(self,
             "The whole industry on one chart: each company placed by its revenue, along the bottom, and by the share of "
             "it kept as profit, up the side. <bookmark mark='a'/> The general contractors, who take on whole projects, "
             f"sit low: Fluor about {100 * g['Fluor']['margin']:.0f} cent, Tutor Perini below zero. <bookmark mark='b'/> "
             "The specialty contractors are larger than you might expect, Quanta the biggest of them, and most keep "
             "between three and six cents. <bookmark mark='c'/> The engineers, who sell hours of design, sit in the same "
             "band. <bookmark mark='d'/> The materials companies sit high: Martin Marietta keeps about "
             f"{100 * g['Martin Marietta']['margin']:.0f} cents, Eagle more. <bookmark mark='e'/> The equipment renters "
             "too. <bookmark mark='f'/> And Ferrovial, half builder and half owner, sits between them. "
             "<bookmark mark='g'/> Now the rest of the world, and the scale changes. China Railway Group and China "
             "Railway Construction, two state-controlled groups that by their own account lead their country in "
             "railways, highways, bridges and tunnels, each took in about five times Quanta's revenue in 2025. China "
             f"Railway Group alone signed about {L['crg_new']:.0f} billion dollars of new contracts in the year, six "
             "times Quanta's record order book. And each kept about two cents of every dollar: a general contractor's "
             "margin, at a size no American builder comes near. Japan's Kajima, and India's Larsen and Toubro, which "
             "says it leads India's construction market and also owns an IT services company and a lender, kept nearer "
             "six. Big or small, American, Chinese, Japanese or Indian, doing the work pays least; owning the stone, the "
             "machines or the road pays most.",
             base=[pa, zero, xl, hd, key, src], steps=[groups["general"], groups["trade"], groups["engineer"], groups["materials"],
                                                       groups["rental"], groups["concession"], groups["asia"]])

    def map(self):
        cols = [("Contractors", GROUP_COL["general"], ["Vinci", "Bouygues", "ACS (Hochtief, Turner)", "Skanska", "Bechtel", "Fluor",
                                                       "Kiewit"]),
                ("China and Asia", BAD, ["China State Construction", "China Railway Group", "China Railway Construction",
                                         "Larsen & Toubro", "Kajima", "Obayashi"]),
                ("Engineers", GROUP_COL["engineer"], ["Jacobs", "AECOM", "WSP", "AtkinsRealis", "Arcadis"]),
                ("Specialty", GROUP_COL["trade"], ["Quanta", "EMCOR", "Comfort Systems", "MasTec"]),
                ("Materials and rental", GROUP_COL["materials"], ["CRH", "Holcim", "Heidelberg Materials", "Vulcan",
                                                                  "United Rentals", "Ashtead (Sunbelt)"]),
                ("Owners", GROUP_COL["concession"], ["Vinci Autoroutes", "Ferrovial", "Transurban", "Brookfield"])]
        g = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            g.add(box)
        note = tx("Measured on the chart: Fluor, the specialty contractors, Jacobs, AECOM, CRH, Vulcan, United Rentals, "
                  "Ferrovial, China Railway Group and Construction, Larsen & Toubro and Kajima; the rest are names only",
                  13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "The same business sorted by kind, with the names that matter beyond the chart. <bookmark mark='a'/> The "
             "big contractors, many of them European, such as Vinci and Bouygues, and America's privately owned ones, "
             "Bechtel and Kiewit. <bookmark mark='b'/> China's state builders and the other Asian giants, among the "
             "largest builders on earth by revenue. <bookmark mark='c'/> The engineering "
             "firms, which design rather than build. <bookmark mark='d'/> The specialty contractors, who wire and plumb. "
             "<bookmark mark='e'/> The materials and rental companies, which own what builders need. "
             "<bookmark mark='f'/> And the owners of roads and other infrastructure, the businesses this film keeps "
             "pointing to as the way out of thin margins. The names without numbers either report to no market regulator "
             "this film reads, or are privately owned.",
             base=[head("The map of the business"), note], steps=list(g))
