from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Pyramid(VoiceoverScene):
    def construct(self):
        card(self, 4, "Up or out", "Why do bright young people work so hard for a firm that will probably let them go?",
             "Chapter four. Up or out: the tournament at the heart of every partnership, and the prize that keeps it running.",
             lit=("make", "moat"))
        self.cravath()
        self.odds()
        self.prize()
        self.rules()
        self.pay()
        self.scale()
        self.lesson()

    def cravath(self):
        P = R["pyramid"]
        steps = VGroup(tx("hire the best graduates of the best law schools", 19, ASSOC, bold=True),
                       tx("train them broadly, rotating between partners", 19, TRAINEE, bold=True),
                       tx("promote the most talented to partner, from within", 19, PARTNER, bold=True),
                       tx("the others, in time, move on", 19, GREY_A, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([1.2, 0, 0])
        hd = tx(f"The Cravath system: Paul Cravath, presiding partner from {P['cravath']}", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        sc = draw.scales(1.8).move_to([-4.8, 0.1, 0])
        src = source("Cravath, Swaine & Moore, 'The System's History' (the firm's own account); the last line is this series' reading",
                     size=12)
        beat(self,
             "<bookmark mark='a'/> Early in the twentieth century, a New York lawyer named Paul Cravath built his firm on a plan "
             "that most of the trade now follows. In the firm's own telling, he hired top graduates straight from the best law "
             "schools, <bookmark mark='b'/> trained them broadly, moving them between partners, <bookmark mark='c'/> and made the "
             "most talented partners from within. <bookmark mark='d'/> The rest, sooner or later, left. That is up or out.",
             base=[hd, sc, src], steps=list(steps))

    def odds(self):
        T = R["pyramid"]["tour"]
        circles = VGroup(*[Circle(radius=0.11, stroke_width=0, fill_color=ASSOC, fill_opacity=0.9) for _ in range(100)])
        circles.arrange_in_grid(rows=5, cols=20, buff=0.12).move_to([0, 0.8, 0])
        reach = int(round(100 * T["reach"]))
        made = int(round(100 * T["odds"]))
        a = VGroup(*[circles[i].copy().set_fill(TRAINEE) for i in range(reach)])
        b = VGroup(*[circles[i].copy().set_fill(PARTNER) for i in range(made)])
        lab = VGroup(tx(f"{reach} of 100 still there in year eight", 18, TRAINEE, bold=True),
                     tx(f"{made} of 100 made partner", 18, PARTNER, bold=True)).arrange(DOWN, buff=0.25).move_to([0, -1.5, 0])
        tag = estimate_tag("the Works' firm in its steady state", size=12)
        beat(self,
             "<bookmark mark='a'/> In the Works' firm, take a hundred new associates. <bookmark mark='b'/> After seven years, "
             f"about {reach} are still there. <bookmark mark='c'/> About {made} become partners. Everyone knows the odds when they "
             "join.",
             base=[tag], steps=[circles, VGroup(a, lab[0]), VGroup(b, lab[1])])

    def prize(self):
        T = R["pyramid"]["tour"]
        items = [("a final-year associate's pay", T["senior_pay"] / 1e6, ASSOC, km(T["senior_pay"])),
                 ("a partner's share of profit", T["ppp"] / 1e6, PARTNER, km(T["ppp"]))]
        rows = hbars(items, max_value=2.6, x0=-0.2, top=1.2, row=1.1, length=6.0, size=18, bar_h=0.6)
        note = tx(f"the prize for winning: about {km(T['prize'])} a year, for perhaps twenty years", 20, PARTNER, bold=True).to_edge(
            DOWN, buff=1.0)
        tag = estimate_tag("the Works' firm in its steady state, demand at the ceiling", size=12)
        beat(self,
             "<bookmark mark='a'/> Why do they stay and work so hard? Because of the prize. A final-year associate in the Works' "
             f"firm earns about {km(T['senior_pay'])}. <bookmark mark='b'/> A partner takes about {km(T['ppp'])}. "
             "<bookmark mark='c'/> Economists call this a tournament: when only a few can win, the prize has to be large for "
             "the race to be worth running, and the losers' years of hard work are what pays for it.",
             base=[rows.axis, tag], steps=list(rows) + [note])

    def rules(self):
        P = R["pyramid"]
        items = [("promote 10% of finalists", 100 * P["tight"]["odds"], P["tight"]["ppp"], PROFIT),
                 ("promote 19% (the Works)", 100 * P["tour"]["odds"], P["tour"]["ppp"], WHITE),
                 ("promote 60% of finalists", 100 * P["gen"]["odds"], P["gen"]["ppp"], OUT)]
        rows = [["rule", "a new hire's odds", "profit per partner, long run"]] + [[n, f"{o:.0f}%", km(v)] for n, o, v, _ in items]
        t = ctable(rows, col_x=[-5.4, 0.4, 3.4], top=1.6, row_h=0.75, size=18, colors=[WHITE, ASSOC, PARTNER])
        tag = estimate_tag("the Works' firm, each rule's steady state at full demand", size=12)
        beat(self,
             "<bookmark mark='a'/> Change the rule and both sides of the bargain move. <bookmark mark='b'/> Promote ten per cent "
             f"and a new hire's odds fall to {P['tight']['odds'] * 100:.0f} per cent, while each partner takes "
             f"{km(P['tight']['ppp'])}. <bookmark mark='c'/> The Works' nineteen per cent. <bookmark mark='d'/> Promote sixty per "
             f"cent and the odds rise to {P['gen']['odds'] * 100:.0f} per cent, but the prize shrinks to {km(P['gen']['ppp'])}. "
             "Firms that promote freely must find another way to keep their best people; firms that promote sparingly must pay "
             "juniors enough to run a long race they will probably lose.",
             base=[t[0], tag], steps=[VGroup()] + list(t[1:]))

    def pay(self):
        P = R["pyramid"]
        items = [("lawyers: 10th percentile", P["law_p10"], ASSOC, usd(P["law_p10"])),
                 ("lawyers: median", P["law_med"], ASSOC, usd(P["law_med"])),
                 ("lawyers: 90th percentile", P["law_p90"], PARTNER, usd(P["law_p90"])),
                 ("paralegals: median", P["para_med"], TRAINEE, usd(P["para_med"])),
                 ("all jobs: median", P["all_med"], MARKET, usd(P["all_med"]))]
        rows = hbars(items, max_value=380000, x0=-0.6, top=1.8, row=0.75, length=6.0, size=17, bar_h=0.45)
        hd = tx("Annual pay, May 2025, all employers", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("BLS, Occupational Employment and Wage Statistics, May 2025 (employees, not partners)", size=12)
        beat(self,
             "<bookmark mark='a'/> Outside the model, the government's survey of pay shows how wide the race is. A lawyer at the "
             f"tenth percentile earned {usd(P['law_p10'])} in 2025; <bookmark mark='b'/> the median lawyer {usd(P['law_med'])}; "
             f"<bookmark mark='c'/> the ninetieth percentile {usd(P['law_p90'])}, and partners, who own their firms, are not "
             f"counted at all. <bookmark mark='d'/> A paralegal's median was {usd(P['para_med'])}, <bookmark mark='e'/> and the "
             f"median of all American jobs {usd(P['all_med'])}.",
             base=[rows.axis, hd, src], steps=list(rows))

    def scale(self):
        P = R["pyramid"]
        c = stat_cards([(f"{P['promoted']:,.0f}", "people Accenture promoted in fiscal 2026", PARTNER),
                        (f"{P['attrition']:.0f}%", "its voluntary attrition", OUT),
                        (f"{P['acn_people']:,.0f}", "its people, 31 August 2026", ASSOC)], y=0.6, size=36, span=12.4)
        src = source("Accenture plc, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> At the scale of a consultancy, the tournament becomes a machine. Accenture promoted about "
             f"{P['promoted']:,.0f} people in fiscal 2026. <bookmark mark='b'/> {P['attrition']:.0f} per cent of its people left "
             f"of their own accord. <bookmark mark='c'/> And it ended the year with {P['acn_people']:,.0f}. A pyramid that size "
             "has to hire and lose a small town's worth of people every month just to stand still.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("hire many, promote few: the partnership is a tournament", PARTNER),
                 ("the prize must be big, because most entrants lose", PROFIT),
                 ("the rule for promotion divides the pie between today's partners and tomorrow's", ASSOC),
                 ("those who leave become clients, competitors and alumni", TRAINEE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> hire many and promote few: the partnership is a tournament. <bookmark mark='b'/> The prize "
             "must be big, because most entrants lose. <bookmark mark='c'/> The promotion rule divides the pie between today's "
             "partners and tomorrow's. <bookmark mark='d'/> And in this series' reading, those who leave are not wasted: they go "
             "to work for clients, and send work back.",
             base=[head("Up or out"), tag], steps=list(g))
