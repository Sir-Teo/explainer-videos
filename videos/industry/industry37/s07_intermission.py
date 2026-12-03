from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.building()
        self.prices()
        self.jobs()
        self.power()

    def building(self):
        T = R["traffic"]
        dc = T["dc"]
        other = {k: T["office"][k] - v for k, v in dc.items() if k in T["office"]}
        ch = line_chart({"data centres": (dc, SERVER), "every other office": (other, HALL)}, x=(2014, 2027), y=(0, 100),
                        xticks=[2014, 2017, 2020, 2023, 2026], yticks=[0, 25, 50, 75, 100], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"${v:.0f}bn", ylabel="US private construction put in place, $bn a year (seasonally adjusted rate)",
                        width=8.6, height=4.3, center=(-1.0, -0.45))
        k = max(dc)
        hd = tx("Intermission: data centres in the economy", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("US Census Bureau, value of private construction put in place (data centres are part of 'office')", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "An intermission, and four pictures. <bookmark mark='a'/> The Census Bureau counts what America spends building "
             "things each month, and since 2014 it has counted data centres separately, as a kind of office. Then, they were "
             f"being built at a rate of {dc[min(dc)]:.1f} billion dollars a year. In September 2026, {dc[k]:.0f} billion. "
             f"<bookmark mark='b'/> Every other kind of office together: {other[k]:.0f} billion. Two of every three dollars "
             "spent building American offices now go on buildings for computers.",
             base=[ch.frame, hd, src], steps=[VGroup(L["data centres"], Lb["data centres"]), VGroup(L["every other office"], Lb["every other office"])])

    def prices(self):
        T = R["traffic"]
        ch = line_chart({"hosting and data processing": (T["ppi"], SERVER), "all consumer prices": (T["cpi"], GREY_B)}, x=(2000, 2027),
                        y=(80, 200), xticks=[2001, 2008, 2015, 2022], yticks=[80, 120, 160, 200], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}", ylabel="price indexes, December 2000 = 100", width=8.6, height=4.3, center=(-1.0, -0.45))
        src = source("BLS producer price index for data processing, hosting and related services, and CPI-U, via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> Consumer prices have risen by {T['cpi'][max(T['cpi'])] - 100:.0f} per cent since 2000. "
             "<bookmark mark='b'/> The prices that hosting and data-processing firms charge, as the Bureau of Labor Statistics "
             f"measures them, have risen {T['ppi'][max(T['ppi'])] - 100:.0f} per cent. In real terms renting computing has got "
             "steadily cheaper; in this series' reading, the index also misses much of the improvement in what each dollar buys.",
             base=[ch.frame, src], steps=[VGroup(L["all consumer prices"], Lb["all consumer prices"]),
                                          VGroup(L["hosting and data processing"], Lb["hosting and data processing"])])

    def jobs(self):
        J = R["traffic"]["jobs"]
        ch = line_chart({"jobs": ({k: v for k, v in J.items()}, AWS)}, x=(1990, 2027), y=(0, 500),
                        xticks=[1990, 2000, 2010, 2020], yticks=[0, 100, 200, 300, 400, 500], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}k", ylabel="employees of computing infrastructure, data processing and web hosting firms, thousands",
                        width=8.6, height=4.3, center=(-1.0, -0.45))
        src = source("BLS, all employees, computing infrastructure providers, data processing, web hosting (SA), via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the people. About {J[min(J)]:.0f} thousand Americans worked for data-processing and "
             f"hosting firms in 1990; today about {J[max(J)]:.0f} thousand. Spending on the buildings has risen sixty-fold "
             "since 2014; the workforce has not. In this series' reading, a data centre, once built, needs few people to run: "
             "the jobs are in building it.",
             base=[ch.frame, src], steps=[VGroup(*ch.lines.values(), *ch.labels.values())])

    def power(self):
        E = R["traffic"]["elec"]
        ch = line_chart({"electricity": ({k: 100 * v for k, v in E.items()}, POWER)}, x=(2000, 2027), y=(0, 20),
                        xticks=[2000, 2007, 2014, 2021], yticks=[0, 5, 10, 15, 20], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}¢", ylabel="average price of electricity to US households, cents per kWh", width=8.6,
                        height=4.3, center=(-1.0, -0.45))
        src = source("BLS average price data, electricity per kWh, US city average, via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> Last, the electricity. American households paid {100 * E[min(E)]:.0f} cents a "
             f"kilowatt-hour in 2000, and about {100 * E[max(E)]:.0f} cents now. Data centres, like other large users, buy "
             "their power for less. But they are now large enough that their demand shows up in the plans of the utilities that "
             "sell to everyone else, and that is where chapter seven goes.",
             base=[ch.frame, src], steps=[VGroup(*ch.lines.values(), *ch.labels.values())])
