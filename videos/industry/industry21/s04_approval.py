from __future__ import annotations

from videos.industry.industry21.common import *  # noqa: F403


class Approval(VoiceoverScene):
    def construct(self):
        card(self, 3, "Two roads to market", "How does a new device reach a hospital?",
             "Chapter three. Two roads to market. A new drug must prove itself in years of trials. Most new devices do not. "
             "Why?", lit=("make", "moat"))
        self.roads()
        self.counts()
        self.panels()
        self.recalls()

    def roads(self):
        def road(x, title, lines, col, icon):
            body = VGroup(tx(title, 19, col, bold=True), *[tx(t, 14, WHITE) for t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            icon.scale_to_fit_height(0.9)
            inner = VGroup(icon, body).arrange(DOWN, buff=0.22)
            panel = RoundedRectangle(corner_radius=0.12, width=3.9, height=inner.height + 0.5, stroke_color=col, stroke_width=1.5,
                                     fill_color="#161B24", fill_opacity=1)
            bar = Rectangle(width=3.9, height=0.08, stroke_width=0, fill_color=col, fill_opacity=1)
            g = VGroup(panel, inner).move_to([x, 0.55, 0])
            bar.next_to(panel, UP, buff=0).match_x(panel)
            return VGroup(g, bar)

        same = VGroup(draw.pacemaker(0.5), tx("=", 26, DEVICE, bold=True), draw.pacemaker(0.5)).arrange(RIGHT, buff=0.15)
        k = road(-4.35, "510(k): clearance", ["substantially equivalent", "to a device already sold", "most devices take it"],
                 DEVICE, same)
        new = VGroup(draw.glucose_sensor(0.3), tx("new", 20, PRICE, bold=True)).arrange(RIGHT, buff=0.15)
        d = road(0, "De Novo", ["a new kind of device,", "low or moderate risk,", "nothing to compare it to"], PRICE, new)
        p = road(4.35, "Premarket approval (PMA)", ["safe and effective,", "usually with clinical studies", "e.g. heart valves, defibrillators"],
                 BAD, VGroup(draw.flask(0.9, BAD), draw.pacemaker(0.5)).arrange(RIGHT, buff=0.2))
        n = 60
        ramp = VGroup(*[Rectangle(width=11.6 / n, height=0.16, stroke_width=0,
                                  fill_color=interpolate_color(ManimColor(GOOD), ManimColor(BAD), i / (n - 1)), fill_opacity=0.9)
                        for i in range(n)]).arrange(RIGHT, buff=0).move_to([0, -2.05, 0])
        cls = VGroup(*[tx(t, 13, GREY_A).move_to([x, -2.4, 0]) for t, x in
                       (("Class I: most need no premarket review", -4.2), ("Class II: mostly 510(k); new kinds by De Novo", 0),
                        ("Class III: mostly PMA", 4.6))])
        ends = VGroup(tx("lower risk", 14, GOOD).next_to(ramp, UP, buff=0.1).align_to(ramp, LEFT),
                      tx("higher risk: harder road", 14, BAD, bold=True).next_to(ramp, UP, buff=0.1).align_to(ramp, RIGHT))
        src = source("US Food and Drug Administration: premarket notification 510(k), premarket approval and De Novo "
                     "classification", size=12)
        beat(self,
             "In America a device reaches the market by one of two main roads. <bookmark mark='a'/> Most use the 510(k): "
             "the maker shows the FDA that its device is substantially equivalent to one already legally on the market, "
             "the predicate: used for the same purpose, and as safe and as effective. Then the device is cleared. <bookmark mark='b'/> Devices of the highest risk, such as many heart valves and "
             "implanted defibrillators, need premarket approval, which usually requires clinical studies showing they are "
             "safe and effective. <bookmark mark='c'/> And a new kind of device of low or moderate risk, with nothing to "
             "compare it to, can take a third road, the De Novo request. <bookmark mark='d'/> The higher the risk, the "
             "harder the road.",
             base=[src, cls], steps=[k, p, d, [ramp, ends]])

    def counts(self):
        F = R["fda"]
        sq = 0.13

        def grid(n, cols, color, x, y):
            return VGroup(*[Square(sq * 0.85, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(
                [x + sq * (i % cols), y - sq * (i // cols), 0]) for i in range(n)])
        g1 = grid(round(F["k510_5"] / 10), 30, DEVICE, -6.0, 2.0)
        g2 = grid(max(1, round(F["denovo_5"] / 10)), 30, PRICE, 0.8, 2.0)
        g3 = grid(max(1, round(F["pma_5"] / 10)), 30, BAD, 3.6, 2.0)
        l1 = tx(f"510(k) clearances: {F['k510_5']:,.0f} a year", 17, DEVICE, bold=True).next_to(g1, DOWN, buff=0.25)
        l2 = tx(f"De Novo: {F['denovo_5']:.0f}", 17, PRICE, bold=True).next_to(g2, DOWN, buff=0.25)
        l3 = tx(f"new PMAs: {F['pma_5']:.0f}", 17, BAD, bold=True).next_to(g3, DOWN, buff=0.25)
        key = tx("each square: ten decisions, average of 2021-2025", 15, GREY_A).to_edge(DOWN, buff=0.9)
        src = source("US Food and Drug Administration via openFDA: 510(k), De Novo and original PMA decisions by year", size=12)
        beat(self,
             f"Count them. <bookmark mark='a'/> From 2021 to 2025 the FDA cleared about {F['k510_5']:,.0f} devices a year "
             "by comparison. <bookmark mark='b'/> It granted about "
             f"{F['denovo_5']:.0f} De Novo requests a year, <bookmark mark='c'/> and approved about {F['pma_5']:.0f} "
             "entirely new high-risk devices. For every device that had to prove itself from scratch, about a hundred "
             "came to market by comparison with something already there. That is one reason devices change by small steps: "
             "each new model is cleared against the last. Every one of these decisions is public, in the FDA's own "
             "records.",
             base=[key, src], steps=[[g1, l1], [g2, l2], [g3, l3]])

    def panels(self):
        F = R["fda"]
        top = sorted(F["panels"].items(), key=lambda kv: -kv[1])[:8]
        items = [(k, v, DEVICE, f"{v}") for k, v in top]
        rows = hbars(items, x0=-0.6, top=2.2, row=0.58, length=6.0, size=16, bar_h=0.36)
        src = source("US Food and Drug Administration via openFDA: 510(k) clearances in 2025 by review panel", size=12)
        beat(self,
             "Where do they come from? Sort a year's clearances by the medical specialty the FDA files them under. "
             f"<bookmark mark='a'/> In 2025 radiology led, with {top[0][1]}: scanners and the software that reads their "
             "images. <bookmark mark='b'/> Then orthopedics: screws, plates, joints. <bookmark mark='c'/> General and "
             "plastic surgery, and the heart. <bookmark mark='d'/> Down to dental, neurology and the hospital's general "
             "supplies. Some radiology clearances are programs, not machines: software that reads an image can itself "
             "be a medical device.",
             base=[rows.axis, head("510(k) clearances in 2025, by review panel"), src],
             steps=[rows[0], rows[1], VGroup(rows[2], rows[3]), VGroup(*rows[4:])])

    def recalls(self):
        F = R["fda"]
        rc = F["recall_c1"]
        items = [(str(y)[2:], v, BAD, f"{v}") for y, v in sorted(rc.items())]
        bars_ = vbars(items, base_y=-2.3, height=3.6, width=0.55, gap=0.22, size=12)
        note = tx("Class I: a reasonable probability of serious harm or death", 16, BAD, bold=True).to_edge(UP, buff=0.9)
        src = source("US Food and Drug Administration via openFDA: device recall enforcement reports, Class I, by report date",
                     size=12)
        hi = max(rc, key=rc.get)
        beat(self,
             "The other end of the road is the recall. <bookmark mark='a'/> The FDA classes the most serious recalls as "
             "Class I: a reasonable probability that using the product will cause serious harm or death. "
             "<bookmark mark='b'/> Counted by the products named in its reports, Class I recalls have swung between "
             f"about {min(rc.values())} and {rc[hi]} a year since 2012. <bookmark mark='c'/> One recall can name many "
             f"products: in 2023 a single recall named {F['c1_max']}. "
             "A device cleared by comparison is watched after it is sold.",
             base=[head("Products in Class I device recalls, by year"), src], steps=[note, VGroup(*bars_[:7]), VGroup(*bars_[7:])])
