from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403

ORDER = [("13-1161", "market research analysts and marketing specialists", CORE),
         ("13-1111", "management analysts (consultants among them)", NEW),
         ("13-2051", "financial and investment analysts", LIVE),
         ("15-2051", "data scientists", BET),
         ("13-2041", "credit analysts", CASH),
         ("13-2054", "financial risk specialists", OLD),
         ("27-3023", "news analysts, reporters and journalists", DEAD),
         ("19-3011", "economists", PAPER)]


class Jobs(VoiceoverScene):
    def construct(self):
        card(self, 2, "The jobs", "Who is paid to analyse companies and industries?",
             "Chapter two. The jobs. Who is paid to analyse companies and industries?", lit=("unit", "dollar"))
        self.count()
        self.pay()
        self.who()
        self.same()
        self.lesson_()

    def count(self):
        J = R["jobs"]
        items = [(name, J[k]["employment"] / 1000, col, f"{J[k]['employment'] / 1000:,.0f}k") for k, name, col in ORDER]
        rows = hbars(items, max_value=950, x0=-0.6, top=2.2, row=0.56, length=5.2, size=15, bar_h=0.36)
        hd = tx("Employment in America, May 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("US Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025", size=12)
        J_ = {k: J[k]["employment"] / 1000 for k, _, _ in ORDER}
        beat(self,
             "<bookmark mark='a'/> The government counts them, roughly. In May 2025 America employed about "
             f"{J_['13-1161']:,.0f} thousand market research analysts and marketing specialists, and "
             f"{J_['13-1111']:,.0f} thousand management analysts, the category that holds most consultants. "
             f"<bookmark mark='b'/> {J_['13-2051']:,.0f} thousand financial and investment analysts, the people who study "
             f"companies for banks and funds; {J_['15-2051']:,.0f} thousand data scientists; and smaller groups: "
             f"{J_['13-2041']:,.0f} thousand credit analysts, {J_['13-2054']:,.0f} thousand risk specialists, "
             f"{J_['27-3023']:,.0f} thousand reporters and news analysts, and only {J_['19-3011']:,.0f} thousand "
             "economists. None of these categories is only about industries; together they are the trade's labour force.",
             base=[hd, src, rows.axis], steps=[VGroup(*rows[:2]), VGroup(*rows[2:])])

    def pay(self):
        J = R["jobs"]
        items = [(name, J[k]["median"] / 1000, col, f"${J[k]['median'] / 1000:,.0f}k") for k, name, col in ORDER]
        items.append(("all occupations", J["00-0000"]["median"] / 1000, GREYED, f"${J['00-0000']['median'] / 1000:,.0f}k"))
        rows = hbars(items, max_value=135, x0=-0.6, top=2.3, row=0.52, length=5.2, size=15, bar_h=0.34)
        hd = tx("Median annual wage, May 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("US Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The pay. The median wage across all American jobs was about "
             f"{J['00-0000']['median'] / 1000:.0f} thousand dollars. <bookmark mark='b'/> Financial analysts' median was "
             f"{J['13-2051']['median'] / 1000:.0f} thousand, management analysts' {J['13-1111']['median'] / 1000:.0f} "
             f"thousand, economists' {J['19-3011']['median'] / 1000:.0f} thousand, and reporters' "
             f"{J['27-3023']['median'] / 1000:.0f} thousand. The median hides the tail: the best-paid tenth of financial "
             f"analysts earned more than {J['13-2051']['p90'] / 1000:.0f} thousand, and the survey leaves out year-end "
             "bonuses, which matter most in finance.",
             base=[hd, src, rows.axis], steps=[rows[-1], VGroup(*rows[:-1])])

    def who(self):
        rows = [["the job", "who pays", "what they deliver"],
                ["sell-side research", "a bank or broker, out of trading and banking", "reports, ratings, a target price"],
                ["buy-side analysis", "a fund, out of its fees", "a decision: buy, sell, or wait"],
                ["strategy consulting", "the client", "a recommendation, in weeks"],
                ["corporate strategy", "the employer", "a plan; the next acquisition"],
                ["credit rating", "mostly the issuer (Part 49)", "a rating, meant to last a cycle"],
                ["antitrust economics", "agencies and litigants", "a market definition; testimony"],
                ["journalism", "readers and advertisers", "a story, and sometimes a scandal"]]
        t = ctable(rows, col_x=[-6.3, -2.4, 1.9], top=2.5, row_h=0.6, size=16, colors=[NEW, WHITE, OLD])
        tag = estimate_tag("this series' summary", size=12)
        beat(self,
             "<bookmark mark='a'/> Seven jobs do this work, and they differ most in who pays. <bookmark mark='b'/> A "
             "broker's analyst, the sell side, is paid by a bank whose income comes from trading and from companies' deals; "
             "a fund's analyst, the buy side, by the fund's fees; a consultant by the client. <bookmark mark='c'/> A "
             "company's own strategists answer to its managers; credit raters, as Part 49 showed, are mostly paid by the "
             "issuers they rate; antitrust economists by agencies and the parties to a merger; and journalists by readers "
             "and advertisers. Chapter seven asks what each payer does to the answer.",
             base=[tag, t[0]], steps=[VGroup(), VGroup(*t[1:4]), VGroup(*t[4:])])

    def same(self):
        rep = draw.research_report(1.3, "HOLD", stamp=NEW).move_to([-4.8, 0.2, 0])
        k = draw.newspaper(1.2).move_to([-1.6, 0.2, 0])
        lap = draw.laptop(2.0).move_to([1.6, 0.0, 0])
        ppl = VGroup(*[draw.person(0.9, c) for c in (CORE, LIVE, CASH)]).arrange(RIGHT, buff=0.15).move_to([4.8, 0.0, 0])
        labs = VGroup(tx("the company's own reports", 15, OLD).next_to(rep, DOWN, buff=0.3),
                      tx("filings: 10-K, 10-Q, 8-K", 15, OLD).next_to(k, DOWN, buff=0.3),
                      tx("public data", 15, OLD).next_to(lap, DOWN, buff=0.3),
                      tx("people", 15, OLD).next_to(ppl, DOWN, buff=0.3))
        tag = estimate_tag("this series' summary", size=12)
        beat(self,
             "<bookmark mark='a'/> But all seven read the same few things. <bookmark mark='b'/> What the company says in its "
             "filings: the annual report, the quarterly reports, and the short notices of anything material. "
             "<bookmark mark='c'/> What governments and others count: the Census Bureau's sales, the Labor Department's "
             "jobs, trade and price data. <bookmark mark='d'/> And what people say: customers, suppliers, competitors and "
             "former employees. The rest of this part takes them in that order.",
             base=[tag], steps=[VGroup(rep, labs[0]), VGroup(k, labs[1]), VGroup(lap, labs[2]), VGroup(ppl, labs[3])])

    def lesson_(self):
        J = R["jobs"]
        lesson(self, "The jobs",
               [(f"about {J['13-2051']['employment'] / 1000:,.0f} thousand financial analysts; many more consultants and "
                 "researchers", LIVE),
                ("paid well above the median job", NEW),
                ("seven jobs, told apart by who pays", CASH),
                ("one craft, on the same filings, data and people", CORE)],
               "So: <bookmark mark='a'/> a few hundred thousand people in America analyse companies for banks and funds, and "
               "far more do related work as consultants and researchers. <bookmark mark='b'/> They are paid well above the "
               "median job. <bookmark mark='c'/> Their jobs differ mostly in who pays them, <bookmark mark='d'/> and they "
               "share one craft, worked on the same filings, data and people.",
               tag="BLS, May 2025; this series' reading")
