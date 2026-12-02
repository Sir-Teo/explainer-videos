from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: one company, five rule books", "What would the same steelmaker do under different rules?",
             "Chapter one. Run it. One steel company, one market, five rule books.", lit=("make", "dollar"))
        self.market_()
        self.books()
        self.capacity()
        self.prices()
        self.jobs()
        self.profit()
        self.lesson_()

    def market_(self):
        U = R["run"]
        d = U["demand"]
        ser = {"what buyers would take at cost": ({float(t): v for t, v in enumerate(d)}, NEW)}
        ch = line_chart(ser, x=(0, len(d) - 1), y=(0, 400), xticks=[0, 5, 10, 15, 20, 25, 29], yticks=[0, 100, 200, 300, 400],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.0f}", ylabel="steel demand, units a year",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        m = U["market"]
        mk = marker(ch.ax, m.boom_years, d[m.boom_years], f"the slump: -{100 * m.slump:.0f}%", DEAD, side=DOWN)
        tag = estimate_tag("the Works (works/regimes.py): every figure this series' assumption, with a range in the Register", size=12)
        beat(self,
             f"<bookmark mark='a'/> The market: a country building fast. Demand for steel grows {100 * m.boom:.0f} per cent a "
             f"year for {m.boom_years} years, <bookmark mark='b'/> then the building slows, demand drops by "
             f"{100 * m.slump:.0f} per cent, and it recovers only slowly. Our company starts with a quarter of the "
             "industry's capacity. The market is the same in every run; only the rules change.",
             base=[ch.frame, tag], steps=[ch.lines["what buyers would take at cost"], mk])

    def books(self):
        B = R["run"]["books"]
        rows = [["rule book", "cost of capital", "layoffs blocked", "who may add capacity", "state pays", "may close"]]
        ent = {"free": "anyone", "coordinated": "only incumbents", "subsidized": "local governments too",
               "licensed": "almost nobody"}
        for b in B:
            rows.append([b.name, f"{100 * b.rate:.0f}%", f"{100 * b.fire:.0f}%", ent[b.entry], f"{100 * b.subsidy:.0f}%",
                         "yes" if b.exit else "no"])
        t = ctable(rows, col_x=[-6.6, -3.2, -1.4, 0.4, 3.4, 5.2], top=1.8, row_h=0.62, size=15,
                   colors=[WHITE, CASH, OLD, NEW, LIVE, GREY_A])
        for i, b in enumerate(B, start=1):
            t[i][0].set_color(BOOKCOL[b.name])
        tag = estimate_tag("the Works: this series' assumptions, in the Register (wk61.*)", size=12)
        beat(self,
             "<bookmark mark='a'/> Five rule books. Each sets the cost of capital; the share of a layoff the company cannot "
             "make within a year; who may build new capacity; how much of it the state pays for; and whether idle plants "
             "may close. <bookmark mark='b'/> America: dear capital, easy layoffs, anyone may enter. Germany: cheaper "
             "capital, harder layoffs. Japan and Korea: cheap capital from main banks and the state, jobs for life, and "
             "new capacity only for the incumbents. China: the cheapest capital, subsidies, and local governments building "
             "plants. India before 1991: licences. <bookmark mark='c'/> Pause, and guess which rules give the most steel, "
             "the highest prices, and the most layoffs in the slump.",
             base=[t[0], tag], steps=[VGroup(), VGroup(*t[1:]), VGroup()])

    def capacity(self):
        U = R["run"]
        res = U["res"]
        ser = {k: ({float(t): v for t, v in enumerate(r["capacity"])}, BOOKCOL[k]) for k, r in res.items()}
        ser["demand at cost"] = ({float(t): v for t, v in enumerate(U["demand"])}, WHITE)
        ch = line_chart(ser, x=(0, 29), y=(0, 400), xticks=[0, 5, 10, 15, 20, 25, 29], yticks=[0, 100, 200, 300, 400],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.0f}", ylabel="the industry's capacity, units a year",
                        width=8.2, height=4.4, center=(-1.3, -0.35),
                        nudge={"China": 0.18, "Japan and Korea": 0.12, "America": -0.16, "Germany": 0.0,
                               "India (licences)": -0.1, "demand at cost": 0.05})
        tag = estimate_tag("the Works", size=12)
        i = res["India (licences)"]
        beat(self,
             "<bookmark mark='a'/> Capacity. Under America's and Germany's rules it follows demand: it grows in the boom, "
             "and plants close in the slump. <bookmark mark='b'/> Under Japan's and Korea's it grows faster on cheap "
             "capital, and no plant closes: it shrinks only as plants wear out. <bookmark mark='c'/> Under China's it "
             f"overshoots: for {U['cn_over_years']} years after the boom the industry could make more than buyers would "
             f"take even at cost, at worst {U['cn_over_peak']:.0f} per cent more. <bookmark mark='d'/> Under licences it "
             f"creeps up to {i['cap_end']:.0f} units, about {100 * U['in_ratio']:.0f} per cent of what buyers would "
             "take at cost: the country is short of steel.",
             base=[ch.frame, tag, ch.lines["demand at cost"], ch.labels["demand at cost"]],
             steps=[VGroup(*[VGroup(ch.lines[k], ch.labels[k]) for k in ("America", "Germany")]),
                    VGroup(ch.lines["Japan and Korea"], ch.labels["Japan and Korea"]),
                    VGroup(ch.lines["China"], ch.labels["China"]),
                    VGroup(ch.lines["India (licences)"], ch.labels["India (licences)"])])

    def prices(self):
        res = R["run"]["res"]
        c = R["run"]["market"].c
        items = [(k, r["price_after"], BOOKCOL[k], f"{r['price_after']:.2f}") for k, r in res.items()]
        rows = hbars(items, max_value=1.4, x0=0.4, top=1.6, row=0.72, length=5.0, size=18, bar_h=0.45)
        hd = tx(f"The price of steel after the boom (the cost of making it: {c:.2f})", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> The price after the boom. Under China's rules it averages {res['China']['price_after']:.2f}, "
             f"barely above the {c:.2f} it costs to make a unit: plenty of steel, cheap, and nobody earning on it. "
             f"<bookmark mark='b'/> Under licences it is {res['India (licences)']['price_after']:.2f}, twice the cost: scarce "
             "steel for everyone who needs it, and rich incumbents.",
             base=[rows.axis, hd, tag], steps=[VGroup(*rows[:4]), rows[4]])

    def jobs(self):
        res = R["run"]["res"]
        items = [(k, max(0.0, r["slump_job_cut"]), BOOKCOL[k],
                  f"{r['slump_job_cut']:.0f}%" if r["slump_job_cut"] >= 0 else "none: it hired") for k, r in res.items()]
        rows = hbars(items, max_value=20, x0=0.4, top=1.6, row=0.72, length=5.0, size=18, bar_h=0.45)
        hd = tx("Jobs cut in the three years after the boom", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Jobs. When the boom ends, America's rules let the industry cut about "
             f"{res['America']['slump_job_cut']:.0f} per cent of its jobs within three years; Germany's, "
             f"{res['Germany']['slump_job_cut']:.0f}; Japan's and Korea's, {res['Japan and Korea']['slump_job_cut']:.0f}, "
             f"keeping the rest on the payroll. China's industry, with the most idle capacity, cuts "
             f"{res['China']['slump_job_cut']:.0f}. <bookmark mark='b'/> Under licences, output never had room to fall: "
             "the shortage protects the jobs.",
             base=[rows.axis, hd, tag], steps=[VGroup(*rows[:4]), rows[4]])

    def profit(self):
        res = R["run"]["res"]
        rows = [["rule book", "our share at the end", "our profit after the cost of capital"]]
        for k, r in res.items():
            rows.append([k, f"{100 * r['own_share_end']:.0f}%", f"{r['pv']:+.0f}"])
        t = ctable(rows, col_x=[-5.6, -1.2, 2.6], top=1.8, row_h=0.65, size=17, colors=[WHITE, NEW, LIVE])
        for i, (k, r) in enumerate(res.items(), start=1):
            t[i][0].set_color(BOOKCOL[k])
            t[i][2].set_color(LIVE if r["pv"] > 0 else DEAD)
        tag = estimate_tag("the Works: discounted at each rule book's own cost of capital", size=12)
        beat(self,
             "<bookmark mark='a'/> And our company. Under America's rules, entrants dilute it to "
             f"{100 * res['America']['own_share_end']:.0f} per cent of the industry, and it earns a little over its cost of "
             f"capital. <bookmark mark='b'/> Under Japan's and Korea's it keeps a quarter of a bigger industry, but earns "
             f"less than its capital costs, even cheap capital. Under China's it shrinks to "
             f"{100 * res['China']['own_share_end']:.0f} per cent and loses money. Under licences it keeps its quarter and "
             "earns a fortune, from customers who have nowhere else to go.",
             base=[t[0], tag], steps=[VGroup(t[1], t[2]), VGroup(*t[3:])])

    def lesson_(self):
        lesson(self, "Run it: one company, five rule books",
               [("cheap capital and no exit build capacity, not profit", JP),
                ("subsidized entry builds more steel than buyers want", CN),
                ("licences make steel scarce and incumbents rich", IN),
                ("easy layoffs move the slump onto workers; hard ones onto the firm", US)],
               "So: <bookmark mark='a'/> cheap capital and no exit build capacity and market share, not profit. "
               "<bookmark mark='b'/> Subsidized entry builds more steel than buyers want, at prices near cost. "
               "<bookmark mark='c'/> Licences make steel scarce and incumbents rich. <bookmark mark='d'/> And the rules on "
               "layoffs decide who carries the slump: the workers, or the firm.")
