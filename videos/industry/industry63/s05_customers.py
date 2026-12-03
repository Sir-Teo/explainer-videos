from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403

COH = {2021: "#9AA3B2", 2022: "#7EC8F5", 2023: "#7BD88F", 2024: "#F6C453", 2025: "#E8554E"}


class Customers(VoiceoverScene):
    def construct(self):
        card(self, 4, "Customers", "Who pays, who stays, and why?",
             "Chapter four. Customers. Who pays, who stays, and why?", lit=("unit", "moat"))
        self.concentration()
        self.cohort_curves()
        self.first_year()
        self.calls()
        self.lesson_()

    def concentration(self):
        b, t = R["target"]["book"], R["target"]["truth"]
        share = {float(y): 100 * d / r for y, d, r in zip(b["years"], t.dso, b["revenue"])}
        ser = {"the largest customer's share of revenue": (share, FOUND)}
        ch = line_chart(ser, x=(2021, 2026), y=(0, 30), xticks=[2021, 2022, 2023, 2024, 2025, 2026], yticks=[0, 10, 20, 30],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="per cent of revenue", width=8.0,
                        height=4.0, center=(-1.2, -0.4), label_end=False)
        end = DashedLine(ch.ax.c2p(2026, 0), ch.ax.c2p(2026, 30), color=FOUND, stroke_width=2)
        el = tx("its contract ends", 16, FOUND, bold=True).next_to(ch.ax.c2p(2026, 27), LEFT, buff=0.15)
        mk = marker(ch.ax, 2025, share[2025.0], f"{share[2025.0]:.0f}%", FOUND, side=UP)
        tag = estimate_tag("the Works: the target's customer ledger", size=12)
        beat(self,
             "<bookmark mark='a'/> First, who pays. The customer list has more than ten thousand offices, which sounds "
             "diversified. But rank the revenue by customer. One customer, a dental service organization, a company that "
             "owns a chain of offices, paid about one dollar in twelve in 2021 and more than one in five in 2025. "
             "<bookmark mark='b'/> Its contract comes up for renewal in 2026. Every buyer of a company asks for the "
             "revenue by customer; this is why.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["the largest customer's share of revenue"], mk), VGroup(end, el)])

    def cohort_curves(self):
        coh = R["checks"]["cohorts"]
        ser = {str(y): ({float(a): 100 * v for a, v in enumerate(curve)}, COH[y]) for y, curve in coh.items() if len(curve) > 1}
        ch = line_chart(ser, x=(0, 4), y=(60, 100), xticks=[0, 1, 2, 3, 4], yticks=[60, 70, 80, 90, 100],
                        xfmt=lambda v: f"year {int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of each year's new offices still customers",
                        width=8.0, height=4.2, center=(-1.0, -0.4), nudge={"2024": -0.1, "2023": 0.0})
        tag = estimate_tag("the Works: retention by cohort", size=12)
        r = R["target"]["truth"].first_retain
        beat(self,
             "<bookmark mark='a'/> Second, who stays. Group the offices by the year they signed, their cohort, and follow "
             f"each group. Of the offices won in 2021, {100 * r[0]:.0f} per cent were still customers a year later. "
             "<bookmark mark='b'/> Of those won in 2022, a few points fewer; in 2023, fewer again; and of 2024's, only about four "
             "in five. Each new cohort leaves faster than the last. A deck that shows one churn figure for everybody "
             "cannot show this.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["2021"], ch.labels["2021"]),
                                          VGroup(*[VGroup(ch.lines[k], ch.labels[k]) for k in ("2022", "2023", "2024")])])

    def first_year(self):
        t, d = R["target"]["truth"], R["deck"]
        items = [(f"won in {y}", 100 * (1 - r), COH[y], f"{100 * (1 - r):.0f}%") for y, r in zip(t.years, t.first_retain)]
        items.append(("the deck: every office, pooled", d["churn"], SELLER, f"{d['churn']:.0f}%"))
        rows = hbars(items, max_value=25, x0=0.4, top=1.8, row=0.62, length=5.0, size=17, bar_h=0.42)
        hd = tx("Share of an office cohort lost in its first year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works (2025's cohort: expected)", size=12)
        beat(self,
             "<bookmark mark='a'/> Put it the other way round, as churn, the share that leaves. About one in twelve of "
             "2021's new offices left within their first year; of 2025's, more than one in five are expected to. "
             f"<bookmark mark='b'/> The deck's single figure, {d['churn']:.0f} per cent, is true for all offices together, "
             "because the loyal old ones are most of them. But the future is made of new cohorts.",
             base=[hd, tag, rows.axis], steps=[VGroup(*rows[:-1]), rows[-1]])

    def calls(self):
        lines = [("the large customer: 'we are piloting our own system in two regions'", FOUND),
                 ("a small office that stayed: 'support answers the phone'", LIVE),
                 ("one that left: 'the new cloud product was cheaper and our patients book online'", CASH),
                 ("a former salesman: 'we discounted hard in 2024 to make the numbers'", OLD)]
        g = VGroup(*[tx(t, 17, c) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for x in g:
            fit(x)
        tag = estimate_tag("the Works: invented calls, like the company", size=12)
        beat(self,
             "Third, why. Numbers say who leaves; only people say why, so diligence calls customers, former customers and "
             "former staff. In the Works' invented world the calls find this. <bookmark mark='a'/> The large customer is "
             "piloting its own system in two regions. <bookmark mark='b'/> Small offices that stay value the support. "
             "<bookmark mark='c'/> Offices that left went to a cheaper cloud product that lets patients book online. "
             "<bookmark mark='d'/> And a former salesman says the newest offices were won with deep discounts, which may "
             "be why they leave.",
             base=[tag], steps=list(g))

    def lesson_(self):
        C = R["checks"]
        lesson(self, "Customers",
               [(f"rank revenue by customer: one pays {C['concentration']['top']:.0f}%", FOUND),
                ("follow cohorts: each new one leaves faster", CASH),
                ("a pooled churn rate hides both", SELLER),
                ("call the customers who left; they say why", CHECK)],
               "Four habits, then. <bookmark mark='a'/> Rank the revenue by customer, and here one pays a fifth. <bookmark mark='b'/> "
               "Follow the cohorts, and each new one leaves faster. <bookmark mark='c'/> A single churn rate for everybody "
               "hides both. <bookmark mark='d'/> And call the customers who left: they are the ones who will say why.")
