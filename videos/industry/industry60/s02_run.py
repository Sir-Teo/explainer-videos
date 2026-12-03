from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: harvest, reinvest or sell", "What is a shrinking business worth, and to whom?",
             f"Chapter one. Run it. You own Larkfield Press, a profitable business whose market shrinks eight per cent a year. What "
             "do you do with it?", lit=("dollar", "change"))
        self.setup_()
        self.choices_()
        self.usual()
        self.harvest_()
        self.reinvest_()
        self.sell_()
        self.answer()
        self.faster()
        self.odds()
        self.lesson_()

    def setup_(self):
        b = R["run"]["b"]
        c = stat_cards([(bn(b.revenue, 1), "revenue this year", PAPER),
                        (f"{100 * b.margin:.0f}%", "left after variable costs", LIVE),
                        (bn(b.fixed, 2), "fixed costs a year", CASH),
                        (f"-{100 * b.decline:.0f}%", "revenue, every year", DEAD)], y=1.2, size=34, span=12.4)
        c2 = stat_cards([(bn(b.liability, 1), "pensions and clean-up, due when it closes", DEAD),
                         (f"{100 * b.rate:.0f}%", "the owners' discount rate", OLD)], y=-1.4, size=30, span=9.0)
        tag = estimate_tag(f"the Works (works/decline.py): Larkfield Press is a model; every figure an assumption, with a range in the Register", size=12)
        paper = draw.newspaper(1.0).move_to([5.6, 2.6, 0])
        beat(self,
             f"<bookmark mark='a'/> Larkfield Press is one of the Works, the model companies these films build in code, so that "
             "every number in them can be seen and changed. It publishes a group of regional daily papers and runs the "
             f"presses and delivery trucks behind them. This year it takes {b.revenue:.0f} billion dollars. After the costs "
             f"that move with sales, such as paper and ink, {100 * b.margin:.0f} cents of each dollar is left, and that has "
             "to pay the fixed costs: the plants, the offices, the newsrooms. And revenue falls "
             f"{100 * b.decline:.0f} per cent a year, for good, as readers and advertisers drift away. "
             "<bookmark mark='b'/> When it closes it will owe its pensions and the costs of clearing its sites, half a "
             "billion dollars, less what the buildings fetch. And money costs its owners eight per cent a year.",
             base=[tag, paper], steps=[c, c2])

    def choices_(self):
        lines = [("harvest: cut costs every year, collect the cash, close when it stops paying", CASH),
                 ("reinvest: spend on a successor that may or may not work", BET),
                 ("sell: to a buyer that owns similar businesses and can cut deeper", LIVE),
                 ("or run it as usual, and close when the profit runs out", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> You have four choices. Harvest: cut the fixed costs six per cent a year, collect the "
                   "cash, and close when it stops paying. <bookmark mark='b'/> Reinvest: spend a hundred million dollars a "
                   "year for four years on a successor, say a paid website and the events and newsletters around it, which "
                   "may or may not work. <bookmark mark='c'/> Sell: to a consolidator, a company that already owns papers "
                   "like yours and can share its presses, offices and trucks with them. <bookmark mark='d'/> Or carry on as "
                   "usual and hope the market steadies. Which would you do? Stop the film here and pick one, before you see "
                   "what each is worth.",
                   lines, "the Works' four choices")

    def usual(self):
        U = R["run"]
        u, h = U["usual"], U["harvest"]
        ser = {"as usual": ({float(t): p * 1000 for t, p in enumerate(u["profit"])}, OLD),
               "harvested": ({float(t): p * 1000 for t, p in enumerate(h["profit"])}, CASH)}
        ch = line_chart(ser, x=(0, 25), y=(0, 250), xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 50, 100, 150, 200, 250],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"${v:.0f}m", ylabel="profit a year, $ million",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        m1 = marker(ch.ax, u["close"] - 1, u["profit"][-1] * 1000, f"as usual: closes in year {u['close']}", OLD, side=UP)
        m2 = marker(ch.ax, h["close"] - 1, h["profit"][-1] * 1000, f"harvested: closes in year {h['close']}", CASH, side=UP)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Start with carrying on. Larkfield Press earns {u['profit'][0] * 1000:.0f} million dollars this "
             "year and less every year after, because its revenue falls and its fixed costs do not. Within "
             f"{u['close']} years it is losing money and closes. <bookmark mark='b'/> Harvested, the profit starts the same, "
             f"but the cuts keep it above zero for {h['close']} years. Decline is a race between the revenue that falls and "
             "the costs that can be cut.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["as usual"], m1), VGroup(ch.lines["harvested"], m2)])

    def harvest_(self):
        U = R["run"]
        h = U["harvest"]
        c = stat_cards([(bn(h["cash"], 2), f"profit collected over {h['close']} years", CASH),
                        (bn(h["value"], 2), "its value today, after the pension bill", LIVE),
                        (f"{U['years_cash']:.1f}", "years of this year's cash flow: the film's yardstick", NEW)], y=0.6, size=36, span=12.4)
        tag = estimate_tag("the Works (decline.harvest)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Harvesting collects about one and a half billion dollars of profit over those years. "
             "<bookmark mark='b'/> But a dollar twenty years away is worth much less than a dollar today, and the pension "
             f"bill comes at the end. Counted today, the harvest is worth {h['value']:.2f} billion. <bookmark mark='c'/> On the "
             f"film's yardstick, Larkfield Press has about {U['years_cash']:.0f} years of cash flow left: twenty years of shrinking "
             "profits are worth five of this one.",
             base=[tag], steps=list(c))

    def reinvest_(self):
        rv = R["run"]["reinvest"]
        items = [(f"it works ({100 * rv['p']:.0f}% chance)", rv["win"], LIVE, bn(rv["win"], 2)),
                 (f"it fails ({100 * (1 - rv['p']):.0f}%)", rv["lose"], DEAD, bn(rv["lose"], 2)),
                 ("expected value", rv["value"], BET, bn(rv["value"], 2))]
        rows = hbars(items, max_value=2.0, x0=0.6, top=1.4, row=0.9, length=5.0, size=18, bar_h=0.5)
        hd = tx("Reinvest: $100m a year for four years on a successor", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works (decline.reinvest): the successor grows 15% a year for 15 years at a 25% margin", size=12)
        beat(self,
             "<bookmark mark='a'/> Reinvesting is a bet. If the successor works, it grows for fifteen years, and although it "
             f"takes readers from the printed papers, the whole company is worth {rv['win']:.2f} billion dollars. "
             "<bookmark mark='b'/> If it fails, the four hundred million is gone and the old business shrinks as before: "
             f"{rv['lose']:.2f} billion. <bookmark mark='c'/> With about a one-in-three chance of success, the bet is worth "
             f"{rv['value']:.2f} billion on average, a little more than harvesting.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def sell_(self):
        s = R["run"]["sell"]
        c = stat_cards([(bn(s["buyer_value"], 2), "the business, to a consolidator with 25% lower fixed costs", LIVE),
                        (bn(s["synergy"], 2), "the gain from its deeper cuts", CASH),
                        (bn(s["price"], 2), "the price, if the seller gets half the gain", NEW)], y=0.6, size=36, span=12.4)
        tag = estimate_tag("the Works (decline.sell)", size=12)
        beat(self,
             "<bookmark mark='a'/> A consolidator already runs presses, offices and trucks for papers like yours, so it can "
             f"run Larkfield Press with fixed costs a quarter lower and keep it open years longer. To the buyer the business is worth "
             f"{s['buyer_value']:.2f} billion dollars. <bookmark mark='b'/> That is nearly half a billion more than it is "
             "worth to you, because the buyer can cut what you cannot. <bookmark mark='c'/> If the two of you split that "
             f"gain, the price is {s['price']:.2f} billion, and the pension bill goes with the business.",
             base=[tag], steps=list(c))

    def answer(self):
        C = R["run"]["choices"]
        order = ["as usual", "harvest", "reinvest", "sell"]
        cols = {"as usual": OLD, "harvest": CASH, "reinvest": BET, "sell": LIVE}
        items = [(k, C[k], cols[k], bn(C[k], 2)) for k in order]
        rows = hbars(items, max_value=1.4, x0=0.2, top=1.6, row=0.85, length=5.4, size=19, bar_h=0.5)
        hd = tx("What the business is worth today, by choice", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Side by side, then. Carried on as usual, Larkfield Press is worth {C['as usual']:.2f} billion "
             "dollars, the least of all. <bookmark mark='b'/> Harvesting and the successor bet come out close, at a little "
             f"under a billion each. Selling to the consolidator is worth most, {C['sell']:.2f} billion. If you picked "
             "carrying on, you chose what many managers do: treat a shrinking market as a bad patch. The business is worth "
             "most to whoever can run it most cheaply.",
             base=[rows.axis, hd, tag], steps=[VGroup(rows[0]), VGroup(*rows[1:])])

    def faster(self):
        S = R["run"]["sens"]
        ds = sorted(S)
        ser = {k: ({100 * d: S[d][k] for d in ds}, c) for k, c in (("harvest", CASH), ("reinvest", BET), ("sell", LIVE))}
        ch = line_chart(ser, x=(3, 15), y=(0, 2.5), xticks=[3, 5, 8, 12, 15], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
                        xfmt=lambda v: f"-{v:.0f}%", yfmt=lambda v: f"${v:.1f}bn", ylabel="value today, by how fast revenue falls each year",
                        width=8.2, height=4.2, center=(-1.0, -0.4), nudge={"harvest": -0.16, "reinvest": 0.0, "sell": 0.2})
        tag = estimate_tag("the Works: the same business, with the yearly fall varied", size=12)
        beat(self,
             "<bookmark mark='a'/> Now change how fast the market shrinks. If it falls only three per cent a year, harvesting "
             "beats the bet: the old papers are too good a business to cannibalize, and every reader the website takes from "
             "print is a loss. <bookmark mark='b'/> If it falls fifteen per cent a year, the bet is worth more than half as much again "
             "as harvesting. The faster the old business dies, the less a successor can take from it, and the more the bet "
             "is worth.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["harvest"], ch.labels["harvest"], ch.lines["sell"], ch.labels["sell"]),
                                          VGroup(ch.lines["reinvest"], ch.labels["reinvest"])])

    def odds(self):
        P = R["run"]["ps"]
        h = R["run"]["choices"]["harvest"]
        items = [(f"{100 * p:.0f}% chance it works", v, LIVE if v > h else DEAD, bn(v, 2)) for p, v in P.items()]
        items.append(("harvesting, for comparison", h, CASH, bn(h, 2)))
        rows = hbars(items, max_value=1.4, x0=0.6, top=2.0, row=0.62, length=5.0, size=17, bar_h=0.38)
        hd = tx("The successor bet's value, by its chance of working", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> And the odds matter most. If the successor has only a one-in-ten chance, the bet is worth "
             f"{P[0.1]:.2f} billion dollars, well below harvesting; at sixty per cent, {P[0.6]:.2f}. "
             "<bookmark mark='b'/> Nobody knows the odds in advance, which is the trouble. A management that believes too "
             "much in its successor spends the old business's cash on it; one that believes too little harvests a business "
             "that could have had an heir.",
             base=[rows.axis, hd, tag], steps=[VGroup(*rows[:-1]), rows[-1]])

    def lesson_(self):
        C = R["run"]["choices"]
        lesson(self, "Run it: harvest, reinvest or sell",
               [("running a shrinking business as usual is the worst choice", DEAD),
                ("harvesting is a race between falling revenue and the costs that can be cut", CASH),
                ("a buyer that can cut deeper is worth more than either", LIVE),
                ("the faster the decline, the more a successor bet is worth", BET)],
               "<bookmark mark='a'/> Running a shrinking business as if nothing had changed is the worst of the four "
               "choices. <bookmark mark='b'/> Harvesting is a race between falling revenue and the costs you can cut. "
               "<bookmark mark='c'/> A buyer that can cut deeper will pay more than the business is worth to you. "
               "<bookmark mark='d'/> And the faster the decline, the more a bet on a successor is worth, if its odds are decent.")
