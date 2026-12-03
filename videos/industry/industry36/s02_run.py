from __future__ import annotations

from videos.industry.industry36.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: a software company for five years", "You run a subscription software company. Where should the next dollar go?",
             "Chapter one. Run it. You run a software company that rents its product by the year. You have a sales team, a "
             "team of engineers, and a choice about where the next dollar goes.", lit=("unit", "dollar"))
        self.company()
        self.year()
        self.leverage()
        self.pose()
        self.choice()
        self.cash()
        self.price_pose()
        self.price()
        self.lesson()

    def company(self):
        C = R["run"]["company"]
        U = R["run"]["unit"]
        c = VGroup(*[VGroup(tx(a, 30, col, bold=True), tx(b_, 14, GREY_A)).arrange(DOWN, buff=0.06) for a, b_, col in (
            (mn(C["arr0"]), "annual recurring revenue (ARR)", SUB),
            (f"{100 * C['gm']:.0f}%", "gross margin: hosting and support take the rest", HOST),
            (f"{C['reps']:.0f}", f"salespeople, each bringing in {mn(C['productivity'], 2)} of new ARR a year", SALES),
            (f"{100 * C['churn']:.0f}% / {100 * C['expansion']:.0f}%", "of ARR lost each year / added by customers who stay", PROFIT))]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([1.6, 0.0, 0])
        lap = draw.laptop(2.2).move_to([-4.2, 0.2, 0])
        tag = estimate_tag("the Works: a subscription company; every input is an assumption (explainer/industry/works/saas.py)", size=12)
        beat(self,
             "Your company lives in the Works, the model businesses these films build in code: every number comes from "
             "running it, customer by customer and quarter by quarter, so you can pull one lever and watch everything else "
             f"move. <bookmark mark='a'/> Customers pay you {C['arr0'] / 1e6:.0f} million dollars a year for "
             "subscriptions: that is your annual recurring revenue, or ARR, the yearly value of every contract in force. "
             "<bookmark mark='b'/> Running the software for them, the servers and the support, costs "
             f"{100 * (1 - C['gm']):.0f} cents of each dollar. <bookmark mark='c'/> A team of salespeople signs up new "
             "customers. <bookmark mark='d'/> And each year some customers leave or cut back, an outflow the industry "
             "calls churn, while those who stay tend to buy more.",
             base=[lap, tag], steps=list(c))

    def year(self):
        U = R["run"]["unit"]
        C = R["run"]["company"]
        items = [("new customers, from the sales team", U["new"] / 1e6, SALES, mn(U["new"])),
                 ("more from customers who stay", U["expanded"] / 1e6, PROFIT, mn(U["expanded"])),
                 ("lost to customers who leave or cut back", -U["churned"] / 1e6, LOSS, "-" + mn(U["churned"]))]
        rows = hbars(items, max_value=50, x0=0.8, top=1.4, row=1.0, length=4.6, size=17, bar_h=0.55)
        hd = tx("the first year's change in ARR", 21, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx(f"the sales team costs {mn(U['sm'])} a year; it pays back in about {U['payback_months']:.0f} months of gross profit",
                  17, GREY_B).to_edge(DOWN, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"Follow the first year. <bookmark mark='a'/> The sales team brings in {U['new'] / 1e6:.0f} million dollars of new "
             "subscriptions. <bookmark mark='b'/> Customers who stay add about half as much again. "
             "<bookmark mark='c'/> Customers who leave take most of that back: a bucket filling from two taps, with a hole "
             "in the bottom. <bookmark mark='d'/> The sales team is expensive, once you count the marketing and the "
             "engineers who help it sell, and each dollar of new business takes about "
             f"{U['payback_months']:.0f} months of gross profit to pay back. Software companies win customers at a loss "
             "and make their money if the customers stay.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[1], rows[2], note])

    def leverage(self):
        b = R["run"]["base"]
        ys = [1, 2, 3, 4, 5]
        arr = {y: b["arr"][4 * y - 1] / 1e6 for y in ys}
        gr = {y: 100 * b["growth"][4 * y - 1] for y in ys}
        om = {y: 100 * b["op_margin"][4 * y - 1] for y in ys}
        ch = line_chart({"growth of ARR, % a year": (gr, SUB), "operating margin, %": (om, PROFIT)}, x=(1, 5), y=(0, 50),
                        xticks=ys, yticks=[0, 10, 20, 30, 40, 50], xfmt=lambda v: f"year {int(v)}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="the company with no new hiring", width=8.4, height=4.2, center=(-1.0, -0.45))
        tag = estimate_tag("the Works: the same salespeople and engineers for five years", size=12)
        beat(self,
             "Now leave the company alone for five years: no new hires. <bookmark mark='a'/> Growth slows, from "
             f"{gr[1]:.0f} per cent in the first year to {gr[5]:.0f} in the fifth, because the same salespeople add the same "
             "new business to an ever larger base. <bookmark mark='b'/> But the operating margin, the share of revenue left "
             f"after all the running costs, nearly doubles, to {om[5]:.0f} per cent, because the costs stay put while the "
             "revenue keeps growing. This is operating leverage, and it is the promise behind every young software "
             "company that loses money today: wait, and the same costs will carry a much larger business.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["growth of ARR, % a year"], ch.labels["growth of ARR, % a year"]),
                                          VGroup(ch.lines["operating margin, %"], ch.labels["operating margin, %"])])

    def choice(self):
        A = R["run"]["alloc"]
        xs = sorted(A)
        arr5 = {100 * s_: A[s_]["arr"][-1] / 1e6 for s_ in xs}
        ch = line_chart({"ARR after five years, $m": (arr5, SUB)}, x=(0, 100), y=(540, 600), xticks=[0, 25, 50, 75, 100],
                        yticks=[540, 560, 580, 600], xfmt=lambda v: f"{v:.0f}%", yfmt=lambda v: f"${v:.0f}m",
                        ylabel="share of an extra $30m a year spent on salespeople (the rest on engineers)", width=8.4, height=4.0,
                        center=(-1.0, -0.4))
        best = max(xs, key=lambda s_: A[s_]["arr"][-1])
        mk = marker(ch.ax, 100 * best, A[best]["arr"][-1] / 1e6, f"half and half: {mn(A[best]['arr'][-1])}", SUB, side=UP)
        tag = estimate_tag("the Works: engineering lowers churn and lifts expansion and sales with a lag; extra salespeople crowd the market", size=12)
        beat(self,
             "Here is what each choice does to revenue. <bookmark mark='a'/> Put it all into engineering and ARR grows the "
             "least of the three: a better product loses fewer customers and sells more to the ones it has, but slowly. All "
             "into sales does a little better: new salespeople sell at once, but each one finds the market a little more "
             "crowded. <bookmark mark='b'/> Half and half does best on growth, at about "
             f"{A[0.5]['arr'][-1] / 1e6:.0f} million dollars after five years. The curve is flat on top, though: on "
             "revenue alone, the choice hardly matters.",
             base=[ch.frame, tag], steps=[VGroup(*ch.lines.values(), *ch.labels.values()), mk])

    def cash(self):
        A = R["run"]["alloc"]
        items = [("all engineers", A[0.0]["cum_cash"] / 1e6, ENG, f"{mn(A[0.0]['cum_cash'])}, margin {100 * A[0.0]['op_margin'][-1]:.0f}%"),
                 ("half and half", A[0.5]["cum_cash"] / 1e6, SUB, f"{mn(A[0.5]['cum_cash'])}, margin {100 * A[0.5]['op_margin'][-1]:.0f}%"),
                 ("all salespeople", A[1.0]["cum_cash"] / 1e6, SALES, f"{mn(A[1.0]['cum_cash'])}, margin {100 * A[1.0]['op_margin'][-1]:.0f}%")]
        rows = hbars(items, max_value=800, x0=-0.2, top=1.3, row=1.1, length=4.8, size=17, bar_h=0.6)
        hd = tx("cash generated over the five years, and the fifth year's operating margin", 20, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works: customers pay a year in advance, so cash runs ahead of profit", size=12)
        beat(self,
             "But growth is not the only score, and on cash the answer is not close. <bookmark mark='a'/> Spent on "
             f"engineers, the money leaves a company that generates about {A[0.0]['cum_cash'] / 1e6:.0f} million dollars of "
             "cash over five years and ends with the best margin, because it keeps its customers. <bookmark mark='b'/> Half "
             "and half leaves less. <bookmark mark='c'/> All on salespeople leaves the least: every salesperson is a cost "
             "every year, while customers keep leaving at the old rate. If you chose salespeople, you bought the fastest "
             "start and the poorest company. Growth and profit pull in different directions, and the board has to choose.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def price(self):
        P = R["run"]["price"]
        c = stat_cards([(mn(P[None]["arr"][-1]), "ARR after five years, prices unchanged", SUB),
                        (mn(P[2]["arr"][-1]), "with prices 10% higher from the third quarter", PROFIT)], y=1.6, size=38, span=11)
        tagd = draw.price_tag("+10%", 1.4).move_to([0, -0.2, 0])
        note = tx("more customers leave for a year, and fewer new ones sign, but the rest pay more", 18, GREY_B).move_to([0, -2.0, 0])
        tag = estimate_tag("the Works: churn up 3 points for a year; new business down with a price elasticity of 1.5", size=12)
        beat(self,
             "Here is the answer. <bookmark mark='a'/> Leave prices alone, and ARR after five years is "
             f"{P[None]['arr'][-1] / 1e6:.0f} million. <bookmark mark='b'/> Raise them, and it ends higher, "
             "<bookmark mark='c'/> even though more customers leave that year and fewer new ones sign. In the Works, "
             "customers who depend on a product rarely leave over ten per cent. Real software companies bet on the same "
             "thing whenever they raise prices, and the next chapters are about why the bet so often pays.",
             base=[tag, tagd], steps=[c[0], c[1], note])

    def pose(self):
        g = VGroup(tx("The board gives you an extra $30m a year. Where does it go?", 22, WHITE, bold=True),
                   tx("A.  all of it on salespeople: more customers, sooner", 18, SALES),
                   tx("B.  all of it on engineers: a better product, later", 18, ENG),
                   tx("C.  half and half", 18, SUB),
                   tx("Which gives the most revenue in five years? Which the most cash?", 18, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.3, 0])
        tag = estimate_tag("the Works: five years from the same start", size=12)
        beat(self,
             "Now a real decision. The board gives you an extra 30 million dollars a year to spend. "
             "<bookmark mark='a'/> You could hire salespeople, who start selling in months. <bookmark mark='b'/> You could "
             "hire engineers, whose better product keeps customers and sells itself, but only after a year or two. "
             "<bookmark mark='c'/> Or you could split it down the middle. <bookmark mark='d'/> Two questions: which choice "
             "leaves you with the most revenue after five years, and which with the most cash? Pause the film and write "
             "down your two answers.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])

    def price_pose(self):
        tagd = draw.price_tag("+10%", 1.6).move_to([0, 0.6, 0])
        q = tx("Raise prices 10%: will you end with more revenue, or less?", 22, WHITE, bold=True).move_to([0, -1.4, 0])
        tag = estimate_tag("the Works: more customers leave for a year, and fewer new ones sign", size=12)
        beat(self,
             "One more lever, the cheapest of all: the price. <bookmark mark='a'/> Suppose you raise it ten per cent in the "
             "third quarter. Some customers will leave in protest, and some who were about to sign will not. Will you end "
             "the five years with more revenue, or less? Decide before the numbers appear.",
             base=[tagd, tag], steps=[q])

    def lesson(self):
        lines = [("the first copy is expensive; the rest are almost free", ENG),
                 ("customers are won at a loss and paid back over years, if they stay", SALES),
                 ("costs stay put while revenue compounds: margins rise with scale", PROFIT),
                 ("salespeople buy growth now; engineers buy retention later", SUB)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "Four lessons from five years. <bookmark mark='a'/> The first copy is expensive and the rest are almost free. <bookmark mark='b'/> "
             "Customers are won at a loss and paid back over years, if they stay. <bookmark mark='c'/> The costs stay put "
             "while the revenue compounds, so margins rise with scale. <bookmark mark='d'/> And salespeople buy growth now, "
             "while engineers buy loyalty later.",
             base=[head("Run it: what the company taught")], steps=list(g))
