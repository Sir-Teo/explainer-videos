from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403

PICK = (0.05, 0.15, 0.30)
PICK_COL = {0.05: EQUITY, 0.15: STOCK, 0.30: LOSS}


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: grow through a boom", "Demand for loans is booming: how fast should your bank grow?",
             "Chapter one. Run it. You run a bank, and the economy is booming. Everyone wants to borrow. How fast do you grow?",
             lit=("unit", "dollar"))
        self.board()
        self.choose()
        self.vintage()
        self.seasoning()
        self.roe()
        self.capital()
        self.profit()
        self.lesson()

    def board(self):
        Bk = R["run"]["bank"]
        bs = draw.balance_sheet([("loans", Bk["loans0"], LOAN), ("bonds", Bk["securities"], BOND), ("cash", Bk["cash"], CASH)],
                                [("deposits", 100 - Bk["equity0"], DEP), ("equity", Bk["equity0"], EQUITY)], w=5.0, h=4.0).move_to([-3.4, -0.2, 0])
        heads = VGroup(tx("what it owns", 16, GREY_A).next_to(bs[0][0], UP, buff=0.15), tx("who paid for it", 16, GREY_A).next_to(bs[0][1], UP, buff=0.15))
        lines = VGroup(tx(f"loans earn {100 * Bk['loan_yield']:.0f}%; deposits cost {100 * Bk['beta'] * Bk['policy']:.1f}%", 18, LOAN, bold=True),
                       tx(f"staff, branches and systems cost {100 * Bk['cost']:.1f}% of assets", 18, COST, bold=True),
                       tx(f"a normal year's loans lose {100 * R['run']['vintage'][0.0]:.1f}% over their life", 18, LOSS, bold=True),
                       tx(f"a boom for {Bk['boom']} years; a recession in year {Bk['recession'] + 1}", 18, STOCK, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([2.8, 0.1, 0])
        tag = estimate_tag("the Works: every number is this series' assumption (explainer/industry/works/bank.py)", size=12)
        beat(self,
             "Your bank lives in the Works: model companies built in code for these films, whose numbers come from how each "
             "business runs. <bookmark mark='a'/> It owns loans, bonds and a little cash, a hundred units in all, paid for by "
             f"{100 - Bk['equity0']:.0f} units of other people's deposits and {Bk['equity0']:.0f} of its owners' money. "
             f"<bookmark mark='b'/> Its loans earn {100 * Bk['loan_yield']:.0f} per cent; its deposits cost it about "
             f"{100 * Bk['beta'] * Bk['policy']:.1f}. <bookmark mark='c'/> Running it costs {100 * Bk['cost']:.1f} per cent of its "
             f"assets a year. <bookmark mark='d'/> In a normal year, about {100 * R['run']['vintage'][0.0]:.1f} per cent of the "
             f"loans it makes will never be repaid. <bookmark mark='e'/> And the economy will boom for {Bk['boom']} years, then "
             "fall into recession.",
             base=[bs, heads, tag], steps=list(lines))

    def choose(self):
        opts = stat_cards([("5%", "a year: only your usual borrowers", EQUITY), ("10%", "a year: a little faster than normal", STOCK),
                           ("15%", "a year: win customers from rivals", STOCK), ("30%", "a year: lend to almost everyone who asks", LOSS)],
                          y=0.5, size=44, span=12.4)
        bk = draw.bank_building(1.9, sign="BANK").move_to([0, -2.3, 0])
        hd = tx("Your decision: how fast do your loans grow while the boom lasts?", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Before the boom starts you set one number: how fast your loans grow each year. <bookmark mark='a'/> Five per cent "
             "keeps you with the borrowers you know. <bookmark mark='b'/> Ten is a little faster than normal. "
             "<bookmark mark='c'/> Fifteen means winning customers from your rivals. <bookmark mark='d'/> Thirty means lending "
             "to almost everyone who asks, and in a boom every new loan pays interest from the first month. Your owners want "
             "profit; your regulator wants you standing in ten years. Pause the film, choose your number, and then watch what "
             "each one does.",
             base=[hd, bk, tag], steps=list(opts))

    def vintage(self):
        V = R["run"]["vintage"]
        items = [(f"growing {100 * g:.0f}% a year", 100 * V[g], LOSS if g > 0.1 else STOCK, f"{100 * V[g]:.1f}% of the loans lost") for g in (0.0, 0.05, 0.10, 0.20, 0.30)]
        rows = hbars(items, max_value=15, x0=0.4, top=1.6, row=0.85, length=5.0, size=16, bar_h=0.5)
        hd = tx("Lifetime losses on a year's new loans, by how fast the bank grows", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "The catch is who you lend to. <bookmark mark='a'/> Growing at a normal pace, you lend to your usual borrowers. "
             "<bookmark mark='b'/> To grow faster you must find new ones, <bookmark mark='c'/> and each extra point of growth "
             "reaches further down the line of applicants. <bookmark mark='d'/> At twenty per cent a year, a year's loans lose "
             f"{100 * V[0.20]:.0f} per cent over their life; <bookmark mark='e'/> at thirty, {100 * V[0.30]:.0f}.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def seasoning(self):
        S = R["run"]["seasoning"]
        items = [(f"year {k + 1}", 100 * v, LOSS, f"{100 * v:.0f}%") for k, v in enumerate(S)]
        bars = vbars(items, base_y=-2.0, height=3.4, width=1.0, gap=0.55, size=16, max_value=35)
        bars.move_to([0, -0.4, 0])
        hd = tx("When a year's lifetime losses arrive, by year after the loans are made", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> And the losses do not arrive at once. In the first year almost nobody defaults: borrowers "
             "have just been given the money. The losses build in the second and third years and peak in the fourth. "
             "A bank that lends badly looks wonderful for a while.",
             base=[hd, tag], steps=[bars])

    def roe(self):
        U = R["run"]
        ys = list(range(1, U["bank"]["years"] + 1))
        def upto(g, key):
            f = U["runs"][g]["failed_at"]
            return {y: 100 * v for y, v in zip(ys, U["runs"][g][key]) if f is None or y <= f + 1}
        ser = {f"grow {100 * g:.0f}% in the boom": (upto(g, "roe"), PICK_COL[g]) for g in PICK}
        ch = line_chart(ser, x=(1, 10), y=(-65, 55), xticks=ys, yticks=[-60, -30, 0, 15, 30, 50], xfmt=lambda v: f"year {int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="return on equity each year", width=8.6, height=4.3, center=(-1.2, -0.45))
        zero = DashedLine(ch.ax.c2p(1, 0), ch.ax.c2p(10, 0), color=GREY_B, stroke_width=1.5)
        shade = Rectangle(width=ch.ax.c2p(6, 0)[0] - ch.ax.c2p(4.5, 0)[0], height=4.3, stroke_width=0, fill_color=LOSS, fill_opacity=0.08
                          ).move_to([(ch.ax.c2p(6, 0)[0] + ch.ax.c2p(4.5, 0)[0]) / 2, -0.45, 0])
        tag = estimate_tag("the Works; the shaded years are the recession", size=12)
        L, Lb = ch.lines, ch.labels
        r = {g: U["runs"][g] for g in PICK}
        beat(self,
             "Now run three banks through the same ten years. <bookmark mark='a'/> The cautious one grows five per cent a year "
             f"in the boom and earns about {100 * r[0.05]['boom_roe']:.0f} per cent on its owners' money. <bookmark mark='b'/> The "
             f"bold one grows fifteen per cent and earns {100 * r[0.15]['boom_roe']:.0f}. <bookmark mark='c'/> The reckless one "
             f"grows thirty per cent and earns {100 * r[0.30]['boom_roe']:.0f}, the best of the three for three years. Then the "
             f"recession arrives with the loans made in the boom: the reckless bank loses {-100 * min(r[0.30]['roe']):.0f} per "
             "cent of its equity in a single year, and its line stops there.",
             base=[ch.frame, zero, shade, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def capital(self):
        U = R["run"]
        ys = list(range(1, U["bank"]["years"] + 1))
        def upto(g, key):
            f = U["runs"][g]["failed_at"]
            return {y: 100 * v for y, v in zip(ys, U["runs"][g][key]) if f is None or y <= f + 1}
        ser = {f"grow {100 * g:.0f}%": (upto(g, "capital"), PICK_COL[g]) for g in PICK}
        ch = line_chart(ser, x=(1, 10), y=(0, 20), xticks=ys, yticks=[0, 4.5, 10, 15, 20], xfmt=lambda v: f"year {int(v)}",
                        yfmt=lambda v: f"{v:g}%", ylabel="equity as a share of risk-weighted assets", width=8.6, height=4.3, center=(-1.2, -0.45))
        mn = DashedLine(ch.ax.c2p(1, 4.5), ch.ax.c2p(10, 4.5), color=LOSS, stroke_width=2)
        mnl = tx("the 4.5% minimum", 14, LOSS, bold=True).next_to(ch.ax.c2p(1.2, 4.5), UP, buff=0.05, aligned_edge=LEFT)
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        f30 = U["runs"][0.30]["failed_at"]
        shut = marker(ch.ax, f30 + 1, 100 * U["runs"][0.30]["capital"][f30], "closed", LOSS, side=DOWN)
        beat(self,
             "<bookmark mark='a'/> Look at the cushion of owners' money behind each bank's loans. Growing fast spends it: every "
             "new loan needs equity behind it. <bookmark mark='b'/> When the losses come, the cautious and bold banks bend. "
             f"<bookmark mark='c'/> The reckless bank's cushion falls below the legal minimum in year {f30 + 1}. In real life, "
             "that is the year the regulators arrive.",
             base=[ch.frame, mn, mnl, tag], steps=[VGroup(L["grow 5%"], Lb["grow 5%"]), VGroup(L["grow 15%"], Lb["grow 15%"]),
                                                    VGroup(L["grow 30%"], Lb["grow 30%"], shut)])

    def profit(self):
        U = R["run"]
        items = [(f"{100 * g:.0f}%", r["cum_profit"], LOSS if r["failed_at"] is not None else (EQUITY if g == U["best"] else STOCK),
                  f"{r['cum_profit']:.1f}") for g, r in U["runs"].items()]
        base_y, hgt, mx = -1.6, 3.4, 21
        bars = vbars([(a, max(v, 0.0), c, t) for a, v, c, t in items], base_y=base_y, height=hgt, width=0.9, gap=0.45, size=16, max_value=mx)
        for b, (_, v, c, t) in zip(bars, items):
            if v < 0:  # a loss: the bar hangs below the line, its year label below it
                h = hgt * -v / mx
                b[0].become(Rectangle(width=0.9, height=h, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([b[0].get_x(), base_y - h / 2, 0]))
                b[1].next_to([b[0].get_x(), base_y, 0], UP, buff=0.08)
                b[2].next_to(b[0], DOWN, buff=0.12)
        base = Line([bars.get_left()[0] - 0.2, base_y, 0], [bars.get_right()[0] + 0.2, base_y, 0], color=GREY_B, stroke_width=1.5)
        hd = tx("Ten years' profit to the owners, by loan growth in the boom (units of the bank's 100)", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works; red: the bank breaches the minimum and is closed, so its owners collect nothing after that", size=12)
        beat(self,
             f"<bookmark mark='a'/> Add up ten years. The most profitable plan is to grow about {100 * U['best']:.0f} per cent a "
             "year: faster than normal, but not much. Beyond that, every extra point of growth in the boom costs more in the "
             "recession than it earned before. And the fastest bank is closed before it can collect anything more: over the "
             "ten years its owners end up behind.",
             base=[hd, tag, base], steps=[bars])

    def lesson(self):
        lines = [("a bank sells loans whose cost is known only years later", LOSS),
                 ("growth flatters profits until the loans season", STOCK),
                 ("equity is the cushion, and growth spends it", EQUITY),
                 ("the best banks hold back when everyone is lending", DEP)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "If you chose thirty, the boom made you look like a genius for three years and then closed your bank. What it "
             "teaches: <bookmark mark='a'/> a bank sells something whose cost it learns only years later, the losses on its "
             "loans. <bookmark mark='b'/> Growth flatters its profits until those loans season, as bankers say: until they are "
             "old enough to go bad. <bookmark mark='c'/> Equity is the cushion, and growth spends it. <bookmark mark='d'/> So "
             "the banks that last are the ones that hold back when everyone else is lending.",
             base=[head("Run it: what the boom taught")], steps=list(g))
