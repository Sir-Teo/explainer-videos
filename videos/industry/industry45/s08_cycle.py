from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Cycle(VoiceoverScene):
    def construct(self):
        card(self, 6, "The underwriting cycle", "Why do insurance prices swing between too cheap and too dear?",
             "Chapter six. The underwriting cycle, as the last four years have run it.", lit=("change",))
        self.allstate()
        self.reinsurer()
        self.growth()
        self.turn()
        self.why()
        self.lesson()

    def allstate(self):
        Cy = R["cycle"]
        items = [(str(y), v, (CLAIM if v > 100 else PROFIT), f"{v:.1f}") for y, v in Cy["all_cr"].items()]
        bars = vbars(items, base_y=-2.0, height=3.4, width=1.6, gap=1.2, size=20, max_value=110)
        bars.move_to([-2.6, -0.4, 0])
        hd = tx("Allstate's combined ratio, property and liability", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        c = VGroup(tx(bn(Cy["all_uw23"], 1), 34, CLAIM, bold=True), tx("underwriting result, 2023", 14, GREY_A),
                   tx(bn(Cy["all_uw25"], 1), 34, PROFIT, bold=True), tx("underwriting result, 2025", 14, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([3.8, 0.0, 0])
        src = source("The Allstate Corporation, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2023 Allstate, a large American car and home insurer, paid out "
             f"{Cy['all_cr'][2023]:.0f} for every 100 of premium, and lost {-Cy['all_uw23']:.1f} billion dollars on its "
             "policies. <bookmark mark='b'/> Its prices rose, and the next year the ratio was back below 100. "
             f"<bookmark mark='c'/> By 2025 it made an underwriting profit of {Cy['all_uw25']:.1f} billion. "
             "Same company, same customers, three years apart.",
             base=[hd, src], steps=[VGroup(bars[0], c[0], c[1]), bars[1], VGroup(bars[2], c[2], c[3])])

    def reinsurer(self):
        Cy = R["cycle"]
        rn = Cy["rnr"]
        assert rn[2021] > 100 and 75 < rn[2023] < 82 and rn[2025] < 100   # 'more than it took in', 'about four-fifths'
        ch = line_chart({"RenaissanceRe's combined ratio": ({y: v for y, v in rn.items()}, CAT)}, x=(2021, 2025), y=(70, 110),
                        xticks=[2021, 2022, 2023, 2024, 2025], yticks=[70, 80, 90, 100, 110], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="claims and costs per 100 of premium", width=8.6, height=4.3, center=(-1.2, -0.45))
        line100 = DashedLine(ch.ax.c2p(2021, 100), ch.ax.c2p(2025, 100), color=GREY_B, stroke_width=1.5)
        src = source("RenaissanceRe Holdings, Form 10-K for 2025", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> The insurers' insurers went through the same turn. RenaissanceRe, a reinsurer, paid "
             "out more than it took in for 2021; two years later, only about four-fifths of it; and in 2025, even with the "
             "California wildfires, it still made money on its policies.",
             base=[ch.frame, line100, src], steps=[VGroup(L["RenaissanceRe's combined ratio"], Lb["RenaissanceRe's combined ratio"])])

    def growth(self):
        Cy = R["cycle"]
        assert 1.4 < Cy["pif"][2025] / Cy["pif"][2021] < 1.5 and Cy["all_cr"][2024] < 100   # 'nearly half', 'back below 100'
        c = stat_cards([(bn(Cy["pgr_npw"][2021], 1), "Progressive's net premiums written, 2021", PREM),
                        (bn(Cy["pgr_npw"][2025], 1), "in 2025", PREM),
                        (f"{Cy['pif'][2021]:.1f}m → {Cy['pif'][2025]:.1f}m", "its personal policies in force", FLOAT)], y=0.4, size=36, span=12)
        src = source("The Progressive Corporation, 2025 Annual Report", size=12)
        beat(self,
             "Meanwhile the insurer that priced early and well took the customers. <bookmark mark='a'/> Progressive wrote "
             f"{Cy['pgr_npw'][2021]:.0f} billion dollars of premiums in 2021 <bookmark mark='b'/> and {Cy['pgr_npw'][2025]:.0f} "
             "billion in 2025. <bookmark mark='c'/> Its personal policies in force grew by nearly half. That is the hard market "
             "rewarding the insurer that came into it with capital, as in chapter one.",
             base=[src], steps=list(c))

    def turn(self):
        Cy = R["cycle"]
        q = quote(["'... aggregate rate decreases taken over the last 12 months", "in response to increased competition in the marketplace'"],
                  "Progressive, Form 10-Q for the quarter to September 2026", size=20).move_to([0, 1.4, 0])
        get("pg45.cut")
        assert Cy["npw_oct"] <= 2   # 'barely grew'
        c = stat_cards([(f"{Cy['cr_oct']:.1f}", "Progressive's combined ratio, October 2026", STOCK),
                        (f"+{Cy['npw_oct']:.0f}%", "growth in its premiums written, October", MARKET)], y=-1.3, size=38, span=9)
        src = source("The Progressive Corporation, Form 10-Q to September 2026 and October 2026 results (Form 8-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> And now the cycle is turning again. In the autumn of 2026 Progressive reported cutting its rates in "
             "response to increased competition. <bookmark mark='b'/> In October it paid out "
             f"{Cy['cr_oct']:.1f} for every 100 of premium, <bookmark mark='c'/> and its premiums barely grew on "
             "a year before. The soft market of chapter one may be starting.",
             base=[src], steps=[q, c[0], c[1]])

    def why(self):
        lines = VGroup(tx("profits attract capital, and capital competes on price", 19, PREM, bold=True),
                       tx("claims costs are only known years later, so prices lag", 19, EXP, bold=True),
                       tx("a catastrophe or a burst of inflation destroys capital", 19, CAT, bold=True),
                       tx("scarce capital raises prices, and the cycle restarts", 19, STOCK, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, 0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "Why does it cycle? One account runs in four steps. <bookmark mark='a'/> Good profits attract capital, and "
             "capital competes on price. <bookmark mark='b'/> Because claims are only known years later, nobody sees the prices "
             "are too low until the losses arrive. <bookmark mark='c'/> A catastrophe or a burst of inflation then destroys "
             "capital. <bookmark mark='d'/> And scarce capital pushes prices up again.",
             base=[tag], steps=list(lines))

    def lesson(self):
        lines = [("insurance prices swing between too cheap and too dear", STOCK),
                 ("the turn shows up first in the combined ratio", CLAIM),
                 ("insurers with capital at the bottom take the customers", PROFIT),
                 ("and the cycle is turning again in 2026", MARKET)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "The cycle, in four lines. <bookmark mark='a'/> Insurance prices swing between too cheap and too dear. <bookmark mark='b'/> The turn shows "
             "first in the combined ratio. <bookmark mark='c'/> Insurers with capital at the bottom take the customers. "
             "<bookmark mark='d'/> And the cycle is turning again.",
             base=[head("The underwriting cycle"), tag], steps=list(g))
