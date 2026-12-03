from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Deals(VoiceoverScene):
    def construct(self):
        card(self, 8, "2026: the great consolidation", "Who bought whom, and why now?",
             "Chapter eight. 2026, the great consolidation. The companies that could not reach Netflix's scale went looking "
             "for it by merging.", lit=("change", "moat"))
        self.timeline()
        self.fee()
        self.roku()
        self.margins()
        self.why()

    def timeline(self):
        D = R["deals"]
        rows = [["when", "what happened"],
                ["4 Dec 2025", "Netflix agrees to buy Warner Bros.' studios, HBO and HBO Max"],
                ["27 Feb 2026", "Warner Bros. Discovery ends that deal and agrees to sell itself to Paramount Skydance"],
                ["6 Oct 2026", f"Skydance completes the purchase: ${D['wbd']:.2f} a share in cash"]]
        cols = [None, [NFLX, WHITE], [DIS, WHITE], [STOCK, WHITE]]
        t = table(rows, col_x=[-6.2, -3.6], top=1.6, row_h=0.95, size=18, colors=cols)
        src = source("Netflix, Form 10-K for 2025 and 10-Q for Q3 2026; Warner Bros. Discovery, Form 8-K, 6 October 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> In December 2025 Netflix agreed to buy Warner Bros.' film and television studios and HBO. "
             "The company that broke the bundle would own one of Hollywood's great libraries. <bookmark mark='b'/> In "
             "February, Warner Bros. Discovery walked away and agreed instead to sell the whole company, channels included, to "
             "Paramount Skydance, itself formed only months before. <bookmark mark='c'/> On the sixth of October the purchase "
             "was completed, for cash.",
             base=[head("Warner Bros.: two bidders"), src, t[0]], steps=[t[1], t[2], t[3]])

    def fee(self):
        D = R["deals"]
        c = stat_cards([(bn(D["fee"], 1), "paid to Netflix for the ended agreement", NFLX),
                        (bn(D["wbd_rev"], 1), "Warner Bros. Discovery's revenue, 2025", DIS)], y=0.4, size=44, span=10)
        src = source("Netflix, Form 10-Q for the third quarter of 2026; SEC company facts", size=12)
        beat(self,
             f"<bookmark mark='a'/> Netflix was paid a {D['fee']} billion dollar termination fee, the price agreed in advance "
             "for a deal called off, and booked it as income. "
             f"<bookmark mark='b'/> What changed hands was a company with {D['wbd_rev']:.0f} billion dollars of revenue: HBO, "
             "Warner Bros.' studios and its cable channels, now under the same owner as Paramount's studio and its CBS network.",
             base=[src], steps=list(c))

    def roku(self):
        D = R["deals"]
        c = stat_cards([("6 Nov 2026", "Fox completes its purchase of Roku", CABLE), (bn(D["roku_rev"], 2), "Roku's revenue, 2025", CABLE),
                        (bn(D["fox_rev"], 1), "Fox's revenue, fiscal 2026", SPORT)], y=0.4, size=38, span=12)
        src = source("Roku, Form 8-K, 6 November 2026; SEC company facts", size=12)
        beat(self,
             "<bookmark mark='a'/> A month later, Fox Corporation completed its purchase of Roku, <bookmark mark='b'/> whose "
             f"streaming devices and television software took in {D['roku_rev']:.1f} billion dollars in 2025. <bookmark mark='c'/> "
             "A maker of programmes bought the front door to the screen: the menu a viewer sees before choosing what to watch, "
             "and the advertising sold on it.",
             base=[src], steps=list(c))

    def margins(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["Netflix", "Disney", "Comcast", "Paramount", "Warner Bros. Discovery"]
        items = [(n, 100 * C[n]["margin"], GROUP_COL[C[n]["group"]] if C[n]["margin"] > 0 else LOSS, f"{100 * C[n]['margin']:.1f}%") for n in names]
        rows = hbars(items, max_value=25, x0=0.6, top=1.6, row=0.85, length=4.6, size=16, bar_h=0.5)
        hd = tx("Five-year median operating margin", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Forms 10-K via SEC company facts (Paramount to 2024); this series' medians", size=12)
        beat(self,
             "The margins tell the story. Take each company's typical year, the middle one of its last five. "
             f"<bookmark mark='a'/> Netflix kept {100 * C['Netflix']['margin']:.0f} cents of each dollar as operating income. "
             "<bookmark mark='b'/> <bookmark mark='c'/> Disney and Comcast, with their parks and broadband, a little less. "
             f"<bookmark mark='d'/> Paramount, {100 * C['Paramount']['margin']:.0f}. <bookmark mark='e'/> And Warner Bros. "
             "Discovery, the company being sold, lost money.",
             base=[rows.axis, hd, src], steps=list(rows))

    def why(self):
        lines = [("a library costs the same whatever the audience: scale wins", STOCK),
                 ("the old groups' cash came from a bundle that is shrinking", CABLE),
                 ("so they merge for scale, or sell to someone who has it", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Why now? <bookmark mark='a'/> A library costs the same whatever the audience, so the largest service wins. "
             "<bookmark mark='b'/> The old groups' cash came from a bundle that keeps shrinking. "
             "<bookmark mark='c'/> So they merge for scale, or sell to someone who has it. Whether bigger libraries can catch a "
             "service that already has three hundred million members is the question for the rest of the decade.",
             base=[head("Why consolidate"), tag], steps=list(g))
