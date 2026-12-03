from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Deals(VoiceoverScene):
    def construct(self):
        card(self, 9, "Labs and clouds: the round trip", "Who is paying for the machines, and with whose money?",
             "Chapter nine. Labs and clouds: the commitments, the stakes and the money that goes round.", lit=("dollar", "moat"))
        self.backlog()
        self.oracle()
        self.microsoft()
        self.amazon()
        self.loop()
        self.lesson()

    def backlog(self):
        D = R["deals"]
        items = [(k, v, CO_COL.get(k.split(" ")[0], CLOUD) if k != "Google Cloud" else CO_COL["Alphabet"], bn(v, 0))
                 for k, v in sorted(D["backlog"].items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=700, x0=0.4, top=1.3, row=1.0, length=5.2, size=16, bar_h=0.56)
        hd = tx(f"Contracted revenue not yet earned, September 2026: ${D['backlog_total'] / 1e3:.2f} trillion", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Forms 10-Q of Microsoft, Oracle, Amazon and Alphabet (remaining performance obligations)", size=12)
        beat(self,
             "Start with what customers have promised to pay the clouds in future years, which the accounts call remaining "
             "performance obligations: work contracted but not yet done. <bookmark mark='a'/> Microsoft's promises are the "
             "largest, <bookmark mark='b'/> and Oracle's, for a company a fraction of its size, nearly as large. "
             "<bookmark mark='c'/> Then Amazon's, mostly for its cloud, <bookmark mark='d'/> and Google's. Together, about "
             f"{D['backlog_total'] / 1e3:.1f} trillion dollars of contracts, several years of the clouds' sales booked "
             "in advance.",
             base=[rows.axis, hd, src], steps=list(rows))

    def oracle(self):
        D = R["deals"]
        a, b, c = D["or_rpo"]
        items = [("31 May 2025", a, RIVAL, bn(a, 0)), ("31 August 2025", b, LOSS, bn(b, 0)), ("31 August 2026", c, LOSS, bn(c, 0))]
        bars = vbars(items, base_y=-2.0, height=3.6, width=1.6, gap=1.0, size=17, max_value=700)
        bars.move_to([-2.4, -0.4, 0])
        note = VGroup(tx(f"about {D['or12']}% to be earned in the next twelve months", 16, GREY_A),
                      tx("'primarily attributable to certain significant cloud contracts'", 15, GREY_A)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([4.4, 1.2, 0])
        hd = tx("Oracle's contracted future revenue", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Oracle, Form 10-K for fiscal 2026 and Form 10-Q to 31 August 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Oracle's promised revenue was {a:.0f} billion dollars in May 2025. <bookmark mark='b'/> Three "
             f"months later, {b:.0f} billion. <bookmark mark='c'/> Now, {c:.0f} billion, almost ten times Oracle's revenue for a "
             f"year, of which only about {D['or12']} per cent falls due in the next twelve months. The company says the jump came "
             f"from a few very large cloud contracts. To build what it has promised it spent {R['capex']['ttm']['Oracle']:.0f} "
             "billion dollars in the last twelve months, against seven billion in the year to May 2024.",
             base=[hd, src], steps=[bars[0], bars[1], VGroup(bars[2], note)])

    def microsoft(self):
        D = R["deals"]
        c = stat_cards([(f"{D['oa_stake']}%", "Microsoft's stake in OpenAI, as converted", CLOUD),
                        (bn(D["oa_commit"], 0), "its funding commitments to OpenAI", CLOUD),
                        (bn(D["oa_rev"], 1), "revenue Microsoft recorded from OpenAI in one quarter, to September 2026", PROFIT)],
                       y=0.4, size=40, span=12.5)
        note = tx(f"a year earlier, Microsoft booked {bn(D['oa_loss'], 1)} of losses in one quarter from its share of OpenAI", 16, LOSS).to_edge(DOWN, buff=1.0)
        src = source("Microsoft, Form 10-Q for the quarter to 30 September 2026", size=12)
        beat(self,
             f"Now the round trips. <bookmark mark='a'/> Microsoft owns about {D['oa_stake']} per cent of OpenAI. "
             f"<bookmark mark='b'/> It has committed {D['oa_commit']:.0f} billion dollars to it. <bookmark mark='c'/> And in the "
             f"last quarter alone it recorded {D['oa_rev']:.0f} billion dollars of revenue from OpenAI, for cloud computing and a "
             "share of OpenAI's sales. <bookmark mark='d'/> A year before, it booked four billion dollars of losses in a single "
             "quarter as its share of OpenAI's own.",
             base=[src], steps=[c[0], c[1], c[2], note])

    def amazon(self):
        D = R["deals"]
        rows = [["Amazon and the labs", "amount"],
                ["OpenAI's commitment to AWS, before 2026", bn(D["aws_openai0"], 0)],
                ["added in Q1 2026, over 8 years", bn(D["aws_openai"], 0)],
                ["Anthropic's added commitment, Q2 2026, over 10 years", f"over {bn(D['aws_anth'], 0)}"],
                ["Amazon's gain on its Anthropic shares, first nine months of 2026", bn(D["anth_gain"], 1)]]
        cols = [None, [GREY_A, LAB], [GREY_A, LAB], [GREY_A, LAB], [GREY_A, PROFIT]]
        t = table(rows, col_x=[-6.0, 2.8], top=1.6, row_h=0.85, size=18, colors=cols)
        src = source("Amazon, Form 10-Q for the quarter to 30 September 2026", size=12)
        beat(self,
             "Amazon plays both sides too. <bookmark mark='a'/> OpenAI had committed "
             f"{D['aws_openai0']:.0f} billion dollars to Amazon's cloud. <bookmark mark='b'/> This year it added "
             f"{D['aws_openai']:.0f} billion over eight years. <bookmark mark='c'/> Anthropic, in which Amazon is a large "
             f"investor, added more than {D['aws_anth']:.0f} billion over ten years. <bookmark mark='d'/> And as Anthropic raised "
             f"money at higher prices, Amazon booked {D['anth_gain']:.0f} billion dollars of gains on its shares in nine months.",
             base=[src, t[0]], steps=[t[1], t[2], t[3], t[4]])

    def loop(self):
        nodes = {"cloud": (CLOUD, [-3.6, 1.2, 0], "the cloud"), "lab": (LAB, [3.6, 1.2, 0], "the lab"),
                 "chips": (CHIP, [-3.6, -1.8, 0], "the chip maker"), "inv": (STOCK, [3.6, -1.8, 0], "investors")}
        g = {}
        for k, (c, p, n) in nodes.items():
            box = RoundedRectangle(corner_radius=0.12, width=3.0, height=0.9, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.15).move_to(p)
            g[k] = VGroup(box, tx(n, 19, c, bold=True).move_to(box))
        ar = [(g["cloud"], g["lab"], "invests, and lends machines", CLOUD, "up"), (g["lab"], g["cloud"], "pays for computing", LAB, "down"),
              (g["cloud"], g["chips"], "buys chips", CLOUD, "left"), (g["inv"], g["lab"], "fund the losses", STOCK, "right")]
        dirs = {"up": UP, "down": DOWN, "left": LEFT, "right": RIGHT}
        arrows = VGroup()
        for a, b, t, c, side in ar:
            shift = UP * 0.25 if side == "up" else DOWN * 0.25 if side == "down" else ORIGIN
            arr = Arrow(a.get_center() + shift, b.get_center() + shift, buff=1.55 if side in ("up", "down") else 0.5, color=c, stroke_width=3)
            lab = tx(t, 14, c).next_to(arr, dirs[side], buff=0.08)
            arrows.add(VGroup(arr, lab))
        tag = estimate_tag("this series' reading of the filings", size=12)
        beat(self,
             "<bookmark mark='a'/> Put together, the money goes round. <bookmark mark='b'/> A cloud invests in a lab, and the lab "
             "spends the money, and more, renting the cloud's machines, <bookmark mark='c'/> which the cloud buys from the chip "
             "maker. <bookmark mark='d'/> The lab's losses are paid by investors, betting that its revenue will one day cover its "
             "bills. The cloud's revenue is real, but part of it is the cloud's own money coming back, and the whole chain "
             "rests on the labs' customers.",
             base=[tag], steps=[VGroup(*g.values()), arrows[0], VGroup(arrows[1], arrows[2]), arrows[3]])

    def lesson(self):
        lines = [("the clouds hold trillions of dollars of promised revenue", CLOUD),
                 ("much of it from a few labs whose profits are unproven", LAB),
                 ("the clouds own pieces of their biggest customers", STOCK),
                 ("so the build-out rests on the labs' customers paying", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "The round trip, in four lines. <bookmark mark='a'/> The clouds hold trillions of dollars of promised revenue. "
             "<bookmark mark='b'/> Much of it comes from a few labs whose own profits are unproven. <bookmark mark='c'/> The "
             "clouds own pieces of their biggest customers. <bookmark mark='d'/> And the whole build-out rests on the labs' "
             "own customers paying.",
             base=[head("Labs and clouds"), tag], steps=list(g))
