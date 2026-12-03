from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


class Server(VoiceoverScene):
    def construct(self):
        card(self, 3, "The server and its life", "How long does a server last, and who decides?",
             "Chapter three. The server and its life. The largest cost of a cloud is a guess: how many years its computers "
             "will stay worth running.", lit=("dollar", "change"))
        self.spread()
        self.amazon()
        self.others()
        self.why()
        self.generations()

    def spread(self):
        G = R["run"]["region"]
        cost = G["servers"] / 1e6
        rows = VGroup()
        for k, life in enumerate((4, 5, 6)):
            per = cost / life
            boxes = VGroup(*[Rectangle(width=1.25, height=0.55, stroke_color="#0E1117", stroke_width=1.5,
                                       fill_color=SERVER if life != 6 else PROFIT, fill_opacity=0.35 + 0.1 * (life - 3)) for _ in range(life)]
                           ).arrange(RIGHT, buff=0.06)
            labs = VGroup(*[tx(f"${per:.1f}m", 13, WHITE, bold=True).move_to(b) for b in boxes])
            name = tx(f"{life} years", 18, SERVER if life != 6 else PROFIT, bold=True)
            row = VGroup(name, VGroup(boxes, labs)).arrange(RIGHT, buff=0.4)
            row.move_to([0, 1.0 - 1.2 * k, 0]).align_to([-5.6, 0, 0], LEFT)
            rows.add(row)
        hd = tx(f"${cost:.0f}m of servers for one megawatt, written off a year at a time", 21, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works' assumption; straight-line depreciation", size=12)
        beat(self,
             f"A megawatt's servers cost the Works' region {cost:.0f} million dollars. They are paid for at once, but the "
             "accounts charge the cost a year at a time, over the years the servers are expected to be useful. "
             f"<bookmark mark='a'/> Over four years, {cost / 4:.1f} million a year. <bookmark mark='b'/> Over five, "
             f"{cost / 5:.0f} million. <bookmark mark='c'/> Over six, {cost / 6:.0f} million. The cash is the same; the profit "
             "reported each year is not.",
             base=[hd, tag], steps=list(rows))

    def amazon(self):
        q1 = quote(["'Effective January 1, 2024, we changed our estimate of the useful lives",
                    "for our servers from five to six years'"], "Amazon.com, Form 10-K for 2025", size=19).move_to([0, 2.0, 0])
        q2 = quote(["'effective January 1, 2025, we changed our estimate of the useful lives of a subset",
                    "of our servers and networking equipment from six to five years'",
                    "'due to the increased pace of technology development, particularly in the area",
                    "of artificial intelligence and machine learning'"], "Amazon.com, Form 10-K for 2025", size=19).move_to([0, -0.2, 0])
        H = R["hall"]
        cost = tx(f"the 2025 change: +{bn(H['amzn_cost'], 1)} of depreciation, -$1.0bn of net income, mostly in AWS", 18, LOSS,
                  bold=True).to_edge(DOWN, buff=0.9)
        src = source("Amazon.com, Form 10-K for 2025", size=12)
        beat(self,
             "Amazon has changed its guess twice in two years. <bookmark mark='a'/> From January 2024 it assumed its servers "
             "would last six years instead of five, which lowered each year's charge and raised its profit. "
             "<bookmark mark='b'/> A year later it went back to five years for some of them, and gave the reason: the pace of "
             "technology, particularly in artificial intelligence. <bookmark mark='c'/> That second change added "
             f"{H['amzn_cost']:.1f} billion dollars of depreciation in 2025 and cut net income by a billion. The chips for AI are "
             "improving so fast that last year's may not be worth running for six.",
             base=[src], steps=[q1, q2, cost])

    def others(self):
        rows = [["company", "servers written off over", "what changed"],
                ["Amazon", "5 years, some 6", "5 to 6 in 2024; a subset back to 5 in 2025"],
                ["Alphabet", f"{R['hall']['goog_life']:.0f} years", "'generally over a period of six years'"],
                ["CoreWeave", "6 years", "5 to 6 from January 2023"]]
        cols = [None, [AWS, GREY_A, GREY_A], [GCP, GREY_A, GREY_A], [AI, GREY_A, GREY_A]]
        t = table(rows, col_x=[-5.6, -2.6, 0.6], top=1.4, row_h=0.8, size=18, colors=cols)
        hd = tx("How long the clouds say their servers last", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Forms 10-K for 2025 of Amazon.com, Alphabet and CoreWeave", size=12)
        beat(self,
             "The others make the same guess. <bookmark mark='a'/> Amazon, as we saw. <bookmark mark='b'/> Alphabet writes off "
             "servers and network equipment generally over six years. <bookmark mark='c'/> And CoreWeave, a company that rents "
             "out computers built around AI chips, moved from five years to six at the start of 2023, just as demand for those "
             "chips took off.",
             base=[hd, src, t[0]], steps=[t[1], t[2], t[3]])

    def why(self):
        L = R["run"]["life"]
        H = dict(R["hook"], amzn_cost=R["hall"]["amzn_cost"])
        c = stat_cards([(f"{100 * L[6]['margin'] - 100 * L[5]['margin']:.0f} points", "of the Works region's margin: six years against five", SERVER),
                        (f"{100 * H['amzn_cost'] / H['awsop'][2025]:.0f}%", "of AWS's 2025 operating income: Amazon's 2025 change", AWS)],
                       y=0.4, size=40, span=11)
        tag = estimate_tag("the Works; Amazon.com, Form 10-K for 2025 (this series' ratio)", size=12)
        beat(self,
             "How much does the guess matter? <bookmark mark='a'/> In the Works' region, going from five years to six adds "
             f"{100 * L[6]['margin'] - 100 * L[5]['margin']:.0f} points to the operating margin. <bookmark mark='b'/> At Amazon, "
             f"the 1.4 billion dollars that the 2025 change cost is about {100 * H['amzn_cost'] / H['awsop'][2025]:.0f} per cent of "
             "AWS's operating income. In this series' reading, anyone who doubts the AI build should start here: if the chips "
             "wear out, economically, faster than the accounts assume, today's profits are overstated.",
             base=[tag], steps=list(c))

    def generations(self):
        old = draw.server_rack(2.0, lit=0.9).move_to([-4.0, -0.2, 0])
        new = draw.gpu_board(2.4).move_to([2.6, -0.2, 0])
        a = Arrow([-2.8, -0.2, 0], [1.0, -0.2, 0], color=GREY_B)
        l1 = tx("still works", 16, GREY_A, bold=True).next_to(old, DOWN, buff=0.3)
        l2 = tx("does the same work for less power and space", 16, AI, bold=True).next_to(new, DOWN, buff=0.3)
        rule = tx("a server's real life ends when a newer one does its work cheaply enough to justify the swap", 18, WHITE,
                  bold=True).to_edge(DOWN, buff=0.8)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In this series' reading, a server's life is not when it breaks. <bookmark mark='a'/> An old rack still works "
             "after six years. <bookmark mark='b'/> But a newer generation does the same work in less space with less power, "
             "and space and power, as chapter seven shows, are now the scarce things. <bookmark mark='c'/> The old server dies "
             "when the new one earns enough more to pay for the swap. The faster the chips improve, the shorter that life.",
             base=[tag], steps=[VGroup(old, l1), VGroup(a, new, l2), rule])
