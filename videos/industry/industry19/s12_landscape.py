from __future__ import annotations

from explainer.industry.board_scene import board_beat
from explainer.industry.beats import column_cards

from videos.industry.industry19.common import *  # noqa: F403

OFFSET = {"Caterpillar": UP, "Deere": DOWN, "CNH": DOWN, "AGCO": DOWN, "Cummins": RIGHT, "Otis": UP, "Carrier": RIGHT,
          "Trane": LEFT, "Johnson Controls": DOWN, "Rockwell": LEFT, "Emerson": UP, "Honeywell": UP, "Illinois Tool Works": UP,
          "Parker Hannifin": RIGHT, "Eaton": UP, "Dover": RIGHT, "United Rentals": LEFT, "Terex": DOWN, "Oshkosh": UP, "3M": DOWN,
          "GE Vernova": DOWN, "Ingersoll Rand": UP, "Xylem": DOWN, "Komatsu": UP, "Kubota": DOWN, "Sany": DOWN, "Kone": LEFT}
SHOW = {"Caterpillar", "Deere", "CNH", "Cummins", "Otis", "Carrier", "Trane", "Rockwell", "Emerson", "Honeywell",
        "Illinois Tool Works", "Parker Hannifin", "Eaton", "United Rentals", "Terex", "3M", "GE Vernova", "Dover", "Komatsu",
        "Kubota", "Sany", "Kone"}


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 10, "The landscape, November 2026", "Who makes the machines, and who keeps the most?",
             "Chapter ten. The landscape, as of November 2026. Who makes the machines, and who keeps the most?",
             lit=("moat", "change"))
        self.scatter()
        self.steady()
        board_beat(self, PART)
        self.map()

    def steady(self):
        S = R["steady"]
        ser = {"Illinois Tool Works": ({y: 100 * v for y, v in S["ITW"].items() if y <= 2025}, "#E6A0C4"),
               "Caterpillar": ({y: 100 * v for y, v in S["CAT"].items() if y <= 2025}, MACHINE),
               "Terex": ({y: 100 * v for y, v in S["TEX"].items() if y <= 2025}, PRICE)}
        ch = line_chart(ser, x=(2010, 2025), y=(-5, 25), xticks=[2010, 2013, 2016, 2019, 2022, 2025], yticks=[-5, 0, 5, 10, 15, 20, 25],
                        yfmt=lambda v: f"{v:.0f}%", ylabel="net income, % of revenue", width=9.0, height=4.4, center=(-1.0, -0.45))
        zero = DashedLine(ch.ax.c2p(2010, 0), ch.ax.c2p(2025, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        src = source("Forms 10-K via SEC company facts", size=12)
        beat(self,
             "Margins also differ in how steady they are. <bookmark mark='a'/> Illinois Tool Works kept between about ten and "
             "twenty-two cents of each dollar every year since 2010. "
             "<bookmark mark='b'/> Caterpillar's margin fell to about zero in 2016 before climbing to records. "
             "<bookmark mark='c'/> Terex, a smaller machine maker, lost money in 2016 and 2020. The bigger "
             "the swings in a maker's sales, the more its profit depends on where the cycle stands.",
             base=[ch.frame, zero, src], steps=[[ch.lines["Illinois Tool Works"], ch.labels["Illinois Tool Works"]],
                                               [ch.lines["Caterpillar"], ch.labels["Caterpillar"]],
                                               [ch.lines["Terex"], ch.labels["Terex"]]])

    def scatter(self):
        C = [c for c in R["landscape"]["companies"] if c["name"] in SHOW]
        lx = np.log10
        pa = viz.plot_axes([0.6, 1.95], [0, 0.22], x_length=10.0, y_length=4.9, xticks=[np.log10(5), 1, np.log10(30), np.log10(60)],
                           yticks=[0, 0.05, 0.1, 0.15, 0.2], xfmt=lambda v: f"${10 ** v:.0f}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="net income per dollar of revenue, median of 2021-2025", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest year (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        dots: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            d = Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=0.05 + 0.03 * np.sqrt(c["rev"] / 10), color=col, fill_opacity=0.85)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            dots.setdefault("world" if c.get("region") else c["group"], VGroup()).add(VGroup(d, lab))
        key = VGroup(*[VGroup(Dot(radius=0.08, color=GROUP_COL[g]), tx(n, 13, GROUP_COL[g])).arrange(RIGHT, buff=0.08)
                       for g, n in (("construction", "construction"), ("farm", "farm"), ("buildings", "buildings"),
                                    ("automation", "automation"), ("components", "components and power"),
                                    ("conglomerate", "diversified"), ("rental", "rental"))]).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.95)
        head_ = tx("Machinery: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K via SEC company facts (median of 2021-2025, robust to one-off gains on sales of businesses); "
                     "annual reports of Komatsu (years to March), Kubota, Sany (2022-2025, IFRS) and Kone, at 2025's average "
                     "exchange rates (Federal Reserve H.10)", size=12)
        if src.width > 13.2:
            src.scale_to_fit_width(13.2)
        g = {c["name"]: c for c in C}
        order = ("construction", "farm", "buildings", "automation", "components", "conglomerate", "rental")
        with self.voiceover(
            "Here is the industry in one picture: each company by its revenue, and by what it typically kept of each "
            "dollar. <bookmark mark='a'/> Caterpillar and Deere, the two giants of construction and farm machines, kept "
            f"about {100 * g['Caterpillar']['margin']:.0f} and {100 * g['Deere']['margin']:.0f} cents; smaller rivals like "
            "Terex and CNH much less. <bookmark mark='b'/> The makers for buildings, of elevators, heating and cooling, "
            "sit together at around a tenth. <bookmark mark='c'/> The automation and component makers, and the "
            f"diversified groups, mostly keep more: Illinois Tool Works about {100 * g['Illinois Tool Works']['margin']:.0f} "
            "cents. <bookmark mark='d'/> GE Vernova, the newest company here, kept the least, and United Rentals, "
            "which rents machines out rather than selling them, about a sixth. <bookmark mark='e'/> And four leaders from "
            "beyond America, measured from their own annual reports. Japan's Komatsu, which builds the same kinds of "
            f"construction and mining machines as Caterpillar, kept about {100 * g['Komatsu']['margin']:.0f} cents. Kubota, a "
            "Japanese maker of tractors and farm machines that earns more than three quarters of its revenue abroad, "
            f"kept {100 * g['Kubota']['margin']:.0f}; it has taken control of India's tractor maker Escorts, and names "
            f"India as a market of great growth potential. China's Sany kept {100 * g['Sany']['margin']:.0f}, and now earns "
            f"{100 * R['landscape']['sany_intl']:.0f} per cent of its revenue outside China, through more than four hundred "
            "overseas subsidiaries, joint ventures and distributors: the dealer network that the chapter on China's "
            "makers asked about, being built. And Finland's Kone, Otis's European rival, which gets almost two thirds of its sales "
            f"from servicing and modernizing lifts and escalators, kept {100 * g['Kone']['margin']:.0f}. Size does not "
            "buy margin in this industry."
        ) as vo:
            self.play(FadeIn(pa), FadeIn(xl), FadeIn(head_), FadeIn(src), FadeIn(key),
                      FadeIn(ghost(*[v for v in dots.values()], opacity=0.2)))
            for mk, grps in zip("abcde", (("construction", "farm"), ("buildings",), ("automation", "conglomerate"),
                                          ("components", "rental"), ("world",))):
                vo.wait_until(mk)
                self.play(*[LaggedStart(*[FadeIn(x) for x in dots[k]], lag_ratio=0.15) for k in grps if k in dots], run_time=1.4)
        self.clear_scene()

    def map(self):
        cols = [("Construction and farm", MACHINE, ["Caterpillar", "Deere", "Komatsu", "Kubota", "CNH", "AGCO", "Sany", "XCMG",
                                                    "Volvo CE", "Escorts Kubota (India)"]),
                ("Automation", ROBOT, ["Siemens", "ABB", "Fanuc", "Yaskawa", "Keyence", "Rockwell", "Emerson", "Schneider"]),
                ("Buildings", BLUE, ["Otis", "Schindler", "Kone", "Trane", "Carrier", "Johnson Controls", "Daikin"]),
                ("Components and power", "#C9D3E0", ["Cummins", "Parker Hannifin", "Eaton", "Atlas Copco", "SKF", "GE Vernova"]),
                ("Diversified", "#E6A0C4", ["Honeywell", "3M", "Illinois Tool Works", "Dover", "Hitachi"]),
                ("Rental", PRICE, ["United Rentals", "Ashtead (Sunbelt)", "Herc"])]
        g = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            g.add(box)
        note = tx("Names only where this film has not measured them: XCMG, Volvo, Escorts Kubota (inside Kubota's accounts), "
                  "Siemens, ABB, Fanuc, Yaskawa, Keyence, Schneider, Schindler, Daikin, Atlas Copco, SKF, Hitachi, Ashtead and "
                  "Herc", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        head_ = tx("The map of the business", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        cards = column_cards(list(g))
        with self.voiceover(
            "Now every name in its place, by role. <bookmark mark='a'/> Construction and farm machines: American, "
            "Japanese, European and now Chinese, with India's tractors among them. <bookmark mark='b'/> Automation: "
            "European, Japanese and American. <bookmark mark='c'/> The makers for buildings: elevators, heating and "
            "cooling. <bookmark mark='d'/> Components and power. <bookmark mark='e'/> The diversified groups that "
            "remain, <bookmark mark='f'/> and the rental companies. Some of the biggest names here, Siemens, ABB and "
            "Fanuc among them, are only named in this film, and their accounts are left for later parts."
        ) as vo:
            self.play(FadeIn(head_), FadeIn(note), FadeIn(ghost(*[b[0] for b in g], opacity=0.35)),
                      *[FadeIn(p_) for p_ in cards])
            for mk, box in zip("abcdef", g):
                vo.wait_until(mk)
                self.play(LaggedStart(*[FadeIn(x, shift=DOWN * 0.1) for x in box], lag_ratio=0.08), run_time=1.2)
        self.clear_scene()
