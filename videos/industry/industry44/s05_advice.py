from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Advice(VoiceoverScene):
    def construct(self):
        card(self, 4, "Advice: fees through the cycle", "Who pays for advice on a merger, and why does it come and go?",
             "Chapter four. Advice. A company that wants to buy another, or to sell itself, hires a bank to advise it.",
             lit=("unit", "change"))
        self.deal()
        self.cycle()
        self.advisory()
        self.boutiques()
        self.people()
        self.lesson()

    def deal(self):
        a = VGroup(draw.bank_building(1.5, color=ADV, sign="BUYER"), tx("the buyer and its bankers", 14, ADV, bold=True)).arrange(DOWN, buff=0.15)
        b = VGroup(draw.bank_building(1.5, color=STAFF, sign="TARGET"), tx("the seller and its bankers", 14, STAFF, bold=True)).arrange(DOWN, buff=0.15)
        row = VGroup(a, b).arrange(RIGHT, buff=4.0).move_to([0, 0.8, 0])
        arr = DoubleArrow(a.get_right(), b.get_left(), color=GREY_B, buff=0.3)
        jobs = VGroup(tx("what is it worth?  who else might bid?  how to pay: cash, shares, debt?", 16, WHITE),
                      tx("a small fee to start, most of it only if the deal closes", 17, UW, bold=True)).arrange(DOWN, buff=0.3).move_to([0, -1.6, 0])
        tag = estimate_tag("a simplified description; Chapter 8 reads the fees in one real merger", size=12)
        beat(self,
             "<bookmark mark='a'/> In a takeover each side hires advisers. <bookmark mark='b'/> They value the company, look for "
             "other bidders, negotiate the price and work out how to pay for it. <bookmark mark='c'/> And they are paid mostly if, "
             "and only if, the deal is done.",
             base=[tag], steps=[VGroup(row, arr), jobs[0], jobs[1]])

    def cycle(self):
        A = R["advice"]
        ib = A["ibfees"]
        items = [(str(y), v, (LOSS if y in (2022, 2023) else UW), f"{v:.1f}") for y, v in ib.items()]
        items.append(("2026, 9 months", A["ib9m26"], ADV, f"{A['ib9m26']:.1f}"))
        bars = vbars(items, base_y=-2.2, height=3.7, width=0.8, gap=0.32, size=14, max_value=15)
        bars.move_to([0, -0.4, 0])
        hd = tx("Goldman Sachs's investment banking fees, $ billion a year", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("The Goldman Sachs Group, Forms 10-K for 2019, 2022 and 2025 and 10-Q to September 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Advice and underwriting rise and fall with confidence. Goldman's fees ran at about "
             f"{ib[2017]:.0f} billion dollars a year before the pandemic. <bookmark mark='b'/> In 2021, with money cheap and "
             f"companies listing and buying, they reached {ib[2021]:.0f} billion. <bookmark mark='c'/> When rates rose they "
             f"more than halved, to about {ib[2023]:.0f} billion in 2023. <bookmark mark='d'/> In the first nine months of 2026 they were "
             f"already {A['ib9m26']:.1f} billion.",
             base=[hd, src], steps=[VGroup(*bars[:3]), VGroup(*bars[3:5]), VGroup(*bars[5:7]), VGroup(*bars[7:])])

    def advisory(self):
        A = R["advice"]
        ad = {y: v for y, v in A["advisory"].items()}
        ib = {y: v for y, v in A["ibfees"].items()}
        uw = {y: ib[y] - ad[y] for y in ib}
        ch = line_chart({"advice": (ad, ADV), "underwriting": (uw, UW)}, x=(2017, 2025), y=(0, 9), xticks=list(range(2017, 2026, 2)),
                        yticks=[0, 3, 6, 9], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="Goldman Sachs, $ billion a year", width=8.6, height=4.3, center=(-1.2, -0.45),
                        nudge={"advice": 0.2, "underwriting": -0.2})
        src = source("The Goldman Sachs Group, Forms 10-K for 2019, 2022 and 2025", size=12)
        L, Lb = ch.lines, ch.labels
        assert uw[2022] < uw[2021] / 3   # 'more than two-thirds'
        beat(self,
             f"<bookmark mark='a'/> Advice is the steadier part: between {min(ad.values()):.1f} and {max(ad.values()):.1f} "
             "billion a year. <bookmark mark='b'/> Underwriting swings harder, because when markets fall companies simply stop "
             "raising money: it fell by more than two-thirds from 2021 to 2022.",
             base=[ch.frame, src], steps=[VGroup(L["advice"], Lb["advice"]), VGroup(L["underwriting"], Lb["underwriting"])])

    def boutiques(self):
        F = [b for b in R["advice"]["firms"] if b["ratio"]]
        F.sort(key=lambda b: -b["ratio"])
        def name(b):
            return b["name"] if b["year"] == 2025 else f"{b['name']} (FY{b['year']})"
        items = [(name(b), b["ratio"], GROUP_COL["boutique"] if b["ticker"] not in ("GS", "MS") else GROUP_COL["bulge"],
                  f"{b['ratio']:.0f}%") for b in F]
        rows = hbars(items, max_value=80, x0=0.6, top=2.0, row=0.62, length=5.4, size=17, bar_h=0.4)
        hd = tx("Pay as a share of revenue, latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Forms 10-K via SEC company facts (compensation over revenue net of interest expense)", size=12)
        gs = next(b for b in F if b["ticker"] == "GS")
        ev = next(b for b in F if b["ticker"] == "EVR")
        beat(self,
             "Advice needs no balance sheet, so small firms can sell it too. <bookmark mark='a'/> The advisory boutiques, firms "
             f"that sell only advice, such as Evercore, Lazard, PJT Partners and Houlihan Lokey, pay their people about two-thirds of what they take in: "
             f"Evercore {ev['ratio']:.0f} per cent. <bookmark mark='b'/> Goldman Sachs pays {gs['ratio']:.0f} per cent. A boutique "
             "has almost nothing but its people; a large bank's revenue also pays for its capital, its systems and its "
             "trading floors.",
             base=[rows.axis, hd, src], steps=[rows[:5], rows[5:]])

    def people(self):
        F = {b["ticker"]: b for b in R["advice"]["firms"]}
        assert R["three"]["gs"]["adv"] > F["EVR"]["revenue"] and 0.7 < R["three"]["ms"]["adv"] / F["EVR"]["revenue"] < 0.8
        c = stat_cards([(bn(F["EVR"]["revenue"], 2), "Evercore's revenue, 2025", GROUP_COL["boutique"]),
                        (bn(R["three"]["gs"]["adv"], 2), "Goldman Sachs's advisory fees alone", GROUP_COL["bulge"]),
                        (bn(R["three"]["ms"]["adv"], 2), "Morgan Stanley's", GROUP_COL["bulge"])], y=0.4, size=40, span=12)
        note = tx("in this series' reading, advice is sold by senior people with relationships, and they can walk", 17, STOCK,
                  bold=True).to_edge(DOWN, buff=1.0)
        src = source("Evercore, Morgan Stanley and The Goldman Sachs Group, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The largest boutique in this film, Evercore, took in {F['EVR']['revenue']:.1f} billion dollars in 2025. "
             "<bookmark mark='b'/> Goldman's advice alone brought in more than that; <bookmark mark='c'/> Morgan Stanley's, about "
             "three-quarters as much. <bookmark mark='d'/> The product is senior bankers with "
             "relationships and judgement, and they can leave and take the clients with them. That is why the boutiques pay so "
             "much of their revenue to their people.",
             base=[src], steps=list(c) + [note])

    def lesson(self):
        lines = [("advice is paid mostly on success", ADV),
                 ("underwriting dries up when markets fall", UW),
                 ("fees swing two to one through the cycle", LOSS),
                 ("the product is people, so the people keep most of it", STAFF)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "Advice, then, in four lines. <bookmark mark='a'/> It is paid mostly when the deal succeeds. <bookmark mark='b'/> Underwriting dries up "
             "when markets fall. <bookmark mark='c'/> The fees swing two to one through the cycle. <bookmark mark='d'/> And the "
             "product is people, so the people keep most of the money.",
             base=[head("Advice"), tag], steps=list(g))
