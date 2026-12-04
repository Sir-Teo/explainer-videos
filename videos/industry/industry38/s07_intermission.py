from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.papers()
        self.prices()
        self.internet()

    def papers(self):
        N = R["traffic"]["news"]
        ch = line_chart({"newspaper publishers' employees": ({y: v for y, v in N.items()}, PUB)}, x=(1987, 2026), y=(0, 500),
                        xticks=[1990, 2000, 2010, 2020], yticks=[0, 100, 200, 300, 400, 500], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}k", ylabel="people employed by US newspaper publishers, thousands", width=8.6, height=4.3,
                        center=(-1.0, -0.45))
        hd = tx("Intermission: what happened to the old media", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("BLS, employment of newspaper publishers (NAICS 511110), via FRED", size=12)
        beat(self,
             "An intermission, and three pictures. <bookmark mark='a'/> In 1987 American newspaper publishers employed about "
             f"{N[min(N)]:.0f} thousand people. In 2025, {N[max(N)]:.0f} thousand: one in six. Newspapers were paid for by "
             "classified and display advertising; the small ads for jobs, homes and cars went to websites that do nothing "
             "else, and much of the rest to search, feeds and marketplaces. Part 60, on how industries decline, comes back to the newspapers.",
             base=[ch.frame, hd, src], steps=[VGroup(*ch.lines.values(), *ch.labels.values())])

    def prices(self):
        T = R["traffic"]
        ch = line_chart({"all consumer prices": (T["cpi"], GREY_B), "print advertising space": (T["print_"], PUB),
                         "broadcast TV advertising time": (T["tv"], GOOG), "radio advertising time": (T["radio"], OUTDOOR)},
                        x=(2009, 2027), y=(60, 170), xticks=[2010, 2014, 2018, 2022, 2026], yticks=[60, 80, 100, 120, 140, 160],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="price indexes, June 2009 = 100",
                        width=8.6, height=4.3, center=(-1.0, -0.45), nudge={"print advertising space": 0.12, "radio advertising time": -0.12})
        src = source("BLS producer price indexes for advertising space and time sales, and CPI-U (NSA), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        k = lambda s_: s_[max(s_)]  # noqa: E731
        beat(self,
             f"<bookmark mark='a'/> Consumer prices have risen {k(T['cpi']) - 100:.0f} per cent since 2009. "
             "<bookmark mark='b'/> The price of advertising space in print has barely moved in all that time. "
             f"<bookmark mark='c'/> Broadcast television time costs {100 - k(T['tv']):.0f} per cent less, and "
             f"<bookmark mark='d'/> radio time {100 - k(T['radio']):.0f} per cent less, even before allowing for inflation. When "
             "audiences leave, the price of reaching what is left falls with them.",
             base=[ch.frame, src], steps=[VGroup(L["all consumer prices"], Lb["all consumer prices"]),
                                          VGroup(L["print advertising space"], Lb["print advertising space"]),
                                          VGroup(L["broadcast TV advertising time"], Lb["broadcast TV advertising time"]),
                                          VGroup(L["radio advertising time"], Lb["radio advertising time"])])

    def internet(self):
        T = R["traffic"]
        ch = line_chart({"internet advertising": (T["net"], META), "all consumer prices": (T["cpi22"], GREY_B)}, x=(2022.9, 2027),
                        y=(90, 145), xticks=[2023, 2024, 2025, 2026], yticks=[90, 100, 110, 120, 130, 140], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}", ylabel="price indexes, December 2022 = 100", width=8.6, height=4.3, center=(-1.0, -0.45))
        src = source("BLS producer price index for internet advertising sales, and CPI-U (NSA), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> And online? The Bureau of Labor Statistics began a new index of internet advertising prices "
             f"at the end of 2022. Since then they have risen {T['net'][max(T['net'])] - 100:.0f} per cent, "
             f"<bookmark mark='b'/> against {T['cpi22'][max(T['cpi22'])] - 100:.0f} per cent for prices in general. The "
             "attention that is left to sell is concentrated, and it is getting dearer.",
             base=[ch.frame, src], steps=[VGroup(L["internet advertising"], Lb["internet advertising"]),
                                          VGroup(L["all consumer prices"], Lb["all consumer prices"])])
