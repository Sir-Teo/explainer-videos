from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: how much debt?", "You are buying a company: how much of the price do you borrow?",
             "Chapter one. Run it. You are buying a company. The more of the price you borrow, the less of your own money you "
             "need, and the more you make if all goes well. How much do you borrow?", lit=("unit", "make", "change"))
        self.board()
        self.stacks()
        self.calm()
        self.storm()
        self.coverage()
        self.results()
        self.sweep()
        self.lesson()

    def board(self):
        Dl = R["run"]["deal"]
        lines = VGroup(tx(f"the company earns EBITDA of ${Dl['ebitda0']:.0f}m a year, growing 7%", 18, EQUITY, bold=True),
                       tx(f"the price: {Dl['entry']:.0f} times EBITDA, ${Dl['ebitda0'] * Dl['entry']:,.0f}m, plus 2% in fees", 18, STOCK, bold=True),
                       tx(f"{100 * Dl['conversion']:.0f}% of EBITDA becomes cash to pay interest and repay debt", 18, LP, bold=True),
                       tx(f"interest: {100 * Dl['base_rate']:.0f}%, one point more for each turn of debt above three", 18, DEBT, bold=True),
                       tx(f"the lenders' covenant: EBITDA at least {Dl['covenant']:.1f} times the interest", 18, OUT, bold=True),
                       tx(f"in {Dl['years']} years you sell at the same multiple", 18, GREY_A, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).move_to([1.4, 0.0, 0])
        for l_ in lines:
            if l_.width > 9.2:
                l_.scale_to_fit_width(9.2)
        fac = draw.factory(2.2).move_to([-4.8, 0.3, 0])
        tag = estimate_tag("the Works: every number is this series' assumption (explainer/industry/works/buyout.py)", size=12)
        beat(self,
             "Here is the company. <bookmark mark='a'/> It earns a hundred million dollars a year of EBITDA, earnings before "
             "interest, tax, depreciation and amortization, the industry's measure of cash profit, and it grows seven per cent "
             "a year. <bookmark mark='b'/> You pay ten times that: a billion dollars, plus two per cent in fees to bankers and "
             "lawyers. <bookmark mark='c'/> Sixty per cent of EBITDA becomes cash you can use to pay interest and repay debt. "
             "<bookmark mark='d'/> Lenders charge six per cent on a modest loan, and more as the loan grows. "
             "<bookmark mark='e'/> They insist that EBITDA stay at least one and a half times the interest; if it falls below, "
             "they can take the company. <bookmark mark='f'/> In five years you sell.",
             base=[fac, tag], steps=list(lines))

    def stacks(self):
        U = R["run"]
        g = VGroup()
        for i, lv in enumerate(U["levs"]):
            c = U["runs"][lv]["calm"]
            x = -4.8 + 3.2 * i
            sc = 3.6 / 1020
            d_ = Rectangle(width=1.4, height=max(c["debt0"] * sc, 0.02), stroke_width=0, fill_color=DEBT, fill_opacity=0.85).move_to([x, -2.0 + c["debt0"] * sc / 2, 0])
            e_ = Rectangle(width=1.4, height=c["equity"] * sc, stroke_width=0, fill_color=EQUITY, fill_opacity=0.85).move_to([x, -2.0 + c["debt0"] * sc + c["equity"] * sc / 2, 0])
            t1 = tx(f"debt {mn(c['debt0'])}", 14, "#0E1117", bold=True).move_to(d_) if c["debt0"] > 150 else tx("", 10, DEBT)
            t2 = tx(f"yours {mn(c['equity'])}", 14, "#0E1117", bold=True).move_to(e_)
            hd_ = tx(f"{lv:.0f} turns of debt", 17, LEV_COL[lv], bold=True).next_to([x, 1.75, 0], UP, buff=0.05)
            rt = tx(f"interest {100 * c['rate']:.0f}%", 14, GREY_A).next_to([x, -2.0, 0], DOWN, buff=0.15)
            g.add(VGroup(d_, e_, t1, t2, hd_, rt))
        hd = tx("The same $1,020m, paid four ways", 22, WHITE, bold=True).to_edge(UP, buff=0.4)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Four ways to pay. <bookmark mark='a'/> Borrow two times EBITDA, two hundred million, and put in 820 million of "
             "your own. <bookmark mark='b'/> Borrow four times, and put in 620. <bookmark mark='c'/> Six times, and put in 420, "
             "at nine per cent interest. <bookmark mark='d'/> Seven times, the boldest choice, and put in just 320, at ten "
             "per cent.",
             base=[hd, tag], steps=list(g))

    def calm(self):
        U = R["run"]
        items = [(f"{lv:.0f}x debt", U["runs"][lv]["calm"]["moic"], LEV_COL[lv],
                  f"{U['runs'][lv]['calm']['moic']:.2f}x, {100 * U['runs'][lv]['calm']['irr']:.1f}% a year") for lv in U["levs"]]
        rows = hbars(items, max_value=3.0, x0=-1.6, top=1.4, row=0.9, length=5.8, size=18, bar_h=0.5)
        hd = tx("Five calm years: what your money becomes", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("EBITDA grows from 100 to 140; the company is sold for $1.4bn", 17, GREY_A).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works", size=12)
        r_ = U["runs"]
        beat(self,
             "Now five calm years. EBITDA grows to 140 million and you sell for 1.4 billion. <bookmark mark='a'/> With two turns "
             f"of debt your money multiplies {r_[2.0]['calm']['moic']:.2f} times: {100 * r_[2.0]['calm']['irr']:.1f} per cent a "
             f"year. <bookmark mark='b'/> With four, {r_[4.0]['calm']['moic']:.2f} times. <bookmark mark='c'/> With six, "
             f"{r_[6.0]['calm']['moic']:.2f}. <bookmark mark='d'/> With seven, {r_[7.0]['calm']['moic']:.2f} times, "
             f"{100 * r_[7.0]['calm']['irr']:.1f} per cent a year. The same company, the same sale: the less of your own money "
             "you used, the more it multiplied.",
             base=[rows.axis, hd, note, tag], steps=list(rows))

    def storm(self):
        U = R["run"]
        p = U["runs"][2.0]
        e_calm = {t: v for t, v in enumerate(p["calm"]["path"]["ebitda"])}
        e_storm = {t: v for t, v in enumerate(p["storm"]["path"]["ebitda"])}
        ch = line_chart({"calm": (e_calm, EQUITY), "a recession in year 3": (e_storm, DEBT)}, x=(0, 5), y=(60, 150), xticks=list(range(6)),
                        yticks=[60, 80, 100, 120, 140], xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"${v:.0f}m", ylabel="EBITDA",
                        width=8.4, height=4.2, center=(-1.2, -0.45))
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works: EBITDA falls 25% in year three, then recovers 20% and 10%; the sale is at 9x", size=12)
        beat(self,
             "<bookmark mark='a'/> But markets are not always calm. <bookmark mark='b'/> Run it again with a recession in year "
             "three: EBITDA falls a quarter, then recovers over two years, and at the end buyers pay only nine times instead of "
             "ten.",
             base=[ch.frame, tag], steps=[VGroup(L["calm"], Lb["calm"]), VGroup(L["a recession in year 3"], Lb["a recession in year 3"])])

    def coverage(self):
        U = R["run"]
        ser = {}
        for lv in U["levs"]:
            cov = U["runs"][lv]["storm"]["path"]["coverage"]
            ser[f"{lv:.0f}x"] = ({t + 1: min(v, 9) for t, v in enumerate(cov)}, LEV_COL[lv])
        ch = line_chart(ser, x=(1, 5), y=(0, 9), xticks=[1, 2, 3, 4, 5], yticks=[0, 1.5, 3, 6, 9], xfmt=lambda v: f"yr {int(v)}",
                        yfmt=lambda v: f"{v:.1f}x", ylabel="EBITDA over interest, through the recession", width=8.4, height=4.2,
                        center=(-1.2, -0.45), nudge={"6x": 0.1, "4x": 0.1})
        line = DashedLine(ch.ax.c2p(1, 1.5), ch.ax.c2p(5, 1.5), color=OUT, stroke_width=2)
        ll = tx("the covenant: 1.5x", 14, OUT, bold=True).next_to(ch.ax.c2p(1, 1.5), DOWN, buff=0.08, aligned_edge=LEFT)
        bust = marker(ch.ax, 3, U["runs"][7.0]["storm"]["path"]["coverage"][-1], "7x: breached", OUT, side=DOWN)
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Watch the lenders' test. The covenant line is at one and a half. <bookmark mark='b'/> With "
             "two or four turns of debt, the recession barely dents the cover. <bookmark mark='c'/> With six it falls to "
             f"{U['runs'][6.0]['storm']['path']['coverage'][2]:.2f} and holds. <bookmark mark='d'/> With seven it falls to "
             f"{U['runs'][7.0]['storm']['path']['coverage'][2]:.2f} in year three: the covenant is broken, and the lenders take "
             "the company.",
             base=[ch.frame, tag], steps=[VGroup(line, ll), VGroup(L["2x"], Lb["2x"], L["4x"], Lb["4x"]), VGroup(L["6x"], Lb["6x"]),
                                          VGroup(L["7x"], Lb["7x"], bust)])

    def results(self):
        U = R["run"]
        items = []
        for lv in U["levs"]:
            s = U["runs"][lv]["storm"]
            items.append((f"{lv:.0f}x debt", max(s["moic"], 0.02), LEV_COL[lv], "lost to the lenders" if s["default"] else f"{s['moic']:.2f}x"))
        rows = hbars(items, max_value=3.0, x0=-1.6, top=1.4, row=0.9, length=5.8, size=18, bar_h=0.5)
        hd = tx("Five years with a recession: what your money becomes", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        r_ = U["runs"]
        beat(self,
             f"<bookmark mark='a'/> With a recession, two turns of debt turn your money into {r_[2.0]['storm']['moic']:.2f} "
             f"times, <bookmark mark='b'/> four turns into {r_[4.0]['storm']['moic']:.2f}, <bookmark mark='c'/> six into "
             f"{r_[6.0]['storm']['moic']:.2f}. The advantage of borrowing has gone. <bookmark mark='d'/> And with seven, your "
             "320 million is gone too.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def sweep(self):
        U = R["run"]
        S = U["sweep"]
        ser = {"calm": ({k: v["calm"] for k, v in S.items()}, EQUITY), "with a recession": ({k: v["storm"] for k, v in S.items()}, DEBT),
               "expected, if a recession has a 30% chance": ({k: v["expected"] for k, v in S.items()}, STOCK)}
        ch = line_chart(ser, x=(0, 7), y=(0, 3), xticks=list(range(8)), yticks=[0, 1, 2, 3], xfmt=lambda v: f"{int(v)}x",
                        yfmt=lambda v: f"{v:.0f}x", ylabel="multiple of your money, by turns of debt", width=8.0, height=4.2,
                        center=(-1.6, -0.45), nudge={"with a recession": -0.15, "expected, if a recession has a 30% chance": 0.0})
        best = marker(ch.ax, U["best_exp"], S[U["best_exp"]]["expected"], f"best: {U['best_exp']:.0f}x", STOCK, side=UP)
        cliff = DashedLine(ch.ax.c2p(U["cliff"], 0), ch.ax.c2p(U["cliff"], 3), color=OUT, stroke_width=2)
        cl = tx(f"the cliff: {U['cliff']:.1f}x", 14, OUT, bold=True).next_to(ch.ax.c2p(U["cliff"], 3), DOWN, buff=0.1).shift(LEFT * 0.5)
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works", size=12)
        k3 = "expected, if a recession has a 30% chance"
        beat(self,
             "<bookmark mark='a'/> Sweep every amount of debt. In calm years, more debt is always better. <bookmark mark='b'/> "
             "With a recession, debt helps a little and then not at all, <bookmark mark='c'/> until the cliff at "
             f"{U['cliff']:.1f} turns, where the covenant breaks and the equity is lost. <bookmark mark='d'/> If you think a "
             f"recession has a thirty per cent chance, the best bet is {U['best_exp']:.0f} turns of debt: just short of the "
             "cliff. That is why buyers borrow so much, and why some of them fall off.",
             base=[ch.frame, tag], steps=[VGroup(L["calm"], Lb["calm"]), VGroup(L["with a recession"], Lb["with a recession"]),
                                          VGroup(cliff, cl), VGroup(L[k3], Lb[k3], best)])

    def lesson(self):
        lines = [("debt multiplies what the equity earns in good years", EQUITY),
                 ("the company, not the buyer, owes the debt and pays the interest", DEBT),
                 ("a recession takes the gain, and past a point the whole stake", OUT),
                 ("the best bet sits just short of the cliff", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "So: <bookmark mark='a'/> debt multiplies what the owners' money earns in good years. <bookmark mark='b'/> The "
             "company, not the buyer, owes the debt and pays the interest. <bookmark mark='c'/> A recession takes the gain, and "
             "past a point the whole stake. <bookmark mark='d'/> And the best bet, on paper, sits just short of the cliff.",
             base=[head("Run it: how much debt?"), tag], steps=list(g))
