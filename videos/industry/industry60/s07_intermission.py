from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.table_()
        self.read()
        self.objects()

    def table_(self):
        T = R["table"]
        rows = [["what", "peak year", "at the peak", "latest", "since the peak"]]
        for t in T:
            rows.append([t["name"], str(t["peak_year"]), t["fmt"].format(t["peak"]), f"{t['fmt'].format(t['last'])} ({t['last_year']})",
                         f"-{t['fall']:.0f}%"])
        tb = ctable(rows, col_x=[-6.5, -1.3, 0.4, 2.3, 4.9], top=2.7, row_h=0.5, size=14, colors=[WHITE, GREY_A, NEW, GREY_A, DEAD])
        hd = tx("Intermission: what is left of nine things America once had more of", 20, WHITE, bold=True).to_edge(UP, buff=0.2)
        src = source("Pew; Federal Reserve; Census Bureau; EIA; BLS; Kodak's, Blockbuster's and Sears's Forms 10-K; money in "
                     "2025 dollars by the CPI; this series' arithmetic", size=12)
        beat(self,
             "An intermission, with a table of endings. <bookmark mark='a'/> Nine things America once had more of, each with "
             "the year it peaked, the peak, the latest figure and the fall since. <bookmark mark='b'/> Newspaper advertising "
             f"down {T[0]['fall']:.0f} per cent in real terms; daily copies down {T[1]['fall']:.0f}; cigarettes "
             f"{T[2]['fall']:.0f}; department store sales {T[3]['fall']:.0f}; coal {T[4]['fall']:.0f}, and the jobs mining it "
             f"{T[5]['fall']:.0f}. Kodak's sales down {T[6]['fall']:.0f} per cent. Blockbuster had lost "
             f"{T[7]['fall']:.0f} per cent of its stores by January 2010, eight months before it filed for bankruptcy; Sears and Kmart "
             f"{T[8]['fall']:.0f} per cent of theirs.",
             base=[hd, src, tb[0]], steps=[VGroup(*tb[1:4]), VGroup(*tb[4:])])

    def read(self):
        T = R["table"]
        lines = [("every one of them was a large business at its peak", NEW),
                 (f"the fastest falls were the cliffs: Kodak, newspaper advertising ({T[0]['fall']:.0f}%)", DEAD),
                 (f"the slowest, cigarettes, left its owners richest", TOB),
                 ("the jobs fell faster than the output: coal", COAL)]
        lines_beat(self,
                   "<bookmark mark='a'/> Every one of these was a large business at its peak. "
                   "<bookmark mark='b'/> The fastest falls were the cliffs: film and newspaper advertising. "
                   "<bookmark mark='c'/> The slowest, cigarettes, left its owners the richest. <bookmark mark='d'/> And in "
                   f"coal the jobs fell further than the output, {T[5]['fall']:.0f} per cent against {T[4]['fall']:.0f}: in "
                   "this series' reading, the mines that kept going needed fewer people for each ton.",
                   lines, "this series' reading of the table")

    def objects(self):
        g = VGroup(draw.newspaper(1.1), draw.film_roll(0.9), draw.cigarette_pack(0.75), draw.vhs(1.4), draw.desk_phone(1.3)
                   ).arrange(RIGHT, buff=0.55).move_to([0, 0.3, 0])
        fit(g, 12.5)
        tag = estimate_tag("the objects of this part", size=12)
        beat(self,
             "<bookmark mark='a'/> A newspaper, a roll of film, a pack of cigarettes, a video cassette and a telephone with a "
             "cord. Each was once an ordinary part of American life. The next chapter visits the shops that sold such "
             "things, and the wire the telephone hung on.",
             base=[tag], steps=[g])
