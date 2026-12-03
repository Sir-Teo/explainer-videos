from __future__ import annotations

from videos.industry.industry28.common import *  # noqa: F403

OFFSET = {"Delta": UP, "United": DOWN, "American": DOWN, "Southwest": DOWN, "LATAM": UP, "Alaska": DOWN, "Ryanair": UP,
          "JetBlue": DOWN, "AerCap": UP, "SkyWest": UP, "Frontier": DOWN, "Copa": UP, "Air Lease": UP, "Sabre": DOWN,
          "Allegiant": UP}


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 13, "The landscape, November 2026", "Who flies, who rents and who keeps the most?",
             "Chapter thirteen. The landscape, as of November 2026. America's airlines, the largest groups of Europe, Asia "
             "and the Gulf, and the lessors, by size and by what they keep.", lit=("moat", "change"))
        self.four()
        self.world()
        self.scatter()
        self.map()

    def four(self):
        L = R["landscape"]
        items = [(n, v, SKY if i < 4 else FUEL, f"${v:.1f}bn") for i, (n, v) in enumerate(L["us_rev"])]
        rows = hbars(items, max_value=66, x0=-0.6, top=2.2, row=0.58, length=6.4, size=16, bar_h=0.34)
        lab = tx("revenue, 2025: America's listed airlines that sell their own tickets", 17, GREY_A).to_edge(UP, buff=0.6)
        tot = tx(f"the four largest: {100 * L['top4']:.0f}% of the eight's revenue", 19, SKY, bold=True).to_edge(DOWN, buff=0.9)
        src = source("Forms 10-K via SEC company facts; Alaska Air Group, Form 10-K for 2025; Spirit filed no 2025 revenue in this form; SkyWest flies for the majors", size=12)
        beat(self,
             "First, who is big. <bookmark mark='a'/> Four airlines dominate America: Delta, United, American and "
             f"Southwest. <bookmark mark='b'/> Then Alaska, which bought Hawaiian, JetBlue, Frontier and Allegiant. "
             f"<bookmark mark='c'/> Of the revenue of these eight, the four largest took {100 * L['top4']:.0f} per cent in "
             "2025. Alaska's purchase of Hawaiian, in 2024, was only the latest of the mergers that have left a few airlines "
             "with most of America's flying.",
             base=[rows.axis, lab, src], steps=[VGroup(*rows[:4]), VGroup(*rows[4:]), tot])

    def world(self):
        W = R["landscape"]["world"]
        RC = {"America": SKY, "Europe": FUEL, "China": BAD, "Japan": CARD, "Korea": CARD, "Gulf": BIZ}
        items = [(n, rev, RC[reg], f"${rev:.0f}bn") for n, reg, rev, m, fy in W]
        top, row = 2.3, 0.33
        rows = hbars(items, max_value=66, x0=-1.4, top=top, row=row, length=5.2, size=13, bar_h=0.22)
        kept = VGroup(*[tx(f"{m:.0f}c", 13, GOOD if m >= 5 else (ALL if m >= 0 else BAD), bold=True).move_to([5.6, top - row * i, 0])
                        for i, (_, _, _, m, _) in enumerate(W)])
        hl = tx("revenue, latest year, US$", 13, GREY_B).move_to([0.9, top + 0.42, 0])
        hr = tx("kept per $1", 13, GREY_B).move_to([5.6, top + 0.42, 0])
        hd = tx("The largest airline groups, by region", 20, WHITE, bold=True).to_edge(UP, buff=0.3)
        F = R["four"]
        india = VGroup(tx(f"India: IndiGo carries {F['indigo']:.0f}% of domestic passengers", 15, LEISURE, bold=True),
                       tx("its accounts are not on this chart", 13, GREY_B)).arrange(DOWN, buff=0.06).move_to([-3.6, -2.75, 0])
        src = source("annual reports and Forms 10-K and 20-F for 2025 (Emirates and Japan Airlines: year to March 2026; Ryanair: "
                     "year to March 2025); converted at the Federal Reserve's average rates (H.10); the dirham at its fixed 3.67; "
                     "DGCA, domestic traffic, Jan-Oct 2025", size=11)

        def pick(*regions):
            return VGroup(*[VGroup(rows[i], kept[i]) for i, w in enumerate(W) if w[1] in regions])
        beat(self,
             "How do America's airlines compare with the rest of the world? This chart sets the largest groups of each "
             "region side by side, in dollars, with what each kept from a dollar of revenue. <bookmark mark='a'/> America's "
             "three biggest lead on size, and Delta keeps the most of them. <bookmark mark='b'/> Europe has three groups of "
             "almost the same size, Lufthansa, IAG and Air France-KLM, each built by merging national airlines across "
             "borders. Ryanair, far smaller, keeps more of each dollar than any of them. <bookmark mark='c'/> China's three "
             "state-controlled groups are each about as big as Southwest, and kept next to nothing. <bookmark mark='d'/> "
             "Japan Airlines, and Korean Air, now with Asiana, are smaller and steadier. <bookmark mark='e'/> And Emirates, "
             "one airline from one city, is bigger than Southwest and kept fifteen cents in the dollar, more than any group "
             "on the chart. <bookmark mark='f'/> India's leader is missing: IndiGo's accounts could not be reached for this "
             "film, but by the regulator's count it carries nearly two of every three passengers flying within India.",
             base=[rows.axis, hl, hr, hd, src], steps=[pick("America"), pick("Europe"), pick("China"), pick("Japan", "Korea"),
                                                      pick("Gulf"), india])

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v) + 0.5
        pa = viz.plot_axes([0.0, 2.5], [-0.2, 0.3], x_length=10.0, y_length=4.9, xticks=[lx(1), lx(3), lx(10), lx(30), lx(60)],
                           yticks=[-0.2, -0.1, 0, 0.1, 0.2, 0.3], xfmt=lambda v: f"${10 ** (v - 0.5):.0f}bn",
                           yfmt=lambda v: f"{100 * v:.0f}%", ylabel="net income per dollar of revenue, median of the last five years",
                           size=13).move_to([-0.3, -0.5, 0])
        zero = DashedLine(pa.ax.c2p(0, 0), pa.ax.c2p(2.5, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        xl = tx("revenue, latest year (log scale; Ryanair in euros)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.03 * np.sqrt(c["rev"] / 10)
            d = Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=r, color=col, fill_opacity=0.85)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["network", "lowcost", "ulcc", "regional", "foreign", "lessor", "systems"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Airlines: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K and 20-F via SEC company facts; Spirit's filed net income is mis-scaled and left out", size=12)
        g = {c["name"]: c for c in C}
        steps = [groups["network"], VGroup(groups["lowcost"], groups["ulcc"], groups["regional"]), groups["foreign"],
                 VGroup(groups["lessor"], groups["systems"])]
        beat(self,
             "Now take the companies that report to America's securities regulator, and look over five years, which "
             "include the pandemic's tail. <bookmark mark='a'/> The big American network airlines kept a few cents of each "
             f"dollar, Delta about {100 * g['Delta']['margin']:.0f}, American close to nothing. <bookmark mark='b'/> The "
             "low-cost and ultra-low-cost airlines sit around zero or below it. <bookmark mark='c'/> From abroad, Copa, "
             "the Panamanian network airline, and Ryanair keep well above ten cents. <bookmark mark='d'/> And at the top, "
             f"the lessors: AerCap about {100 * g['AerCap']['margin']:.0f} cents. The owners of the planes keep more than "
             "the airlines that fly them, wherever the airline is.",
             base=[pa, zero, xl, hd, key, src], steps=steps)

    def map(self):
        cols = [("Network airlines", GROUP_COL["network"], ["Delta", "United", "American", "Lufthansa", "IAG", "Air France-KLM",
                                                            "China's big three", "JAL and ANA", "Korean Air", "Air India",
                                                            "Emirates", "Qatar", "Turkish"]),
                ("Low-cost", GROUP_COL["lowcost"], ["Southwest", "Ryanair", "easyJet", "IndiGo", "AirAsia", "JetBlue"]),
                ("Ultra-low-cost", GROUP_COL["ulcc"], ["Spirit", "Frontier", "Allegiant", "Wizz Air"]),
                ("Lessors", GROUP_COL["lessor"], ["AerCap", "Air Lease", "SMBC Aviation Capital", "BOC Aviation"]),
                ("Airports", GROUP_COL["foreign"], ["Aena", "Fraport", "Heathrow", "ADP"]),
                ("Booking systems", GROUP_COL["systems"], ["Amadeus", "Sabre", "Travelport"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only, not measured in this chapter: Qatar, Turkish, ANA, Air India, easyJet, AirAsia, Wizz Air, SMBC, "
                  "BOC Aviation, the airports and Travelport; Amadeus is measured in chapter eight", 13,
                  GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Who does what, around the world? <bookmark mark='a'/> Network airlines, which feed their hubs from every "
             "direction, in America, Europe, Asia and the Gulf. <bookmark mark='b'/> Low-cost airlines, the challengers "
             "of chapter nine. <bookmark mark='c'/> Ultra-low-cost ones, which sell a bare seat and charge for everything "
             "else. <bookmark mark='d'/> The lessors, who own the planes. <bookmark mark='e'/> The "
             "airports, which own the runways and the slots. <bookmark mark='f'/> And the booking systems through which "
             "agents sell the seats. The pattern repeats in every country: a few large network airlines, low-cost challengers "
             "on the short routes, and the lessors, airports and booking systems taking their share from all of them.",
             base=[head("The map of the business"), note], steps=list(gr))
