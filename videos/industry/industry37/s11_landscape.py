from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry37.common import *  # noqa: F403

OFFSET = {"Microsoft": UP, "Meta": DOWN, "AWS": UP, "Dell": DOWN, "Oracle": LEFT, "Cisco": DOWN, "Google Cloud": DOWN,
          "Super Micro": UP, "HPE": DOWN, "Constellation": DOWN, "Vistra": UP, "Vertiv": DOWN, "Equinix": UP, "Arista": UP,
          "Iron Mountain": LEFT, "Digital Realty": DOWN, "CoreWeave": DOWN, "Ciena": DOWN, "Akamai": LEFT, "Cloudflare": RIGHT,
          "Applied Digital": RIGHT}
FLOOR = -0.42
UNLABELLED = {"Ciena", "HPE"}


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who rents, who builds, who supplies, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: the clouds, the companies that build for themselves, the "
             "landlords, the equipment makers, the networks and the power companies.", lit=("moat", "change"))
        self.scatter()
        self.intensity()
        self.beyond()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([-0.4, 2.7], [FLOOR - 0.02, 0.5], x_length=10.0, y_length=4.9,
                           xticks=[lx(0.5), lx(1), lx(3), lx(10), lx(30), lx(100), lx(300)], yticks=[-0.4, -0.2, 0, 0.2, 0.4],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="operating income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest fiscal year (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.02 * np.sqrt(c["rev"] / 3)
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(c["rev"]), y), radius=min(r, 0.3), color=col, fill_opacity=0.85)
            lab = tx(c["name"], 11, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.05)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d) if c["name"] in UNLABELLED else VGroup(d, lab))
        order = ["cloud", "builder", "landlord", "equipment", "network", "power"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Cloud and data centres: size against what each kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(-0.4, 0), pa.ax.c2p(2.7, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K via SEC company facts; AWS and Google Cloud are segments (2023-25), the rest whole companies; "
                     "Applied Digital shown at the floor", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        beat(self,
             "Here is the whole business: size along the bottom, and up the side the share of each dollar of revenue kept as "
             "operating income. <bookmark mark='a'/> The clouds: AWS kept a median "
             f"{pc('AWS'):.0f} cents of each dollar over three years, Google Cloud {pc('Google Cloud'):.0f}, Oracle as a whole "
             "nearly a third, and CoreWeave about nothing. <bookmark mark='b'/> Microsoft and Meta, whose own data centres run "
             "their software and apps, keep around two-fifths. <bookmark mark='c'/> The landlords, Equinix and Digital Realty, "
             "keep property margins, between a tenth and a fifth. <bookmark mark='d'/> The equipment makers range from Dell, "
             f"which assembles servers and keeps about {pc('Dell'):.0f} cents, to Arista, which sells the switches that wire them "
             f"together and keeps {pc('Arista'):.0f}. <bookmark mark='e'/> The networks, Akamai and Cloudflare. "
             "<bookmark mark='f'/> And the power companies, Constellation and Vistra, now part of the same story.",
             base=[pa, xl, hd, key, zero, src],
             steps=[groups["cloud"], groups["builder"], groups["landlord"], groups["equipment"], groups["network"], groups["power"]])

    def intensity(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["Applied Digital", "CoreWeave", "Oracle", "Equinix", "Microsoft", "Meta", "Iron Mountain", "Akamai", "Dell", "Arista"]
        items = [(n, min(100 * C[n]["capex"], 240), GROUP_COL[C[n]["group"]], f"{100 * C[n]['capex']:.0f}¢") for n in names]
        rows = hbars(items, max_value=250, x0=-0.6, top=2.5, row=0.52, length=6.0, size=15, bar_h=0.32)
        hd = tx("Capital spending per dollar of revenue, latest fiscal year", 20, WHITE, bold=True).to_edge(UP, buff=0.35)
        src = source("Forms 10-K via SEC company facts; capital spending over revenue; bars above 240 cents cut short", size=12)
        beat(self,
             "Who is doing the building? <bookmark mark='a'/> The new AI landlords and clouds spend several times their "
             f"revenue: Applied Digital {100 * C['Applied Digital']['capex']:.0f} cents for every dollar it took in, CoreWeave "
             f"{100 * C['CoreWeave']['capex']:.0f}. <bookmark mark='b'/> Oracle most of a dollar, Equinix about half, Microsoft "
             "and Meta about a third. <bookmark mark='c'/> And the companies that sell them the equipment spend almost nothing "
             "on buildings and machines of their own: a few cents in the dollar at Dell and Arista. The builders carry the "
             "risk; the suppliers are paid on delivery.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:2]), VGroup(*rows[2:8]), VGroup(*rows[8:])])

    def beyond(self):
        B = R["beyond"]
        X = R["beyond_x"]
        rows = [["", "home", "what it does", "revenue", "profit per $"]]
        cols = [None]
        for b in B:
            c = AI if b["group"] == "ai" else GROUP_COL[b["group"]]
            rows.append([b["name"], b["home"], b["what"], f"${b['rev']:.2f}bn" if b["rev"] < 1 else f"${b['rev']:.1f}bn",
                         f"{100 * b['margin']:.1f}c"])
            cols.append([c, GREY_A, GREY_A, c, PROFIT if b["margin"] > 0 else LOSS])
        t = table(rows, col_x=[-6.7, -3.4, -1.3, 3.3, 5.2], top=2.3, row_h=0.62, size=15, colors=cols)
        hd = head("Beyond America: leaders elsewhere, latest fiscal year, in dollars", 20)
        foot = tx("operating income per dollar of revenue (Alibaba Cloud: adjusted EBITA, the measure Alibaba reports for it)", 13,
                  GREY_B).to_edge(DOWN, buff=0.75)
        src = source("Forms 20-F of Alibaba (year to March 2026), GDS and Nebius (2025) and Sify (year to March 2026); SAKURA "
                     "internet's results to March 2026; converted at H.10 average rates", size=11)
        idx = {b["name"]: i + 1 for i, b in enumerate(B)}
        beat(self,
             "That chart is American, because it is built from filings made to America's securities regulator. Here are "
             "five companies from elsewhere, each one's latest year turned into dollars. <bookmark mark='a'/> China's largest "
             f"public cloud is Alibaba's: its revenue grew by about a third, and it kept about {100 * B[0]['margin']:.0f} cents of each "
             "dollar on Alibaba's own measure, about a quarter of what AWS keeps. China's landlords had a harder year: GDS wrote "
             "down some of its halls by about a seventh of a year's revenue, blaming lower prices and slower move-ins, and "
             "ended with a small operating loss. <bookmark mark='b'/> Nebius, an AI cloud based in Amsterdam, "
             f"spent nearly {X['nb_capex']:.0f} dollars on equipment for every dollar it took in, and lost more than it sold; a "
             "five-year contract with Microsoft is worth up to about "
             f"{X['nb_msft']:.0f} billion dollars. <bookmark mark='c'/> In Japan, SAKURA internet, chosen as one of the "
             "suppliers of the government's cloud, slipped into a small operating loss as the depreciation on its AI chips "
             "and the cost of its hiring rose. "
             "<bookmark mark='d'/> And India's Sify, which says it opened the country's first commercial data centre in 2000, "
             "keeps about seven cents, with a third of the capacity it has built not yet in operation. Everywhere the pattern of this chapter "
             "holds: the builders spend first and hope the tenants follow.",
             base=[t[0], hd, foot, src],
             steps=[VGroup(t[idx["Alibaba Cloud"]], t[idx["GDS"]]), t[idx["Nebius"]], t[idx["SAKURA internet"]], t[idx["Sify"]]])

    def map(self):
        cols = [("Clouds", GROUP_COL["cloud"], ["Amazon Web Services", "Microsoft Azure", "Google Cloud", "Oracle", "Alibaba Cloud",
                                                "Huawei Cloud", "Tencent Cloud", "SAKURA internet"]),
                ("AI clouds", AI, ["CoreWeave", "Nebius", "Lambda"]),
                ("Landlords", GROUP_COL["landlord"], ["Equinix", "Digital Realty", "NTT Data", "GDS", "Sify", "Iron Mountain",
                                                     "Applied Digital"]),
                ("Equipment", GROUP_COL["equipment"], ["Nvidia (Part 15)", "Dell", "Super Micro", "HPE", "Arista", "Cisco", "Ciena",
                                                       "Vertiv", "Schneider Electric"]),
                ("Networks", GROUP_COL["network"], ["Cloudflare", "Akamai", "submarine-cable owners"]),
                ("Power", GROUP_COL["power"], ["Constellation", "Vistra", "the utilities (Part 13)"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.3, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Huawei, Tencent, Lambda, NTT Data, Nvidia and Schneider "
                  "Electric", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Every name on one page. <bookmark mark='a'/> The clouds, with China's own three, Alibaba, Huawei and Tencent, "
             "serving a market the American clouds barely reach, and Japan's SAKURA. <bookmark mark='b'/> The new AI clouds. "
             "<bookmark mark='c'/> The landlords, with Japan's NTT, China's GDS and India's Sify. <bookmark mark='d'/> The "
             "equipment makers, including the chip designer Nvidia, which Part 15 met and Part 42 returns to, and the power and "
             "cooling suppliers. <bookmark mark='e'/> The networks, including the cables under the oceans. <bookmark mark='f'/> "
             "And the power companies. Where data may be stored is now politics too: rules that keep citizens' data at home "
             "mean more halls, nearer the people they serve.",
             base=[head("The map of the business"), note], steps=list(gr))
