from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Law(VoiceoverScene):
    def construct(self):
        card(self, 8, "Law, and the base of the pyramid", "What happens to the pyramid when software can do the juniors' work?",
             "Chapter eight. Law: an industry of very different firms, and what software is doing to the bottom of every "
             "professional pyramid.", lit=("change", "make"))
        self.spread()
        self.industry()
        self.jobs()
        self.works()
        self.who()
        self.bets()
        self.lesson()

    def spread(self):
        W = R["law"]
        items = [("10th percentile", W["p10"], ASSOC, usd(W["p10"])), ("median", W["med"], ASSOC, usd(W["med"])),
                 ("mean", W["mean"], TRAINEE, usd(W["mean"])), ("90th percentile", W["p90"], PARTNER, usd(W["p90"]))]
        rows = hbars(items, max_value=380000, x0=-0.4, top=1.6, row=0.85, length=6.0, size=18, bar_h=0.5)
        hd = tx(f"American lawyers' pay, May 2025 ({W['lawyers'][2025]:,.0f} thousand employed lawyers)", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("BLS, Occupational Employment and Wage Statistics, May 2025 (employees; partners and the self-employed are "
                     "not counted)", size=12)
        beat(self,
             "<bookmark mark='a'/> Law is really two industries: a few firms at the top, and everyone else. The pay survey "
             f"from chapter four shows the spread. Among employed lawyers, the tenth percentile earned {usd(W['p10'])} in "
             "2025. <bookmark mark='b'/> Then the median, <bookmark mark='c'/> and above it the mean, pulled up by the top. "
             f"<bookmark mark='d'/> The ninetieth percentile earned {usd(W['p90'])}, and that is only the employees: the "
             "partners of the richest firms earn millions and are not in this survey.",
             base=[rows.axis, hd, src], steps=list(rows))

    def industry(self):
        W = R["law"]
        c = stat_cards([(f"${W['rev98']:.0f}bn to ${W['rev22']:.0f}bn", "lawyers' offices' revenue, 1998 to 2022", CLIENT),
                        (f"{W['emp']:.2f}m", "people employed in legal services, 2026", ASSOC),
                        (f"{W['legal96']:.1f}x", "lawyers' prices since 1996", PARTNER)], y=0.6, size=34, span=12.4)
        src = source("Census Services Annual Survey; BLS Current Employment Statistics and producer price index; all via FRED",
                     size=12)
        beat(self,
             f"<bookmark mark='a'/> Lawyers' offices took in {W['rev22']:.0f} billion dollars in 2022, up from "
             f"{W['rev98']:.0f} billion in 1998. <bookmark mark='b'/> The industry employs {W['emp']:.2f} million people. "
             f"<bookmark mark='c'/> And its prices have multiplied {W['legal96']:.1f} times since 1996. Put those together. "
             f"Between 1998 and 2022, lawyers' prices rose about {W['price98_22']:.1f} times, while jobs grew only "
             f"{100 * (W['jobs98_22'] - 1):.0f} per cent. Nearly all the growth in revenue came from charging more, not from "
             "doing more.",
             base=[src], steps=list(c))

    def jobs(self):
        W = R["law"]
        I = W["index"]
        cols = {"paralegals": TRAINEE, "lawyers": PARTNER, "bookkeeping clerks": AUDIT, "legal secretaries": OUT}
        ser = {k: ({float(y): v for y, v in I[k].items()}, cols[k]) for k in cols}
        ch = line_chart(ser, x=(2013, 2025), y=(60, 150), xticks=[2013, 2016, 2019, 2022, 2025], yticks=[60, 80, 100, 120, 140],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="employment, May 2013 = 100",
                        width=7.8, height=4.0, center=(-1.6, -0.45), nudge={"paralegals": 0.12, "lawyers": -0.12})
        L, Lb = ch.lines, ch.labels
        src = source("BLS, Occupational Employment and Wage Statistics, May 2013, 2019, 2024 and 2025; this series' index "
                     "(legal secretaries counted with legal administrative assistants from 2021)", size=12)
        beat(self,
             "<bookmark mark='a'/> Software has been eating routine professional work for years, but not where people "
             f"expected. Paralegals, whose work was said to be easy to automate, grew from {W['para'][2013]:.0f} thousand in "
             f"2013 to {W['para'][2025]:.0f} thousand in 2025, <bookmark mark='b'/> faster than lawyers. <bookmark mark='c'/> "
             f"Bookkeeping, accounting and auditing clerks fell, from {W['clerks'][2013] / 1000:.2f} million to "
             f"{W['clerks'][2025] / 1000:.2f} million, most likely as accounting software took over their ledgers. "
             "<bookmark mark='d'/> And legal secretaries fell by more than a quarter, even after the government widened the "
             "category.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in cols])

    def works(self):
        W = R["law"]
        b, a, k = W["base5"], W["auto"][False], W["auto"][True]
        rows = [["after five years", "associates", "per partner", "revenue"],
                ["as before", f"{b['associates']:.0f}", km(b["ppp"]), f"${b['revenue'] / 1e6:.0f}m"],
                ["software does 30% of junior work, billed by the hour", f"{a['associates']:.0f}", km(a["ppp"]), f"${a['revenue'] / 1e6:.0f}m"],
                ["the same, billed at a fixed fee", f"{k['associates']:.0f}", km(k["ppp"]), f"${k['revenue'] / 1e6:.0f}m"]]
        t = ctable(rows, col_x=[-6.2, 1.6, 3.4, 5.4], top=1.6, row_h=0.8, size=17, colors=[WHITE, ASSOC, PARTNER, CLIENT])
        tag = estimate_tag("the Works' firm: software does 30% of the first three years' work; the firm hires 30% fewer", size=12)
        beat(self,
             "<bookmark mark='a'/> Now run the Works' firm with software that does thirty per cent of its first three years' "
             "work, and the firm hiring thirty per cent fewer juniors to match. <bookmark mark='b'/> The steady firm, for "
             f"comparison. <bookmark mark='c'/> If clients pay by the hour, the hours simply vanish: revenue falls to "
             f"${a['revenue'] / 1e6:.0f} million and profit per partner to {km(a['ppp'])}, because juniors' hours were profitable. "
             f"<bookmark mark='d'/> If the firm charges a fixed fee for the same work, it keeps the revenue with fewer people, and "
             f"profit per partner jumps to {km(k['ppp'])}.",
             base=[t[0], tag], steps=[VGroup()] + list(t[1:]))

    def who(self):
        clock = draw.billing_clock(2.0, fraction=0.1).move_to([-4.6, 0.3, 0])
        lines = VGroup(tx("billing by the hour: the client keeps the saving", 19, CLIENT, bold=True),
                       tx("billing by the matter: the firm keeps it", 19, PARTNER, bold=True),
                       tx("either way, fewer juniors are hired", 19, ASSOC, bold=True),
                       tx("and fewer juniors today means fewer trained partners later", 19, GREY_A, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([1.4, 0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> So the question is not only whether software does the work, but who keeps the saving. Billed "
             "by the hour, the client does. <bookmark mark='b'/> Billed by the matter, the firm does. <bookmark mark='c'/> Either "
             "way the base of the pyramid shrinks. <bookmark mark='d'/> And a firm that trains fewer juniors today will have fewer "
             "people fit to be partners in ten years.",
             base=[clock, tag], steps=list(lines))

    def bets(self):
        W = R["law"]
        c = stat_cards([(f"+{W['ey_ai']:.0f}%", "growth in EY's sales of AI services, FY2026", ADVICE),
                        (f"${W['dtt_inv']:.0f}bn", "Deloitte's investment through 2030", PROFIT),
                        (f"${W['kpmg_inv']:.1f}bn", "KPMG's three-year plan from 2023", ASSOC)], y=0.6, size=38, span=12.4)
        src = source("EY's FY26 and Deloitte's FY2026 revenue releases; KPMG's December 2025 release", size=12)
        beat(self,
             "<bookmark mark='a'/> The big firms are selling the change as well as living through it. EY said its sales of AI "
             f"services grew {W['ey_ai']:.0f} per cent in its latest year. <bookmark mark='b'/> Deloitte is investing "
             f"{W['dtt_inv']:.0f} billion dollars through 2030 <bookmark mark='c'/> and KPMG announced a "
             f"{W['kpmg_inv']:.1f}-billion-dollar plan in 2023, largely in technology.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("law is two industries: the top firms and everyone else", PARTNER),
                 ("software removed clerks' ledgers, but paralegal jobs grew", TRAINEE),
                 ("whoever sets the price keeps the saving from automation", CLIENT),
                 ("a thinner base today means fewer partners tomorrow", ASSOC)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Law, then. <bookmark mark='a'/> It is two industries, the top firms and everyone else. <bookmark mark='b'/> "
             "Software took the clerks' ledgers, but paralegal jobs grew. <bookmark mark='c'/> Whoever sets the price keeps "
             "the saving from automation. <bookmark mark='d'/> And a thinner base today means fewer partners tomorrow.",
             base=[head("Law, and the base of the pyramid"), tag], steps=list(g))
