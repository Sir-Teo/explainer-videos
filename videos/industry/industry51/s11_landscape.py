from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry51.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, December 2026", "Who are the payers and the middlemen, at home and abroad?",
             "Chapter nine. The landscape, as of December 2026: the listed insurers and wholesalers, the payers that file no "
             "accounts, and who pays for care elsewhere.", lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.year()
        self.abroad()
        board_beat(self, PART)
        self.map()

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["revenue"]], key=lambda c: -c["revenue"])
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], bn(c["revenue"], 0)) for c in C]
        rows = hbars(items, max_value=470, x0=-0.8, top=2.25, row=0.42, length=6.4, size=14, bar_h=0.27)
        hd = tx("Revenue, latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[k]), tx(GROUP_NAME[k], 13, GROUP_COL[k])).arrange(RIGHT, buff=0.06)
                       for k in GROUP_COL]).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.75)
        src = source("Forms 10-K via SEC company facts (wholesalers' fiscal years end in March, June and September 2026)", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             "<bookmark mark='a'/> By revenue these are among the largest companies in America. UnitedHealth took in "
             f"{g['UNH']['revenue']:.0f} billion dollars; McKesson, the wholesaler of Part 33, and CVS are not far behind, and "
             "Cencora, Cigna and Cardinal each pass two hundred billion. <bookmark mark='b'/> Then come Elevance, Centene, "
             "Humana, Molina and Oscar, which live mostly on Medicaid, Medicare and the Marketplace. Revenue this large is "
             "mostly other people's money passing through: the claims and the drugs.",
             base=[rows.axis, hd, key, src], steps=[rows[:6], rows[6:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.1f}%") for c in C]
        rows = hbars(items, max_value=9, x0=-0.4, top=2.25, row=0.42, length=5.0, size=14, bar_h=0.27)
        hd = tx("Pre-tax income over revenue, median of the last five years", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             "<bookmark mark='a'/> And among the thinnest margins of any industry in these films. Over five years "
             f"UnitedHealth kept a median {g['UNH']['margin']:.1f} cents of pre-tax profit per revenue dollar, and it is the "
             "fattest bar here; <bookmark mark='b'/> the wholesalers kept about one cent or less, and Oscar lost money. "
             "Compare the sixty cents of Part 49's toll collectors: here, enormous flows of money pass through, and a sliver "
             "stays.",
             base=[rows.axis, hd, src], steps=[rows[:7], rows[7:]])

    def year(self):
        C = [c for c in R["landscape"]["companies"] if c["group"] != "wholesaler" and c["margin"] is not None and c["last"] is not None]
        items = [(c["name"], c["margin"], c["last"]) for c in sorted(C, key=lambda c: -c["margin"])]
        d = recolor(dumbbell(items, x=(-6, 9), center=(1.6, -0.4), width=7.0, height=4.2, xticks=[-6, -3, 0, 3, 6, 9],
                             xfmt=lambda v: f"{v:.0f}%", size=14), [IN if b >= a else OUT for _, a, b in items])
        hd = tx("2025 against the five-year median: pre-tax margin", 22, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Forms 10-K via SEC company facts; this series' ratios", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             "<bookmark mark='a'/> And 2025 was a hard year for nearly all the insurers. UnitedHealth's pre-tax margin fell "
             f"to {g['UNH']['last']:.1f} per cent; <bookmark mark='b'/> Centene wrote down {get('cn51.goodwill'):.1f} billion "
             "dollars of goodwill, the premium it had paid for companies it bought, and lost money; Humana, Molina and CVS "
             "kept barely a cent.",
             base=[d.frame, hd, src], steps=[d.rows[:2], d.rows[2:]])

    def abroad(self):
        P = R["landscape"]["payers"]
        order = sorted(P, key=lambda c: -P[c]["gov"])
        rows = VGroup()
        for i, c in enumerate(order):
            v = P[c]
            y = 2.3 - i * 0.36
            x = -2.2
            seg = VGroup()
            for share, col in ((v["gov"], GOV), (v["other"], PLAN), (v["oop"], OOP)):
                w = 7.0 * share / 100
                seg.add(Rectangle(width=max(w, 0.01), height=0.26, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([x + w / 2, y, 0]))
                x += w
            nm = tx(v["name"], 13, OUT if c == "USA" else WHITE, bold=c == "USA").next_to([-2.3, y, 0], LEFT, buff=0.1)
            rows.add(VGroup(nm, seg))
        key = VGroup(*[VGroup(Square(0.16, stroke_width=0, fill_color=c, fill_opacity=0.9), tx(t, 13, c)).arrange(RIGHT, buff=0.08)
                       for t, c in (("government and social insurance", GOV), ("private insurance and other", PLAN), ("out of pocket", OOP))]
                    ).arrange(RIGHT, buff=0.4).to_edge(DOWN, buff=0.7)
        hd = tx("Who pays for health care, share of current spending, latest year", 21, WHITE, bold=True).to_edge(UP, buff=0.25)
        src = source("WHO Global Health Expenditure Database via the World Bank; 'private and other' is this series' arithmetic", size=12)
        u = P["USA"]
        beat(self,
             "<bookmark mark='a'/> Abroad, governments and compulsory insurance pay most of the bill: in Japan, Britain and "
             "Germany around four-fifths. <bookmark mark='b'/> America is the outlier among rich countries: its government, "
             f"through Medicare, Medicaid and the rest, pays about {u['gov']:.0f} per cent, and private insurance and other "
             "private payers most of the remainder. Switzerland is the other exception: everyone must buy cover from "
             "regulated private insurers, which these figures count as private. And at the bottom of the chart, the poorer "
             "giants: in China patients pay about a third of the bill themselves, at the counter, and in India more still.",
             base=[hd, key, src], steps=[rows[:9], rows[9:]])

    def map(self):
        names = [("the Blue Cross and Blue Shield plans", "independent, many non-profit, the heirs of Baylor's plan", PATIENT),
                 ("Kaiser Permanente", "insurer, hospitals and doctors in one", IN),
                 ("Germany's statutory sickness funds", "regulated non-profit insurers that most Germans must join", GOV),
                 ("Ping An, Star Health", "private health insurers in China and India", PLAN),
                 ("the NHS", "Britain's single payer, which buys from its own hospitals", PBM)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            fit(row)
        tag = estimate_tag("this series' map: descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Some of the largest payers file no American accounts. The Blue Cross and Blue Shield "
             "plans, many of them non-profit, descend from the Baylor plan of Part 50. <bookmark mark='b'/> Kaiser Permanente "
             "is insurer, hospitals and doctors in one. <bookmark mark='c'/> Germany's statutory funds are regulated "
             "non-profit insurers that most Germans must join. <bookmark mark='d'/> Ping An and Star Health sell private "
             "health cover in China and India, alongside large public schemes. "
             "<bookmark mark='e'/> And Britain's NHS is a single payer buying mostly from its own hospitals.",
             base=[tag], steps=list(g))
