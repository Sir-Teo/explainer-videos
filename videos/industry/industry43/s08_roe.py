from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


def waterfall(items, x0=-5.6, base_y=-2.3, height=4.2, width=1.25, gap=0.45, max_value=1200.0, size=15):
    """Bars that start where the last one ended: (label, signed value, colour); a value of None draws the running total."""
    g = VGroup()
    run = 0.0
    k = 1.0 * height / max_value
    for i, (lab, v, col) in enumerate(items):
        x = x0 + i * (width + gap)
        if v is None:
            lo, hi = 0.0, run
        else:
            lo, hi = (run, run + v) if v >= 0 else (run + v, run)
            run += v
        r = Rectangle(width=width, height=max((hi - lo) * k, 0.02), stroke_width=0, fill_color=col, fill_opacity=0.9)
        r.move_to([x, base_y + (lo + hi) / 2 * k, 0])
        val = tx(f"{'' if v is None or v >= 0 else '-'}${abs(hi - lo if v is None else v):,.0f}bn", size, col, bold=True).next_to(r, UP, buff=0.08)
        name = tx(lab, size - 2, GREY_A).next_to([x, base_y, 0], DOWN, buff=0.15)
        g.add(VGroup(r, val, name))
    return g


class Roe(VoiceoverScene):
    def construct(self):
        card(self, 7, "Return on equity", "How much does a bank make for its owners, and where does it come from?",
             "Chapter seven. Return on equity: the number every bank is judged by, taken apart.", lit=("make", "dollar"))
        self.fall()
        self.ratio()
        self.years()
        self.jpm()
        self.lesson()

    def fall(self):
        P = R["roe"]["parts"]
        items = [("interest", P["nii"], PROFIT), ("fees", P["fees"], FEE), ("costs", -P["costs"], COST), ("credit losses", -P["provisions"], LOSS),
                 ("taxes, other", -P["other"], GREY_B), ("profit", None, EQUITY)]
        w = waterfall(items)
        hd = tx("All FDIC-insured banks, the last four quarters", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("FDIC Quarterly Banking Profile via FRED (net interest income, noninterest income and expense, provisions, net income); "
                     "taxes and other: this series' remainder", size=12)
        beat(self,
             "Put the pieces together for all American banks over the last four quarters. <bookmark mark='a'/> The spread "
             f"brought in the most, about {P['nii']:.0f} billion dollars. <bookmark mark='b'/> Fees, the other half from "
             "chapter five, added about half as much again. <bookmark mark='c'/> Staff, buildings and systems took more than "
             "half of all that back. <bookmark mark='d'/> Credit losses, in a good year like this one, took a small slice. "
             f"<bookmark mark='e'/> Taxes took theirs. <bookmark mark='f'/> Left for the owners: about {P['net']:.0f} billion "
             "dollars.",
             base=[hd, src], steps=list(w))

    def ratio(self):
        Ro = R["roe"]
        eq = VGroup(VGroup(tx(f"{Ro['roa']:.2f}%", 46, LOAN, bold=True), tx("profit per dollar of assets", 15, GREY_A)).arrange(DOWN, buff=0.12),
                    tx("x", 40, GREY_B),
                    VGroup(tx(f"{Ro['leverage']:.0f}", 46, DEP, bold=True), tx("dollars of assets per dollar of equity", 15, GREY_A)).arrange(DOWN, buff=0.12),
                    tx("=", 40, GREY_B),
                    VGroup(tx(f"{Ro['roe']:.1f}%", 46, EQUITY, bold=True), tx("profit per dollar of the owners' money", 15, GREY_A)).arrange(DOWN, buff=0.12)
                    ).arrange(RIGHT, buff=0.45).move_to([0, 1.9, 0])
        n = max(2, round(Ro["leverage"]))
        blocks = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.72, height=0.72, stroke_width=0,
                                           fill_color=EQUITY if k == 0 else DEP, fill_opacity=0.9) for k in range(n)])
        blocks.arrange(RIGHT, buff=0.1).move_to([0, -0.35, 0])
        labs = VGroup(*[tx("$1", 15, "#0E1117", bold=True).move_to(b) for b in blocks])
        cap1 = tx("the owners' dollar", 14, EQUITY, bold=True).next_to(blocks[0], DOWN, buff=0.14)
        cap2 = tx(f"and {n - 1} more, borrowed from depositors and lenders", 14, DEP, bold=True).next_to(VGroup(*blocks[1:]), DOWN, buff=0.14)
        note = tx("the same arithmetic run backwards: a loss of 1% of assets costs the owners about 10% of their money", 17, LOSS,
                  bold=True).move_to([0, -2.4, 0])
        src = source("FDIC Quarterly Banking Profile via FRED; this series' calculation (four quarters' profit over average assets and equity)", size=12)
        beat(self,
             f"<bookmark mark='a'/> As a share of everything banks own, that profit is only about {Ro['roa']:.2f} per cent. "
             f"<bookmark mark='b'/> But each dollar of the owners' money supports about {Ro['leverage']:.0f} dollars of assets. "
             f"<bookmark mark='c'/> So the owners earn about {Ro['roe']:.0f} per cent a year on their money: an ordinary return "
             "made from a thin margin, multiplied. <bookmark mark='d'/> And the same multiplier works on losses.",
             base=[src], steps=[eq[0], [VGroup(eq[1], eq[2]), blocks, labs, cap1, cap2], VGroup(eq[3], eq[4]), note])

    def years(self):
        ni = R["roe"]["ni_year"]
        items = [(str(y)[2:], v, LOSS if y == 2020 else EQUITY, f"{v:.0f}") for y, v in ni.items()]
        bars = vbars(items, base_y=-2.2, height=3.6, width=0.6, gap=0.28, size=13, max_value=320)
        bars.move_to([0, -0.4, 0])
        hd = tx("Net income of all FDIC-insured banks, $bn a year", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("FDIC Quarterly Banking Profile via FRED (net income, sum of four quarters)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Year by year, American banks have earned between {min(ni.values()):.0f} and "
             f"{max(ni.values()):.0f} billion dollars since 2012. <bookmark mark='b'/> The dip is 2020, the year of the big "
             f"provisions. Last year they earned {ni[2025]:.0f} billion, the most on this record.",
             base=[hd, src], steps=[VGroup(*bars[:8]), VGroup(*bars[8:])])

    def jpm(self):
        Ro = R["roe"]
        c = stat_cards([(f"{Ro['jpm_roe']}%", "JPMorgan Chase's return on common equity, 2025", EQUITY),
                        (f"{Ro['jpm_roa']:.2f}%", "its return on assets", LOAN),
                        (f"{Ro['jpm_overhead']}%", "its costs as a share of its revenue", COST)], y=0.4, size=42, span=12)
        bk = draw.bank_building(2.2, sign="JPM").move_to([0, -2.4, 0])
        src = source("JPMorgan Chase, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The best-run large bank does better: JPMorgan earned {Ro['jpm_roe']} per cent on its owners' "
             f"money last year. <bookmark mark='b'/> Its return on assets was {Ro['jpm_roa']:.2f} per cent, about the industry's, "
             f"<bookmark mark='c'/> and it spent {Ro['jpm_overhead']} cents of each dollar of revenue on running itself. What "
             "separates good banks from ordinary ones is mostly three things: cheap deposits, low costs, and losses that stay "
             "low in bad years.",
             base=[bk, src], steps=list(c))

    def lesson(self):
        lines = [("profit is about one per cent of what a bank owns", LOAN),
                 (f"leverage turns it into about a {R['roe']['roe']:.0f} per cent return for the owners", EQUITY),
                 ("spread and fees in; costs, losses and taxes out", FEE),
                 ("and leverage multiplies losses just the same", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> a bank's profit is about one per cent of what it owns. <bookmark mark='b'/> Leverage turns "
             f"that into a return of about {R['roe']['roe']:.0f} per cent for its owners. <bookmark mark='c'/> Spread and fees come in; costs, "
             "losses and taxes go out. <bookmark mark='d'/> And leverage multiplies losses just the same.",
             base=[head("Return on equity"), tag], steps=list(g))
