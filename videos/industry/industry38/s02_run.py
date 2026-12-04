from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: a publisher's ad load", "You run an app that lives on ads. How many should each page carry?",
             "Chapter one. Run it. You run an app paid for by advertising. Every page your users see can carry ads, and "
             "each one you add earns money today and costs you some users tomorrow.", lit=("unit", "dollar"))
        self.app()
        self.market()
        self.per_page()
        self.pose()
        self.first_year()
        self.users()
        self.total()
        self.lesson()

    def app(self):
        P = R["run"]["pub"]
        phone = draw.feed_phone(3.4, posts=5, ad_every=3).move_to([-3.8, -0.2, 0])
        c = VGroup(*[VGroup(tx(a, 28, col, bold=True), tx(b_, 14, GREY_A)).arrange(DOWN, buff=0.06, aligned_edge=LEFT) for a, b_, col in (
            (f"{P['users'] / 1e6:.0f} million", "users today", USER),
            (f"{P['pages']:.0f}", "pages each user sees a year", PUB),
            (f"+{100 * P['growth']:.0f}% / -{100 * P['churn']:.0f}%", "new users a year / users who leave, with no ads", PROFIT),
            (f"-{100 * P['annoy']:.1f}%", "more users leaving a year for each ad slot on a page", LOSS))]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([2.4, 0.0, 0])
        tag = estimate_tag("the Works: a publisher; every input is this series' assumption (explainer/industry/works/ads.py)", size=12)
        beat(self,
             "Here is your app. Like every business you run in these films, it belongs to the Works: a model, built in "
             "the open, whose every assumption you can change. "
             f"<bookmark mark='a'/> {P['users'] / 1e6:.0f} million people use it, <bookmark mark='b'/> each "
             f"seeing about {P['pages']:.0f} pages a year. <bookmark mark='c'/> With no ads at all it would grow: "
             f"{100 * P['growth']:.0f} per cent new users a year against {100 * P['churn']:.0f} per cent who drift away. "
             "<bookmark mark='d'/> But every ad slot you put on a page drives away another "
             f"{100 * P['annoy']:.1f} per cent of users a year. Ads are a tax on your users' patience.",
             base=[phone, tag], steps=list(c))

    def market(self):
        M = R["run"]["market"]
        ctr = [M["ctr1"] * M["decay"] ** k for k in range(4)]
        items = [(f"slot {k + 1}", 100 * c_, BID if k == 0 else GOOG, f"{100 * c_:.1f}% clicked") for k, c_ in enumerate(ctr)]
        rows = hbars(items, max_value=4.5, x0=-1.6, top=1.2, row=0.85, length=4.2, size=16, bar_h=0.5)
        hd = tx("Who buys your pages", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        side = VGroup(tx(f"{M['n']} advertisers", 26, STOCK, bold=True), tx("bid for each page", 15, GREY_A),
                      tx(f"${M['value']:.2f}", 26, STOCK, bold=True), tx("a typical click's worth to them", 15, GREY_A)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([4.4, 0.4, 0])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"Who buys your pages? <bookmark mark='a'/> About {M['n']} advertisers want each one, and a click is typically worth "
             f"about a dollar to them, more to some and less to others. <bookmark mark='b'/> The top ad slot is clicked "
             f"{100 * ctr[0]:.0f} times in a hundred. <bookmark mark='c'/> The second, {100 * ctr[1]:.1f}. "
             f"<bookmark mark='d'/> Each slot further down is seen less and clicked less, <bookmark mark='e'/> so it is worth less.",
             base=[rows.axis, hd, tag], steps=[side, rows[0], rows[1], rows[2], rows[3]])

    def per_page(self):
        Pg = R["run"]["page"]
        ks = [1, 2, 3, 4, 6, 8]
        items = [(f"{k} ad slot{'s' if k > 1 else ''}", 1000 * Pg[k]["revenue"], PROFIT, f"${1000 * Pg[k]['revenue']:.0f} per 1,000 pages; "
                  f"${Pg[k]['cpm']:.0f} per 1,000 ads") for k in ks]
        rows = hbars(items, max_value=140, x0=-1.2, top=2.0, row=0.75, length=3.6, size=15, bar_h=0.45)
        hd = tx("What a page earns, by the number of ad slots", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works: 4,000 auctions for each count of slots", size=12)
        beat(self,
             f"Run the auctions. <bookmark mark='a'/> With one ad slot, a thousand pages earn about "
             f"{1000 * Pg[1]['revenue']:.0f} dollars. <bookmark mark='b'/> Two slots earn more, <bookmark mark='c'/> and three, "
             f"{1000 * Pg[3]['revenue']:.0f}. <bookmark mark='d'/> Four, a little more again. <bookmark mark='e'/> Six, more "
             f"still. <bookmark mark='f'/> Eight, {1000 * Pg[8]['revenue']:.0f}. Each extra slot adds less, because it is clicked "
             f"less and sold to a weaker bidder: the price of a thousand ads falls from {Pg[1]['cpm']:.0f} dollars to "
             f"{Pg[8]['cpm']:.0f}.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def pose(self):
        g = VGroup(tx("Your choice: how many ad slots on each page?", 24, WHITE, bold=True),
                   tx("one: users barely notice", 19, USER),
                   tx("three or four: a middle course", 19, PROFIT),
                   tx("eight: every page full", 19, LOSS),
                   tx("Which earns the most over five years, not just this one?", 20, STOCK, bold=True)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.1, 0])
        tag = estimate_tag("the Works: five years of your app", size=12)
        beat(self,
             "Now the choice is yours, and it sets the page for five years. <bookmark mark='a'/> One slot keeps your users "
             "happy. <bookmark mark='b'/> Three or four is a middle course. <bookmark mark='c'/> Eight fills every page with "
             "ads. <bookmark mark='d'/> Every slot earns money this year and drives away users in every year after. Which "
             "earns the most over five years? Pause the film, and pick a number.",
             base=[tag], steps=[VGroup(g[0], g[1]), g[2], g[3], g[4]])

    def first_year(self):
        S = R["run"]["sweep"]
        ks = list(range(0, 9))
        ch = line_chart({"revenue in the first year, $m": ({k: S[k]["first"] / 1e6 for k in ks}, PROFIT)}, x=(0, 8), y=(0, 600),
                        xticks=ks, yticks=[0, 200, 400, 600], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}m",
                        ylabel="first year's revenue, by ad slots per page", width=8.4, height=4.2, center=(-1.0, -0.45))
        xl = tx("ad slots per page", 14, GREY_B).next_to(ch.ax, DOWN, buff=0.45)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "First, the short view. <bookmark mark='a'/> Judged on this year alone, more ads always win: revenue climbs from "
             f"{S[1]['first'] / 1e6:.0f} million dollars with one slot to {S[8]['first'] / 1e6:.0f} million with eight. A "
             "manager paid on this year's numbers fills the page.",
             base=[ch.frame, xl, tag], steps=[VGroup(*ch.lines.values(), *ch.labels.values())])

    def users(self):
        S = R["run"]["sweep"]
        ks = list(range(0, 9))
        ch = line_chart({"users after five years, millions": ({k: S[k]["last_users"] / 1e6 for k in ks}, USER)}, x=(0, 8), y=(0, 16),
                        xticks=ks, yticks=[0, 4, 8, 12, 16], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m",
                        ylabel="users after five years, by ad slots per page", width=8.4, height=4.2, center=(-1.0, -0.45))
        xl = tx("ad slots per page", 14, GREY_B).next_to(ch.ax, DOWN, buff=0.45)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> But look at the users. With no ads the app grows to "
             f"{S[0]['last_users'] / 1e6:.0f} million in five years. With three slots it shrinks a little, to "
             f"{S[3]['last_users'] / 1e6:.1f} million. With eight it falls to {S[8]['last_users'] / 1e6:.0f} million: the "
             "audience you are selling is leaving.",
             base=[ch.frame, xl, tag], steps=[VGroup(*ch.lines.values(), *ch.labels.values())])

    def total(self):
        S = R["run"]["sweep"]
        b = R["run"]["best"]
        ks = list(range(0, 9))
        ch = line_chart({"revenue over five years, $bn": ({k: S[k]["total"] / 1e9 for k in ks}, STOCK)}, x=(0, 8), y=(0, 2.6),
                        xticks=ks, yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.1f}bn",
                        ylabel="revenue over five years, by ad slots per page", width=8.4, height=4.2, center=(-1.0, -0.45))
        mk = marker(ch.ax, b, S[b]["total"] / 1e9, f"best: {b} slots, {bn(S[b]['total'] / 1e9, 2)}", STOCK, side=UP)
        xl = tx("ad slots per page", 14, GREY_B).next_to(ch.ax, DOWN, buff=0.45)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Add up five years. <bookmark mark='a'/> Revenue rises steeply with the first few slots, then flattens, then falls "
             f"as the audience drains away. <bookmark mark='b'/> Three or four slots do best, about {S[b]['total'] / 1e9:.2f} "
             f"billion dollars; eight earn {S[8]['total'] / 1e9:.2f}. The long-run answer is fewer ads than the short-run one, "
             "and every ad-funded business lives inside that tension.",
             base=[ch.frame, xl, tag], steps=[VGroup(*ch.lines.values(), *ch.labels.values()), mk])

    def lesson(self):
        lines = [("each page is sold by auction, one ad slot at a time", BID),
                 ("each extra slot earns less: fewer clicks, weaker bidders", PROFIT),
                 ("ads cost users; users are the thing being sold", USER),
                 ("so the best ad load is a long-run choice", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "Four things the app taught. <bookmark mark='a'/> Each page is sold by auction, one slot at a time. "
             "<bookmark mark='b'/> Each extra slot earns less, clicked less and bought by a weaker bidder. "
             "<bookmark mark='c'/> Ads cost users, and users are what is being sold. <bookmark mark='d'/> So the best ad load "
             "is a long-run choice, and a manager paid on this year's numbers will choose too many.",
             base=[head("Run it: what the app taught")], steps=list(g))
