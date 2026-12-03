from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Debt(VoiceoverScene):
    def construct(self):
        card(self, 7, "The model and the debt", "Can the company carry the loan in a bad year?",
             "Chapter seven. The model and the debt. Can the company carry the loan in a bad year?",
             lit=("dollar", "change"))
        self.cases_()
        self.revenue()
        self.debt()
        self.leverage()
        self.returns()
        self.lesson_()

    def cases_(self):
        C = R["deal"]["cases"]
        rows = [["case", "offices won a year", "first-year retention", "price rises", "the large customer"]]
        for k in ("seller", "base", "downside"):
            c = C[k]
            if c.dso_after is None:
                dso = f"renews, grows {100 * c.dso_growth:.0f}% a year" if c.dso_growth else "renews, flat"
            else:
                dso = "leaves in 2027" if c.dso_after == 0 else "renews, smaller"
            won = f"{c.new_offices:,.0f}" + (f", +{100 * c.new_growth:.0f}% a year" if c.new_growth else "")
            rows.append([CNAME[k], won, f"{100 * c.first_retain:.0f}%", f"{100 * c.price_up:.0f}% a year", dso])
        t = ctable(rows, col_x=[-6.4, -3.1, -0.5, 1.6, 3.6], top=1.6, row_h=0.8, size=16, colors=[WHITE, CHECK, FOUND, NEW, CASH])
        for i, k in enumerate(("seller", "base", "downside"), start=1):
            t[i][0].set_color(CCOL[k])
        tag = estimate_tag("the Works: this series' cases for an invented company", size=12)
        beat(self,
             "<bookmark mark='a'/> The model runs five years ahead in three cases. The seller's case: more offices every "
             "year, new customers staying as long as old ones did, and the large customer renewing and growing. "
             "<bookmark mark='b'/> A base case built from the ledger: offices won at today's pace, new customers leaving at "
             "today's rate, the large customer renewing but not growing. <bookmark mark='c'/> And a downside: fewer wins, "
             "more churn, smaller price rises, and the large customer leaving when its contract ends.",
             base=[tag, t[0]], steps=[t[1], t[2], t[3]])

    def revenue(self):
        Dd = R["deal"]
        b = R["target"]["book"]
        ser = {}
        for k in ("seller", "base", "downside"):
            pts = {2025.0: b["adjusted"][-1]}
            pts.update({float(r["year"]): r["adjusted"] for r in Dd["runs"][k]["rows"]})
            ser[CNAME[k]] = (pts, CCOL[k])
        ser["history"] = ({float(y): v for y, v in zip(b["years"], b["adjusted"])}, WHITE)
        ch = line_chart(ser, x=(2021, 2030), y=(0, 80), xticks=[2021, 2023, 2025, 2027, 2030], yticks=[0, 20, 40, 60, 80],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="adjusted EBITDA, $m", width=8.0,
                        height=4.2, center=(-1.4, -0.4), nudge={CNAME["base"]: 0.1, CNAME["downside"]: -0.1, "history": -0.45})
        tag = estimate_tag("the Works", size=12)
        r = Dd["runs"]
        beat(self,
             f"<bookmark mark='a'/> Adjusted EBITDA, the number the loan is measured against. In the seller's case it "
             f"reaches {r['seller']['rows'][-1]['adjusted']:.0f} million dollars by 2030. <bookmark mark='b'/> In the base "
             f"case, {r['base']['rows'][-1]['adjusted']:.0f} million: growth slows to a crawl once the large customer "
             f"stops growing. <bookmark mark='c'/> In the downside it falls to {r['downside']['rows'][1]['adjusted']:.0f} "
             "million in 2027, when the large customer leaves, because that customer's revenue was the most profitable "
             "the company had.",
             base=[ch.frame, tag, ch.lines["history"], ch.labels["history"]],
             steps=[VGroup(ch.lines[CNAME["seller"]], ch.labels[CNAME["seller"]]),
                    VGroup(ch.lines[CNAME["base"]], ch.labels[CNAME["base"]]),
                    VGroup(ch.lines[CNAME["downside"]], ch.labels[CNAME["downside"]])])

    def debt(self):
        Dd = R["deal"]
        r0 = Dd["runs"]["base"]
        c = stat_cards([(m(Dd["ask"], 0), "the price", CASH),
                        (m(r0["debt0"], 0), f"borrowed: {Dd['kw']['leverage']:.0f} times adjusted EBITDA", FOUND),
                        (m(r0["equity"], 0), "the fund's own money", NEW),
                        (f"{100 * Dd['kw']['rate']:.0f}%", "interest, about " + m(Dd['kw']['rate'] * r0['debt0'], 0) + " a year", OLD)],
                       y=0.4, size=32, span=12.6)
        tag = estimate_tag("the Works; how buyouts borrow is Part 47's", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now the debt, as Part 47 described. At the asking price of {Dd['ask']:,.0f} million "
             f"dollars, <bookmark mark='b'/> lenders will lend about {Dd['kw']['leverage']:.0f} times the adjusted EBITDA, "
             f"{r0['debt0']:,.0f} million, because they size loans on that number. <bookmark mark='c'/> The fund puts in "
             f"the other {r0['equity']:,.0f} million. <bookmark mark='d'/> Interest at {100 * Dd['kw']['rate']:.0f} per "
             f"cent comes to about {Dd['kw']['rate'] * r0['debt0']:.0f} million dollars a year, which must be paid from the "
             f"cash EBITDA of {R['checks']['qoe']['cash']:.0f} million, after tax, development and working capital.",
             base=[tag], steps=list(c))

    def leverage(self):
        Dd = R["deal"]
        ser = {}
        for k in ("seller", "base", "downside"):
            ser[CNAME[k]] = ({float(r["year"]): r["leverage"] for r in Dd["runs"][k]["rows"]}, CCOL[k])
        ser[CNAME["base"]][0][2025.0] = Dd["runs"]["base"]["opening"]
        for k in ("seller", "downside"):
            ser[CNAME[k]][0][2025.0] = Dd["runs"][k]["opening"]
        ch = line_chart(ser, x=(2025, 2030), y=(0, 10), xticks=[2025, 2026, 2027, 2028, 2029, 2030], yticks=[0, 2, 4, 6, 8, 10],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}x", ylabel="debt / adjusted EBITDA", width=8.0,
                        height=4.2, center=(-1.4, -0.4), nudge={CNAME["seller"]: -0.15})
        cov = DashedLine(ch.ax.c2p(2025, Dd["kw"]["covenant"]), ch.ax.c2p(2030, Dd["kw"]["covenant"]), color=WHITE, stroke_width=2)
        cl = tx(f"the loan's limit: {Dd['kw']['covenant']:.1f}x", 15, WHITE, bold=True).next_to(ch.ax.c2p(2025.2, Dd["kw"]["covenant"]), UR, buff=0.08)
        tag = estimate_tag("the Works", size=12)
        w = Dd["runs"]["downside"]["worst"]
        beat(self,
             "<bookmark mark='a'/> Loans carry a covenant, here a limit on debt of "
             f"{Dd['kw']['covenant']:.1f} times adjusted EBITDA. In the seller's and base cases the ratio falls as the "
             "company pays down debt. <bookmark mark='b'/> In the downside, when the large customer leaves, EBITDA falls, "
             f"the cash no longer covers interest, and the ratio jumps to {w:.1f} times: the covenant is broken, and the "
             "lenders can demand their money or take control.",
             base=[ch.frame, tag, cov, cl], steps=[VGroup(ch.lines[CNAME["seller"]], ch.labels[CNAME["seller"]],
                                                          ch.lines[CNAME["base"]], ch.labels[CNAME["base"]]),
                                                   VGroup(ch.lines[CNAME["downside"]], ch.labels[CNAME["downside"]])])

    def returns(self):
        Dd = R["deal"]
        rows = [["case", "the equity's return", "money multiple", "highest price for " + f"{100 * Dd['hurdle']:.0f}%"]]
        for k in ("seller", "base", "downside"):
            r = Dd["runs"][k]
            rows.append([CNAME[k], f"{100 * r['irr']:+.0f}% a year", f"{r['multiple']:.1f}x", m(Dd["max_price"][k], 0)])
        t = ctable(rows, col_x=[-6.0, -1.6, 1.4, 3.6], top=1.6, row_h=0.8, size=18, colors=[WHITE, NEW, OLD, CASH])
        for i, k in enumerate(("seller", "base", "downside"), start=1):
            t[i][0].set_color(CCOL[k])
        hd = tx(f"At the asking price of {m(Dd['ask'], 0)}", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: sold after five years at 14 times adjusted EBITDA", size=12)
        beat(self,
             f"<bookmark mark='a'/> The returns, sold after five years at {Dd['kw']['exit_multiple']:.0f} times EBITDA. "
             f"Even the seller's case earns the fund about {100 * Dd['runs']['seller']['irr']:.0f} per cent a year at the "
             f"asking price, short of the {100 * Dd['hurdle']:.0f} it needs. <bookmark mark='b'/> The base case, "
             f"{100 * Dd['runs']['base']['irr']:.0f} per cent. <bookmark mark='c'/> The downside loses money. The last "
             "column is the useful one: the most the fund could pay and still earn its hurdle, about "
             f"{Dd['max_price']['seller']:,.0f} million dollars if it believed the seller, and "
             f"{Dd['max_price']['base']:,.0f} million on its own base case.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3]])

    def lesson_(self):
        Dd = R["deal"]
        lesson(self, "The model and the debt",
               [("run cases, not a forecast: the seller's, a base, a downside", CHECK),
                ("lenders size the loan on adjusted EBITDA; the cash pays it", FOUND),
                ("the downside must survive the covenant", CASH),
                (f"the base case supports about {m(Dd['max_price']['base'], 0)}, not {m(Dd['ask'], 0)}", NEW)],
               "So: <bookmark mark='a'/> run cases, not a single forecast. <bookmark mark='b'/> Lenders size the loan on "
               "the adjusted number, but cash pays it. <bookmark mark='c'/> The downside, not the base case, decides "
               "whether the debt is safe. <bookmark mark='d'/> And on the buyer's own base case, the price that earns its "
               f"return is about {Dd['max_price']['base']:,.0f} million dollars, not {Dd['ask']:,.0f}.")
