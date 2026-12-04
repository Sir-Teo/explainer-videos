from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: price a model", "You have spent billions training a model: what should a million tokens cost?",
             "Chapter one. Run it. You run a lab that has just finished training a new model, and you must set its price.",
             lit=("sold", "made", "dollar"))
        self.board()
        self.choice()
        self.options()
        self.sweep()
        self.path()
        self.costplus()
        self.lead()
        self.rival()
        self.lesson()

    def board(self):
        M = R["run"]["model"]
        chip = draw.chip_package(2.2).move_to([-4.4, 0.4, 0])
        lines = VGroup(tx(f"training the model cost ${M['train'] / 1e9:.0f} billion, already spent", 20, LOSS, bold=True),
                       tx(f"serving a million tokens costs ${M['serve']:.2f} in chips, power and buildings", 20, CLOUD, bold=True),
                       tx(f"a rival's open model sells for ${M['rival']:.2f} a million tokens", 20, RIVAL, bold=True),
                       tx(f"customers buy {M['tokens0'] / 1e12:,.0f} trillion tokens a month, {100 * M['growth']:.0f}% more each month", 20, APP, bold=True),
                       tx(f"you sell it for {M['months']} months; your lead fades as rivals catch up", 18, GREY_A)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([1.5, 0.0, 0])
        tag = estimate_tag("the Works: every number is this series' assumption (explainer/industry/works/lab.py)", size=12)
        beat(self,
             "Your lab lives in the Works, the model companies this series builds in code, so that every number in them can "
             "be changed and its effect watched. <bookmark mark='a'/> Training your model cost "
             f"{M['train'] / 1e9:.0f} billion dollars, and that money is gone. <bookmark mark='b'/> You will sell it by the "
             "token. A token is a piece of a word, about three quarters of one on average, so a million tokens is about seven "
             "hundred and fifty thousand words, or, as OpenAI once put it, two and a half thousand pages of a book. Every "
             f"million tokens costs you {M['serve']:.2f} dollars to serve: the chips' time, the power, the building. "
             "<bookmark mark='c'/> A rival sells "
             f"an open model, a little less capable, for {M['rival']:.2f} dollars. <bookmark mark='d'/> Customers buy "
             f"{M['tokens0'] / 1e12:,.0f} trillion tokens a month between you, and the market grows {100 * M['growth']:.0f} per "
             f"cent a month. <bookmark mark='e'/> You have {M['months']} months before your next model, and every month your "
             "lead shrinks.",
             base=[chip, tag], steps=list(lines))

    def choice(self):
        M = R["run"]["model"]
        you = VGroup(draw.neural_net(2.2, (3, 4, 4, 2), LAB), tx("your model: better, dearer", 17, LAB, bold=True)).arrange(DOWN, buff=0.2).move_to([-3.4, 0.4, 0])
        riv = VGroup(draw.neural_net(2.2, (3, 4, 4, 2), RIVAL), tx(f"the rival: ${M['rival']:.2f} a million tokens", 17, RIVAL, bold=True)
                     ).arrange(DOWN, buff=0.2).move_to([3.4, 0.4, 0])
        cust = draw.crowd(8, 0.35, APP, cols=8).move_to([0, -2.2, 0])
        a1 = Arrow(cust.get_top(), you.get_bottom(), buff=0.2, color=LAB, stroke_width=3)
        a2 = Arrow(cust.get_top(), riv.get_bottom(), buff=0.2, color=RIVAL, stroke_width=3)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Each customer weighs two things. <bookmark mark='a'/> Your model is better, by a margin that is worth paying "
             "for. <bookmark mark='b'/> The rival is far cheaper. <bookmark mark='c'/> The higher your price, the more of them "
             "choose the rival; and as the rival improves, your margin of quality is worth less. The model treats them the "
             "way economists treat shoppers choosing between brands.",
             base=[tag], steps=[you, riv, VGroup(cust, a1, a2)])

    def options(self):
        M = R["run"]["model"]
        b = R["run"]["best"]
        spec = [("A", "$2", CLOUD, 12, 1, "just above the cost of serving:", "sell a great deal"),
                ("B", f"${b}", LAB, 6, 4, "a premium for being better:", "sell less, keep more of each sale"),
                ("C", "$20", STOCK, 2, 10, "a luxury price:", "only those who need the very best")]
        cards = VGroup()
        for letter, price, col, buyers, coins, l1, l2 in spec:
            panel = RoundedRectangle(corner_radius=0.15, width=3.8, height=4.3, stroke_color=col, stroke_width=2.5,
                                     fill_color=PANEL, fill_opacity=1)
            top = VGroup(tx(letter, 36, col, bold=True), draw.price_tag(price, 1.4, col)).arrange(RIGHT, buff=0.4)
            who = VGroup(draw.crowd(buyers, 0.34, GREY_A, cols=6), tx("customers", 13, GREY_B)).arrange(DOWN, buff=0.1)
            keep = VGroup(draw.coin_stack(coins, 0.26), tx("kept per sale", 13, GREY_B)).arrange(DOWN, buff=0.1)
            mid = VGroup(who, keep).arrange(RIGHT, buff=0.45, aligned_edge=DOWN)
            cap = VGroup(tx(l1, 14, GREY_A), tx(l2, 14, GREY_A)).arrange(DOWN, buff=0.05)
            top.move_to(panel.get_top() + DOWN * 0.8)
            mid.move_to(panel.get_center()).align_to(panel.get_center() + DOWN * 0.55, DOWN)
            cap.next_to(mid, DOWN, buff=0.4)
            body = VGroup(top, mid, cap)
            cards.add(VGroup(panel, body))
        cards.arrange(RIGHT, buff=0.35).move_to([0, 0.45, 0])
        ask = tx("Pause, and pick one.", 22, WHITE, bold=True).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "So, your price. Three choices. <bookmark mark='a'/> You could charge two dollars, just above what serving costs "
             f"you, and win a great deal of the market. <bookmark mark='b'/> You could charge {b}, a premium for being "
             "better, and keep more of every sale. <bookmark mark='c'/> Or twenty: a luxury price for the customers who need "
             f"the very best, whatever the rival charges. Remember the training bill of {M['train'] / 1e9:.0f} billion. "
             "<bookmark mark='d'/> Pause the film here, and pick one.",
             base=[tag], steps=[cards[0], cards[1], cards[2], ask])

    def sweep(self):
        U = R["run"]
        sw = U["sweep"]
        pts = {np.log10(p): v["profit"] / 1e9 for p, v in sw.items()}
        ch = line_chart({"profit over 18 months, $bn": (pts, PROFIT)}, x=(0, 1.62), y=(-11, 4), xticks=[0, np.log10(2), np.log10(5), 1, np.log10(20), np.log10(40)],
                        yticks=[-10, -5, 0, 4], xfmt=lambda v: f"${10 ** v:,.0f}", yfmt=lambda v: f"{'-' if v < 0 else ''}${abs(v):.0f}bn",
                        ylabel="your price per million tokens (log scale)", width=8.4, height=4.2, center=(-0.8, -0.45))
        b = U["best"]
        bv = U["bv"]
        mk = marker(ch.ax, np.log10(b), bv["profit"] / 1e9, f"best: ${b}, {bn(bv['profit'] / 1e9, 2)}", PROFIT, side=UP)
        zero = DashedLine(ch.ax.c2p(0, 0), ch.ax.c2p(1.62, 0), color=GREY_B, stroke_width=1.5)
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Here is what each choice earns over eighteen months, with every other price from one dollar to forty drawn in. "
             f"<bookmark mark='a'/> At two dollars, choice A, you sell a great deal and lose about {-sw[2]['profit'] / 1e9:.1f} "
             "billion: the margin over serving is too thin to repay the training. At twenty, choice C, most customers take the "
             f"rival, and you make only {sw[20]['profit'] / 1e9:.1f} billion. <bookmark mark='b'/> {b} dollars, choice B, is the best price on "
             "the whole curve: more than five times what a token costs to serve. The model earns back its training with "
             f"about {bv['profit'] / 1e9:.1f} billion to spare, and pays back in month {bv['payback']}.",
             base=[ch.frame, zero, tag], steps=[VGroup(L["profit over 18 months, $bn"], Lb["profit over 18 months, $bn"]), mk])

    def path(self):
        U = R["run"]
        bv = U["bv"]
        ms = list(range(1, len(bv["share"]) + 1))
        ch = line_chart({"your share of tokens, %": ({m: 100 * s for m, s in zip(ms, bv["share"])}, LAB),
                         "money back so far, $100m": ({m: c / 1e8 for m, c in zip(ms, bv["cum"])}, PROFIT)},
                        x=(1, 18), y=(-60, 40), xticks=[1, 6, 12, 18], yticks=[-50, -25, 0, 25], xfmt=lambda v: f"month {int(v)}",
                        yfmt=lambda v: f"{v:.0f}", ylabel=f"at ${U['best']} a million tokens", width=8.6, height=4.3, center=(-1.0, -0.45))
        zero = DashedLine(ch.ax.c2p(1, 0), ch.ax.c2p(18, 0), color=GREY_B, stroke_width=1.5)
        tag = estimate_tag("the Works; money back is training, serving and staff netted, in hundreds of millions of dollars", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> At that price you start with {100 * bv['share'][0]:.0f} per cent of the tokens bought, and "
             f"by the eighteenth month only {100 * bv['share'][-1]:.0f} per cent: the rival has nearly caught up. "
             "<bookmark mark='b'/> The money comes back in a hurry at first, because the market is growing and your lead is "
             "widest, then more slowly. A model is a depreciating asset, and it depreciates in months.",
             base=[ch.frame, zero, tag], steps=[VGroup(L["your share of tokens, %"], Lb["your share of tokens, %"]),
                                                VGroup(L["money back so far, $100m"], Lb["money back so far, $100m"])])

    def costplus(self):
        U = R["run"]
        c = U["cost"]
        bv = U["bv"]
        rows = [["the rule", "price", "gross margin", "18-month profit"],
                ["cost plus 20%", f"${c['price']:.2f}", f"{100 * c['gross_margin']:.0f}%", bn(c["profit"] / 1e9, 2)],
                ["the best price", f"${bv['price']:.2f}", f"{100 * bv['gross_margin']:.0f}%", bn(bv["profit"] / 1e9, 2)]]
        cols = [None, [GREY_A, LOSS, LOSS, LOSS], [GREY_A, PROFIT, PROFIT, PROFIT]]
        t = table(rows, col_x=[-5.4, -1.6, 1.0, 3.8], top=1.2, row_h=0.95, size=19, colors=cols)
        hd = tx("Why the price of a token is not its cost", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Why not simply charge the cost of serving and a little more? <bookmark mark='a'/> At cost plus twenty per cent you "
             f"sell a great many tokens and lose {-c['profit'] / 1e9:.1f} billion dollars, because the training bill is never "
             f"paid. <bookmark mark='b'/> The best price keeps {100 * bv['gross_margin']:.0f} cents of each dollar above the cost "
             "of serving, and that gross margin is what pays for the training. The price of a model's tokens is set by its lead, "
             "not by its cost.",
             base=[hd, tag, t[0]], steps=[t[1], t[2]])

    def lead(self):
        U = R["run"]
        Lv = U["lives"]
        ks = sorted(Lv)
        rows = [["the lead halves every", "best price", "18-month profit", "pays back in"]]
        rows += [[f"{k:.0f} months", f"${Lv[k][0]}", bn(Lv[k][1]['profit'] / 1e9, 2), f"month {Lv[k][1]['payback']}" if Lv[k][1]["payback"] else "never"]
                 for k in ks]
        cols = [None] + [[GREY_A, LAB, PROFIT if Lv[k][1]["profit"] > 0 else LOSS, GREY_A] for k in ks]
        t = table(rows, col_x=[-5.6, -1.8, 0.8, 3.8], top=1.4, row_h=0.9, size=19, colors=cols)
        hd = tx("How long the lead lasts decides whether the model pays", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works; the range is the Register's for this assumption", size=12)
        beat(self,
             "What decides it most is how fast the rivals catch up. <bookmark mark='a'/> If your lead halves every "
             f"{ks[0]:.0f} months, the model never pays back. <bookmark mark='b'/> Every {ks[1]:.0f} months, it pays back in "
             f"month {Lv[ks[1]][1]['payback']}. <bookmark mark='c'/> Every {ks[2]:.0f}, it makes "
             f"{Lv[ks[2]][1]['profit'] / 1e9:.1f} billion. The labs race to ship the next model because the last one is "
             "losing its value every week.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3]])

    def rival(self):
        U = R["run"]
        Rv = U["rivals"]
        ks = sorted(Rv)
        items = [(f"rival at ${k:.2f}", Rv[k][1]["profit"] / 1e9, PROFIT if Rv[k][1]["profit"] > 0 else LOSS,
                  f"{bn(Rv[k][1]['profit'] / 1e9, 1)} at your best price, ${Rv[k][0]}") for k in ks]
        rows = hbars(items, max_value=36, x0=-0.4, top=1.2, row=1.1, length=4.6, size=16, bar_h=0.6)
        hd = tx("Your 18-month profit, by the rival's price", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> If the rival charges only {ks[0]:.2f} dollars, you cannot earn back the training at any "
             f"price: you lose {-Rv[ks[0]][1]['profit'] / 1e9:.1f} billion. <bookmark mark='b'/> At {ks[1]:.2f}, the case we "
             f"started with. <bookmark mark='c'/> At {ks[2]:.0f} dollars, you make {Rv[ks[2]][1]['profit'] / 1e9:.0f} billion. "
             "A cheap rival model, given away or sold near cost, does not need to be the best to wreck the economics of the "
             "best.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def lesson(self):
        lines = [("training is a fixed cost; serving is a marginal cost that is not zero", LOSS),
                 ("the price is set by the lead, and the lead decays in months", LAB),
                 ("a cheaper rival caps what the best model can charge", RIVAL),
                 ("so the labs must keep spending to stay ahead", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "What the lab taught: <bookmark mark='a'/> training is a fixed cost, and serving is a cost per token that is not zero. "
             "<bookmark mark='b'/> The price is set by the lead in quality, and the lead decays in months. "
             "<bookmark mark='c'/> A cheaper rival caps what even the best model can charge. <bookmark mark='d'/> And so the "
             "labs must keep spending to stay ahead, which is where the hundreds of billions go.",
             base=[head("Run it: what the model taught")], steps=list(g))
