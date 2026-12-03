from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Costs(VoiceoverScene):
    def construct(self):
        card(self, 4, "Why costs rise", "Is a degree dear because teaching is dear, or because colleges spend what they get?",
             "Chapter four. Why costs rise: three explanations, and which the numbers support.", lit=("make", "change"))
        self.baumol()
        self.chart()
        self.functions()
        self.bowen()
        self.jobs()
        self.lesson()

    def baumol(self):
        board = draw.chalkboard(3.4, text="a class of 30, one teacher").move_to([-3.4, 0.6, 0])
        fac = draw.factory(2.2).move_to([3.4, 0.6, 0])
        l1 = tx("teaching: the same hours per student, decade after decade", 16, STUDENT, bold=True).next_to(board, DOWN, buff=0.3)
        l2 = tx("making goods: more output per hour every year", 16, IN, bold=True).next_to(fac, DOWN, buff=0.3)
        for m in (l1, l2):
            fit(m, 6.2)
        tag = estimate_tag("this series' explanation, after William Baumol's 'cost disease'", size=12)
        beat(self,
             "<bookmark mark='a'/> The first explanation is the economist William Baumol's. In 1966 he and William Bowen made "
             "it about the performing arts: a string quartet needs four players for as long as it did two centuries ago. A "
             "lecture or a seminar, likewise, takes about as many teacher-hours per student as it did fifty years ago. "
             "<bookmark mark='b'/> A factory makes far more per worker-hour every decade. Yet the teacher's wage has to keep "
             "up with the factory worker's, or teachers would leave. So teaching gets dearer relative to goods, every year, "
             "without anyone doing anything wrong. Economists call it the cost disease, and it afflicts every service that is "
             "mostly a person's time: a haircut, a nurse's shift, a live concert.",
             base=[tag], steps=[VGroup(board, l1), VGroup(fac, l2)])

    def chart(self):
        C = R["costs"]
        b = C["baumol"]
        ser = {"price of a year of teaching, relative to goods": ({float(t): v for t, v in zip(b["years"], b["relative"])}, OUT)}
        ch = line_chart(ser, x=(0, 40), y=(0, 2.5), xticks=[0, 10, 20, 30, 40], yticks=[0, 1, 2], xfmt=lambda v: f"yr {int(v)}",
                        yfmt=lambda v: f"{v:.0f}x", ylabel="relative price", width=7.6, height=3.8, center=(-1.8, -0.5))
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag(f"the Works: goods' productivity grows {get('wk52.prod'):.0f}% a year; teaching's does not", size=12)
        beat(self,
             "<bookmark mark='a'/> With productivity in goods growing two per cent a year, the relative price of a year of "
             "teaching more than doubles in forty years. Baumol's effect alone could explain a good part of the rise in "
             f"tuition. But not all of it: public tuition rose {C['real_mult_pub']:.1f} times after inflation in sixty years, "
             "faster than the effect would predict through the 1980s, 1990s and 2000s. Something else was pushing too.",
             base=[ch.frame, tag], steps=[VGroup(L["price of a year of teaching, relative to goods"], Lb["price of a year of teaching, relative to goods"])])

    def functions(self):
        G = R["costs"]["growth"]
        names = {"hospital": "hospitals", "aid": "aid to students", "academic": "academic support", "student": "student services",
                 "institutional": "institutional support", "research": "research", "auxiliary": "housing, dining, sport",
                 "instruction": "instruction"}
        order = sorted(names, key=lambda k: -(G[k][1] / G[k][0]))
        items = [(names[k], 100 * (G[k][1] / G[k][0] - 1), STUDENT if k == "instruction" else MARKET, f"+{100 * (G[k][1] / G[k][0] - 1):.0f}%")
                 for k in order]
        rows = hbars(items, max_value=160, x0=0.4, top=2.1, row=0.55, length=5.2, size=15, bar_h=0.32)
        hd = tx("Public universities' spending, 2009-10 to 2021-22, current dollars", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("NCES, Digest of Education Statistics 2023, Table 334.10; this series' growth rates", size=12)
        t = G["total"]
        beat(self,
             "<bookmark mark='a'/> The second explanation: colleges spend more on everything around teaching. In the twelve "
             f"years to 2021-22, public universities' spending rose {100 * (t[1] / t[0] - 1):.0f} per cent. "
             f"<bookmark mark='b'/> Teaching rose {100 * (G['instruction'][1] / G['instruction'][0] - 1):.0f} per cent, the "
             "slowest of the big items; support for students and faculty, administration and aid all rose faster, and "
             "hospitals most of all.",
             base=[rows.axis, hd, src], steps=[rows[:-1], rows[-1]])

    def bowen(self):
        g = VGroup(tx("the third explanation", 18, GREY_A, bold=True),
                   tx("a prestigious college spends what it can raise", 24, COLLEGE, bold=True),
                   tx("because prestige, not profit, is the goal, and prestige is relative", 20, WHITE),
                   tx("so more revenue becomes more spending: faculty, buildings, services, aid", 20, WHITE)
                   ).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' summary of an argument made by the economist Howard Bowen (1980)", size=12)
        beat(self,
             "<bookmark mark='a'/> The third explanation comes from a different Bowen, the economist Howard Bowen, who in "
             "1980 put it as a set of laws. <bookmark mark='b'/> A college does not try to make a profit. It tries to be "
             "excellent, and excellence is measured against other colleges, so no amount of money is ever enough. "
             "<bookmark mark='c'/> So it raises all the money it can, <bookmark mark='d'/> and spends all it raises: on "
             "faculty, buildings, services and aid. Then the price is set by what families and governments will pay, not by "
             "what teaching costs.",
             base=[tag], steps=list(g))

    def jobs(self):
        J = R["costs"]["jobs"]
        cols = {"local government education": STATE, "state government education": COLLEGE, "private educational services": FAMILY}
        ser = {k: ({kk: vv for kk, vv in v.items() if kk >= 1990}, cols[k]) for k, v in J.items()}
        ch = line_chart(ser, x=(1990, 2027), y=(0, 9), xticks=[1990, 2000, 2010, 2020], yticks=[0, 3, 6, 9], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}m", ylabel="people employed, millions", width=8.2, height=4.0, center=(-1.4, -0.45),
                        nudge={"state government education": 0.12, "private educational services": -0.12})
        L, Lb = ch.lines, ch.labels
        src = source("BLS, Current Employment Statistics, via FRED (state government education is mostly public universities)", size=12)
        last = {k: v[max(v)] for k, v in J.items()}
        beat(self,
             f"<bookmark mark='a'/> Education is people. Local governments employ {last['local government education']:.1f} "
             f"million in schools; <bookmark mark='b'/> state governments {last['state government education']:.1f} million, "
             "most of them at public universities; <bookmark mark='c'/> private schools and colleges more than twice as many "
             "as in 1990. Whatever else a college buys, most of its money goes on people's time.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in ("local government education", "state government education",
                                                                       "private educational services")])

    def lesson(self):
        lines = [("teaching's productivity barely grows, so its relative price rises", STUDENT),
                 ("colleges have added more around teaching than in it", MARKET),
                 ("and prestige-seeking colleges spend what they can raise", COLLEGE),
                 ("all three are true; the second and third explain the excess", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Teaching's productivity barely grows, so its relative price rises. <bookmark mark='b'/> "
             "Colleges have added more around teaching than in it. <bookmark mark='c'/> And prestige-seeking colleges spend "
             "what they can raise. <bookmark mark='d'/> Our own reading of the evidence: all three are at work, and the "
             "second and third explain the part Baumol cannot.",
             base=[head("Why costs rise"), tag], steps=list(g))
