from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.prices()
        self.years()
        self.jobs()

    def prices(self):
        T = R["tickets"]
        ser = {"admission to sporting events": ({k: v for k, v in T["sp"].items()}, TICKET),
               "all consumer prices": ({k: v for k, v in T["cp"].items()}, GREY_B)}
        ch = line_chart(ser, x=(1998, 2027), y=(90, 250), xticks=[1998, 2002, 2006, 2010, 2014, 2018, 2022, 2026],
                        yticks=[100, 150, 200, 250], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="price index, December 1997 = 100", width=8.4, height=4.2, center=(-1.0, -0.45))
        hd = tx("Intermission: the price of a seat", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("BLS consumer price indexes via FRED (CUUR0000SS62031, CPIAUCNS), not seasonally adjusted", size=12)
        beat(self,
             "An intermission, with the price of a seat. <bookmark mark='a'/> Since December 1997, America's price index for "
             f"admission to sporting events has risen to {T['sp_last']:.0f}. <bookmark mark='b'/> All consumer prices together "
             f"have risen to {T['cp_last']:.0f}. Over almost thirty years the seat has outpaced the shopping basket by about a "
             "seventh.",
             base=[ch.frame, hd, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def years(self):
        T = R["tickets"]
        D = T["dec"]
        items = []
        for y in (2019, 2020, 2021, 2022, 2023, 2024, 2025):
            a, b = D[y]
            items.append((f"{y}", a - b, TICKET if a > b else GREY_B, f"{a:+.1f}% against {b:+.1f}%"))
        rows = hbars(items, max_value=5, x0=0.0, top=2.0, row=0.6, length=3.6, size=16, bar_h=0.36)
        hd = tx("Sports tickets' inflation minus all prices', December to December", 20, WHITE, bold=True).to_edge(UP, buff=0.45)
        c = tx(f"faster than all prices in {T['faster']} of {T['years']} years since 1999", 19, TICKET, bold=True).to_edge(DOWN, buff=0.9)
        src = source("BLS via FRED; this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> Year by year it is uneven. Ticket prices rose more slowly than prices in general in the "
             "inflation of 2021, matched it in 2022, and ran ahead in 2023 and in 2025. <bookmark mark='b'/> Since 1999, "
             f"sports tickets beat the overall rate in {T['faster']} years out of {T['years']}.",
             base=[rows.axis, hd, src], steps=[rows, c])

    def jobs(self):
        T = R["tickets"]
        ser = {"jobs in spectator sports": ({k: v for k, v in T["emp"].items()}, CLUB)}
        ch = line_chart(ser, x=(1990, 2027), y=(0, 650), xticks=[1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025],
                        yticks=[0, 200, 400, 600], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}k",
                        ylabel="thousands of employees", width=8.4, height=4.0, center=(-1.0, -0.5))
        m = marker(ch.ax, 2020.3, T["e20"], f"2020: {T['e20']:.0f}k", PUBLIC, side=DOWN)
        hd = tx("People employed by spectator sports in America", 21, WHITE, bold=True).to_edge(UP, buff=0.35)
        src = source("BLS Current Employment Statistics via FRED (CES7071100001), seasonally adjusted", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the people. Spectator sports employed about {T['e90']:.0f} thousand Americans in 1990 "
             f"and {T['e_last']:.0f} thousand in late 2026: clubs, racetracks, and the people who run the events. "
             f"<bookmark mark='b'/> In 2020, with the stands empty, employment fell from {T['e19']:.0f} thousand to "
             f"{T['e20']:.0f} thousand, and took about two years to recover.",
             base=[ch.frame, hd, src], steps=[VGroup(ch.lines["jobs in spectator sports"], ch.labels["jobs in spectator sports"]), m])
