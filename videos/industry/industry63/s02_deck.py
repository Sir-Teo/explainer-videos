from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Deck(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: the seller's deck", "What are the three things the deck does not say?",
             "Chapter one. Run it. The seller's deck, and the three things it does not say.", lit=("unit", "dollar"))
        self.growth()
        self.three()
        self.hidden()
        self.price()
        self.lesson_()

    def growth(self):
        b = R["target"]["book"]
        items = [(str(y), v, SELLER, m(v)) for y, v in zip(b["years"], b["revenue"])]
        bars = vbars(items, max_value=110, x0=-5.0, base_y=-2.2, width=0.9, gap=0.55, height=4.0, size=16)
        hd = tx(f"Revenue, $m: up {R['deck']['cagr']:.0f}% a year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        sl = draw.slide(2.6, "Strong, durable growth").move_to([4.6, 0.6, 0])
        tag = estimate_tag("the Works: the seller's presentation", size=12)
        beat(self,
             f"<bookmark mark='a'/> The deck's best chart: revenue from {b['revenue'][0]:.1f} million dollars in 2021 to "
             f"{b['revenue'][-1]:.1f} million in 2025, up {R['deck']['cagr']:.0f} per cent a year, every bar taller than "
             "the last. <bookmark mark='b'/> The caption says strong, durable growth. Diligence starts by asking where "
             "each dollar of that growth came from.",
             base=[hd, tag], steps=[bars, sl])

    def three(self):
        C, Q = R["checks"], R["checks"]["qoe"]
        rows = [("1", f"one customer is {C['concentration']['top']:.0f}% of revenue, and its contract ends in "
                      f"{C['concentration']['ends']}", FOUND),
                ("2", f"the newest offices leave fastest: {C['new_churn']:.0f}% in their first year, against "
                      f"{100 * (1 - R['target']['truth'].first_retain[0]):.0f}% for 2021's", FOUND),
                ("3", f"a third of 'adjusted EBITDA' is not cash: {m(Q['adjusted'])} becomes {m(Q['cash'])}", FOUND)]
        g = VGroup()
        for n, text, col in rows:
            box = RoundedRectangle(corner_radius=0.1, width=12.2, height=1.0, stroke_color=col, stroke_width=2.5,
                                   fill_color="#1A2130", fill_opacity=1)
            t = VGroup(tx(n, 28, col, bold=True), tx(text, 18, WHITE)).arrange(RIGHT, buff=0.45)
            fit(t, 11.6)
            t.move_to(box.get_left() + RIGHT * 0.35, aligned_edge=LEFT)
            g.add(VGroup(box, t))
        g.arrange(DOWN, buff=0.35).move_to([0, -0.2, 0])
        hd = tx("What the deck does not say", 22, FOUND, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: the target's ledger", size=12)
        beat(self,
             "Here are the three things, found in the data room. <bookmark mark='a'/> One. A single customer, a dental "
             f"service organization that owns many practices, now pays {C['concentration']['top']:.0f} per cent of all "
             f"revenue, up from {C['concentration']['top_then']:.0f} per cent in 2021, and its contract ends in "
             f"{C['concentration']['ends']}. <bookmark mark='b'/> Two. The offices won most recently leave fastest: "
             f"{C['new_churn']:.0f} per cent of 2025's new customers are expected to be gone within a year, against "
             f"{100 * (1 - R['target']['truth'].first_retain[0]):.0f} per cent of 2021's. <bookmark mark='c'/> Three. A "
             f"third of the adjusted EBITDA is not cash: take out costs called one-off that come every year, and the "
             f"development spending that is capitalized rather than expensed, and {Q['adjusted']:.1f} million becomes "
             f"{Q['cash']:.1f}.",
             base=[hd, tag], steps=list(g))

    def hidden(self):
        d, C = R["deck"], R["checks"]
        rows = [["the deck says", "measured how", "what it hides"],
                [f"net revenue retention {d['nrr']:.0f}%", "all of last year's customers, pooled", "the one customer's growth"],
                [f"churn {d['churn']:.0f}% a year", "every office, old and new, pooled", "the new cohorts' churn"],
                [f"{d['practices']:,.0f} practices", "a count of offices", "who pays the revenue"],
                [f"adjusted EBITDA {m(d['adjusted_ebitda'])}", "'one-offs' added back", "they recur; development is capitalized"]]
        t = ctable(rows, col_x=[-6.2, -1.9, 2.4], top=2.0, row_h=0.72, size=17, colors=[SELLER, OLD, FOUND])
        tag = estimate_tag("the Works: each deck figure and its definition", size=12)
        beat(self,
             "<bookmark mark='a'/> None of this is a lie on the page. Each number is a definition. Net revenue retention "
             "pools all of last year's customers, so the big customer's growth hides the small ones leaving. "
             "<bookmark mark='b'/> Churn pools every office, so the loyal old customers hide the restless new ones. The "
             "practice count is a count of offices, not of who pays the revenue. And adjusted EBITDA adds back costs "
             "described as one-offs, though there has been one every year.",
             base=[tag, t[0]], steps=[VGroup(t[1], t[2]), VGroup(t[3], t[4])])

    def price(self):
        Dd = R["deal"]
        items = [(CNAME[k], 100 * Dd["runs"][k]["irr"], CCOL[k], f"{100 * Dd['runs'][k]['irr']:+.0f}% a year")
                 for k in ("seller", "base", "downside")]
        rows = hbars([(n, v, c, lab) for n, v, c, lab in items], max_value=25, x0=0.4, top=1.2, row=0.85,
                     length=5.0, size=18, bar_h=0.5)
        hx = 0.4 + 5.0 * 100 * Dd["hurdle"] / 25
        hline_ = DashedLine([hx, 1.8, 0], [hx, -1.0, 0], color=WHITE, stroke_width=2)
        hl = tx(f"the {100 * Dd['hurdle']:.0f}% the fund needs", 15, WHITE).next_to(hline_, UP, buff=0.1)
        hd = tx(f"The equity's return at the asking price, {m(Dd['ask'], 0)}", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: five years, six turns of debt, sold at 14 times; chapter seven", size=12)
        beat(self,
             f"<bookmark mark='a'/> What these three things do to the price is chapter seven's subject, but here is the "
             f"answer. At the asking price, with the usual debt, the buyer's money earns about "
             f"{100 * Dd['runs']['seller']['irr']:.0f} per cent a year if everything in the seller's case comes true. "
             f"<bookmark mark='b'/> About {100 * Dd['runs']['base']['irr']:.0f} per cent in a base case built from the "
             f"ledger. <bookmark mark='c'/> And it loses money, {100 * Dd['runs']['downside']['irr']:.0f} per cent a "
             "year, if the big customer leaves, while the loan's limit on debt is broken. The fund needs "
             f"{100 * Dd['hurdle']:.0f}.",
             base=[hd, tag, rows.axis, hline_, hl], steps=[rows[0], rows[1], rows[2]])

    def lesson_(self):
        lesson(self, "Run it: the seller's deck",
               [("every number is true, and defined to flatter", SELLER),
                ("pooled averages hide the parts that are getting worse", FOUND),
                ("ask where each dollar of growth came from", CHECK),
                ("find the three things that change the price", NEW)],
               "So: <bookmark mark='a'/> a seller's deck is true number by number and flattering definition by definition. "
               "<bookmark mark='b'/> Averages pooled over everything hide the parts that are getting worse. "
               "<bookmark mark='c'/> The first question is where each dollar of growth came from. <bookmark mark='d'/> "
               "And the job is to find the few facts that change the price.")
