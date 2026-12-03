from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Memo(VoiceoverScene):
    def construct(self):
        card(self, 9, "The memo", "What does the buyer recommend, and what would change its mind?",
             "Chapter nine. The memo. A recommendation in two pages, and what would change it.", lit=("dollar", "change"))
        self.page()
        self.terms()
        self.returns()
        self.change()
        self.lesson_()

    def page(self):
        Mm, Dd, M, C = R["memo"], R["deal"], R["market"], R["checks"]
        rows = VGroup(
            tx("Recommendation: bid, but not at the asking price", 21, NEW, bold=True),
            tx(f"Price: up to {m(Mm['bid'], 0)}, {Mm['multiple']:.1f}x adjusted EBITDA, against {m(Dd['ask'], 0)} asked", 17, WHITE),
            tx(f"Debt: no more than {Mm['safe_lev']:.1f}x adjusted EBITDA", 17, WHITE),
            tx("Conditions: the large customer's renewal signed; the founder's contract and shares", 17, WHITE),
            tx(f"Why: a ${M['bottom_up']:.1f}bn market, {M['share']:.0f}% already won; new offices leave faster; "
               f"{m(C['qoe']['cash'])} of cash EBITDA, not {m(C['qoe']['adjusted'])}", 16, OLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, 0.1, 0])
        for x in rows:
            fit(x)
        tag = estimate_tag("the Works: the memo's numbers, computed", size=12)
        beat(self,
             "<bookmark mark='a'/> The memo fits on two pages, and its first line is the answer: bid, but not at the "
             f"asking price. <bookmark mark='b'/> Offer up to {Mm['bid']:,.0f} million dollars, about eleven times "
             "adjusted EBITDA, against the nearly six hundred asked. <bookmark mark='c'/> Borrow no more than five times, "
             "so the loan survives the downside. <bookmark mark='d'/> Make the "
             "large customer's renewal, and the founder's staying, conditions of the deal. <bookmark mark='e'/> And say "
             "why, in one line: a smaller market than the deck's, newer customers leaving faster, and a third less cash "
             "than the headline profit.",
             base=[tag], steps=list(rows))

    def terms(self):
        Mm = R["memo"]
        c = stat_cards([(m(Mm["bid"], 0), "the bid", NEW),
                        (f"{Mm['multiple']:.1f}x", "adjusted EBITDA", SELLER),
                        (f"{Mm['cash_multiple']:.1f}x", "cash EBITDA", FOUND),
                        (f"{Mm['safe_lev']:.1f}x", "the most debt", CASH)], y=0.4, size=36, span=12.4)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Notice what the bid is in the seller's terms: about eleven times adjusted EBITDA, which "
             "will look like an insult. <bookmark mark='b'/> In cash terms it is more than sixteen times what the business "
             "actually earns before interest and tax, a full price. "
             "<bookmark mark='c'/> The memo's job is to make the buyer's committee see the second number, and the "
             "seller's banker to see the first.",
             base=[tag], steps=[VGroup(c[0], c[1]), c[2], c[3]])

    def returns(self):
        Mm = R["memo"]
        rows = [["case", "return at the bid, with less debt", "the loan's limit"]]
        for k in ("seller", "base", "downside"):
            r = Mm["at_safe"][k]
            rows.append([CNAME[k], f"{100 * r['irr']:+.0f}% a year", "broken" if r["breach"] else f"held (worst {r['worst']:.1f}x)"])
        t = ctable(rows, col_x=[-5.6, -1.2, 2.8], top=1.6, row_h=0.8, size=18, colors=[WHITE, NEW, CASH])
        for i, k in enumerate(("seller", "base", "downside"), start=1):
            t[i][0].set_color(CCOL[k])
        hd = tx(f"At {m(Mm['bid'], 0)} with {Mm['safe_lev']:.1f}x of debt", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        a = Mm["at_safe"]
        beat(self,
             "<bookmark mark='a'/> Now rerun the cases at that price and that debt. The seller's case would earn about "
             f"{100 * a['seller']['irr']:.0f} per cent a year. <bookmark mark='b'/> The base case comes in just under the "
             f"{100 * R['deal']['hurdle']:.0f} the fund needs. <bookmark mark='c'/> And the downside gives back little more "
             "than the money put in, a poor result but not a broken loan. That is what a good bid looks like: it earns the "
             "return if the buyer's own view is right, and survives if it is wrong.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3]])

    def change(self):
        lines = [("a signed five-year renewal from the large customer: bid more", LIVE),
                 ("new cohorts' retention back above 85%: bid more", LIVE),
                 ("the large customer's own system goes live: walk away", FOUND),
                 ("a breach or a clearinghouse outage in the data room: walk away", FOUND)]
        lines_beat(self,
                   "<bookmark mark='a'/> The memo's last section says what would change its mind, so that the committee "
                   "knows which facts matter. A signed five-year renewal from the large customer: bid more. "
                   "<bookmark mark='b'/> Evidence that new customers' retention has recovered: bid more. "
                   "<bookmark mark='c'/> The large customer's own system going live: walk away. <bookmark mark='d'/> A "
                   "hidden breach, or a dependence nobody can replace: walk away.",
                   lines, "our reading")

    def lesson_(self):
        lesson(self, "The memo",
               [("lead with the answer: bid, at a price, with conditions", NEW),
                ("price it on cash, borrow for the downside", CASH),
                ("say why in one line", CHECK),
                ("say what would change your mind", FOUND)],
               "The memo, then, in four rules. <bookmark mark='a'/> Lead with the answer: bid, at a stated price, with conditions. "
               "<bookmark mark='b'/> Price it on cash and borrow for the downside. <bookmark mark='c'/> Say why in one "
               "line. <bookmark mark='d'/> And say what would change your mind.")
