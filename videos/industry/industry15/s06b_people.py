from __future__ import annotations

from videos.industry.industry15.common import *  # noqa: F403

JOBS = {"technicians": DIE, "assistant engineers and clerks": SILICON, "professionals": LIGHT, "managers": PRICE}


class People(VoiceoverScene):
    def construct(self):
        card(self, 6, "The people in the fab", "Who works in a fab, and why do fabs cluster?",
             "Chapter six. The people in the fab.", lit=("make", "moat"))
        self.jobs()
        self.pay()
        self.bonus()
        self.america()
        self.shortfall()
        self.cluster()
        self.lesson()

    def jobs(self):
        P = R["people"]
        n = {k: int(round(v / 1000)) for k, v in P["func"].items()}
        grid = VGroup(*[draw.person(0.42, JOBS[k]) for k in JOBS for _ in range(n[k])]).arrange_in_grid(
            rows=7, buff=(0.09, 0.1)).move_to([-2.7, -0.15, 0])
        groups, i = [], 0
        for k in JOBS:
            groups.append(VGroup(*grid[i:i + n[k]]))
            i += n[k]
        legend = [VGroup(Square(0.22, stroke_width=0, fill_color=c, fill_opacity=1),
                         VGroup(tx(k, 17, c, bold=True), tx(f"{P['func'][k]:,.0f}", 15, GREY_A)).arrange(
                             DOWN, aligned_edge=LEFT, buff=0.04)).arrange(RIGHT, buff=0.15)
                  for k, c in JOBS.items()]
        for j, row in enumerate(legend):
            row.move_to([1.55, 1.75 - 0.72 * j, 0], aligned_edge=LEFT)
        degree = VGroup(draw.mortarboard(1.1), VGroup(tx(f"{P['postgrad']:.0f}%", 34, PRICE, bold=True),
                                                      tx("hold a master's degree or a PhD", 15, GREY_A)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06)).arrange(RIGHT, buff=0.3).move_to([3.6, -1.85, 0])
        key = tx("each figure: 1,000 employees", 13, GREY_B).next_to(grid, DOWN, buff=0.2)
        hd = head("TSMC's employees at the end of 2025, by job")
        src = source("TSMC, Form 20-F 2025 (Item 6: employees by function and by education)", size=12)
        beat(self,
             f"Chapter five counted about {words(P['staff'] / 1000)} thousand people at TSMC. Who are they? "
             f"<bookmark mark='a'/> About {words(P['func']['technicians'] / 1000)} thousand are technicians, who run and "
             "mend the machines in shifts around the clock. <bookmark mark='b'/> About one in "
             "eight are assistant engineers and clerks. <bookmark mark='c'/> The largest group, about half of everyone, are "
             "engineers and other professionals, who tune each step a wafer passes through and hunt down the causes of "
             "defects. <bookmark mark='d'/> Nearly "
             f"{words(P['func']['managers'] / 1000)} thousand are managers. <bookmark mark='e'/> And more than half of all "
             "of them hold a master's degree or a doctorate. A fab is a factory where the typical worker has a "
             "postgraduate degree.",
             base=[hd, src, key], steps=[VGroup(groups[0], legend[0]), VGroup(groups[1], legend[1]),
                                         VGroup(groups[2], legend[2]), VGroup(groups[3], legend[3]), degree])

    def pay(self):
        P = R["people"]
        cols = {"chipmaking": PRICE, "all manufacturing": SILICON, "all private jobs": GREY_B}
        rows = hbars([(k, v, cols[k], f"${v:.2f}") for k, v in P["pay"].items()], max_value=60, x0=-1.6, top=1.3,
                     row=1.05, length=6.4, size=19, bar_h=0.6)
        chip = draw.chip(0.7, PRICE).next_to(rows[0][0], LEFT, buff=0.35)
        hd = head("What an hour of work paid in America in 2025 (average hourly earnings, all employees)")
        src = source("US Bureau of Labor Statistics, Current Employment Statistics: semiconductor and related device "
                     "manufacturing (NAICS 334413), manufacturing, total private; annual average of monthly data", size=12)
        beat(self,
             "The pay follows the skill. <bookmark mark='a'/> An hour of work in American chipmaking paid about "
             f"{words(P['pay']['chipmaking'])} dollars in 2025, <bookmark mark='b'/> against about "
             f"{words(P['pay']['all manufacturing'])} across all of manufacturing <bookmark mark='c'/> and "
             f"{words(P['pay']['all private jobs'])} across all private jobs. That is about {P['pay_ratio']:.1f} times the "
             "factory average.",
             base=[hd, src, rows.axis, chip], steps=list(rows))

    def bonus(self):
        P = R["people"]
        cards = stat_cards([(f"NT${P['bonus_twd']:.0f}bn", "TSMC's employee bonuses for 2025's profits", PRICE),
                            (f"{100 * P['bonus_share']:.0f}%", "share of the year's net profit", DIE),
                            (f"${P['bonus_each'] / 1000:.0f}k", "a head, if shared equally (it is not)", GOOD)],
                           y=1.0, size=40)
        coins = VGroup(*[draw.coin_stack(k, r=0.17) for k in (3, 5, 7, 9, 11, 13)]).arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
        coins.move_to([0, -2.0, 0])
        hd = head("Sharing the profit")
        src = source("TSMC, Form 20-F 2025 (business performance bonus and cash profit sharing for 2025, NT$103.1bn each); "
                     "converted at NT$31.2 to the dollar (2025 average)", size=12)
        beat(self,
             "TSMC also shares its profits with its staff. <bookmark mark='a'/> For 2025 it set aside about "
             f"{P['bonus_twd']:.0f} billion Taiwan dollars in bonuses. "
             f"<bookmark mark='b'/> That is about one dollar in every {words(1 / P['bonus_share'])} of the year's profit. "
             f"<bookmark mark='c'/> Shared out equally, which it is not, it would come to about {words(P['bonus_each'] / 1000)} "
             "thousand US dollars for each employee, on top of pay. People who know why a yield has fallen are hard to "
             "replace, and keeping them is part of the cost of making chips.",
             base=[hd, src, coins], steps=list(cards))

    def america(self):
        P = R["people"]
        jobs = {y: v for y, v in P["jobs"].items() if y <= 2025}
        py, pv = P["peak"]
        lm, lv = P["last"]
        ch = line_chart({"chipmaking jobs": (jobs, DIE)}, x=(1972, 2026), y=(0, 320),
                        xticks=[1972, 1980, 1990, 2000, 2010, 2020], yticks=[0, 100, 200, 300],
                        yfmt=lambda v: f"{v:.0f}k", ylabel="people employed, thousands (annual average)", width=9.4,
                        height=4.3, center=(-0.5, -0.45), label_end=False)
        first = marker(ch.ax, 1972, jobs[1972], f"1972: {jobs[1972]:.0f}k", DIE, side=UP)
        peak = marker(ch.ax, py, pv, f"{py}: {pv:.0f}k, the peak", PRICE, side=UP)
        now = marker(ch.ax, 2025.7, lv, f"{lm[:4]}: {lv:.0f}k", BAD, side=DOWN)
        hd = head("People employed making semiconductors in America")
        src = source(f"US Bureau of Labor Statistics, Current Employment Statistics, NAICS 334413 (seasonally adjusted; "
                     f"latest month {lm})", size=12)
        fall = 1 - lv / pv
        beat(self,
             "In America the story runs the other way. <bookmark mark='a'/> The government has counted the people "
             "employed making semiconductors since 1972; their number grew for three decades, <bookmark mark='b'/> to "
             f"a peak of about {words(pv)} thousand in {py}. <bookmark mark='c'/> Then it fell, by about "
             f"{100 * fall:.0f} per cent to the latest month, even as American companies sold more chips than ever. Much of "
             "the making moved to the foundries of Asia, as the next chapter explains.",
             base=[ch.frame, hd, src], steps=[VGroup(ch.lines["chipmaking jobs"], first), peak, now])

    def shortfall(self):
        S = R["people"]["sia"]
        bars = vbars([("2023", S["now"] / 1000, SILICON, f"{S['now'] / 1000:.0f}k"),
                      ("2030, projected", S["y2030"] / 1000, DIE, f"{S['y2030'] / 1000:.0f}k")],
                     base_y=-2.3, height=3.6, width=1.3, gap=0.6, size=16, max_value=480)
        bars.move_to([-4.4, -0.55, 0])
        gap = stat_cards([(f"{S['gap'] / 1000:.0f}k", f"new jobs that could go unfilled: {S['share']:.0f}% of them", BAD)],
                         y=1.55, size=40, span=5.6)
        gap.move_to([2.3, 1.55, 0])
        cols = {"technicians": PRICE, "four-year engineers": LIGHT, "master's and PhD engineers": DIE}
        split = hbars([(k, v, cols[k], f"{v:.0f}%") for k, v in S["split"].items()], max_value=40, x0=2.05, top=-0.35,
                      row=0.72, length=3.3, size=15, bar_h=0.42)
        sl = tx("who the missing workers are", 15, GREY_A).next_to(split, UP, buff=0.2).align_to(split, RIGHT)
        hd = head("America's chip industry, designers included: the workers it may lack")
        src = source("Semiconductor Industry Association and Oxford Economics, 'Chipping Away' (July 2023), executive summary; "
                     "a trade group's projection, not a count", size=12)
        beat(self,
             "Can America find the people for the fabs it is now building? <bookmark mark='a'/> A 2023 study for the "
             "Semiconductor Industry Association, the chipmakers' trade group, expects the whole "
             f"industry, designers included, to grow from about {S['now'] / 1000:.0f} thousand workers to about "
             f"{S['y2030'] / 1000:.0f} thousand by 2030. <bookmark mark='b'/> At the rate students now finish the right "
             f"degrees, about {words(S['gap'] / 1000)} thousand of the new jobs, more than half, could go unfilled. "
             "<bookmark mark='c'/> And the biggest gap is not in doctors of physics. It is in technicians, with two-year "
             "degrees and certificates. It is a lobby's projection, but the shape is telling.",
             base=[hd, src, split.axis, sl], steps=[bars, gap, VGroup(*split)])

    def cluster(self):
        P = R["people"]
        pl = P["places"]
        cols = {"Taiwan": DIE, "North America": PRICE, "China": BAD, "Japan": LIGHT, "Europe": GOOD}
        rows = hbars([(k, v / 1000, cols[k], f"{v:,.0f}") for k, v in pl.items()], max_value=80, x0=-3.4, top=2.25,
                     row=0.5, length=7.6, size=16, bar_h=0.34)
        q1 = quote(["'An important aspect of our business operation is an ecosystem of interconnected semiconductor fabs,",
                    "employees and suppliers ... we are able to temporarily reassign thousands of our engineers",
                    "and other relevant personnel from one manufacturing site to another'"],
                   "TSMC, Form 20-F 2025, risk factors", size=15, width=11.6).move_to([0, -0.95, 0])
        q2 = quote(["Abroad: 'higher costs associated with the construction of new fabs, establishing supply chains ...",
                    "in different locations, sustaining our current level of productivity ... and recruiting and retaining talent'"],
                   "TSMC, Form 20-F 2025, risk factors", size=15, width=11.6).move_to([0, -2.6, 0])
        hd = head("Where TSMC's people work (end of 2025)")
        src = source("TSMC, Form 20-F 2025 (Item 6: employees by location)", size=12)
        beat(self,
             f"Which is why fabs cluster. <bookmark mark='a'/> About {100 * P['taiwan_share']:.0f} per cent of TSMC's people "
             "work in Taiwan, most of them in three science parks. <bookmark mark='b'/> North America is the biggest group "
             "outside, and it has nearly doubled in two years. <bookmark mark='c'/> TSMC's filing explains the pull of "
             "home: fabs, staff and suppliers so close together that it can lend thousands of engineers from one site to "
             "another. <bookmark mark='d'/> Abroad, it warns, everything costs more, the people included.",
             base=[hd, src, rows.axis], steps=[rows[0], VGroup(*rows[1:]), q1, q2])

    def lesson(self):
        lines = [("fabs run on engineers: half of TSMC's staff, most with postgraduate degrees", LIGHT),
                 ("chipmaking pays well above the factory average, and bonuses share the profit", PRICE),
                 ("the scarcest worker in America's plans may be the technician", DIE),
                 ("people, suppliers and fabs sit close together, so the industry clusters", GOOD)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.1, 0])
        beat(self,
             "Four things to take from the fab floor. <bookmark mark='a'/> Fabs are run by engineers, and highly "
             "schooled ones. <bookmark mark='b'/> They are paid well, and share in the profit. <bookmark mark='c'/> The "
             "worker America may lack most is the technician. <bookmark mark='d'/> And because the people, the suppliers "
             "and the fabs work best close together, the industry gathers in a few places.",
             base=[head("The people in the fab")], steps=list(g))
