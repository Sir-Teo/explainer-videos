from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: price a class", "One price for everyone, or a high price and a lot of aid?",
             "Chapter one. Run it. You set the price of a private college with a thousand places and six thousand applicants. "
             "You want money, and you want a strong class, because the rankings reward it. You can have more of one only by "
             "giving up some of the other, unless you find a cleverer way to price.", lit=("dollar", "moat"))
        self.applicants()
        self.oneprice()
        self.frontier()
        self.schemes()
        self.merit()
        self.cheap()
        self.lesson()

    def applicants(self):
        U = R["run"]
        crowd = draw.crowd(60, h=0.32, color=STUDENT, cols=20).move_to([0, 2.0, 0])
        g = VGroup(tx(f"{U['n']:,} applicants for {U['seats']:,} places", 22, WHITE, bold=True),
                   tx("each differs in ability and in family income", 18, STUDENT),
                   tx("what a year is worth to them rises with both", 18, COLLEGE),
                   tx(f"educating one student costs you {usd(U['cost'])} a year", 18, OUT)).arrange(DOWN, buff=0.25).move_to([0, -0.6, 0])
        tag = estimate_tag("the Works: a simulated class (explainer/industry/works/university.py)", size=12)
        beat(self,
             "<bookmark mark='a'/> The college lives in the Works, the simulated companies these films build in code, so "
             f"every applicant here is a made-up student with an ability and a family income. {U['n']:,} of them apply for "
             f"{U['seats']:,} places. <bookmark mark='b'/> They differ in ability and in what their families earn, "
             "<bookmark mark='c'/> and what a year at your college is worth to each of them rises with both. "
             f"<bookmark mark='d'/> Teaching a student costs you about {U['cost']:,.0f} dollars a year. When more want to come "
             "than you have places, you take the ablest. Now choose how to price. One price for everyone, as a shop does? A "
             "high list price, with aid for each family that cannot pay it? Or that list price with aid for the ablest "
             "students, whatever their families earn? Pause, and pick one.",
             base=[tag], steps=[crowd, g[0], VGroup(g[1], g[2]), g[3]])

    def oneprice(self):
        U = R["run"]
        fr = [(p, a, r) for p, a, r in U["front"] if p <= 52_500]
        rev = {p / 1000: r / 1e6 for p, a, r in fr}
        abl = {p / 1000: a for p, a, r in fr}
        c1 = line_chart({"revenue": (rev, COLLEGE)}, x=(15, 52.5), y=(0, 60), xticks=[15, 25, 35, 45], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"${v:.0f}k", yfmt=lambda v: f"${v:.0f}m", ylabel="tuition revenue a year", width=4.6, height=3.4,
                        center=(-3.6, -0.6))
        c2 = line_chart({"ability": (abl, STUDENT)}, x=(15, 52.5), y=(0.5, 1.6), xticks=[15, 25, 35, 45], yticks=[0.6, 1.0, 1.4],
                        xfmt=lambda v: f"${v:.0f}k", yfmt=lambda v: f"{v:.1f}", ylabel="the class's average ability (s.d.)", width=4.6,
                        height=3.4, center=(3.0, -0.6))
        hd = tx("One price for everyone, from $15,000 to $52,500 a year", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works", size=12)
        b, ch = U["schemes"]["one price, $52,500"], U["schemes"]["one price, $35,000"]
        beat(self,
             "<bookmark mark='a'/> If you picked one price for all: as you raise it, revenue rises, up to about "
             f"{b['revenue'] / 1e6:.0f} million dollars at {b['list']:,.0f} a year. <bookmark mark='b'/> But the class gets "
             "weaker: the able students from poorer families can no longer come, and you fill the places with whoever can "
             "pay. At that price almost no one in the class comes from a lower-income family.",
             base=[c1.frame, c2.frame, hd, tag], steps=[VGroup(c1.lines["revenue"], c1.labels["revenue"]),
                                                        VGroup(c2.lines["ability"], c2.labels["ability"])])

    def frontier(self):
        U = R["run"]
        fr = [(p, a, r) for p, a, r in U["front"] if p <= 52_500]
        pts = {a: r / 1e6 for p, a, r in fr}
        ch = line_chart({"one price for all": (pts, MARKET)}, x=(0.8, 1.6), y=(0, 60), xticks=[0.8, 1.0, 1.2, 1.4, 1.6], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{v:.1f}", yfmt=lambda v: f"${v:.0f}m", ylabel="tuition revenue a year",
                        xlabel="the class's average ability (s.d. above the applicants' mean)", width=8.0, height=4.0, center=(-1.4, -0.4))
        S = U["schemes"]
        m1 = marker(ch.ax, S["list and need-based aid"]["ability"], S["list and need-based aid"]["revenue"] / 1e6,
                    "list price with need-based aid", AID, side=UP)
        m2 = marker(ch.ax, S["list, need and merit aid"]["ability"], S["list, need and merit aid"]["revenue"] / 1e6,
                    "plus merit aid", COLLEGE, side=DOWN)
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works", size=12)
        n = S["list and need-based aid"]
        beat(self,
             "<bookmark mark='a'/> Plot the class you get against the money you get. A single price gives you this curve: "
             "more of one means less of the other. <bookmark mark='b'/> If you picked the high list price with aid for need, "
             f"you publish {U['list']:,.0f} dollars and bring every family that cannot pay it down to half its income. You get "
             f"{n['revenue'] / 1e6:.1f} million dollars and a class as strong as at a single price of 35 thousand: a point "
             "above the curve, which no single price can reach. <bookmark mark='c'/> And if you added merit aid, you buy a "
             "slightly stronger class for a little less money.",
             base=[ch.frame, tag], steps=[VGroup(L["one price for all"], Lb["one price for all"]), m1, m2])

    def schemes(self):
        U = R["run"]
        S = U["schemes"]
        rows = [["", "revenue", "ability", "lower-income", "pay the list", "average discount"]]
        cols = [None]
        for k in ("one price, $35,000", "one price, $52,500", "list and need-based aid", "list, need and merit aid", "list and merit aid only"):
            v = S[k]
            rows.append([k, f"${v['revenue'] / 1e6:.1f}m", f"{v['ability']:.2f}", f"{100 * v['poor_share']:.0f}%",
                         f"{100 * v['paying_list']:.0f}%", f"{100 * v['discount']:.0f}%"])
            cols.append([WHITE, COLLEGE, STUDENT, AID, MARKET, OUT])
        t = table(rows, col_x=[-6.4, -2.0, -0.3, 1.3, 3.2, 5.0], top=1.8, row_h=0.7, size=16, colors=cols)
        tag = estimate_tag(f"the Works: the list price is {usd(U['list'])}; need-based aid down to {100 * U['efc']:.0f}% of family income", size=12)
        n = S["list and need-based aid"]
        beat(self,
             "<bookmark mark='a'/> Here are all the choices side by side. <bookmark mark='b'/> One price at 35 thousand fills "
             "the class with able students and loses money. <bookmark mark='c'/> One price at the revenue-maximizing 52 "
             "thousand earns the most and gets the weakest, richest class. <bookmark mark='d'/> The list price with "
             f"need-based aid earns a little less, keeps a strong class, and brings in {100 * n['poor_share']:.0f} per cent "
             "from lower-income families; only about one student in four pays the list price. <bookmark mark='e'/> With merit "
             "aid added, nobody pays the list. <bookmark mark='f'/> With merit aid alone, the class is smaller and richer, "
             "and the discount smaller too.",
             base=[t[0], tag], steps=[VGroup()] + list(t[1:]))

    def merit(self):
        U = R["run"]
        S = U["schemes"]
        a, b = S["list and need-based aid"], S["list, need and merit aid"]
        c = stat_cards([(f"+{b['ability'] - a['ability']:.2f} s.d.", "a stronger class, from merit aid", STUDENT),
                        (f"-${(a['revenue'] - b['revenue']) / 1e6:.1f}m", "the cost in revenue", OUT),
                        (f"{100 * a['poor_share']:.0f}% to {100 * b['poor_share']:.0f}%", "lower-income students", AID)], y=0.5, size=36, span=12.4)
        tag = estimate_tag("the Works; why colleges pay it is this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Merit aid buys a stronger class, <bookmark mark='b'/> at a cost of "
             f"{(a['revenue'] - b['revenue']) / 1e6:.1f} million dollars a year, <bookmark mark='c'/> and some of the places "
             "go from poorer students to abler, richer ones. Why pay it? Because rankings reward the class's test scores, and "
             "a higher ranking draws more applicants willing to pay. Merit aid is a bid for position: money spent to look "
             "better next year.",
             base=[tag], steps=list(c))

    def cheap(self):
        U = R["run"]
        c_ = U["cheap"]
        loss = c_["enrolled"] * U["cost"] - c_["revenue"]
        c = stat_cards([(f"{c_['ability']:.2f} s.d.", "the class's ability at $20,000", STUDENT),
                        (f"${c_['revenue'] / 1e6:.0f}m", "tuition revenue", COLLEGE),
                        (f"-${loss / 1e6:.0f}m", f"against costs of ${U['cost'] / 1000:.0f},000 a student", OUT)], y=0.5, size=36, span=12.4)
        tag = estimate_tag("the Works; who fills the gap is this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> One more choice you might have made: charge everyone twenty thousand dollars. Nearly five "
             "thousand want to come, and you pick the ablest class of all. <bookmark mark='b'/> But tuition brings in only "
             f"{c_['revenue'] / 1e6:.0f} million dollars, <bookmark mark='c'/> and teaching a thousand students costs "
             f"{c_['enrolled'] * U['cost'] / 1e6:.0f} million. Someone else must pay the difference: a state, for a public "
             "university, or an endowment and donors, for a rich private one. A cheap, selective college is a subsidized "
             "college.",
             base=[tag], steps=list(c))

    def lesson(self):
        lines = [("a college sells a place in a class, and the class is part of the product", STUDENT),
                 ("a high list price with aid charges each family closer to what it can pay", AID),
                 ("so few pay the list, and the discount is large", COLLEGE),
                 ("merit aid is a bid for the students who lift the ranking", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> A college sells a place in a class, and the class itself is part of the product. "
             "<bookmark mark='b'/> A high list price with aid charges each family closer to what it can pay, "
             "<bookmark mark='c'/> so few pay the list and the average discount is large. <bookmark mark='d'/> And merit aid "
             "is a bid for the students who lift the ranking.",
             base=[head("Run it: price a class"), tag], steps=list(g))
