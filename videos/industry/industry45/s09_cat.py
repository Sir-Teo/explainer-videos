from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Cat(VoiceoverScene):
    def construct(self):
        card(self, 7, "Catastrophe and reinsurance", "Who insures the insurers when a storm hits everyone at once?",
             "Chapter seven. Catastrophe and reinsurance: the losses no pool can average away.", lit=("make", "change"))
        self.shared()
        self.layer()
        self.payout()
        self.fires()
        self.retreat()
        self.lesson()

    def shared(self):
        Ct = R["cat"]
        st = draw.storm(2.2).move_to([-3.6, 0.6, 0])
        houses = VGroup(*[draw.house(0.7, color=PREM) for _ in range(6)]).arrange(RIGHT, buff=0.15).move_to([-3.4, -1.2, 0])
        c = VGroup(tx(bn(Ct["all_cat"], 1), 40, CAT, bold=True), tx("Allstate's catastrophe losses, 2025", 15, GREY_A),
                   tx("about the same in 2023 and 2024", 15, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([3.2, 0.2, 0])
        src = source("The Allstate Corporation, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Chapter two's exception is the one that matters most for homes: a hailstorm, a hurricane or "
             "a wildfire hits thousands of houses at once. <bookmark mark='b'/> Allstate counted "
             f"{Ct['all_cat']:.1f} billion dollars of catastrophe losses in 2025, and about the same in each of the two years "
             "before. No amount of pooling within one country's homes averages that away.",
             base=[src], steps=[VGroup(st, houses), c])

    def layer(self):
        L_ = R["cat"]["layer"]
        ax = NumberLine(x_range=[0, 1600, 400], length=4.2, rotation=PI / 2, include_numbers=False, color=GREY_B).move_to([-4.8, -0.3, 0])
        nums = VGroup(*[tx(f"${v}m", 13, GREY_A).next_to(ax.n2p(v), LEFT, buff=0.15) for v in (0, 500, 1000, 1500)])
        own = Rectangle(width=2.2, height=ax.n2p(500)[1] - ax.n2p(0)[1], stroke_width=0, fill_color=PREM, fill_opacity=0.85
                        ).move_to([-3.2, (ax.n2p(500)[1] + ax.n2p(0)[1]) / 2, 0])
        re = Rectangle(width=2.2, height=ax.n2p(1000)[1] - ax.n2p(500)[1], stroke_width=0, fill_color=RE, fill_opacity=0.85
                       ).move_to([-3.2, (ax.n2p(1000)[1] + ax.n2p(500)[1]) / 2, 0])
        top = Rectangle(width=2.2, height=ax.n2p(1500)[1] - ax.n2p(1000)[1], stroke_width=0, fill_color=CLAIM, fill_opacity=0.5
                        ).move_to([-3.2, (ax.n2p(1500)[1] + ax.n2p(1000)[1]) / 2, 0])
        l1 = tx("the insurer keeps the first $500m", 16, PREM, bold=True).next_to(own, RIGHT, buff=0.3)
        l2 = tx("a reinsurer pays the next $500m", 16, RE, bold=True).next_to(re, RIGHT, buff=0.3)
        l3 = tx("above that: the insurer again, or a catastrophe bond", 16, CLAIM, bold=True).next_to(top, RIGHT, buff=0.3)
        hd = tx("A reinsurance layer: '$500m excess of $500m'", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("an illustration (the Works' layer)", size=12)
        beat(self,
             "Insurers pass the shared part on. <bookmark mark='a'/> A typical arrangement is a layer: the insurer keeps the "
             "first 500 million dollars of a single catastrophe's losses, <bookmark mark='b'/> a reinsurer pays the next 500 "
             "million, <bookmark mark='c'/> and above that the insurer is on its own again, unless it has bought another layer or "
             "sold a catastrophe bond to investors. The reinsurer, in turn, pools catastrophes across the world: a Florida "
             "hurricane, a Japanese earthquake and a European flood are unlikely to come in the same year.",
             base=[ax, nums, hd, tag], steps=[VGroup(own, l1), VGroup(re, l2), VGroup(top, l3)])

    def payout(self):
        L_ = R["cat"]["layer"]
        items = [(f"a ${loss}m storm", pay, RE, f"pays ${pay:.0f}m") for loss, pay in L_["losses"].items()]
        rows = hbars(items, max_value=600, x0=0.4, top=1.8, row=0.85, length=5.0, size=17, bar_h=0.5)
        hd = tx("What the layer pays, by the size of the storm", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' calculation: min(max(loss - 500, 0), 500)", size=12)
        beat(self,
             "<bookmark mark='a'/> A 300 million dollar storm costs the reinsurer nothing. <bookmark mark='b'/> A 600 million "
             "storm costs it 100. <bookmark mark='c'/> A 900 million storm, 400. <bookmark mark='d'/> Anything above a billion "
             "costs it the whole 500, <bookmark mark='e'/> however big. The reinsurer sells a promise that is rarely called and "
             "very expensive when it is.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def fires(self):
        Ct = R["cat"]
        fl = VGroup(*[draw.flame(1.0 + 0.3 * (k % 2)) for k in range(5)]).arrange(RIGHT, buff=0.1).move_to([-3.4, 0.4, 0])
        c = VGroup(tx(bn(Ct["fires"], 2), 40, CLAIM, bold=True), tx("cost of the January 2025 California wildfires", 15, GREY_A),
                   tx("to one reinsurer, RenaissanceRe", 15, GREY_A), tx(f"{Ct['rnr_roe']:.1f}%", 40, PROFIT, bold=True),
                   tx("its return on equity for 2025 all the same", 15, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([3.0, 0.2, 0])
        src = source("RenaissanceRe Holdings, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> In January 2025 wildfires burned through southern California. <bookmark mark='b'/> They cost "
             f"RenaissanceRe alone about {Ct['fires']:.1f} billion dollars of underwriting result. Yet it earned "
             f"{Ct['rnr_roe']:.1f} per cent on its equity for the year, because it had been paid well for that risk and for "
             "others that did not happen.",
             base=[src], steps=[fl, c])

    def retreat(self):
        Ct = R["cat"]
        hs = VGroup(*[draw.house(0.8, color=CAT) for _ in range(5)]).arrange(RIGHT, buff=0.2).move_to([0, 1.0, 0])
        q = quote(["'We stopped writing new homeowners and condominium business", f"in California in {Ct['ca']}.'"],
                  "Allstate, Form 10-K for 2025", size=20).move_to([0, -0.6, 0])
        note = tx("when a risk cannot be priced at a level regulators allow, insurers stop selling it", 17, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        src = source("The Allstate Corporation, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> And when the price an insurer needs is more than it is allowed to charge, it stops selling. "
             f"<bookmark mark='b'/> Allstate's annual report says it stopped writing new home insurance in California in "
             f"{Ct['ca']}. <bookmark mark='c'/> In this series' reading, that is the market's signal about a changing risk: where "
             "insurers retreat, homeowners fall back on state-backed plans of last resort, and the cost of the risk moves from "
             "premiums to taxpayers and to the value of the houses.",
             base=[src], steps=[hs, q, note])

    def lesson(self):
        lines = [("catastrophes strike many policies at once", CAT),
                 ("insurers pass the shared part to reinsurers, in layers", RE),
                 ("reinsurers pool catastrophes across the world", PREM),
                 ("where the price cannot be charged, insurers leave", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> catastrophes strike many policies at once. <bookmark mark='b'/> Insurers pass the shared "
             "part to reinsurers, in layers. <bookmark mark='c'/> Reinsurers pool catastrophes across the world. "
             "<bookmark mark='d'/> And where the price the risk needs cannot be charged, insurers leave.",
             base=[head("Catastrophe and reinsurance"), tag], steps=list(g))
