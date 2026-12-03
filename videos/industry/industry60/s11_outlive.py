from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Outlive(VoiceoverScene):
    def construct(self):
        card(self, 9, "What outlives the business", "Who pays when an industry is gone?",
             "Chapter nine. What outlives the business. Pensions, clean-up and towns do not shrink with the sales.",
             lit=("dollar",))
        self.peabody()
        self.over_time()
        self.patriot()
        self.barrier()
        self.cost()
        self.people()
        self.lesson_()

    def peabody(self):
        c = stat_cards([(bn(get("btu60.retiree"), 2), "Peabody's obligation for retirees' health care, end of 2015", DEAD),
                        (bn(get("btu60.aro"), 2), "its obligation to restore the land it mined", COAL),
                        (f"{int(get('btu60.ch11'))}", "the year it filed for bankruptcy", OLD)], y=0.6, size=36, span=12.4)
        src = source("Peabody Energy, Form 10-K for 2015 and Form 8-K of 13 April 2016", size=12)
        beat(self,
             f"<bookmark mark='a'/> At the end of 2015 Peabody owed its retired miners about {get('btu60.retiree') * 1000:,.0f} "
             f"million dollars of health and life insurance. <bookmark mark='b'/> It owed another {get('btu60.aro') * 1000:,.0f} "
             "million to restore the land it had mined. <bookmark mark='c'/> Four months later it was in bankruptcy. These "
             "debts are owed to people and places, and they do not shrink with the sales.",
             base=[src], steps=list(c))

    def over_time(self):
        C = R["coal"]
        ys = sorted(set(C["btu_rev"]) & set(C["btu_aro"]))
        ser = {"revenue": ({float(y): C["btu_rev"][y] for y in ys}, COAL),
               "clean-up owed": ({float(y): C["btu_aro"][y] for y in ys}, DEAD)}
        ch = line_chart(ser, x=(ys[0], ys[-1]), y=(0, 9), xticks=[2009, 2013, 2017, 2021, 2025], yticks=[0, 3, 6, 9],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="Peabody Energy, $bn",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        src = source("SEC company facts (Peabody's Forms 10-K): revenue and asset retirement obligations", size=12)
        beat(self,
             f"<bookmark mark='a'/> Over the years the revenue has gone up and down. "
             "<bookmark mark='b'/> The clean-up bill, which accountants call an asset retirement obligation, has not. It "
             "rose to about three-quarters of a billion dollars by 2014 and has stayed there since, while the revenue that "
             "must pay it halved. A mine is dug once and restored once, whatever coal sells for in between.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["revenue"], ch.labels["revenue"]),
                                          VGroup(ch.lines["clean-up owed"], ch.labels["clean-up owed"])])

    def patriot(self):
        lines = [("2007: Peabody spins off Patriot Coal, with mines in West Virginia and Kentucky", COAL),
                 ("2012 and 2015: Patriot files for bankruptcy, twice", DEAD),
                 ("Peabody remains 'secondarily liable' for black lung claims of Patriot's workers", OLD),
                 ("a liability can be moved; it is harder to make it disappear", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> Liabilities can be moved. In 2007 Peabody spun off Patriot Coal, with mines in West "
                   "Virginia and Kentucky and the obligations that came with them. <bookmark mark='b'/> Patriot went bankrupt "
                   "in 2012, and again in 2015. <bookmark mark='c'/> By statute, Peabody's filings say, it remains secondarily "
                   "liable for the black lung claims of Patriot's workers who had worked for its old subsidiaries. "
                   "<bookmark mark='d'/> A liability can be moved; it is much harder to make it disappear.",
                   lines, "Peabody Energy, Form 10-K for 2015")

    def barrier(self):
        b = R["run"]["b"]
        lines = [("closing triggers the bill: pensions, clean-up, leases", DEAD),
                 (f"staying open postpones it: at {100 * b.rate:.0f}%, a $1bn bill costs $80m a year to delay", CASH),
                 ("so a business may run at a loss rather than close", OLD),
                 ("liabilities are an exit barrier: capacity stays too long", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> Debts that fall due at closing change behaviour. Closing triggers the bill. "
                   f"<bookmark mark='b'/> Staying open postpones it, and at {100 * b.rate:.0f} per cent a year, putting off a "
                   "billion-dollar bill is worth about eighty million dollars a year. <bookmark mark='c'/> So a business "
                   "losing less than that may stay open rather than close. <bookmark mark='d'/> Liabilities are an exit "
                   "barrier: they keep capacity in a dying industry longer than its market can carry it, and prices lower for "
                   "everyone in it.",
                   lines, "this series' reading; the Works' arithmetic")

    def cost(self):
        L = R["run"]["liab"]
        items = [(f"with ${k:.1f}bn due at closure", v, LIVE if v > 0 else DEAD, bn(v, 2)) for k, v in L.items()]
        rows = hbars(items, max_value=1.4, x0=0.6, top=1.6, row=0.85, length=5.0, size=18, bar_h=0.5)
        hd = tx("Run it's business, harvested: its value today", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works (decline.harvest), with the liability varied", size=12)
        beat(self,
             f"<bookmark mark='a'/> Back to Larkfield Press, harvested. With nothing owed at closure, it is worth about "
             f"{L[0.0]:.2f} billion dollars today. <bookmark mark='b'/> Triple the bill to one and a half billion and it is "
             f"still worth {L[1.5]:.2f}. A bill twenty years away looks small today. That is exactly why such debts are easy "
             "to leave to whoever owns the business last, and why they so often end with the state.",
             base=[rows.axis, hd, tag], steps=[VGroup(rows[0]), VGroup(*rows[1:])])

    def people(self):
        C = R["coal"]
        lines = [(f"coal-mining jobs: {C['jobs'][min(C['jobs'])]:.0f} thousand in {min(C['jobs'])}, "
                  f"{C['jobs_last'][1]:.0f} thousand in {C['jobs_last'][0][:4]}", COAL),
                 ("a mine or a mill is often the largest employer in its town", OLD),
                 ("when it closes, the shops, the tax base and the schools feel it", DEAD),
                 ("the workers' skills fit the old industry best", NEW)]
        lines_beat(self,
                   f"<bookmark mark='a'/> And the people. American coal mining employed about {C['jobs'][min(C['jobs'])]:.0f} "
                   f"thousand people in {min(C['jobs'])} and {C['jobs_last'][1]:.0f} thousand in {C['jobs_last'][0][:4]}. "
                   "<bookmark mark='b'/> A mine or a mill is often the largest employer in its town, "
                   "<bookmark mark='c'/> and when it closes the shops, the tax base and the schools feel it. "
                   "<bookmark mark='d'/> The workers' skills fit the old industry best, which is why its decline falls on them "
                   "harder than on its shareholders, who can sell in a day.",
                   lines, "BLS (FRED CES1021210001); this series' reading")

    def lesson_(self):
        lesson(self, "What outlives the business",
               [("pensions and clean-up do not shrink with the sales", DEAD),
                ("a liability can be moved, but rarely made to disappear", COAL),
                ("debts due at closure keep dying businesses open too long", CASH),
                ("workers and towns carry more of a decline than shareholders", OLD)],
               "What outlives the business, in short. <bookmark mark='a'/> Pensions and clean-up do not shrink with the "
               "sales. <bookmark mark='b'/> A liability "
               "can be moved, but rarely made to disappear. <bookmark mark='c'/> Debts due at closure keep dying businesses "
               "open too long. <bookmark mark='d'/> And workers and towns carry more of a decline than shareholders do.")
