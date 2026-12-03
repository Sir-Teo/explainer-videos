from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Buildout(VoiceoverScene):
    def construct(self):
        card(self, 7, "The build-out", "How much is being spent, and how much revenue would it take to earn it back?",
             "Chapter seven. The build-out: what the largest buyers spend on data centres, and what that spending needs to earn.",
             lit=("dollar", "change"))
        self.history()
        self.ttm()
        self.need()
        self.lives()
        self.compare()
        self.lesson()

    def history(self):
        C = R["capex"]
        ser = {nm: ({y: v for y, v in h.items() if y >= 2015}, CO_COL[nm]) for nm, h in C["hist"].items()}
        ch = line_chart(ser, x=(2015, 2026), y=(0, 140), xticks=[2015, 2017, 2019, 2021, 2023, 2025], yticks=[0, 35, 70, 105, 140],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="capital spending by fiscal year, $bn",
                        width=8.6, height=4.3, center=(-1.2, -0.45), nudge={"Microsoft": 0.12, "Alphabet": -0.1, "Meta": -0.05, "Oracle": 0.0})
        src = source("Forms 10-K via SEC company facts (fiscal years as each company keeps them)", size=12)
        sy = C["sum_by_year"]
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> Ten years ago the five companies on this chart together spent about {sy[2015]:.0f} billion "
             f"dollars a year on buildings and equipment. <bookmark mark='b'/> By 2020, {sy[2020]:.0f} billion. "
             f"<bookmark mark='c'/> In their latest full fiscal years, {sy[2025]:.0f} billion, and the line is still steepening.",
             base=[ch.frame, src], steps=[VGroup(*[VGroup(L[k], Lb[k]) for k in ("Microsoft", "Alphabet")]),
                                          VGroup(*[VGroup(L[k], Lb[k]) for k in ("Amazon", "Meta")]), VGroup(L["Oracle"], Lb["Oracle"])])

    def ttm(self):
        C = R["capex"]
        items = [(k, v, CO_COL[k], bn(v, 0)) for k, v in sorted(C["ttm"].items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=230, x0=0.4, top=1.6, row=0.85, length=5.2, size=16, bar_h=0.5)
        hd = tx(f"Capital spending over the latest twelve months: {bn(C['total'], 0)}", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Forms 10-K and 10-Q to September 2026 (Oracle to August); this series' sums of the latest four quarters", size=12)
        beat(self,
             "Now the latest twelve months, to about September 2026, which accountants call capital spending, or capex: money "
             "spent on things that last, rather than on running costs. <bookmark mark='a'/> Amazon spent the most, "
             f"{C['ttm']['Amazon']:.0f} billion dollars. <bookmark mark='b'/> Alphabet came next, <bookmark mark='c'/> then "
             "Microsoft, <bookmark mark='d'/> Meta, <bookmark mark='e'/> and Oracle, a seller of databases that has turned "
             f"itself into a cloud. In all, {C['total']:.0f} billion dollars in a year, much of it on chips and the "
             "buildings to hold them.",
             base=[rows.axis, hd, src], steps=list(rows))

    def need(self):
        C = R["capex"]
        n5 = C["need"][5]
        bars = VGroup(*[Rectangle(width=1.6, height=4.0 * v / max(C["total"], n5), stroke_width=0, fill_color=c, fill_opacity=0.85)
                        for v, c in ((C["total"], LOSS), (n5, STOCK))]).arrange(RIGHT, buff=1.6, aligned_edge=DOWN).move_to([-1.0, -0.4, 0])
        labs = VGroup(tx(f"{bn(C['total'], 0)} spent in a year", 17, LOSS, bold=True).next_to(bars[0], UP, buff=0.15),
                      tx(f"{bn(n5, 0)} of revenue needed, every year for five years", 17, STOCK, bold=True).next_to(bars[1], UP, buff=0.15))
        rule = VGroup(tx(f"to repay it with a {100 * C['wacc']:.0f}% return over five years", 16, GREY_A),
                      tx(f"if {100 * C['margin']:.0f}% of the revenue is left after running costs", 16, GREY_A)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([4.4, 0.4, 0])
        tag = estimate_tag("this series' calculation; the return and the margin are assumptions", size=12)
        beat(self,
             "What would it take to earn that back? <bookmark mark='a'/> Suppose the chips and buildings last five years, the "
             f"owners want a {100 * C['wacc']:.0f} per cent return, and half of what customers pay is left after electricity, "
             f"staff and the rest. <bookmark mark='b'/> Then one year's spending needs about {n5:.0f} billion dollars of revenue "
             "a year, every year, for five years. <bookmark mark='c'/> And next year's spending needs its own.",
             base=[tag], steps=[VGroup(bars[0], labs[0], rule), VGroup(bars[1], labs[1]),
                                tx("each year's spending adds its own bill", 18, LOSS, bold=True).to_edge(DOWN, buff=0.8)])

    def lives(self):
        C = R["capex"]
        nd = C["need"]
        items = [(f"if the equipment lasts {k} years", v, STOCK if k == 5 else RIVAL, bn(v, 0)) for k, v in sorted(nd.items())]
        rows = hbars(items, max_value=600, x0=0.6, top=1.0, row=1.1, length=5.0, size=16, bar_h=0.6)
        hd = tx("Revenue needed each year to repay one year's spending", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("this series' calculation", size=12)
        beat(self,
             "The answer depends heavily on how long the equipment lasts. <bookmark mark='a'/> If it is worn out or obsolete "
             f"in three years, the year's spending needs {nd[3]:.0f} billion of revenue a year. <bookmark mark='b'/> Five years, "
             f"{nd[5]:.0f}. <bookmark mark='c'/> Seven years, {nd[7]:.0f}. Chapter ten asks which is right.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def compare(self):
        C = R["capex"]
        D = R["deals"]["cloud"]
        c = stat_cards([(bn(C["nv_dc_ttm"], 0), "Nvidia's data-centre sales, last four quarters", CHIP),
                        (f"+{100 * (D['g'][1] / D['g'][0] - 1):.0f}%", "Google Cloud's revenue, Q3 2026 against a year before", CLOUD),
                        (f"+{D['azure']}%", "Microsoft's Azure, the same quarter", CLOUD)], y=0.4, size=40, span=12)
        src = source("NVIDIA's releases for the last four quarters; Alphabet and Microsoft, Forms 10-Q to 30 September 2026", size=12)
        beat(self,
             "Is the revenue arriving? <bookmark mark='a'/> Nvidia's data-centre sales over the last four quarters were "
             f"{C['nv_dc_ttm']:.0f} billion dollars, equal to about half of what the five spent. <bookmark mark='b'/> The clouds' own revenue "
             f"is growing fast: Google Cloud's doubled in a year; <bookmark mark='c'/> Microsoft's Azure grew by nearly half."
             " The clouds are earning on renting out the machines today. Whether the customers renting them earn it "
             "back is the open question.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [(f"five companies spend about ${C_total():.0f}bn a year on the build-out", LOSS),
                 ("repaying a year of it takes hundreds of billions of revenue a year", STOCK),
                 ("how long the chips last changes the answer by half", RIVAL),
                 ("the clouds' revenue is growing; their customers' is the question", CLOUD)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             f"Put plainly: <bookmark mark='a'/> five companies spend about {C_total():.0f} billion dollars a year on the "
             "build-out. <bookmark mark='b'/> Repaying one year of it takes hundreds of billions of revenue a year. "
             "<bookmark mark='c'/> How long the chips last changes the answer by half. <bookmark mark='d'/> And the clouds' "
             "revenue is growing; their customers' is the question.",
             base=[head("The build-out"), tag], steps=list(g))


def C_total():
    return R["capex"]["total"]
