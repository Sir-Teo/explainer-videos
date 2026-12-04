from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: a cloud region for eight years", "You run a cloud region. How much should you build, a year before anyone asks?",
             "Chapter one. Run it. You run a cloud region: a cluster of data centres that rents out computing by the hour. "
             "Everything you sell has to be built a year before anyone buys it.", lit=("unit", "dollar"))
        self.region()
        self.costs()
        self.rule()
        self.pose()
        self.paths()
        self.sweep()
        self.table()
        self.life()
        self.lesson()

    def region(self):
        G = R["run"]["region"]
        hall = draw.data_hall(4.6, halls=5).move_to([-3.4, -0.3, 0])
        c = VGroup(*[VGroup(tx(a, 28, col, bold=True), tx(b_, 14, GREY_A)).arrange(DOWN, buff=0.06, aligned_edge=LEFT) for a, b_, col in (
            (f"{G['capacity0']:.0f} MW", "of computers ready today, counted by the power they draw", HALL),
            (f"{G['demand0']:.0f} MW", "of it rented out this year", AWS),
            (f"+{100 * G['growth']:.0f}% a year", f"expected growth of demand, give or take {100 * G['sigma']:.0f} points", PROFIT),
            (f"${G['rev'] / 1e6:.0f}m", "of revenue a year for each megawatt in use", STOCK))]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.2, 0.0, 0])
        tag = estimate_tag("the Works: a cloud region; every input is this series' assumption (explainer/industry/works/cloud.py)", size=12)
        beat(self,
             "Here is your region. It stands in the Works, the model companies this film builds so that any number can "
             "be changed and the rest watched as they move. The industry counts a region's size not in computers but in "
             f"the electricity they draw, in megawatts. <bookmark mark='a'/> You have {G['capacity0']:.0f} megawatts of computers ready. <bookmark mark='b'/> "
             f"Customers rent {G['demand0']:.0f} of them this year. <bookmark mark='c'/> Demand grows by about "
             f"{100 * G['growth']:.0f} per cent a year, but any year could be {100 * G['sigma']:.0f} points better or worse. "
             f"<bookmark mark='d'/> And each megawatt in use brings in about {G['rev'] / 1e6:.0f} million dollars a year: the "
             "bills of everyone renting the servers it powers.",
             base=[hall, tag], steps=list(c))

    def costs(self):
        G = R["run"]["region"]
        items = [("servers and network, per MW", G["servers"] / 1e6, SERVER, f"${G['servers'] / 1e6:.0f}m, written off over {G['life']:.0f} years"),
                 ("the building, power and cooling, per MW", G["hall"] / 1e6, HALL, f"${G['hall'] / 1e6:.0f}m, over 25 years"),
                 ("staff, engineering and sales, per MW a year", G["opex"] / 1e6, OPEX, f"${G['opex'] / 1e6:.0f}m a year"),
                 ("electricity, per MW at full use a year", 8760 * G["pue"] * G["power"] / 1e6, POWER,
                  f"${8760 * G['pue'] * G['power'] / 1e6:.2f}m a year")]
        rows = hbars(items, max_value=34, x0=0.2, top=1.6, row=0.95, length=3.8, size=16, bar_h=0.55)
        hd = tx("What a megawatt costs", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works: this series' assumptions, with their ranges in the Register", size=12)
        beat(self,
             f"And here is what it costs. <bookmark mark='a'/> The servers and the network for each megawatt: about "
             f"{G['servers'] / 1e6:.0f} million dollars, which the accountants spread over {G['life']:.0f} years. "
             f"<bookmark mark='b'/> The building around them, with its power supply and cooling: about {G['hall'] / 1e6:.0f} "
             f"million, spread over twenty-five. <bookmark mark='c'/> People: about {G['opex'] / 1e6:.0f} million a year. "
             f"<bookmark mark='d'/> And the electricity, less than a million dollars a year per megawatt even at full use. The "
             "servers are most of the bill, and they are bought before the customers arrive.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def rule(self):
        G = R["run"]["region"]
        line = Line([-5.2, 0.4, 0], [5.2, 0.4, 0], color=GREY_B)
        now = VGroup(Dot([-3.6, 0.4, 0], color=STOCK), tx("this year: you order", 16, STOCK, bold=True).move_to([-3.6, 1.0, 0]))
        ready = VGroup(Dot([3.6, 0.4, 0], color=PROFIT), tx("next year: it is ready", 16, PROFIT, bold=True).move_to([3.6, 1.0, 0]))
        rack = draw.server_rack()
        rack.scale_to_fit_height(1.3).next_to(now[1], UP, buff=0.2)
        hall = draw.data_hall()
        hall.scale_to_fit_height(1.3)
        if hall.width > 3.2:
            hall.scale_to_fit_width(3.2)
        hall.next_to(ready[1], UP, buff=0.2)
        arc = CurvedArrow([-3.4, 0.6, 0], [3.4, 0.6, 0], angle=-PI / 5, color=GREY_B)
        rule_ = tx(f"order = next year's expected demand ÷ {100 * G['max_util']:.0f}% × (1 + your buffer)", 21, WHITE, bold=True).move_to([0, -1.0, 0])
        miss = tx(f"too little: customers turned away, and {100 * G['leave']:.0f}% of them never come back", 18, LOSS).move_to([0.5, -1.9, 0])
        over = tx("too much: servers ageing in empty halls", 18, HALL).move_to([0.5, -2.6, 0])
        gone = VGroup(*[draw.person(0.38, LOSS) for _ in range(3)]).arrange(RIGHT, buff=0.05).next_to(miss, LEFT, buff=0.3)
        empty = draw.server_rack().set_opacity(0.45)
        empty.scale_to_fit_height(0.45).next_to(over, LEFT, buff=0.3)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "The catch is time. <bookmark mark='a'/> Servers, power and buildings take a year or more to arrive, so this "
             "year you order what you will sell next year. <bookmark mark='b'/> You aim at next year's expected demand. You "
             f"never sell more than {100 * G['max_util']:.0f} per cent of what you have, because customers expect a computer to "
             "be there the moment they ask, and you add a buffer for luck. <bookmark mark='c'/> Order too little, and you "
             f"turn customers away; {100 * G['leave']:.0f} per cent of them go to a rival and stay there. <bookmark mark='d'/> "
             "Order too much, and the servers lose value in empty rooms.",
             base=[line, tag], steps=[VGroup(now, ready, arc, rack, hall), rule_, VGroup(miss, gone), VGroup(over, empty)])

    def pose(self):
        g = VGroup(tx("Your choice: how far ahead do you build?", 24, WHITE, bold=True),
                   tx("A.  fifteen per cent short of the rule: fewer idle servers", 18, LOSS),
                   tx("B.  exactly the rule", 18, GREY_A),
                   tx("C.  five per cent ahead", 18, STOCK),
                   tx("D.  twenty per cent ahead", 18, AWS),
                   tx("E.  forty per cent ahead: no customer ever turned away", 18, HALL),
                   tx("Which earns the most over eight years?", 20, PROFIT, bold=True)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).move_to([0, 0.1, 0])
        tag = estimate_tag("the Works: the same eight years of luck for every choice", size=12)
        beat(self,
             "Now the decision is yours. <bookmark mark='a'/> Building short saves money on servers that would sit idle. "
             "<bookmark mark='b'/> You could follow the rule exactly, <bookmark mark='c'/> or build ahead of it by a little, "
             "<bookmark mark='d'/> or by more, <bookmark mark='e'/> or by so much that no customer is ever turned away. "
             "<bookmark mark='f'/> Which buffer earns the most over eight years? Pause the film, and pick one before the "
             "region runs.",
             base=[tag], steps=[VGroup(g[0], g[1]), g[2], g[3], g[4], g[5], g[6]])

    def paths(self):
        P = R["run"]["paths"]
        best = R["run"]["best"]
        lo = P[-0.15]
        hi = P[best]
        ys = list(range(len(hi)))
        ch = line_chart({"capacity, cautious": ({y: lo[y]["cap"] for y in ys}, HALL), "demand, cautious": ({y: lo[y]["demand"] for y in ys}, LOSS),
                         "capacity, a 5% buffer": ({y: hi[y]["cap"] for y in ys}, STOCK), "demand, a 5% buffer": ({y: hi[y]["demand"] for y in ys}, AWS)},
                        x=(0, 7), y=(0, 400), xticks=ys, yticks=[0, 100, 200, 300, 400], xfmt=lambda v: f"year {int(v)}",
                        yfmt=lambda v: f"{v:.0f}", ylabel="megawatts, one run of the same luck", width=8.4, height=4.3, center=(-1.0, -0.45),
                        nudge={"capacity, cautious": -0.16, "demand, cautious": 0.16})
        tag = estimate_tag("the Works: both regions see the same eight years of demand shocks", size=12)
        L = ch.lines
        Lb = ch.labels
        beat(self,
             "Start with two of the choices, run with the same luck. <bookmark mark='a'/> A cautious manager orders fifteen "
             "per cent less than the rule says. Capacity creeps up, <bookmark mark='b'/> demand keeps bumping into it, and every year some "
             f"customers leave. After eight years demand is {lo[-1]['demand']:.0f} megawatts. <bookmark mark='c'/> A manager "
             "who orders five per cent more than the rule builds ahead, <bookmark mark='d'/> and demand, never turned away, "
             f"reaches {hi[-1]['demand']:.0f}. The customers you turn away do not just cost a year's sales: they take their "
             "growth with them.",
             base=[ch.frame, tag],
             steps=[VGroup(L["capacity, cautious"], Lb["capacity, cautious"]), VGroup(L["demand, cautious"], Lb["demand, cautious"]),
                    VGroup(L["capacity, a 5% buffer"], Lb["capacity, a 5% buffer"]), VGroup(L["demand, a 5% buffer"], Lb["demand, a 5% buffer"])])

    def sweep(self):
        S = R["run"]["sweep"]
        best = R["run"]["best"]
        pr = {100 * b: v["profit"] / 1e9 for b, v in S.items()}
        ch = line_chart({"profit over eight years, $bn": (pr, PROFIT)}, x=(-20, 60), y=(0, 12), xticks=[-20, 0, 20, 40, 60],
                        yticks=[0, 4, 8, 12], xfmt=lambda v: f"{v:+.0f}%", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="buffer over the rule (average of 400 runs of luck)", width=8.4, height=4.2, center=(-1.0, -0.45))
        mk = marker(ch.ax, 100 * best, S[best]["profit"] / 1e9, f"best: {100 * best:+.0f}%, {bn(S[best]['profit'] / 1e9, 1)}", PROFIT, side=UP)
        tag = estimate_tag("the Works: 400 runs of eight years; profit after depreciation, power and staff", size=12)
        beat(self,
             "Now try every buffer, each against four hundred runs of luck. <bookmark mark='a'/> Build fifteen or twenty per "
             f"cent short, and the region earns {S[-0.2]['profit'] / 1e9:.1f} to {S[-0.15]['profit'] / 1e9:.1f} billion dollars "
             "over eight years. Profit rises as the buffer grows, because customers stop leaving, <bookmark mark='b'/> and "
             f"peaks at a buffer of {100 * best:.0f} per cent: {S[best]['profit'] / 1e9:.1f} billion. Beyond that the halls fill "
             f"up with idle servers, and at sixty per cent the region makes only {S[0.6]['profit'] / 1e9:.1f} billion.",
             base=[ch.frame, tag], steps=[VGroup(*ch.lines.values(), *ch.labels.values()), mk])

    def table(self):
        S = R["run"]["sweep"]
        best = R["run"]["best"]
        keys = [-0.15, 0.0, best, 0.2, 0.4]
        rows = [["buffer", "capacity used", "demand turned away", "profit, 8 years"]] + [
            [f"{100 * b:+.0f}%", f"{100 * S[b]['utilization']:.0f}%", f"{100 * S[b]['lost']:.1f}%", bn(S[b]["profit"] / 1e9)] for b in keys]
        cols = [None] + [[LOSS] * 4, [GREY_A] * 4, [PROFIT] * 4, [GREY_A] * 4, [HALL] * 4]
        t = table(rows, col_x=[-4.2, -1.4, 1.6, 4.4], top=1.8, row_h=0.62, size=18, colors=cols)
        hd = tx("The trade: full halls against lost customers", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> The cautious region keeps {100 * S[-0.15]['utilization']:.0f} per cent of its capacity busy, "
             f"but turns away {100 * S[-0.15]['lost']:.0f} per cent of demand. <bookmark mark='b'/> The best region runs "
             f"emptier, at {100 * S[best]['utilization']:.0f} per cent, and turns away under two. <bookmark mark='c'/> A region "
             f"that builds forty per cent ahead turns away no one and uses only {100 * S[0.4]['utilization']:.0f} per cent. The "
             "best answer leaves a fifth of the computers idle on purpose, and that idle fifth is what the customer is paying "
             "for: the promise that there is always one more.",
             base=[hd, tag, t[0]], steps=[t[1], VGroup(t[2], t[3]), VGroup(t[4], t[5])])

    def life(self):
        L = R["run"]["life"]
        G = R["run"]["region"]
        items = [(f"servers written off over {k} years", 100 * L[k]["margin"], SERVER if k != 6 else PROFIT, f"{100 * L[k]['margin']:.0f}%")
                 for k in (4, 5, 6)]
        rows = hbars(items, max_value=45, x0=0.6, top=1.0, row=1.1, length=5.0, size=17, bar_h=0.6)
        hd = tx("The best region's operating margin, by the servers' assumed life", 21, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx("the same computers and the same customers: only the accounting changes", 18, GREY_B).to_edge(DOWN, buff=0.9)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "One more dial, and it is not an engineering one. <bookmark mark='a'/> If the accountants assume the servers last "
             f"four years, the region's operating margin is {100 * L[4]['margin']:.0f} per cent. <bookmark mark='b'/> Five years, "
             f"{100 * L[5]['margin']:.0f}. <bookmark mark='c'/> Six, {100 * L[6]['margin']:.0f}. <bookmark mark='d'/> Nothing "
             "real has changed. Servers are so much of the cost that one assumption about how long they stay useful moves "
             "profit more than any decision about prices. Chapter three shows the cloud companies changing it.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[1], rows[2], note])

    def lesson(self):
        lines = [("capacity is ordered a year before it is sold", STOCK),
                 ("a customer turned away takes their growth to a rival", LOSS),
                 ("so the best region runs a fifth empty, on purpose", PROFIT),
                 ("servers are most of the cost; their assumed life moves the profit", SERVER)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "What did eight years of the region teach? <bookmark mark='a'/> That capacity is ordered a year before it is "
             "sold. <bookmark mark='b'/> That a customer you turn away takes their growth to a rival. <bookmark mark='c'/> "
             "That the best region therefore runs a fifth empty, on purpose. <bookmark mark='d'/> And that servers are so much "
             "of the cost that how long they are assumed to last moves the profit.",
             base=[head("Run it: what the region taught")], steps=list(g))
