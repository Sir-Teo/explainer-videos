from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Consult(VoiceoverScene):
    def construct(self):
        card(self, 7, "Consulting, and the government", "What do consultants sell, and who buys it?",
             "Chapter seven. Consulting: the largest listed consultancy, a contractor that lives on the government, and the "
             "margins of the rest.", lit=("unit", "change"))
        self.accenture()
        self.split()
        self.bah()
        self.bah_why()
        self.margins()
        self.lesson()

    def accenture(self):
        C = R["consult"]
        ser = {"Accenture's revenue": ({float(y): v for y, v in C["acn"].items()}, ASSOC)}
        ch = line_chart(ser, x=(2010, 2026), y=(0, 80), xticks=[2010, 2014, 2018, 2022, 2026], yticks=[0, 20, 40, 60, 80],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="fiscal years to August",
                        width=7.8, height=4.0, center=(-1.6, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("SEC company facts (Accenture plc, Forms 10-K)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Accenture is the largest professional firm that publishes accounts like any company. Its "
             f"revenue grew from {C['acn'][2010]:.0f} billion dollars in fiscal 2010 to {C['acn'][2026]:.1f} billion in fiscal "
             "2026, more than three times; in this series' reading, by riding one wave of technology after another, from cloud to "
             "artificial intelligence.",
             base=[ch.frame, src], steps=[VGroup(L["Accenture's revenue"], Lb["Accenture's revenue"])])

    def split(self):
        C = R["consult"]
        c = stat_cards([(bn(C["consulting"]), "consulting: projects that end", PARTNER),
                        (bn(C["managed"]), "managed services: running clients' systems and processes", ASSOC),
                        (bn(C["bookings"]), "new bookings: work signed in the year", CLIENT)], y=0.6, size=38, span=12.4)
        note = tx(f"operating margin {C['margin']:.1f}%", 20, PROFIT, bold=True).move_to([0, -1.4, 0])
        src = source("Accenture plc, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Half of it is consulting: projects with a start and an end, {bn(C['consulting'])}. "
             f"<bookmark mark='b'/> Half is managed services, running a client's systems or back office for years, "
             f"{bn(C['managed'])}. <bookmark mark='c'/> It signed {bn(C['bookings'])} of new work in the year, more than it "
             f"billed. <bookmark mark='d'/> And it kept {C['margin']:.1f} cents of operating profit on each dollar: far less than a "
             "top law firm's partners keep. In this series' reading that is mostly a matter of who is paid how: Accenture pays its "
             "senior people salaries, and its shareholders take what is left.",
             base=[src], steps=list(c) + [note])

    def bah(self):
        C = R["consult"]
        ser = {"Booz Allen's revenue": ({float(y): v for y, v in C["bah"].items()}, ADVICE)}
        ch = line_chart(ser, x=(2017, 2026), y=(0, 14), xticks=[2017, 2020, 2023, 2026], yticks=[0, 4, 8, 12],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="fiscal years to March",
                        width=7.8, height=4.0, center=(-1.6, -0.45))
        L, Lb = ch.lines, ch.labels
        m = marker(ch.ax, 2026, C["bah_rev"], f"FY2026: {bn(C['bah_rev'], 2)}", OUT, side=DOWN)
        src = source("SEC company facts (Booz Allen Hamilton, Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> Booz Allen Hamilton is a consultancy of a different kind. About "
             f"{C['bah_gov']:.0f} per cent of its revenue comes from the American government: defence, intelligence and civil "
             f"agencies. It grew for years, to {bn(C['bah_rev25'], 2)} in the year to March 2025. <bookmark mark='b'/> Then, in "
             f"the year to March 2026, revenue fell {C['bah_fall']:.0f} per cent.",
             base=[ch.frame, src], steps=[VGroup(L["Booz Allen's revenue"], Lb["Booz Allen's revenue"]), m])

    def bah_why(self):
        C = R["consult"]
        q = quote(["Revenue decreased 6% to $11,217 million, primarily driven by the impact of a slowed procurement and",
                   "funding environment, including the government shutdown that occurred in the third quarter of fiscal 2026."],
                  who="Booz Allen Hamilton, Form 10-K for the year to 31 March 2026", size=18, width=11.5).move_to([0, 1.0, 0])
        c = stat_cards([(f"{C['bah_gov']:.0f}%", "of revenue from the US government", ADVICE),
                        (f"{C['bah_people']:,.0f}", "employees, March 2026", ASSOC)], y=-1.5, size=34, span=9)
        src = source("Booz Allen Hamilton, Form 10-K for the year to 31 March 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Its annual report says why: the government bought more slowly, funded less, and shut down "
             "for part of the year. <bookmark mark='b'/> When one customer pays nearly all the bills, that customer's budget is "
             "the firm's weather. Its headcount fell with the work.",
             base=[src], steps=[q, c])

    def margins(self):
        Cs = [c for c in R["landscape"]["companies"] if c["group"] == "consulting" and c["margin"] is not None]
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.1f}%") for c in sorted(Cs, key=lambda c: -c["margin"])]
        rows = hbars(items, max_value=30, x0=-0.6, top=1.9, row=0.6, length=6.0, size=16, bar_h=0.38)
        hd = tx("Listed consultancies: pre-tax income over revenue, median of the last five years", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("SEC company facts (Forms 10-K); this series' medians", size=12)
        ex = next(c for c in Cs if c["ticker"] == "EXPO")
        beat(self,
             f"<bookmark mark='a'/> Across listed consultancies, pre-tax margins mostly sit between five and fifteen per cent. "
             f"The exception is Exponent, {ex['margin']:.0f} per cent: scientists and engineers who investigate failures and "
             "testify in court, work clients need urgently and rarely shop around for. <bookmark mark='b'/> In this series' "
             "reading, the more a client needs one particular expert, the more that expert can charge.",
             base=[rows.axis, hd, src], steps=[rows[:2], rows[2:]])

    def lesson(self):
        lines = [("consulting sells projects; managed services sell years of work", ASSOC),
                 ("a listed consultancy pays salaries and keeps a thin margin", PROFIT),
                 ("a government contractor's budget is the government's", ADVICE),
                 ("the scarcer the expert, the higher the margin", PARTNER)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> consulting sells projects; managed services sell years of work. <bookmark mark='b'/> A "
             "listed consultancy pays its seniors salaries and keeps a thin margin for shareholders. <bookmark mark='c'/> A "
             "government contractor's budget is the government's. <bookmark mark='d'/> And the scarcer the expert, the higher the "
             "margin.",
             base=[head("Consulting, and the government"), tag], steps=list(g))
