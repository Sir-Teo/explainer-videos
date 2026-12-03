from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: staff a pyramid", "How many juniors should a firm hire, and how many should it make partner?",
             "Chapter one. Run it. You run a law firm. Each year you decide how many young lawyers to hire, and how many of those "
             "who stay eight years to make partner.", lit=("make", "dollar"))
        self.firm_setup()
        self.funnel()
        self.accounts()
        self.policies()
        self.paths()
        self.demand()
        self.lesson()

    def firm_setup(self):
        U = R["run"]
        F, b = U["firm"], U["base"][0]
        a_w, p_w = 0.012 * b["associates"], 0.012 * b["partners"]
        bottom = Rectangle(width=a_w, height=1.1, stroke_width=0, fill_color=ASSOC, fill_opacity=0.9).move_to([-3.2, -1.2, 0])
        top = Rectangle(width=p_w, height=1.1, stroke_width=0, fill_color=PARTNER, fill_opacity=0.95).next_to(bottom, UP, buff=0.08)
        lb = tx(f"{b['associates']:.0f} associates", 17, ASSOC, bold=True).next_to(bottom, DOWN, buff=0.15)
        lt = tx(f"{b['partners']:.0f} partners", 17, PARTNER, bold=True).next_to(top, UP, buff=0.15)
        rules = VGroup(tx(f"hire {F.hires:.0f} new lawyers a year", 17, ASSOC),
                       tx(f"{100 * F.stay:.0f}% stay each year; the rest leave", 17, WHITE),
                       tx(f"after {F.years} years, {100 * F.promote:.0f}% become partners; the rest leave", 17, PARTNER),
                       tx(f"{100 * F.retire:.0f}% of partners retire each year", 17, GREY_A),
                       tx(f"bill ${F.rate0:.0f} to ${F.rate0 + F.rate_step * (F.years - 1):.0f} an hour for associates, "
                          f"${F.partner_rate:,.0f} for partners", 17, CLIENT)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([2.9, 0.1, 0])
        for m in rules:
            fit(m, 7.2)
        tag = estimate_tag("the Works' firm (explainer/industry/works/partnership.py): this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> Start with the Works' firm. The Works is our workshop of model companies, built in code with "
             "made-up people and realistic numbers, so that we can change one rule at a time and watch what happens. This one "
             "is a law firm in its steady state: about four hundred associates <bookmark mark='b'/> and a hundred partners. "
             "<bookmark mark='c'/> It hires eighty-two new lawyers a year. Each year fifteen per cent of the associates leave "
             "of their own accord. After eight years, the firm makes nineteen per cent of those still there partners, and the "
             "rest leave: up or out. Partners retire at five per cent a year. Clients pay by the hour, more for seniors, most "
             "for partners.",
             base=[tag], steps=[VGroup(bottom, lb), VGroup(top, lt), rules])

    def funnel(self):
        U = R["run"]
        co, T = U["cohorts"], U["tour"]
        made = U["firm"].promote * co[-1]
        items = [(f"year {k + 1}", n, interpolate_color(ManimColor(ASSOC), ManimColor("#2F6FA3"), k / 7), f"{n:.0f}")
                 for k, n in enumerate(co)] + [("made partner", made, PARTNER, f"{made:.1f}")]
        rows = hbars(items, max_value=90, x0=-1.2, top=2.3, row=0.45, length=6.0, size=15, bar_h=0.3)
        odds = tx(f"a new hire's odds of partnership: {100 * T['odds']:.0f}%", 21, PARTNER, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works' firm in its steady state", size=12)
        beat(self,
             f"<bookmark mark='a'/> Follow one year's class. Eighty-two start. <bookmark mark='b'/> Each year a few leave, so "
             f"{co[-1]:.0f} reach their eighth year. <bookmark mark='c'/> About {made:.0f} are made partner. "
             f"<bookmark mark='d'/> So a new hire's odds of partnership are about {100 * T['odds']:.0f} per cent: one in "
             f"{1 / T['odds']:.0f}.",
             base=[rows.axis, tag], steps=[rows[0], rows[1:8], rows[8], odds])

    def accounts(self):
        b = R["run"]["base"][0]
        items = [("fees billed", b["revenue"] / 1e6, CLIENT, f"${b['revenue'] / 1e6:.0f}m"),
                 ("associates' pay", b["salaries"] / 1e6, ASSOC, f"${b['salaries'] / 1e6:.0f}m"),
                 ("offices, support staff, systems", b["overhead"] / 1e6, SUPPORT, f"${b['overhead'] / 1e6:.0f}m"),
                 ("left for the partners", b["profit"] / 1e6, PROFIT, f"${b['profit'] / 1e6:.0f}m")]
        rows = hbars(items, max_value=520, x0=-0.6, top=1.8, row=0.8, length=6.0, size=17, bar_h=0.5)
        ppp = tx(f"profit per partner: {km(b['ppp'])}; clients use {100 * b['util']:.0f}% of the firm's hours", 20, PARTNER,
                 bold=True).to_edge(DOWN, buff=1.0)
        fit(ppp)
        tag = estimate_tag("the Works' firm in its first year", size=12)
        beat(self,
             f"<bookmark mark='a'/> In a year the firm bills about {b['revenue'] / 1e6:.0f} million dollars. "
             "<bookmark mark='b'/> Associates' pay takes about a quarter of it. <bookmark mark='c'/> Offices, secretaries, "
             f"technology and insurance take about a third. <bookmark mark='d'/> That leaves {b['profit'] / 1e6:.0f} million "
             f"for the hundred partners: <bookmark mark='e'/> about {b['ppp'] / 1e6:.1f} million dollars each. And there is "
             f"slack: clients want only {100 * b['util']:.0f} per cent of the hours its lawyers could bill.",
             base=[rows.axis, tag], steps=list(rows) + [ppp])

    def policies(self):
        P = R["run"]["paths"]
        hdr = ["policy for five years", "partners", "associates", "hours used", "profit per partner"]
        rows = [hdr] + [[k, f"{a[-1]['partners']:.0f}", f"{a[-1]['associates']:.0f}", f"{100 * a[-1]['util']:.0f}%",
                         km(a[-1]["ppp"])] for k, a in P.items()]
        t = ctable(rows, col_x=[-5.6, -0.9, 1.1, 3.1, 5.2], top=2.1, row_h=0.62, size=17,
                  colors=[WHITE, PARTNER, ASSOC, CLIENT, PROFIT])
        tag = estimate_tag("the Works' firm, five years on; clients' demand grows 2% a year", size=12)
        beat(self,
             "<bookmark mark='a'/> Now the firm is yours. Clients' demand will grow two per cent a year, and for five years "
             "you set the policy. You can carry on as before. You can promote sixty per cent of each class instead of "
             "nineteen, to keep your best people. You can promote only ten per cent. Or you can change the intake: hire sixty "
             "a year instead of eighty-two, to save on salaries, or a hundred and twenty, to be ready for growth. Which "
             "policy leaves each partner richest after five years? Pause here, and pick one. <bookmark mark='b'/> Carry on as "
             "before, and the work grows into the firm's spare hours: profit per partner rises to "
             f"{km(P['as before'][-1]['ppp'])}. <bookmark mark='c'/> Promote sixty per cent, and there are "
             f"{P['promote 60%'][-1]['partners']:.0f} partners sharing the profit: {km(P['promote 60%'][-1]['ppp'])} each. "
             f"<bookmark mark='d'/> Promote only ten per cent and each partner gets {km(P['promote 10%'][-1]['ppp'])}, the "
             "most of all, for now. <bookmark mark='e'/> Hire sixty a year and the firm runs out of hands, and profit per "
             "partner ends below carrying on. <bookmark mark='f'/> Hire a hundred and twenty and clients use only "
             f"{100 * P['hire 120 a year'][-1]['util']:.0f} per cent of their hours: profit per partner falls to "
             f"{km(P['hire 120 a year'][-1]['ppp'])}.",
             base=[t[0], tag], steps=[VGroup()] + list(t[1:]))

    def paths(self):
        P = R["run"]["paths"]
        cols = {"as before": WHITE, "promote 60%": OUT, "promote 10%": PROFIT, "hire 60 a year": TRAINEE, "hire 120 a year": CLIENT}
        ser = {k: ({float(a["year"]): a["ppp"] / 1e6 for a in v}, cols[k]) for k, v in P.items()}
        ch = line_chart(ser, x=(0, 5), y=(1.0, 3.0), xticks=[0, 1, 2, 3, 4, 5], yticks=[1.0, 1.5, 2.0, 2.5, 3.0],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"${v:.1f}m", ylabel="profit per partner",
                        width=7.8, height=4.2, center=(-1.6, -0.4),
                        nudge={"promote 10%": 0.18, "as before": 0.0, "hire 60 a year": -0.18, "promote 60%": 0.0, "hire 120 a year": 0.0})
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works' firm", size=12)
        beat(self,
             "<bookmark mark='a'/> Year by year, the paths split. <bookmark mark='b'/> Generous promotion dilutes the partners "
             "at once. <bookmark mark='c'/> Stingy promotion enriches them, for now. <bookmark mark='d'/> Too few hires leaves work "
             "undone; <bookmark mark='e'/> too many leaves people idle, and idle lawyers are paid all the same.",
             base=[ch.frame, tag], steps=[VGroup(L["as before"], Lb["as before"]), VGroup(L["promote 60%"], Lb["promote 60%"]),
                                          VGroup(L["promote 10%"], Lb["promote 10%"]), VGroup(L["hire 60 a year"], Lb["hire 60 a year"]),
                                          VGroup(L["hire 120 a year"], Lb["hire 120 a year"])])

    def demand(self):
        P = R["run"]["paths"]
        b = P["as before"]
        ser = {"share of hours clients use": ({float(a["year"]): 100 * a["util"] for a in b}, CLIENT)}
        ch = line_chart(ser, x=(0, 5), y=(80, 95), xticks=[0, 1, 2, 3, 4, 5], yticks=[80, 85, 90, 95], xfmt=lambda v: f"yr {int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="utilization, as before", width=7.6, height=3.8, center=(-1.6, -0.5))
        cap = hline(ch.ax, 100 * R["run"]["firm"].cap, 0, 5, color=GREY_B, text=f"the ceiling: {100 * R['run']['firm'].cap:.0f}%")
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works' firm", size=12)
        beat(self,
             "<bookmark mark='a'/> Why does doing nothing new pay? Because the firm started with spare hours. As clients' demand "
             "grows, more of each lawyer's time is billed, <bookmark mark='b'/> until it hits a ceiling: holidays, training and "
             "work clients refuse to pay for. After that, the firm must hire, or turn work away.",
             base=[ch.frame, tag], steps=[VGroup(L["share of hours clients use"], Lb["share of hours clients use"]), cap])

    def lesson(self):
        lines = [("a firm's profit depends on how many people each partner keeps busy", ASSOC),
                 ("promote too many and the profit is shared too thinly", OUT),
                 ("hire too many and they sit idle; too few and work is lost", CLIENT),
                 ("the art is matching the pyramid to the work, years ahead", PARTNER)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "So: <bookmark mark='a'/> a firm's profit depends on how many people each partner keeps busy. <bookmark mark='b'/> "
             "Promote too many and the profit is shared too thinly. <bookmark mark='c'/> Hire too many and they sit idle; hire too "
             "few and the work goes elsewhere. <bookmark mark='d'/> Running a partnership is the art of matching a pyramid of "
             "people to the work, years before the work arrives.",
             base=[head("Run it: staff a pyramid"), tag], steps=list(g))
