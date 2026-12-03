from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.investment()
        self.share()
        self.jobs()

    def investment(self):
        T = R["traffic"]
        ch = line_chart({"business investment in computers": (T["comp"], CHIP), "imports of computers and parts": (T["imports"], RIVAL)},
                        x=(2010, 2027), y=(0, 800), xticks=[2010, 2014, 2018, 2022, 2026], yticks=[0, 200, 400, 600, 800],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="United States, $bn a year (seasonally adjusted rates)",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        hd = tx("Intermission: machines in the economy", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("BEA, private fixed investment in computers and peripheral equipment; imports of computers, peripherals and parts; via FRED", size=12)
        c, im = T["comp"], T["imports"]
        L, Lb = ch.lines, ch.labels
        beat(self,
             "An intermission, with the national accounts. <bookmark mark='a'/> American businesses' investment in computers "
             f"ran at about {c[min(c)]:.0f} billion dollars a year in 2010, and at {c[max(c)]:.0f} billion in the latest quarter. "
             f"<bookmark mark='b'/> Imports of computers and their parts reached {im[max(im)]:.0f} billion dollars a year: much "
             "of the build-out is assembled abroad and shipped in.",
             base=[ch.frame, hd, src], steps=[VGroup(L["business investment in computers"], Lb["business investment in computers"]),
                                              VGroup(L["imports of computers and parts"], Lb["imports of computers and parts"])])

    def share(self):
        T = R["traffic"]
        sh = T["share"]
        ch = line_chart({"computer investment, % of GDP": (sh, CHIP)}, x=(2010, 2027), y=(0, 2.0), xticks=[2010, 2014, 2018, 2022, 2026],
                        yticks=[0, 0.5, 1.0, 1.5, 2.0], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}%",
                        ylabel="business investment in computers as a share of GDP", width=8.6, height=4.3, center=(-1.2, -0.45))
        src = source("BEA, via FRED; this series' calculation", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> As a share of the whole economy, investment in computers was about {sh[min(sh)]:.1f} per cent "
             f"of GDP for most of the decade, and {sh[max(sh)]:.1f} per cent in the latest quarter. In this series' reading, a "
             "visible part of America's growth now comes from building machines for AI.",
             base=[ch.frame, src], steps=[VGroup(L["computer investment, % of GDP"], Lb["computer investment, % of GDP"])])

    def jobs(self):
        T = R["traffic"]
        j = T["jobs"]
        hall = draw.data_hall(4.0, halls=3).move_to([-3.4, 0.0, 0])
        c = stat_cards([(f"{j[min(j)]:.0f}k", "jobs in data processing, hosting and computing infrastructure, 2010", CLOUD),
                        (f"{j[max(j)]:.0f}k", "the latest month", CLOUD)], y=0.4, size=44, span=6.5)
        c.shift(RIGHT * 2.8)
        src = source("BLS, all employees: computing infrastructure providers, data processing, web hosting (CES5051800001), via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> The industry that runs the machines employed about {j[min(j)]:.0f} thousand Americans in "
             f"2010 <bookmark mark='b'/> and about {j[max(j)]:.0f} thousand now: in this series' reading, a business that costs a "
             "great deal to build and needs relatively few people to run.",
             base=[hall, src], steps=list(c))
