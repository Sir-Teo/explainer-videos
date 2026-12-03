from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.pools()
        self.world()
        self.jobs()
        self.jar()

    def pools(self):
        T = R["traffic"]
        items = [("pension funds", T["pens"], WEALTH, tn(T["pens"], 1)), ("mutual funds", T["mf"], ACTIVE, tn(T["mf"], 1)),
                 ("ETFs", T["etf"], ETF, tn(T["etf"], 1)), ("money market funds", T["mmf"], INDEX, tn(T["mmf"], 1))]
        rows = hbars(items, max_value=32, x0=-0.6, top=1.5, row=0.9, length=6.4, size=18, bar_h=0.5)
        hd = tx("Intermission: America's pools of savings, second quarter of 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        note = tx(f"of the pensions: private plans {tn(T['private'], 1)}, state and local governments' {tn(T['state'], 1)}", 15, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("Federal Reserve, Financial Accounts of the United States (Z.1), via FRED (total financial assets)", size=12)
        beat(self,
             "An intermission, with the Federal Reserve's accounts of the pools that asset managers fish in. "
             f"<bookmark mark='a'/> America's pension funds held the largest pool, about {T['pens']:.0f} trillion dollars in the "
             "middle of 2026, <bookmark mark='b'/> its mutual funds a little less, <bookmark mark='c'/> its ETFs about half as "
             "much, <bookmark mark='d'/> and its money market funds, the funds that hold cash, the smallest of the four. Much "
             "of the pension money is itself handed to the same managers to run, so the pools overlap more than the bars "
             "suggest.",
             base=[rows.axis, hd, src], steps=list(rows[:1]) + [rows[1], rows[2], VGroup(rows[3], note)])

    def world(self):
        T = R["traffic"]
        globe = draw.world_map(11.0).move_to([0, 0.3, 0])
        c = VGroup(tx(tn(T["world"], 1), 54, FEE, bold=True), tx("in regulated open-end funds worldwide, end of 2024", 17, GREY_A)
                   ).arrange(DOWN, buff=0.12).move_to([0, 0.2, 0])
        src = source("Investment Company Institute, 2025 Investment Company Fact Book", size=12)
        beat(self,
             "<bookmark mark='a'/> Around the world, regulated funds that let investors in and out every day, mutual funds, ETFs "
             f"and their European and Asian cousins, held {T['world']:.1f} trillion dollars at the end of 2024, by the "
             "Investment Company Institute's count. <bookmark mark='b'/> At a fee of a quarter of a per cent, that would be close "
             "to two hundred billion dollars a year.",
             base=[globe, src], steps=[c, tx("x 0.25% a year = about $185bn of fees", 20, STOCK, bold=True).move_to([0, -1.6, 0])])

    def jobs(self):
        T = R["traffic"]
        j = T["jobs"]
        crowd = draw.crowd(30, h=0.42, color=ETF, cols=10).move_to([-3.2, -0.1, 0])
        c = stat_cards([(f"{j[min(j)] / 1000:.2f}m", "Americans working in securities, funds and investments, 1990", ETF),
                        (f"{j[max(j)] / 1000:.2f}m", "the latest month", ETF)], y=0.4, size=44, span=6.5)
        c.shift(RIGHT * 2.9)
        src = source("BLS, all employees: securities, commodity contracts, funds, trusts and other financial investments (CES5552300001), via FRED",
                     size=12)
        beat(self,
             f"<bookmark mark='a'/> About {j[min(j)]:,.0f} thousand Americans worked in securities, funds and investments in "
             f"1990, the brokers, traders, fund managers and advisers together; <bookmark mark='b'/> about {j[max(j)] / 1000:.1f} "
             "million do now. The money they look after grew far faster than they did.",
             base=[crowd, src], steps=list(c))

    def jar(self):
        jar = draw.fund_jar(2.0, fill=0.85, color=INDEX).move_to([0, 0.5, 0])
        note = tx("a small tap on a very large jar", 20, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> That is the whole industry in one picture: <bookmark mark='b'/> a small tap on a very large "
             "jar, opened a little every year, by a workforce that grows far more slowly than the jar.",
             base=[tag], steps=[jar, note])
