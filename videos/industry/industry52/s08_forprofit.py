from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Forprofit(VoiceoverScene):
    def construct(self):
        card(self, 6, "For-profit colleges", "What happens when a college is run for its shareholders?",
             "Chapter six. For-profit colleges: their boom, their bust, and the businesses that replaced them.", lit=("dollar", "change"))
        self.boom()
        self.rule()
        self.perdoceo()
        self.partner()
        self.lesson()

    def boom(self):
        F = R["forprofit"]
        ser = {"students at for-profit colleges": ({float(y): v for y, v in F["enrol"].items() if y >= 1990}, OUT)}
        ch = line_chart(ser, x=(1990, 2023), y=(0, 2.5), xticks=[1990, 2000, 2010, 2020], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}m", ylabel="fall enrolment, millions", width=8.0, height=4.0,
                        center=(-1.4, -0.45))
        m = marker(ch.ax, F["peak"], F["peak_v"], f"{F['peak']}: {F['peak_v']:.2f}m", OUT, side=UP)
        L, Lb = ch.lines, ch.labels
        src = source("NCES, Digest of Education Statistics 2024, Table 303.10", size=12)
        beat(self,
             "<bookmark mark='a'/> For-profit colleges, owned by investors, grew fast after 2000, mostly online, mostly for "
             f"adults working while they studied. <bookmark mark='b'/> Enrolment peaked in {F['peak']} at {F['peak_v']:.1f} "
             f"million students, then halved by {F['last_y']}, while regulators and courts examined their recruiting, their "
             "students' debts and their graduates' earnings.",
             base=[ch.frame, src], steps=[VGroup(L["students at for-profit colleges"], Lb["students at for-profit colleges"]), m])

    def rule(self):
        F = R["forprofit"]
        bar = Rectangle(width=10, height=0.9, stroke_color=GREY_B, stroke_width=2).move_to([0, 0.6, 0])
        fed = Rectangle(width=9, height=0.9, stroke_width=0, fill_color=FED, fill_opacity=0.85).align_to(bar, LEFT).align_to(bar, DOWN)
        oth = Rectangle(width=1, height=0.9, stroke_width=0, fill_color=AID, fill_opacity=0.85).align_to(bar, RIGHT).align_to(bar, DOWN)
        l1 = tx(f"up to {100 - F['ninety']:.0f}% from federal student aid", 18, FED, bold=True).next_to(fed, DOWN, buff=0.2)
        l2 = tx(f"at least {F['ninety']:.0f}% from anywhere else", 18, AID, bold=True).next_to(oth, UP, buff=0.2)
        note = tx(f"{F['loan_fp']:.0f}% of their new full-time students borrow, against {F['loan_np']:.0f}% at private non-profits", 18, OUT
                  ).move_to([0, -1.8, 0])
        src = source("34 CFR 668.28 (the 90/10 rule); NCES, Digest of Education Statistics 2024, Table 331.20", size=12)
        beat(self,
             "<bookmark mark='a'/> Their customers mostly pay with federal grants and loans. So the law sets a limit, known "
             f"as the ninety-ten rule: <bookmark mark='b'/> a for-profit college must earn at least {F['ninety']:.0f} per cent "
             "of its revenue from somewhere other than federal student aid. <bookmark mark='c'/> And its students borrow "
             f"more: {F['loan_fp']:.0f} per cent of new full-time students, against about half at private non-profits.",
             base=[src, bar], steps=[VGroup(fed, l1), VGroup(oth, l2), note])

    def perdoceo(self):
        F = R["forprofit"]
        items = [("Perdoceo, 2009", F["prdo09"], OUT, bn(F["prdo09"], 2)), ("Perdoceo, 2025", F["prdo25"], OUT, bn(F["prdo25"], 2))]
        rows = hbars(items, max_value=2.0, x0=0.6, top=0.9, row=1.1, length=5.0, size=18, bar_h=0.6)
        hd = tx("Revenue of one of the largest for-profit college groups", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("SEC company facts (Perdoceo Education, Forms 10-K)", size=12)
        beat(self,
             f"<bookmark mark='a'/> One of the largest groups, Perdoceo, took in {F['prdo09']:.1f} billion dollars in 2009. "
             "<bookmark mark='b'/> By 2025 it was less than half that size, and profitable: smaller, cheaper to run, and "
             "online.",
             base=[rows.axis, hd, src], steps=list(rows))

    def partner(self):
        F = R["forprofit"]
        u = VGroup(draw.schoolhouse(2.0, color="#4F8FE6"), tx("Grand Canyon University: a non-profit", 16, COLLEGE, bold=True)).arrange(DOWN, buff=0.1).move_to([-3.8, 0.4, 0])
        c = VGroup(draw.bank_building(1.6, color=OUT, sign="GCE"), tx("Grand Canyon Education: listed, for profit", 16, OUT, bold=True)).arrange(DOWN, buff=0.1).move_to([3.8, 0.4, 0])
        arr = Arrow(u.get_right(), c.get_left(), buff=0.3, color=STOCK, stroke_width=5)
        lab = tx(f"{F['gcu_share']:.0f}% of tuition and fees", 18, STOCK, bold=True).next_to(arr, UP, buff=0.12)
        lab2 = tx("for marketing, technology, counselling and back office", 14, GREY_A).next_to(arr, DOWN, buff=0.12)
        note = tx(f"GCE's revenue, 2025: {bn(F['lope'], 2)}; operating income {bn(F['lope_op'], 2)}", 17, WHITE).to_edge(DOWN, buff=1.0)
        src = source("Grand Canyon Education, Form 10-K for 2025; SEC company facts", size=12)
        beat(self,
             "<bookmark mark='a'/> The model that replaced many of them splits the college in two. Grand Canyon University is "
             "a non-profit. <bookmark mark='b'/> A listed company, Grand Canyon Education, runs its marketing, technology, "
             f"counselling and back office, <bookmark mark='c'/> in return for {F['gcu_share']:.0f} per cent of the "
             f"university's tuition and fee revenue. That company took in about {F['lope']:.1f} billion dollars in 2025 and "
             "kept roughly a quarter of it as operating income. Other universities buy similar services for their online "
             "programmes, from firms the trade calls online programme managers.",
             base=[src], steps=[u, c, VGroup(arr, lab, lab2, note)])

    def lesson(self):
        lines = [("for-profit colleges live on federal student aid, up to 90% of revenue", FED),
                 ("their students borrow most, and their enrolment halved after 2010", OUT),
                 ("the survivors are smaller, online and profitable", COLLEGE),
                 ("and service companies now take a share of non-profits' tuition", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> For-profit colleges live on federal student aid, up to ninety per cent of their revenue. "
             "<bookmark mark='b'/> Their students borrow most, and their enrolment halved after 2010. <bookmark mark='c'/> "
             "The survivors are smaller, online and profitable, <bookmark mark='d'/> and service companies now take a share "
             "of non-profits' tuition instead.",
             base=[head("For-profit colleges"), tag], steps=list(g))
