from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Staffing(VoiceoverScene):
    def construct(self):
        card(self, 7, "Staffing agencies", "Why is temporary work the first casualty of every recession?",
             "Chapter seven. Staffing agencies: a spread on a wage, and the most cyclical jobs in the economy.",
             lit=("dollar", "change"))
        self.spread()
        self.temps()
        self.share()
        self.margins()
        self.rhi()
        self.works()
        self.peo()
        self.lesson_()

    def spread(self):
        A = R["staffing"]["agency"]
        y = A.year(1)
        bill = A.pay * (1 + A.markup)
        items = [("billed to the client an hour", bill, CLIENT, usd(bill, 2)),
                 ("paid to the worker", A.pay, TEMP, usd(A.pay, 2)),
                 ("payroll taxes and benefits", A.pay * A.burden, COST, usd(A.pay * A.burden, 2)),
                 ("the agency's gross profit", bill - A.pay * (1 + A.burden), MARGIN, f"{usd(bill - A.pay * (1 + A.burden), 2)} ({100 * y['gross_margin']:.0f}%)")]
        rows = hbars(items, max_value=70, x0=0.4, top=1.6, row=0.85, length=5.4, size=17, bar_h=0.5)
        hd = tx("The Works' agency: one hour of a temporary worker", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works' agency: this series' assumptions", size=12)
        beat(self,
             f"<bookmark mark='a'/> A staffing agency's product is a spread. The client is billed {usd(bill, 2)} an hour. "
             f"<bookmark mark='b'/> The worker is paid {usd(A.pay)}. <bookmark mark='c'/> Payroll taxes and benefits take "
             f"{usd(A.pay * A.burden, 2)}. <bookmark mark='d'/> The agency keeps {usd(bill - A.pay * (1 + A.burden), 2)}, "
             f"{100 * y['gross_margin']:.0f} per cent, to pay its recruiters, its offices and its owners.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def temps(self):
        S = R["staffing"]
        ser = {"temporary help jobs": ({k: v for k, v in S["temp"].items() if k >= 1990}, TEMP)}
        ch = line_chart(ser, x=(1990, 2027), y=(0, 3.5), xticks=[1990, 2000, 2010, 2020, 2026], yticks=[0, 1, 2, 3],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="Americans employed in temporary help",
                        width=7.8, height=4.0, center=(-1.6, -0.45))
        shade = VGroup()
        ax = ch.ax
        rec = sorted(k for k, v in S["rec"].items() if v >= 1)
        for k in rec:
            p0, p1 = ax.c2p(k, 0), ax.c2p(k + 1 / 12, 3.5)
            shade.add(Rectangle(width=max(0.01, p1[0] - p0[0]), height=p1[1] - p0[1], stroke_width=0, fill_color=GREY_B,
                                fill_opacity=0.18).move_to([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0]))
        L, Lb = ch.lines, ch.labels
        pk, tr = list(S["peaks"].items()), list(S["troughs"].items())
        src = source("BLS Current Employment Statistics via FRED (TEMPHELPS); recessions shaded (NBER, USREC)", size=12)
        beat(self,
             "<bookmark mark='a'/> Temporary jobs are the economy's shock absorber. <bookmark mark='b'/> In each recession, "
             f"shaded, they fall early and hard: from {pk[0][1] / 1000:.2f} million in 2000 to {tr[0][1] / 1000:.2f} million; "
             f"from {pk[1][1] / 1000:.2f} million in 2006 to {tr[1][1] / 1000:.2f} million in 2009; from "
             f"{pk[2][1] / 1000:.2f} million in 2019 to {tr[2][1] / 1000:.2f} million in the spring of 2020. "
             f"<bookmark mark='c'/> Since a peak of {S['peak22']:.2f} million in 2022, they have fallen to {S['last']:.2f} million "
             "without a recession at all.",
             base=[ch.frame, src], steps=[VGroup(L["temporary help jobs"], Lb["temporary help jobs"]), shade, VGroup()])

    def share(self):
        E = R["extra"]
        c = stat_cards([(f"{E['temp_share_peak']:.1f}%", f"temporary help's share of American jobs at its peak, {int(E['temp_share_peak_at'])}", TEMP),
                        (f"{E['temp_share_last']:.1f}%", "in October 2026", TEMP)], y=0.6, size=46, span=9.6)
        src = source("BLS Current Employment Statistics via FRED (TEMPHELPS over PAYEMS); this series' shares", size=12)
        beat(self,
             f"<bookmark mark='a'/> At its peak, temporary help was {E['temp_share_peak']:.1f} per cent of all American jobs. "
             f"<bookmark mark='b'/> Now it is {E['temp_share_last']:.1f} per cent. Economists read the temp count as a leading "
             "sign: firms cut temporary workers before they cut their own, and hire them back first.",
             base=[src], steps=list(c))

    def margins(self):
        S = R["staffing"]
        items = [("Robert Half: contract talent, gross margin", S["rh_gm"], TEMP, f"{S['rh_gm']:.1f}%"),
                 ("Robert Half: contract talent, selling and overhead", S["rh_sga"], COST, f"{S['rh_sga']:.1f}% of revenue"),
                 ("ManpowerGroup: gross profit margin", S["mp_gm"], TEMP, f"{S['mp_gm']:.1f}%")]
        rows = hbars(items, max_value=45, x0=0.6, top=1.4, row=1.0, length=5.0, size=16, bar_h=0.55)
        hd = tx("Agencies' margins, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Robert Half and ManpowerGroup, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Robert Half places accountants and technologists, and keeps {S['rh_gm']:.0f} per cent of "
             f"what it bills for them. <bookmark mark='b'/> But in 2025 its selling and overhead costs for that business were "
             f"{S['rh_sga']:.1f} per cent of revenue: more than its gross margin, because revenue fell and its offices did not. "
             f"<bookmark mark='c'/> ManpowerGroup, which places workers across industries and countries, keeps only "
             f"{S['mp_gm']:.1f} per cent.",
             base=[rows.axis, hd, src], steps=list(rows))

    def rhi(self):
        S = R["staffing"]
        ser = {"Robert Half": ({float(y): v for y, v in S["rhi"].items()}, TEMP),
               "ManpowerGroup": ({float(y): v for y, v in S["man"].items()}, OFFSHORE)}
        ch = line_chart(ser, x=(2015, 2025), y=(0, 25), xticks=[2015, 2017, 2019, 2021, 2023, 2025], yticks=[0, 5, 10, 15, 20, 25],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue", width=7.8, height=4.0,
                        center=(-1.6, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("SEC company facts (Forms 10-K)", size=12)
        r = S["rhi"]
        beat(self,
             f"<bookmark mark='a'/> Robert Half's revenue rose to {max(r.values()):.1f} billion dollars in the hiring boom of "
             f"2022 and fell to {r[2025]:.1f} billion in 2025. <bookmark mark='b'/> ManpowerGroup's has drifted down from "
             f"{S['man'][2018]:.0f} billion in 2018 to {S['man'][2025]:.0f} billion.",
             base=[ch.frame, src], steps=[VGroup(L["Robert Half"], Lb["Robert Half"]), VGroup(L["ManpowerGroup"], Lb["ManpowerGroup"])])

    def works(self):
        S = R["staffing"]
        cy = S["cycle"]
        rows = [["year", "hours billed", "revenue", "operating margin"]] + [[f"{a['t']}", f"{a['hours'] / 1e6:.0f}m",
                                                                              bn(a["revenue"] / 1e9, 2), f"{100 * a['op_margin']:+.1f}%"]
                                                                             for a in cy]
        t = ctable(rows, col_x=[-4.6, -2.4, 0.4, 3.0], top=2.4, row_h=0.56, size=16, colors=[WHITE, TEMP, CLIENT, MARGIN])
        tag = estimate_tag("the Works' agency: a recession in years 3 and 4", size=12)
        lo = min(cy, key=lambda a: a["op_margin"])
        beat(self,
             "<bookmark mark='a'/> Run the Works' agency through a recession. <bookmark mark='b'/> In good years it earns about "
             f"{100 * cy[1]['op_margin']:.0f} cents on the dollar. <bookmark mark='c'/> When hours fall by more than a quarter, revenue "
             f"falls with them, but recruiters and offices still cost the same, and the margin goes to "
             f"{100 * lo['op_margin']:+.0f} per cent. <bookmark mark='d'/> Hours return, and so does the profit.",
             base=[t[0], tag], steps=[VGroup(), t[1:3], t[3:6], t[6:]])

    def peo(self):
        L = R["landscape"]
        n = L["nsp"]
        c = stat_cards([(bn(n[2016], 2), "Insperity's revenue, 2016", TEMP), (bn(n[2025], 2), "in 2025", TEMP)], y=0.6, size=46, span=9)
        note = tx("a professional employer organization: it becomes the co-employer of a small firm's staff and runs their payroll, "
                  "benefits and compliance", 15, GREY_A).move_to([0, -1.3, 0])
        fit(note)
        src = source("SEC company facts (Insperity, Forms 10-K); the description is this series' summary of its 10-K", size=12)
        beat(self,
             "<bookmark mark='a'/> One more kind of agency rents out not workers but employment itself. Insperity becomes the "
             "legal co-employer of small firms' staff, and runs their payroll, insurance and paperwork. Its revenue grew from "
             f"{n[2016]:.1f} billion dollars in 2016 <bookmark mark='b'/> to {n[2025]:.1f} billion in 2025, on a margin of a few "
             "per cent.",
             base=[src], steps=[c[0], VGroup(c[1], note)])

    def lesson_(self):
        lesson(self, "Staffing agencies",
               [("an agency sells a spread on a wage", TEMP),
                ("temporary jobs are cut first in every downturn", COST),
                ("revenue moves with hours; offices and recruiters do not", CLIENT),
                ("so agencies' profits swing far more than the economy", MARGIN)],
               "So: <bookmark mark='a'/> an agency sells a spread on a wage. <bookmark mark='b'/> Temporary jobs are the first cut "
               "in every downturn. <bookmark mark='c'/> Revenue moves with hours, but offices and recruiters do not, "
               "<bookmark mark='d'/> so agencies' profits swing far more than the economy around them.")
