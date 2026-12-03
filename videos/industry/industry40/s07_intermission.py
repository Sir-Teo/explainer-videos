from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.prices()
        self.toys()
        self.publishers()
        self.shop()

    def prices(self):
        T = R["traffic"]
        ch = line_chart({"game software publishers' prices": (T["ppi"], PUB), "all consumer prices": (T["cpi"], GREY_B)}, x=(2013.9, 2027),
                        y=(60, 160), xticks=[2014, 2017, 2020, 2023, 2026], yticks=[60, 80, 100, 120, 140, 160], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}", ylabel="price indexes, December 2013 = 100", width=8.6, height=4.3, center=(-1.0, -0.45))
        hd = tx("Intermission: games in the economy", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("BLS, PPI for game software publishing, and CPI-U (NSA), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"An intermission, and three pictures. <bookmark mark='a'/> Prices in general have risen {T['cpi'][max(T['cpi'])] - 100:.0f} "
             "per cent since the end of 2013. <bookmark mark='b'/> The prices game publishers charge, as the Bureau of Labor "
             f"Statistics measures them, have risen {T['ppi'][max(T['ppi'])] - 100:.1f} per cent. The price of a new game has "
             "barely moved for a decade; in this series' reading, that is one reason publishers looked for money inside the game "
             "instead.",
             base=[ch.frame, hd, src], steps=[VGroup(L["all consumer prices"], Lb["all consumer prices"]),
                                              VGroup(L["game software publishers' prices"], Lb["game software publishers' prices"])])

    def toys(self):
        T = R["traffic"]
        ch = line_chart({"toys": (T["toys"], DEV), "all consumer prices": (T["cpi00"], GREY_B)}, x=(2000, 2027), y=(0, 220),
                        xticks=[2000, 2007, 2014, 2021, 2026], yticks=[0, 50, 100, 150, 200], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="consumer price indexes, January 2000 = 100", width=8.6, height=4.3, center=(-1.0, -0.45))
        src = source("BLS, CPI-U for toys and for all items (NSA), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> The consumer price index for toys has fallen "
             f"{100 - T['toys'][max(T['toys'])]:.0f} per cent since 2000 while prices in general doubled. In this series' reading, "
             "much of that is the statisticians' allowance for better quality: today's toys and games do far more for the money.",
             base=[ch.frame, src], steps=[VGroup(*L.values(), *Lb.values())])

    def publishers(self):
        Hh = R["deals"]["hist"]
        col = {"EA": PUB, "ATVI": HW, "TTWO": DEV}
        name = {"EA": "Electronic Arts", "ATVI": "Activision Blizzard", "TTWO": "Take-Two"}
        ch = line_chart({name[k]: (v, col[k]) for k, v in Hh.items()}, x=(2009, 2026), y=(0, 10), xticks=[2009, 2013, 2017, 2021, 2025],
                        yticks=[0, 2, 4, 6, 8, 10], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="revenue by fiscal year, $bn (a year to March shown at the year it began)", width=8.6, height=4.3, center=(-1.0, -0.45),
                        nudge={"Activision Blizzard": 0.45, "Electronic Arts": -0.05})
        src = source("Forms 10-K via SEC company facts (Activision Blizzard to 2022)", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> The big American publishers grew steadily: Electronic Arts from {Hh['EA'][2009]:.1f} billion "
             f"dollars a year to {Hh['EA'][max(Hh['EA'])]:.1f} billion, <bookmark mark='b'/> Activision Blizzard to "
             f"{Hh['ATVI'][2021]:.1f} billion before it was sold, <bookmark mark='c'/> Take-Two from under a billion to "
             f"{Hh['TTWO'][max(Hh['TTWO'])]:.1f} billion, in jumps that follow its biggest releases.",
             base=[ch.frame, src], steps=[VGroup(L["Electronic Arts"], Lb["Electronic Arts"]), VGroup(L["Activision Blizzard"], Lb["Activision Blizzard"]),
                                          VGroup(L["Take-Two"], Lb["Take-Two"])])

    def shop(self):
        Gm = R["traffic"]["gme"]
        items = [(str(y), v, STORE if y < 2024 else LOSS, f"${v:.1f}bn") for y, v in Gm.items() if y in (2009, 2011, 2013, 2015, 2017, 2019, 2021, 2023, 2025)]
        bars = vbars(items, base_y=-2.4, height=4.0, width=0.9, gap=0.45, size=14, max_value=10.5)
        hd = tx("GameStop's revenue, fiscal years", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("GameStop, Forms 10-K via SEC company facts (years to January, named for the year before)", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the shop that sold games on discs. GameStop took in {Gm[2011]:.1f} billion dollars at its "
             f"peak, around 2011, and {Gm[2025]:.1f} billion in its latest year. <bookmark mark='b'/> <bookmark mark='c'/> "
             "<bookmark mark='d'/> <bookmark mark='e'/> <bookmark mark='f'/> <bookmark mark='g'/> <bookmark mark='h'/> "
             "<bookmark mark='i'/> Games moved from boxes on a shelf to downloads in the console makers' own stores; in this "
             "series' reading, the share a shop once kept moved with them.",
             base=[hd, src], steps=list(bars))
