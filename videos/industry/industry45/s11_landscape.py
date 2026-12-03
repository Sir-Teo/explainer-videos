from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the insurers, and which earn the most on their capital?",
             "Chapter nine. The landscape, as of November 2026: car and home insurers, commercial insurers, reinsurers, life "
             "insurers, the brokers and two newcomers.", lit=("moat", "change"))
        self.premiums()
        self.returns()
        self.brokers()
        self.world()

    def premiums(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["premiums"] and c["group"] in ("pc", "re", "life")], key=lambda c: -c["premiums"])[:12]
        items = [(c["name"], c["premiums"], GROUP_COL[c["group"]], bn(c["premiums"], 1)) for c in C]
        rows = hbars(items, max_value=90, x0=0.4, top=2.4, row=0.42, length=5.8, size=14, bar_h=0.28)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in ("pc", "re", "life")]).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.9)
        hd = tx("Premiums earned, 2025 (Berkshire Hathaway reports its insurers separately)", 20, WHITE, bold=True).to_edge(UP, buff=0.45)
        src = source("Forms 10-K via SEC company facts (premiums earned, net)", size=12)
        beat(self,
             f"<bookmark mark='a'/> By premiums, Progressive is the largest here, at {C[0]['premiums']:.0f} billion dollars, "
             f"then {C[1]['name']}, {C[2]['name']} and {C[3]['name']}. Berkshire reports its insurers separately; GEICO alone "
             f"earned {R['float']['geico']['prem']:.0f} billion. <bookmark mark='b'/> Below them come the commercial insurers, "
             "the reinsurers and the life insurers, whose premiums are only part of their business.",
             base=[rows.axis, hd, key, src], steps=[rows[:4], rows[4:]])

    def returns(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["group"] in ("pc", "re", "life", "new")], key=lambda c: -c["roe"])
        items = [(c["name"], max(100 * c["roe"], -40), GROUP_COL[c["group"]], f"{100 * c['roe']:.0f}%") for c in C]
        rows = hbars(items, max_value=40, x0=0.6, top=2.5, row=0.3, length=4.6, size=12, bar_h=0.2)
        hd = tx("Profit over shareholders' equity, median of the last five years", 20, WHITE, bold=True).to_edge(UP, buff=0.45)
        src = source("Forms 10-K via SEC company facts (net income over year-end shareholders' equity, median of 2021-2025)", size=12)
        g = {c["name"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> On the owners' money, the best of them earn about twenty per cent over five years: Aflac, "
             f"Progressive at {100 * g['Progressive']['roe']:.0f}, the specialty insurers W. R. Berkley and Arch. Most earn "
             f"between ten and fifteen. <bookmark mark='b'/> The two newcomers, Lemonade and Root, which sell renters' and car "
             "insurance through apps, have lost money in most of those years: an app is cheap to build; a well-priced book of "
             "risks is not.",
             base=[rows.axis, hd, src], steps=[rows[:len(rows) - 2], rows[len(rows) - 2:]])

    def brokers(self):
        Lm = R["landscape"]["mmc"]
        B = [c for c in R["landscape"]["companies"] if c["group"] == "broker"]
        items = [(c["name"], c["revenue"], GROUP_COL["broker"], bn(c["revenue"], 1)) for c in sorted(B, key=lambda c: -c["revenue"])]
        rows = hbars(items, max_value=30, x0=0.4, top=1.6, row=0.8, length=5.4, size=17, bar_h=0.45)
        hd = tx("The brokers: revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"Marsh McLennan: {bn(Lm['op'], 1)} of operating income, with more than {Lm['staff']:,} people", 16, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("Forms 10-K via SEC company facts; Marsh McLennan, Form 10-K for 2025", size=12)
        beat(self,
             "Between the customer and the insurer stand the brokers, who place large companies' risks with insurers and are paid "
             f"commissions and fees, with no claims to pay. <bookmark mark='a'/> The largest, Marsh McLennan, took in "
             f"{Lm['rev']:.0f} billion dollars last year and kept {100 * Lm['op'] / Lm['rev']:.0f} per cent as operating "
             "income. <bookmark mark='b'/> Aon, Gallagher and WTW follow. In this series' reading, the brokers are the toll "
             "collectors of insurance, the subject of Part 49.",
             base=[rows.axis, hd, src, note], steps=[rows[:1], rows[1:]])

    def world(self):
        names = [("Lloyd's", "a market of syndicates in London", CAT), ("Munich Re, Swiss Re", "the largest reinsurers", RE),
                 ("Allianz, AXA, Zurich", "Europe's composite insurers", PREM), ("Ping An, China Life", "China's giants", LIFE),
                 ("LIC of India, Japan Post Insurance", "state-owned life insurers", STOCK)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 15, GREY_A)).arrange(RIGHT, buff=0.35) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.0, 0])
        tag = estimate_tag("this series' map; these firms do not file with the SEC, so their figures are not shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Outside America, the map changes. Lloyd's of London, the old coffee-shop market, is now a "
             "market of syndicates backed by capital from around the world. <bookmark mark='b'/> The largest reinsurers are "
             "German and Swiss. <bookmark mark='c'/> Europe's composites sell every kind of insurance. <bookmark mark='d'/> "
             "China's are among the largest life insurers anywhere, <bookmark mark='e'/> and in India and Japan the state still "
             "owns giants. None of them files accounts with the SEC, so this film shows their names but not their numbers.",
             base=[tag], steps=list(g))
