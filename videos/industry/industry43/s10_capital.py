from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Capital(VoiceoverScene):
    def construct(self):
        card(self, 8, "Capital: the rules on the cushion", "How much of its own money must a bank put in?",
             "Chapter eight. Capital: the rules that say how much of its owners' money a bank must have at risk.",
             lit=("moat", "make"))
        self.weights()
        self.ladder()
        self.svb()
        self.tradeoff()
        self.lesson()

    def weights(self):
        assets = [("cash and central-bank reserves", 0.0, CASH), ("government bonds", 0.0, BOND), ("home mortgages", 0.5, LOAN),
                  ("loans to companies", 1.0, LOAN), ("credit cards", 1.0, LOSS)]
        rows = VGroup()
        for i, (nm, w, col) in enumerate(assets):
            full = Rectangle(width=3.2, height=0.42, stroke_color=col, stroke_width=1.5, fill_opacity=0)
            part = Rectangle(width=max(3.2 * w, 0.02), height=0.42, stroke_width=0, fill_color=col, fill_opacity=0.85)
            part.align_to(full, LEFT)
            lab = tx(nm, 16, col, bold=True)
            pct = tx(f"{100 * w:.0f}%", 16, WHITE, bold=True)
            row = VGroup(lab, VGroup(full, part), pct).arrange(RIGHT, buff=0.3)
            lab.align_to([-5.8, 0, 0], LEFT)
            VGroup(full, part).move_to([1.4, 0, 0])
            pct.next_to(full, RIGHT, buff=0.3)
            row.move_to([row.get_center()[0], 1.6 - 0.78 * i, 0])
            rows.add(row)
        hd = tx("How much each dollar counts as 'at risk': typical weights under the international rules", 20, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("illustrative weights in the style of the Basel standardized approach; the actual weights vary by loan", size=12)
        beat(self,
             "The rules start by asking how risky each thing a bank owns is. <bookmark mark='a'/> Cash and reserves at the "
             "central bank count for nothing. <bookmark mark='b'/> Government bonds count for nothing either: the government "
             "will repay. <bookmark mark='c'/> A home mortgage counts for about half. <bookmark mark='d'/> A loan to a company "
             "counts in full, <bookmark mark='e'/> and so does a credit card. Add it up and you have the bank's risk-weighted "
             "assets: the measure the cushion is held against.",
             base=[hd, tag], steps=list(rows))

    def ladder(self):
        Cp = R["capital"]
        items = [("the legal minimum for every bank", Cp["minimum"], LOSS, f"{Cp['minimum']:.1f}%"),
                 ("JPMorgan's requirement, with its buffers", Cp["req"], STOCK, f"{Cp['req']:.1f}%"),
                 ("what JPMorgan held, end of 2025", Cp["cet1"], EQUITY, f"{Cp['cet1']:.1f}%")]
        rows = hbars(items, max_value=16, x0=0.4, top=1.4, row=1.05, length=5.6, size=18, bar_h=0.6)
        hd = tx("Common equity as a share of risk-weighted assets (CET1)", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("JPMorgan Chase, Form 10-K for 2025 (standardized approach)", size=12)
        beat(self,
             "Then the rules set the cushion: the owners' common equity, as a share of those risk-weighted assets. "
             f"<bookmark mark='a'/> Every American bank must hold at least {Cp['minimum']:.1f} per cent. <bookmark mark='b'/> "
             f"The largest must hold more: JPMorgan's requirement, with the extra buffers for size and for stress, was "
             f"{Cp['req']:.1f} per cent. <bookmark mark='c'/> It held {Cp['cet1']:.1f}: {Cp['capital']:.0f} billion dollars of "
             f"common equity against {Cp['rwa'] / 1e3:.2f} trillion of risk-weighted assets, about {Cp['excess']:.0f} billion more "
             "than the rule demanded: money it could have paid to its owners, and kept instead.",
             base=[rows.axis, hd, src], steps=list(rows))

    def svb(self):
        Cp = R["capital"]
        Ra = R["rates"]
        c = stat_cards([(f"{Cp['svb']:.0f}%", "Silicon Valley Bank's CET1 ratio, end of 2022: above its peers", EQUITY),
                        (bn(Ra["htm_loss"], 1), "its loss on bonds held to maturity: not counted", LOSS),
                        (bn(Cp["aoci"], 1), "its loss on its other bonds: left out, as its size allowed", LOSS)], y=0.4, size=38, span=12.5)
        note = tx(f"against {bn(Ra['equity'], 1)} of owners' equity", 18, EQUITY, bold=True).to_edge(DOWN, buff=1.0)
        src = source("Federal Reserve review of the supervision of Silicon Valley Bank, 28 April 2023; SVB Financial Group, Form 10-K for 2022", size=12)
        beat(self,
             f"<bookmark mark='a'/> By this measure Silicon Valley Bank looked strong: {Cp['svb']:.0f} per cent at the end of "
             "2022, above its peers. <bookmark mark='b'/> But its bonds carried little or no risk weight, and the loss on the "
             f"bonds it meant to hold, {Ra['htm_loss']:.1f} billion dollars, did not count against its capital at all. "
             f"<bookmark mark='c'/> Even the smaller loss on its other bonds, {Cp['aoci']:.1f} billion, it was allowed to leave "
             f"out, as a bank of its size. Against {Ra['equity']:.1f} billion of owners' money. In this series' reading, the "
             "cushion measured the risk that borrowers would not pay; what broke the bank was the risk in rates, and a run.",
             base=[src], steps=[c[0], c[1], VGroup(c[2], note)])

    def tradeoff(self):
        Ro = R["roe"]
        roa = Ro["roa"]
        ratios = [6, 8, 10, 12, 14, 16]
        items = [(f"equity {k}% of assets", 100 * (roa / 100) / (k / 100), EQUITY if k == round(100 / Ro["leverage"]) else STOCK,
                  f"{100 * (roa / 100) / (k / 100):.0f}%") for k in ratios]
        bars = vbars(items, base_y=-2.0, height=3.4, width=1.1, gap=0.55, size=14, max_value=25)
        bars.move_to([0, -0.4, 0])
        hd = tx(f"Return on equity at today's {roa:.2f}% return on assets, by how much equity a bank holds", 21, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("this series' calculation: return on equity = return on assets / equity share", size=12)
        beat(self,
             "<bookmark mark='a'/> This is why bankers argue with regulators. With the same profit on its assets, a bank "
             "funded with less equity earns more on each dollar of it: more than twenty per cent at six per cent equity, under "
             "ten at sixteen. More cushion makes a bank safer and its owners' return lower. In this series' reading, every "
             "capital rule is an argument about where to stand on this chart.",
             base=[hd, tag], steps=[bars])

    def lesson(self):
        lines = [("the rules weigh each asset by its risk", LOAN),
                 ("and set a minimum cushion of common equity against them", EQUITY),
                 ("the large banks hold far more than the minimum", STOCK),
                 ("but a ratio can look strong while rate losses go uncounted", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> the rules weigh each asset by its risk, <bookmark mark='b'/> and set a minimum cushion of "
             "common equity against them. <bookmark mark='c'/> The largest banks hold well above the minimum. "
             "<bookmark mark='d'/> But a ratio can look strong while losses from rates go uncounted.",
             base=[head("Capital"), tag], steps=list(g))
