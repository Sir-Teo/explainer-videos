from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.revenues()
        self.prices()
        self.shelf()

    def revenues(self):
        T = R["traffic"]
        ser = {"live promoters (with sports)": (T["live"], LIVE), "book publishers": (T["books"], BOOK),
               "record companies": (T["rec"], LABEL), "music publishers": (T["pub"], PUBL)}
        ch = line_chart(ser, x=(2002, 2025), y=(0, 55), xticks=[2002, 2006, 2010, 2014, 2018, 2022], yticks=[0, 10, 20, 30, 40, 50],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue of American firms, $bn a year",
                        width=8.6, height=4.3, center=(-1.2, -0.45), nudge={"record companies": 0.15, "music publishers": -0.15})
        hd = tx("Intermission: music and books in the economy", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Census Bureau, Service Annual Survey and Annual Integrated Economic Survey, via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        lv, bk = T["live"], T["books"]
        beat(self,
             "An intermission, with the Census Bureau's counts of what American firms take in. <bookmark mark='a'/> Promoters "
             f"of concerts, shows and sports events took in {lv[2002]:.0f} billion dollars in 2002 and {lv[max(lv)]:.0f} billion "
             f"in {max(lv)}. <bookmark mark='b'/> Book publishers, {bk[2002]:.0f} billion then and {bk[max(bk)]:.0f} billion now, "
             "flat for twenty years. <bookmark mark='c'/> Record companies fell by half and came back. <bookmark mark='d'/> And "
             "the publishers of songs more than doubled, quietly.",
             base=[ch.frame, hd, src], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def prices(self):
        T = R["traffic"]
        ch = line_chart({"concert, theatre and cinema tickets": (T["concerts"], LIVE), "all consumer prices": (T["cpi"], GREY_B),
                         "books": (T["bookcpi"], BOOK)}, x=(1998, 2027), y=(50, 260), xticks=[1998, 2004, 2010, 2016, 2022, 2026],
                        yticks=[50, 100, 150, 200, 250], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="consumer price indexes, December 1997 = 100", width=8.6, height=4.3, center=(-1.2, -0.45))
        src = source("BLS, CPI-U for admission to movies, theaters and concerts, for recreational books and for all items (NSA), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        c, a, b = (T[k][max(T[k])] for k in ("concerts", "cpi", "bookcpi"))
        beat(self,
             f"And prices. <bookmark mark='a'/> Tickets to concerts, theatres and cinemas cost {c - 100:.0f} per cent more than at "
             f"the end of 1997, <bookmark mark='b'/> while prices in general rose {a - 100:.0f} per cent. <bookmark mark='c'/> "
             f"Books cost {100 - b:.0f} per cent less than they did, in dollars, with no allowance for inflation at all. The things "
             "that can be copied got cheaper; the evening that cannot be copied got dearer.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in ("concert, theatre and cinema tickets", "all consumer prices", "books")])

    def shelf(self):
        sh = draw.bookshelf(5.0, rows=2).move_to([-2.8, 0.2, 0])
        st = draw.stage(3.6).move_to([3.2, -0.2, 0])
        a = tx("copyable", 20, BOOK, bold=True).next_to(sh, DOWN, buff=0.3)
        b = tx("not copyable", 20, LIVE, bold=True).next_to(st, DOWN, buff=0.3)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In this series' reading, that is the thread of this film. <bookmark mark='a'/> A book, a recording or a song can "
             "be copied at no cost, so its price falls towards what the gatekeepers can hold it at. <bookmark mark='b'/> A night "
             "in a crowd cannot be copied, so the money of the music business has moved towards it.",
             base=[tag], steps=[VGroup(sh, a), VGroup(st, b)])
