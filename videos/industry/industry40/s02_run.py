from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: launch a console", "What should a new console cost, and how big a cut of every game should it take?",
             "Chapter one. Run it. You are launching a games console against a rival that launches the same week. You set two "
             "numbers: the price of the box, and the share you take of every game sold for it.", lit=("unit", "dollar"))
        self.board()
        self.sides()
        self.prices()
        self.tip()
        self.split()
        self.path()
        self.spending()
        self.fees()
        self.lesson()

    def board(self):
        Gn = R["run"]["gen"]
        a = VGroup(draw.console_box(1.6, accent=SW), tx("yours", 18, SW, bold=True)).arrange(DOWN, buff=0.2).move_to([-3.6, -0.2, 0])
        b = VGroup(draw.console_box(1.6, color="#2E3645", accent=RIVAL), tx("the rival", 18, RIVAL, bold=True)).arrange(DOWN, buff=0.2).move_to([3.6, -0.2, 0])
        c = VGroup(tx(f"${Gn['cost']:.0f} to make at launch, falling {100 * Gn['cost_fall']:.0f}% a year", 17, HW, bold=True),
                   tx(f"the rival: ${Gn['rival_price']:.0f}, taking {100 * Gn['rival_fee']:.0f}% of every game", 17, RIVAL, bold=True),
                   tx(f"{Gn['households'] / 1e6:.0f} million households, {Gn['years']} years", 17, PLAYER, bold=True)
                   ).arrange(DOWN, buff=0.3).move_to([0, 2.4, 0])
        tag = estimate_tag("the Works: a console generation; every input is this series' assumption (explainer/industry/works/console.py)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Your console costs {Gn['cost']:.0f} dollars to build at launch, less each year as parts get "
             f"cheaper. <bookmark mark='b'/> Your rival will sell at {Gn['rival_price']:.0f} dollars and take "
             f"{100 * Gn['rival_fee']:.0f} per cent of every game. <bookmark mark='c'/> There are {Gn['households'] / 1e6:.0f} "
             f"million households who might buy one over a {Gn['years']}-year generation.",
             base=[tag], steps=[VGroup(a, c[0]), VGroup(b, c[1]), c[2]])

    def sides(self):
        pl = VGroup(draw.crowd(6, 0.6, PLAYER, cols=3), tx("players buy the console with the most games for the price", 15, PLAYER, bold=True)).arrange(DOWN, buff=0.25).move_to([-3.6, 0.0, 0])
        dv = VGroup(draw.crowd(6, 0.6, DEV, cols=3), tx("developers make games for the console with the most players", 15, DEV, bold=True)).arrange(DOWN, buff=0.25).move_to([3.6, 0.0, 0])
        a1 = CurvedArrow(pl.get_top() + UP * 0.1, dv.get_top() + UP * 0.1, angle=-PI / 3, color=GREY_B)
        a2 = CurvedArrow(dv.get_bottom() + DOWN * 0.1, pl.get_bottom() + DOWN * 0.1, angle=-PI / 3, color=GREY_B)
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "Two groups have to choose you. <bookmark mark='a'/> Players buy the console with the most games for the money. "
             "<bookmark mark='b'/> Developers make games for the console with the most players, after your cut. "
             "<bookmark mark='c'/> Each side brings the other: a lead on one side becomes a lead on both.",
             base=[tag], steps=[pl, dv, VGroup(a1, a2)])

    def prices(self):
        S = R["run"]["sweep"]
        b = R["run"]["best"]
        ch = line_chart({"profit over the generation, $bn": ({p: v["profit"] / 1e9 for p, v in S.items()}, PROFIT)}, x=(299, 699), y=(0, 10),
                        xticks=[299, 399, 499, 599, 699], yticks=[0, 2, 4, 6, 8, 10], xfmt=lambda v: f"${int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="your console's price at launch, taking 30% of games", width=8.4, height=4.2, center=(-1.0, -0.45))
        mk = marker(ch.ax, b, S[b]["profit"] / 1e9, f"best: ${b}, {bn(S[b]['profit'] / 1e9, 1)}", PROFIT, side=UP)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Take the usual thirty per cent and try every price. <bookmark mark='a'/> Price it at 299 dollars and you sell "
             f"to most of the market but lose so much on each box that you make only {S[299]['profit'] / 1e9:.1f} billion over the "
             f"generation. Price it at 699 and you make money on every box but sell few: {S[699]['profit'] / 1e9:.1f} billion. "
             f"<bookmark mark='b'/> The best price is {b} dollars, below what the box costs to make at launch: "
             f"{S[b]['profit'] / 1e9:.1f} billion.",
             base=[ch.frame, tag], steps=[VGroup(*ch.lines.values(), *ch.labels.values()), mk])

    def tip(self):
        U = R["run"]
        rows = [["your price", "your share of owners", "your games", "the rival's games", "your profit"]]
        for lab, v in (("$50 below the rival", U["under"]), ("the same as the rival", U["even"]), ("$50 above", U["over"])):
            rows.append([lab, f"{100 * v['final_share']:.0f}%", f"{v['final_titles']:.0f}", f"{v['rival_titles']:.0f}", bn(v["profit"] / 1e9, 1)])
        cols = [None, [PROFIT] * 5, [GREY_A] * 5, [LOSS] * 5]
        t = table(rows, col_x=[-6.2, -3.0, -0.6, 1.6, 4.2], top=1.4, row_h=0.85, size=17, colors=cols)
        hd = tx("Fifty dollars decides the generation", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        U_, E, O = U["under"], U["even"], U["over"]
        beat(self,
             "Look at what fifty dollars does. <bookmark mark='a'/> Fifty dollars below the rival, you end the generation with "
             f"{100 * U_['final_share']:.0f} per cent of owners and {U_['final_titles'] / U_['rival_titles']:.0f} times as many games. "
             f"<bookmark mark='b'/> At the same price, you split the market evenly. <bookmark mark='c'/> Fifty dollars above, you "
             f"end with {100 * O['final_share']:.0f} per cent, and the developers have gone to the rival. The market tips: a small "
             "lead in players becomes a large lead in games, which becomes a larger lead in players.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3]])

    def split(self):
        S = R["run"]["sweep"]
        b = R["run"]["best"]
        v = S[b]
        items = [("the boxes: sold near cost, at a loss at first", v["hw_total"] / 1e9, HW, bn(v["hw_total"] / 1e9, 1)),
                 ("the games: 30% of every one sold", v["sw_total"] / 1e9, SW, bn(v["sw_total"] / 1e9, 1))]
        rows = hbars(items, max_value=8, x0=1.6, top=0.9, row=1.2, length=4.4, size=16, bar_h=0.6)
        hd = tx(f"Where the best console's {bn(v['profit'] / 1e9, 1)} comes from", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx(f"first year on the boxes: {bn(v['hw'][0] / 1e9, 2)}", 18, LOSS, bold=True).to_edge(DOWN, buff=0.9)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"Where does the money come from? <bookmark mark='a'/> The boxes earn {v['hw_total'] / 1e9:.1f} billion over seven "
             f"years, only because they get cheaper to make. <bookmark mark='b'/> The games earn {v['sw_total'] / 1e9:.1f} billion. "
             f"<bookmark mark='c'/> In the first year you lose {abs(v['hw'][0]) / 1e9:.2f} billion dollars on the boxes. The "
             "console is the razor; the games are the blades.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[1], note])

    def path(self):
        U = R["run"]
        v = U["sweep"][U["best"]]
        ys = list(range(1, len(v["hw"]) + 1))
        ch = line_chart({"profit on boxes": ({y: x / 1e9 for y, x in zip(ys, v["hw"])}, HW), "profit on games": ({y: x / 1e9 for y, x in zip(ys, v["sw"])}, SW)},
                        x=(1, 7), y=(-0.6, 1.4), xticks=ys, yticks=[-0.5, 0, 0.5, 1.0], xfmt=lambda x: f"year {int(x)}", yfmt=lambda x: f"{'-' if x < 0 else ''}${abs(x):.1f}bn",
                        ylabel=f"the best console (${U['best']}), year by year", width=8.4, height=4.2, center=(-1.0, -0.45))
        zero = DashedLine(ch.ax.c2p(1, 0), ch.ax.c2p(7, 0), color=GREY_B, stroke_width=1.5)
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Year by year the shape is always the same. <bookmark mark='a'/> The boxes lose money at launch and turn a small "
             f"profit as they get cheaper to make: {v['hw'][0] / 1e9:.2f} billion dollars in the first year, "
             f"{v['hw'][-1] / 1e9:.2f} in the last. <bookmark mark='b'/> The games' fee grows every year with the number of owners "
             f"and the size of the library, to {v['sw'][-1] / 1e9:.2f} billion in the seventh year. A console maker is patient "
             "money: it buys an audience at launch and rents it out to developers for the rest of the generation.",
             base=[ch.frame, zero, tag], steps=[VGroup(L["profit on boxes"], Lb["profit on boxes"]), VGroup(L["profit on games"], Lb["profit on games"])])

    def spending(self):
        B = R["run"]["by_spend"]
        ks = sorted(B)
        rows = [["what an owner spends on games a year", "best console price", "first-year loss on boxes", "owners' share, year 7"]]
        rows += [[f"${k:,.0f}", f"${B[k]['best']}", f"${-B[k]['hw0'] / 1e9:.2f}bn", f"{100 * B[k]['share']:.0f}%"] for k in ks]
        cols = [None] + [[GREY_A, HW, LOSS, STOCK]] * 3
        t = table(rows, col_x=[-6.2, -1.6, 1.2, 4.2], top=1.4, row_h=0.85, size=17, colors=cols)
        hd = tx("The richer the games, the cheaper the box", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works; the low and high spending are the Register's range for this assumption", size=12)
        beat(self,
             "How low should the box go? It depends on what owners spend on games. <bookmark mark='a'/> If an owner spends "
             f"{ks[0]:.0f} dollars a year, the best price is {B[ks[0]]['best']} dollars. <bookmark mark='b'/> At {ks[1]:.0f} "
             f"dollars, {B[ks[1]]['best']}. <bookmark mark='c'/> At {ks[2]:.0f} dollars, {B[ks[2]]['best']}, and the platform "
             f"loses {-B[ks[2]]['hw0'] / 1e9:.1f} billion dollars on boxes in the first year to win "
             f"{100 * B[ks[2]]['share']:.0f} per cent of owners. The more each player is worth inside the store, the more a "
             "platform will pay to sign them up, which is why the console makers sell boxes at a loss and phone makers, whose "
             "phones are bought for other reasons, do not.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3]])

    def fees(self):
        Fz = R["run"]["fees"]
        b = R["run"]["best"]
        items = [(f"you take {100 * f_:.0f}%", v["profit"] / 1e9, PROFIT if v["final_titles"] > v["rival_titles"] else LOSS,
                  f"{bn(v['profit'] / 1e9, 1)}; your games {v['final_titles']:.0f}, rival's {v['rival_titles']:.0f}") for f_, v in Fz.items()]
        rows = hbars(items, max_value=11, x0=-0.6, top=2.2, row=0.62, length=3.6, size=14, bar_h=0.38)
        hd = tx(f"Your profit by the share you take, at ${b}", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works", size=12)
        J = R["run"]["joint"]
        jt = tx(f"both at once: ${J['price']} and {100 * J['fee']:.0f}% earns {bn(J['profit'] / 1e9, 1)}, with {100 * J['share']:.0f}% of owners",
                17, STOCK, bold=True).to_edge(DOWN, buff=0.75)
        beat(self,
             "Now the other number. <bookmark mark='a'/> Take nothing from the games and you make "
             f"{Fz[0.0]['profit'] / 1e9:.1f} billion. <bookmark mark='b'/> Thirty per cent, like the rival: "
             f"{Fz[0.3]['profit'] / 1e9:.1f} billion. <bookmark mark='c'/> With your larger audience you can take a bit more: at forty "
             f"per cent, {Fz[0.4]['profit'] / 1e9:.1f} billion. <bookmark mark='d'/> Beyond that, developers start to leave for the "
             f"rival; at seventy per cent it has {Fz[0.7]['rival_titles'] / Fz[0.7]['final_titles']:.0f} times your games. At this "
             "price, the fee is limited by what developers can get elsewhere. <bookmark mark='e'/> Move both numbers at once and the "
             f"Works goes further: a box at {J['price']} dollars and a fee of {100 * J['fee']:.0f} per cent earns "
             f"{J['profit'] / 1e9:.1f} billion, because cheap boxes bring the players, and developers follow the players whatever "
             "the fee. Real console makers have stayed near thirty per cent. In this series' reading, that is because the biggest "
             "games are sold on every console and on personal computers too, so developers have other doors, which this model "
             "leaves out.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[3], rows[4], VGroup(rows[1], rows[2], *rows[5:]), jt])

    def lesson(self):
        lines = [("a console is sold near or below cost; the games pay", SW),
                 ("players and developers follow each other: the market tips", PLAYER),
                 ("a small price advantage at launch decides the generation", STOCK),
                 ("the fee is limited by what developers can earn elsewhere", DEV)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "So: <bookmark mark='a'/> a console is sold near or below cost, and the games pay. <bookmark mark='b'/> Players "
             "and developers follow each other, so the market tips. <bookmark mark='c'/> A small price advantage at launch can "
             "decide a generation. <bookmark mark='d'/> And the fee is limited by what developers can earn elsewhere.",
             base=[head("Run it: what the console taught")], steps=list(g))
