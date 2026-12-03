from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: launch a console", "What should a new console cost, and how big a cut of every game should it take?",
             "Chapter one. Run it. You are launching a games console against a rival that launches the same week. You set two "
             "numbers: the price of the box, and the share you take of every game sold for it.", lit=("unit", "dollar"))
        self.board()
        self.sides()
        self.choose()
        self.tip()
        self.prices()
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
        tag = estimate_tag("the Works: a console generation; every input is an assumption (explainer/industry/works/console.py)", size=12)
        beat(self,
             "This chapter runs on the Works, the model companies built in code for this course, where every input is an "
             "assumption you can change and every result can be checked. "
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
        tag = estimate_tag("an illustration", size=12)
        beat(self,
             "Two groups have to choose you. Economists call this a two-sided market: a platform that sells to two kinds of "
             "customer, each of whom wants the platform because the other is there. <bookmark mark='a'/> Players buy the console with the most games for the money. "
             "<bookmark mark='b'/> Developers make games for the console with the most players, after your cut. "
             "<bookmark mark='c'/> Each side brings the other: a lead on one side becomes a lead on both.",
             base=[tag], steps=[pl, dv, VGroup(a1, a2)])

    def choose(self):
        Gn = R["run"]["gen"]
        rp = Gn["rival_price"]
        opts = [("A", f"${rp - 50:.0f}: fifty under", "lose more on every box, win the crowd", PLAYER),
                ("B", f"${rp:.0f}: match the rival", "split the market; nobody gets an edge", STOCK),
                ("C", f"${rp + 50:.0f}: fifty over", "a better margin on every box sold", HW)]
        cards = VGroup()
        for k, (L, t, sub, col) in enumerate(opts):
            box = RoundedRectangle(corner_radius=0.12, width=3.8, height=2.6, stroke_color=col, stroke_width=2.5,
                                   fill_color="#1F2633", fill_opacity=1)
            txt = VGroup(tx(L, 40, col, bold=True), tx(t, 18, WHITE, bold=True), tx(sub, 13, GREY_A)).arrange(DOWN, buff=0.18)
            if txt.width > 3.5:
                txt.scale_to_fit_width(3.5)
            cards.add(VGroup(box, txt.move_to(box)))
        cards.arrange(RIGHT, buff=0.35).move_to([0, 0.2, 0])
        ask = tx("Pause, and choose", 22, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        hd = tx(f"The rival launches at ${rp:.0f}, taking 30% of games: your price?", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Now decide, before you see what happens. Your fee is the usual thirty per cent, like the rival's. "
             f"<bookmark mark='a'/> You could undercut: {rp - 50:.0f} dollars, losing more on every box to win players. "
             f"<bookmark mark='b'/> You could match the rival at {rp:.0f}, and let the games decide. "
             f"<bookmark mark='c'/> Or you could charge {rp + 50:.0f}, betting that a better margin on each box beats a smaller "
             "crowd. <bookmark mark='d'/> Pause here, and pick one.",
             base=[hd, tag], steps=[cards[0], cards[1], cards[2], ask])

    def prices(self):
        S = R["run"]["sweep"]
        b = R["run"]["best"]
        ch = line_chart({"profit over the generation, $bn": ({p: v["profit"] / 1e9 for p, v in S.items()}, PROFIT)}, x=(299, 699), y=(0, 10),
                        xticks=[299, 399, 499, 599, 699], yticks=[0, 2, 4, 6, 8, 10], xfmt=lambda v: f"${int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="your console's price at launch, taking 30% of games", width=8.4, height=4.2, center=(-1.0, -0.45))
        mk = marker(ch.ax, b, S[b]["profit"] / 1e9, f"best: ${b}, {bn(S[b]['profit'] / 1e9, 1)}", PROFIT, side=UP)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Was fifty dollars under the best you could do? Try every price, in steps of twenty-five dollars. "
             "<bookmark mark='a'/> Price it at the bottom of the range and you sell to most of the market but lose so much on "
             "each box that the generation barely pays. Price it at the top and you make money on every box but sell few. "
             f"<bookmark mark='b'/> The best price is {b} dollars, the same as option A, and below what the box costs to make "
             f"at launch: {S[b]['profit'] / 1e9:.1f} billion over the generation.",
             base=[ch.frame, tag], steps=[VGroup(*ch.lines.values(), *ch.labels.values()), mk])

    def tip(self):
        U = R["run"]
        rows = [["your price", "your share of owners", "your games", "the rival's games", "your profit"]]
        for lab, v in (("A: $50 below the rival", U["under"]), ("B: the same as the rival", U["even"]), ("C: $50 above", U["over"])):
            rows.append([lab, f"{100 * v['final_share']:.0f}%", f"{v['final_titles']:.0f}", f"{v['rival_titles']:.0f}", bn(v["profit"] / 1e9, 1)])
        cols = [None, [PROFIT] * 5, [GREY_A] * 5, [LOSS] * 5]
        t = table(rows, col_x=[-6.2, -3.0, -0.6, 1.6, 4.2], top=1.4, row_h=0.85, size=17, colors=cols)
        hd = tx("A, B or C: fifty dollars decides the generation", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        U_, E, O = U["under"], U["even"], U["over"]
        beat(self,
             "Here is what each choice does over seven years. <bookmark mark='a'/> A, fifty dollars under the rival: you end the "
             f"generation with {100 * U_['final_share']:.0f} per cent of owners, {U_['final_titles'] / U_['rival_titles']:.0f} times "
             f"as many games, and the most profit, {U_['profit'] / 1e9:.1f} billion. <bookmark mark='b'/> B, the same price: you "
             f"split the market evenly and make {E['profit'] / 1e9:.1f}. <bookmark mark='c'/> C, fifty dollars over: you end with "
             f"{100 * O['final_share']:.0f} per cent, the developers have gone to the rival, and the better margin on each box has "
             "not made up for it. The market tips: a small lead in players becomes a large lead in games, which becomes a larger "
             "lead in players.",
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
             "years, and only because they get cheaper to make. <bookmark mark='b'/> The games earn far more. "
             f"<bookmark mark='c'/> In the first year you lose {abs(v['hw'][0]) / 1e9:.1f} billion dollars on the boxes. It is the "
             "old razor-and-blades trade: sell the razor near cost, and earn on the blades that only fit it. The console is the "
             "razor; the games are the blades.",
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
             "profit as they get cheaper to make. <bookmark mark='b'/> The games' fee grows every year with the number of owners "
             f"and the size of the library, to {v['sw'][-1] / 1e9:.1f} billion in the seventh year. A console maker is patient "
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
             f"loses {-B[ks[2]]['hw0'] / 1e9:.1f} billion dollars on boxes in the first year to win most of the owners. The more "
             "each player is worth inside the store, the more a platform will pay to sign them up. That is why the console makers "
             "sell boxes at a loss, while phone makers, whose phones are bought for other reasons, do not.",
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
             "Now the other number, the share you take of every game. <bookmark mark='a'/> Take nothing from the games and you "
             "make only what the boxes earn. <bookmark mark='b'/> Thirty per cent, like the rival: "
             f"{Fz[0.3]['profit'] / 1e9:.1f} billion. <bookmark mark='c'/> With your larger audience you can take a bit more: at forty "
             f"per cent, {Fz[0.4]['profit'] / 1e9:.1f} billion. <bookmark mark='d'/> Beyond that, developers start to leave for the "
             "rival, and at seventy per cent it has several times your games. At this price, the fee is limited by what developers "
             "can get elsewhere. <bookmark mark='e'/> Move both numbers at once and the Works goes further: a box at "
             f"{J['price']} dollars and a fee of {100 * J['fee']:.0f} per cent earns {J['profit'] / 1e9:.1f} billion, because cheap "
             "boxes bring the players, and developers follow the players whatever the fee. Real console makers have stayed near "
             "thirty per cent. The likely reason is one the model leaves out: the biggest games are sold on every console and on "
             "personal computers too, so developers have other doors.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[3], rows[4], VGroup(rows[1], rows[2], *rows[5:]), jt])

    def lesson(self):
        lines = [("a console is sold near or below cost; the games pay", SW),
                 ("players and developers follow each other: the market tips", PLAYER),
                 ("a small price advantage at launch decides the generation", STOCK),
                 ("the fee is limited by what developers can earn elsewhere", DEV)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "What the console taught. <bookmark mark='a'/> A console is sold near or below cost, and the games pay. "
             "<bookmark mark='b'/> Players and developers follow each other, so the market tips. <bookmark mark='c'/> A small price "
             "advantage at launch can decide a generation, which is why option A won. <bookmark mark='d'/> And the fee is limited "
             "by what developers can earn elsewhere.",
             base=[head("Run it: what the console taught")], steps=list(g))
