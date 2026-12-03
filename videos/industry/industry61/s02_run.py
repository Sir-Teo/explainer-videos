from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


def usd(v: float) -> str:
    """A price in the Works' units as dollars a tonne."""
    return f"${USD * v:,.0f}"


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: one company, five rule books", "Which country's rules would you build a steelmaker under?",
             f"Chapter one. Run it. You run Harbour Steel. One market, five rule books, and three choices to make.",
             lit=("make", "dollar"))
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
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="steel demand, million tonnes a year", width=8.2, height=4.2, center=(-1.0, -0.4))
        m = U["market"]
        mk = marker(ch.ax, m.boom_years, d[m.boom_years], f"the slump: -{100 * m.slump:.0f}%", DEAD, side=DOWN)
        tag = estimate_tag("the Works (works/regimes.py): every figure an assumption, with a range in the Register", size=12)
        beat(self,
             f"<bookmark mark='a'/> You run Harbour Steel, a steelmaker with blast furnaces on a harbour, in a country that is "
             "building fast. It owns a quarter of the country's capacity. A tonne of steel costs it "
             f"{usd(m.c)} in ore, coal and power, and a new tonne of yearly capacity costs {usd(m.k)} to build. For "
             f"fifteen years demand grows {100 * m.boom:.0f} per cent a year, as the country lays railways and puts up "
             f"flats. <bookmark mark='b'/> Then the building stops, demand falls by almost a third, and it recovers only "
             "slowly. The market is the same in every run; only the rules change.",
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
        tag = estimate_tag("the Works: assumptions, in the Register (wk61.*)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now the choice. You may build Harbour Steel under any of five rule books. Each sets what "
             "your money costs, how much of a layoff you cannot make within the year, who else may build mills, how much "
             "of a new plant the state pays for, and whether an idle plant may close. <bookmark mark='b'/> America's: dear "
             "money, easy layoffs, and anyone may enter. Germany's: cheaper money, harder layoffs. Japan's and Korea's: "
             "cheap money from main banks and the state, jobs for life, and new mills only for the firms already there. "
             "China's: the cheapest money, subsidies, and local governments building mills of their own. And India's "
             "before 1991: a licence for everything. <bookmark mark='c'/> Make three picks. Which rule book would you "
             f"choose to make Harbour Steel's owners richest? Which gives the country the most steel at the lowest price? And "
             "which keeps the most workers in their jobs when the boom ends? Pause, and choose all three before the film "
             "runs them.",
             base=[t[0], tag], steps=[VGroup(), VGroup(*t[1:]), VGroup()])

    def capacity(self):
        U = R["run"]
        res = U["res"]
        ser = {k: ({float(t): v for t, v in enumerate(r["capacity"])}, BOOKCOL[k]) for k, r in res.items()}
        ser["demand at cost"] = ({float(t): v for t, v in enumerate(U["demand"])}, WHITE)
        ch = line_chart(ser, x=(0, 29), y=(0, 400), xticks=[0, 5, 10, 15, 20, 25, 29], yticks=[0, 100, 200, 300, 400],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="the industry's capacity, million tonnes a year",
                        width=8.2, height=4.4, center=(-1.3, -0.35),
                        nudge={"China": 0.18, "Japan and Korea": 0.12, "America": -0.16, "Germany": 0.0,
                               "India (licences)": -0.1, "demand at cost": 0.05})
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Here is what gets built. Under America's and Germany's rules, capacity follows demand: "
             "mills go up in the boom, and the worst of them close in the slump, because their owners can no longer pay "
             "for the money tied up in them. <bookmark mark='b'/> Under Japan's and Korea's, cheap money builds faster, and "
             "nothing closes: the industry shrinks only as old furnaces wear out. <bookmark mark='c'/> Under China's it "
             f"overshoots. For {U['cn_over_years']} years after the boom the country can make more steel than buyers would "
             "take even at cost, because local governments kept adding mills whatever the price. <bookmark mark='d'/> And "
             f"under licences capacity creeps up to about half of what buyers want: the country is short of steel.",
             base=[ch.frame, tag, ch.lines["demand at cost"], ch.labels["demand at cost"]],
             steps=[VGroup(*[VGroup(ch.lines[k], ch.labels[k]) for k in ("America", "Germany")]),
                    VGroup(ch.lines["Japan and Korea"], ch.labels["Japan and Korea"]),
                    VGroup(ch.lines["China"], ch.labels["China"]),
                    VGroup(ch.lines["India (licences)"], ch.labels["India (licences)"])])

    def prices(self):
        res = R["run"]["res"]
        c = R["run"]["market"].c
        items = [(k, r["price_after"], BOOKCOL[k], usd(r["price_after"])) for k, r in res.items()]
        rows = hbars(items, max_value=1.4, x0=0.4, top=1.6, row=0.72, length=5.0, size=18, bar_h=0.45)
        hd = tx(f"Steel's price after the boom, a tonne (it costs {usd(c)} to make)", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Your second pick: the most steel at the lowest price. That is China's rules, by a "
             f"distance. After the boom a tonne sells for {usd(res['China']['price_after'])}, barely above what it costs to "
             "make: a builder's paradise, and a steelmaker's nightmare, because nobody earns anything on all those "
             "furnaces. <bookmark mark='b'/> Licences give the opposite. Steel is scarce, a tonne costs about twice what "
             "it costs to make, and every railway and factory in the country pays the difference.",
             base=[rows.axis, hd, tag], steps=[VGroup(*rows[:4]), rows[4]])

    def jobs(self):
        res = R["run"]["res"]
        items = [(k, max(0.0, r["slump_job_cut"]), BOOKCOL[k],
                  f"{r['slump_job_cut']:.0f}%" if r["slump_job_cut"] >= 0 else "none: it hired") for k, r in res.items()]
        rows = hbars(items, max_value=20, x0=0.4, top=1.6, row=0.72, length=5.0, size=18, bar_h=0.45)
        hd = tx("Jobs cut in the three years after the boom", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Your third pick: the safest jobs. When the boom ends, America's rules let the industry "
             f"shed about {res['America']['slump_job_cut']:.0f} per cent of its workers within three years. Japan's and "
             "Korea's keep almost everyone on the payroll, and the companies pay for the idle hands. China's, with the "
             "most idle mills, cut the most. <bookmark mark='b'/> And under licences nobody is laid off at all: output "
             "never had room to fall, because the country was short of steel all along.",
             base=[rows.axis, hd, tag], steps=[VGroup(*rows[:4]), rows[4]])

    def profit(self):
        res = R["run"]["res"]
        rows = [["rule book", f"Harbour Steel's share at the end", "its profit over the cost of its capital"]]
        for k, r in res.items():
            rows.append([k, f"{100 * r['own_share_end']:.0f}%", f"{'+' if r['pv'] >= 0 else '-'}${abs(r['pv']):,.1f}bn"])
        t = ctable(rows, col_x=[-5.6, -1.2, 2.6], top=1.8, row_h=0.65, size=17, colors=[WHITE, NEW, LIVE])
        for i, (k, r) in enumerate(res.items(), start=1):
            t[i][0].set_color(BOOKCOL[k])
            t[i][2].set_color(LIVE if r["pv"] > 0 else DEAD)
        tag = estimate_tag("the Works: thirty years, discounted at each rule book's own cost of capital", size=12)
        beat(self,
             f"<bookmark mark='a'/> And your first pick, the owners. Under America's rules newcomers dilute Harbour Steel to an "
             "eighth of the industry, and it earns a little more than its money costs. Germany's are much the same. "
             f"<bookmark mark='b'/> Under Japan's and Korea's it keeps its quarter of a bigger industry, yet loses about "
             f"{abs(res['Japan and Korea']['pv']):.0f} billion dollars against even its cheap money. Under China's it shrinks "
             f"to a sliver and loses about {abs(res['China']['pv']):.0f} billion. And under licences it makes a fortune, "
             "about ninety billion dollars more than its capital costs, from customers who have nowhere else to go.",
             base=[t[0], tag], steps=[VGroup(t[1], t[2]), VGroup(*t[3:])])

    def lesson_(self):
        lesson(self, "Run it: no rule book wins all three",
               [("richest owners: licences, paid for by every buyer of steel", IN),
                ("most steel, cheapest: China's rules, paid for by the steelmakers", CN),
                ("safest jobs: licences and Japan's and Korea's, paid for by the firms", JP),
                ("easy layoffs move the slump onto the workers", US)],
               "<bookmark mark='a'/> Compare your three picks. The owners do best under licences, and every buyer of "
               "steel pays for it. <bookmark mark='b'/> The country gets the most steel, cheapest, under China's rules, and "
               "the steelmakers pay for that. <bookmark mark='c'/> The jobs are safest where the firms carry the slump. "
               "<bookmark mark='d'/> And where layoffs are easy, the workers carry it instead. No rule book wins all three. "
               "Every country in this film chose, on purpose or not, who would pay.",
               tag="the Works")
