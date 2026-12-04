from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Paid(VoiceoverScene):
    def construct(self):
        card(self, 3, "How a hospital is paid", "By the day, by the case, by the service or by the head: what does each make it do?",
             "Chapter three. How a hospital is paid, and what each way of paying makes it do.", lit=("dollar", "change"))
        self.four()
        self.day_case()
        self.service_head()
        self.history()
        self.lesson()

    def four(self):
        rows = [["paid", "the hospital gains by", "the risk"],
                ["by the day", "keeping patients longer", "stays that are too long"],
                ["by the case", "discharging sooner, costing less", "discharging too soon, picking easy cases"],
                ["by the service", "doing more tests and procedures", "care that is not needed"],
                ["by the head", "keeping members out of hospital", "care withheld"]]
        cols = [[None] * 3] + [[c, None, OUT] for c in (MEDICAID, MEDICARE, PRIVATE, IN)]
        t = table(rows, col_x=[-6.2, -3.4, 1.2], top=1.8, row_h=0.75, size=18, colors=cols)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "There are four basic ways to pay a hospital. <bookmark mark='a'/> By the day: a rate for every night a patient stays. "
             "<bookmark mark='b'/> By the case: one price for an admission of a given kind, however long it lasts. "
             "<bookmark mark='c'/> By the service: a fee for every test, scan and procedure. <bookmark mark='d'/> And by the head: a "
             "fixed sum a year for each person a provider looks after, whatever they need. Each rewards something different.",
             base=[t[0], tag], steps=list(t[1:]))

    def day_case(self):
        C = R["paid"]["curves"]
        ser = {"paid by the day": (C["per day"], MEDICAID), "paid by the case": (C["per case"], MEDICARE)}
        ch = line_chart(ser, x=(2.5, 8), y=(-6000, 12000), xticks=[3, 4, 5, 6, 7, 8], yticks=[-6000, 0, 6000, 12000],
                        xfmt=lambda v: f"{v:.0f} days", yfmt=lambda v: ("-" if v < 0 else "") + f"${abs(v) / 1000:,.0f}k", ylabel="profit per admission",
                        xlabel="length of stay", width=8.0, height=4.0, center=(-1.4, -0.3))
        zero = DashedLine(ch.ax.c2p(2.5, 0), ch.ax.c2p(8, 0), color=GREY_B, stroke_width=1.5)
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works: the same hospital, paid two ways", size=12)
        beat(self,
             "<bookmark mark='a'/> In the Works, pay by the day and every extra day is profit: the longer the stay, the better. "
             "<bookmark mark='b'/> Pay by the case and the opposite holds: the price is fixed, so every day saved is money kept. The "
             "same hospital, with the same patients, is pushed in opposite directions.",
             base=[ch.frame, zero, tag], steps=[VGroup(L["paid by the day"], Lb["paid by the day"]), VGroup(L["paid by the case"], Lb["paid by the case"])])

    def service_head(self):
        C = R["paid"]["curves"]
        ser = {"paid by the service": (C["per service"], PRIVATE), "paid by the head (per member)": (C["per head"], IN)}
        ch = line_chart(ser, x=(2.5, 8), y=(-6000, 20000), xticks=[3, 4, 5, 6, 7, 8], yticks=[0, 10000, 20000],
                        xfmt=lambda v: f"{v:.0f} days", yfmt=lambda v: ("-" if v < 0 else "") + f"${abs(v) / 1000:,.0f}k", ylabel="profit",
                        xlabel="length of stay and intensity", width=8.0, height=4.0, center=(-1.4, -0.3))
        zero = DashedLine(ch.ax.c2p(2.5, 0), ch.ax.c2p(8, 0), color=GREY_B, stroke_width=1.5)
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Pay by the service and more is always better: every test and procedure brings its own fee. "
             "<bookmark mark='b'/> Pay by the head and the reward is to keep people out of hospital altogether: each admission is a "
             "cost against a fixed sum. Real payers mix these, and argue endlessly over the balance.",
             base=[ch.frame, zero, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def history(self):
        P_ = R["paid"]
        C = R["costs"]
        q = quote(["'Since 1983, when Medicare moved from paying hospitals", "on the basis of their costs to paying' a price per case"],
                  "MedPAC, Report to the Congress, March 2026", size=19).move_to([0, 1.2, 0])
        note = VGroup(tx("before: paid their costs, so higher costs meant more money", 18, OUT, bold=True),
                      tx(f"after: a fixed price per case; HCA's patients now stay {C['alos']} days on average", 18, IN, bold=True)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([0, -0.9, 0])
        src = source("MedPAC, March 2026, chapter 3; HCA Healthcare, Form 10-K for 2025", size=12)
        get("mp50.1983")
        beat(self,
             f"<bookmark mark='a'/> Medicare, the largest single payer, changed its rules in {P_['year']}. Until then Medicare paid hospitals what "
             "they said their care had cost, so a hospital that spent more was paid more. Then it switched to a fixed price for each "
             "kind of case. <bookmark mark='b'/> A price per case rewards the short stay, as the Works showed, and stays are short "
             "today: at HCA, the largest listed hospital company, patients stay under five days on average.",
             base=[src], steps=[q, note])

    def lesson(self):
        lines = [("by the day rewards long stays; by the case, short ones", MEDICARE),
                 ("by the service rewards doing more", PRIVATE),
                 ("by the head rewards keeping people well, or doing less", IN),
                 ("Medicare has paid by the case since 1983", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> paying by the day rewards long stays, and by the case short ones. <bookmark mark='b'/> Paying "
             "by the service rewards doing more. <bookmark mark='c'/> Paying by the head rewards keeping people well, or doing less. "
             "<bookmark mark='d'/> And since 1983 Medicare has paid by the case.",
             base=[head("How a hospital is paid"), tag], steps=list(g))
