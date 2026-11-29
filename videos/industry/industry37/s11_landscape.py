from __future__ import annotations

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
             "The whole business in one picture. <bookmark mark='a'/> The clouds: AWS kept a median "
             f"{pc('AWS'):.0f} cents of each dollar over three years, Google Cloud {pc('Google Cloud'):.0f}, Oracle as a whole "
             f"{pc('Oracle'):.0f}, CoreWeave about nothing. <bookmark mark='b'/> Microsoft and Meta, whose own data centres run "
             f"their software and apps, {pc('Microsoft'):.0f} and {pc('Meta'):.0f}. <bookmark mark='c'/> The landlords, "
             f"Equinix {pc('Equinix'):.0f}, Digital Realty {pc('Digital Realty'):.0f}: property margins. <bookmark mark='d'/> The "
             f"equipment makers, from Dell at {pc('Dell'):.0f} cents, assembling servers, to Arista at {pc('Arista'):.0f}, selling "
             f"the switches that wire them together. <bookmark mark='e'/> The networks, Akamai and Cloudflare. "
             "<bookmark mark='f'/> And the power companies, Constellation and Vistra, now part of the same story.",
             base=[pa, xl, hd, key, zero, src],
             steps=[groups["cloud"], groups["builder"], groups["landlord"], groups["equipment"], groups["network"], groups["power"]])

    def intensity(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["Applied Digital", "CoreWeave", "Oracle", "Equinix", "Microsoft", "Meta", "Iron Mountain", "Akamai", "Dell", "Arista"]
        items = [(n, min(100 * C[n]["capex"], 240), GROUP_COL[C[n]["group"]], f"{100 * C[n]['capex']:.0f}¢") for n in names]
        rows = hbars(items, max_value=250, x0=-0.6, top=2.5, row=0.52, length=6.0, size=15, bar_h=0.32)
        hd = tx("Capital spending per dollar of revenue, latest fiscal year", 20, WHITE, bold=True).to_edge(UP, buff=0.35)
        src = source("Forms 10-K via SEC company facts; this series' ratio; bars above 240 cents cut short", size=12)
        beat(self,
             "Now measure who is building. <bookmark mark='a'/> The new AI landlords and clouds spend several times their "
             f"revenue: Applied Digital {100 * C['Applied Digital']['capex']:.0f} cents for every dollar it took in, CoreWeave "
             f"{100 * C['CoreWeave']['capex']:.0f}. <bookmark mark='b'/> Oracle {100 * C['Oracle']['capex']:.0f}, Equinix "
             f"{100 * C['Equinix']['capex']:.0f}, Microsoft and Meta about {100 * C['Microsoft']['capex']:.0f}. "
             f"<bookmark mark='c'/> And the companies that sell them the equipment spend almost nothing: Dell "
             f"{100 * C['Dell']['capex']:.0f} cents, Arista {100 * C['Arista']['capex']:.0f}. The builders carry the risk; the "
             "suppliers are paid on delivery.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:2]), VGroup(*rows[2:8]), VGroup(*rows[8:])])

    def map(self):
        cols = [("Clouds", GROUP_COL["cloud"], ["Amazon Web Services", "Microsoft Azure", "Google Cloud", "Oracle", "Alibaba Cloud",
                                                "Huawei Cloud", "Tencent Cloud"]),
                ("AI clouds", AI, ["CoreWeave", "Nebius", "Lambda"]),
                ("Landlords", GROUP_COL["landlord"], ["Equinix", "Digital Realty", "NTT Data", "Iron Mountain", "Applied Digital"]),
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
        note = tx("Names only where this film has not measured them: Alibaba, Huawei, Tencent, Nebius, Lambda, NTT Data, Nvidia "
                  "and Schneider Electric", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "And the map. <bookmark mark='a'/> The clouds, with China's own three, Alibaba, Huawei and Tencent, serving a "
             "market the American clouds barely reach. <bookmark mark='b'/> The new AI clouds. <bookmark mark='c'/> The "
             "landlords, with Japan's NTT. <bookmark mark='d'/> The equipment makers, including "
             "the chip designer Nvidia, which Part 15 met and Part 42 returns to, and the power and cooling suppliers. "
             "<bookmark mark='e'/> The networks, including the cables under the oceans. <bookmark mark='f'/> And the power "
             "companies. In this series' reading, where data may be stored is now also politics: Europe's rules and India's "
             "and China's push to keep their citizens' data at home all mean more halls, nearer the people they serve.",
             base=[head("The map of the business"), note], steps=list(gr))
