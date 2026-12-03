from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


class Model(VoiceoverScene):
    def construct(self):
        card(self, 4, "The company model", "What drives a retailer's sales, and what would change them?",
             "Chapter four. The company model. What drives a retailer's sales, and what would change them?",
             lit=("dollar", "change"))
        self.drivers()
        self.since()
        self.page()
        self.cases()
        self.sense()
        self.lesson_()

    def drivers(self):
        M = R["model"]
        y = 2025
        eq = VGroup(tx(f"{M['tx'][y]:,.1f}m", 40, CORE, bold=True), tx("transactions", 16, CORE)).arrange(DOWN, buff=0.1)
        x_ = tx("×", 40, WHITE)
        tk = VGroup(tx(f"${M['ticket'][y]:.2f}", 40, NEW, bold=True), tx("average ticket", 16, NEW)).arrange(DOWN, buff=0.1)
        eqs = tx("=", 40, WHITE)
        ss = VGroup(tx(bn(M["store_sales"][y], 1), 40, LIVE, bold=True), tx("sales through the stores and website", 16, LIVE)
                    ).arrange(DOWN, buff=0.1)
        row = VGroup(eq, x_, tk, eqs, ss).arrange(RIGHT, buff=0.6).move_to([0, 2.0, 0])
        icons = [draw.cart(1.1), draw.price_tag(f"${M['ticket'][y]:.0f}", 1.1, NEW), draw.shop(1.4)]
        for ic, tgt in zip(icons, (eq, tk, ss)):
            ic.scale_to_fit_height(min(ic.height, 1.0)).next_to(tgt, DOWN, buff=0.3).set_x(tgt.get_x())
        tot = M["sales25"]
        L, x0, yb = 11.0, -5.5, -1.5
        a = Rectangle(width=L * M["store_sales"][y] / tot, height=0.5, stroke_width=0, fill_color=LIVE, fill_opacity=0.9)
        a.move_to([x0 + a.width / 2, yb, 0])
        a.grow = LEFT
        b = Rectangle(width=L * M["base"].other / tot, height=0.5, stroke_width=0, fill_color=OLD, fill_opacity=0.9)
        b.move_to([x0 + a.width + b.width / 2, yb, 0])
        b.grow = LEFT
        al = tx(f"stores and website {bn(M['store_sales'][y], 1)}", 14, LIVE, bold=True).next_to(a, DOWN, buff=0.1).align_to(a, LEFT)
        bl = tx(f"HD Supply, SRS, GMS {bn(M['base'].other, 1)}", 14, OLD, bold=True).next_to(b, UP, buff=0.1).align_to(b, RIGHT)
        rest = tx(f"+ {bn(M['base'].other, 1)} from HD Supply and SRS = {bn(M['sales25'], 1)}", 20, OLD).move_to([0, -2.6, 0])
        src = source("The Home Depot, Form 10-K for fiscal 2025, 'Selected Sales Data'; this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> A model starts by breaking sales into the few numbers that drive them. A retailer's "
             f"are simple. In fiscal 2025 The Home Depot rang up {M['tx'][y]:,.1f} million customer transactions, "
             f"<bookmark mark='b'/> at an average ticket of {M['ticket'][y]:.2f} dollars. <bookmark mark='c'/> Multiply, "
             f"and you get {M['store_sales'][y]:.0f} billion dollars through the stores and the website. "
             f"<bookmark mark='d'/> The rest, about {M['base'].other:.0f} billion, came from the businesses that sell to "
             "contractors and are not counted in those transactions: HD Supply, SRS and GMS.",
             base=[src], steps=[[eq, icons[0]], [VGroup(x_, tk), icons[1]], [VGroup(eqs, ss), icons[2], a, al], [rest, b, bl]])

    def since(self):
        M = R["model"]
        ys = sorted(M["tx"])
        b = ys[0]
        ser = {"average ticket": ({float(y): 100 * M["ticket"][y] / M["ticket"][b] for y in ys}, NEW),
               "store sales": ({float(y): 100 * M["store_sales"][y] / M["store_sales"][b] for y in ys}, LIVE),
               "transactions": ({float(y): 100 * M["tx"][y] / M["tx"][b] for y in ys}, CORE)}
        ch = line_chart(ser, x=(b, 2025), y=(80, 170), xticks=list(range(b, 2026, 2)) + [2025], yticks=[80, 100, 120, 140, 160],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel=f"fiscal {b} = 100",
                        width=8.2, height=4.2, center=(-1.0, -0.4), nudge={"store sales": 0.18, "average ticket": -0.12})
        src = source("The Home Depot, Forms 10-K for fiscal 2018 to 2025, 'Selected Sales Data'", size=12)
        t0, t1 = M["tx"][b], M["tx"][2025]
        k0, k1 = M["ticket"][b], M["ticket"][2025]
        beat(self,
             f"<bookmark mark='a'/> Since fiscal {b}, the two drivers have told very different stories. Transactions: "
             f"{t0:,.0f} million then, {t1:,.0f} million in 2025, up only {100 * (t1 / t0 - 1):.0f} per cent, with a jump in "
             "the first pandemic year that has since been given back. <bookmark mark='b'/> The average ticket: from "
             f"{k0:.2f} dollars to {k1:.2f}, up {100 * (k1 / k0 - 1):.0f} per cent. Nearly all the growth in what the stores "
             "sell has come from each visit costing more, through dearer products and higher prices, not from more "
             "visits. <bookmark mark='c'/> An analyst who knows that asks a sharper question: what happens to the ticket "
             "when prices stop rising?",
             base=[ch.frame, src], steps=[VGroup(ch.lines["transactions"], ch.labels["transactions"]),
                                          VGroup(ch.lines["average ticket"], ch.labels["average ticket"]),
                                          VGroup(ch.lines["store sales"], ch.labels["store sales"])])

    def page(self):
        M = R["model"]
        B = M["base"]
        vals = [["fiscal 2025", "", "driver"],
                ["transactions", f"{B.transactions:,.0f}m", "visits"],
                ["average ticket", f"${B.ticket:.2f}", "price x mix"],
                ["store sales", bn(B.store_sales, 1), "= tx x ticket"],
                ["other sales", bn(B.other, 1), "acquisitions"],
                ["net sales", bn(B.sales, 1), "the sum"],
                ["gross margin", f"{100 * B.gross_margin:.1f}%", "buying, freight"],
                ["operating income", bn(B.operating_income, 1), f"{M['om25']:.1f}% of sales"]]
        sheet = draw.spreadsheet(3, len(vals), 7.2, 4.6, values=vals).move_to([-1.2, -0.3, 0])
        note = VGroup(tx("then: the balance sheet", 16, OLD), tx("and the cash flow", 16, OLD),
                      tx("each line a driver", 16, OLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([4.9, -0.3, 0])
        src = source("The Home Depot, Form 10-K for fiscal 2025 and its quarterly filings (SEC company facts); this series' model", size=12)
        beat(self,
             "<bookmark mark='a'/> On one page, the model of fiscal 2025. Transactions times ticket gives store sales; add "
             f"the other businesses and you have net sales of {B.sales:.1f} billion. <bookmark mark='b'/> Out of that, a "
             f"gross margin of {100 * B.gross_margin:.1f} per cent after the cost of the goods, and an operating income of "
             f"{B.operating_income:.1f} billion, {M['om25']:.1f} per cent of sales, after the stores' wages, rents and the "
             "rest. A full model carries on into the balance sheet and the cash flow, every line tied to a driver, so "
             "that changing one assumption changes everything it should.",
             base=[src], steps=[sheet, note])

    def cases(self):
        M = R["model"]
        S, C = M["scenarios"], M["cases"]
        rows = [["fiscal 2026", "transactions", "ticket", "other sales", "net sales", "growth", "operating income"]]
        for k in ("bear", "base", "bull"):
            c, s = C[k], S[k]
            rows.append([k, f"{100 * c['transactions']:+.1f}%", f"{100 * c['ticket']:+.1f}%", f"{100 * c['other']:+.0f}%",
                         bn(s["sales"], 1), f"{s['growth']:+.1f}%", bn(s["operating_income"], 1)])
        t = ctable(rows, col_x=[-6.4, -4.4, -2.4, -0.6, 1.4, 3.3, 5.0], top=1.6, row_h=0.75, size=17,
                   colors=[NEW, CORE, NEW, OLD, LIVE, WHITE, CASH])
        for i, col in enumerate((DEAD, NEW, LIVE), start=1):
            t[i][0].set_color(col)
        g = tx(f"the company's guidance: {get('hd62.g26_lo'):.1f}% to {get('hd62.g26_hi'):.1f}% in February; about "
               f"{get('hd62.g26_nov'):.1f}% in November", 17, CORE).move_to([0, -1.9, 0])
        tag = estimate_tag("the Works: this series' assumptions (wk62.*), with ranges in the Register", size=12)
        beat(self,
             "<bookmark mark='a'/> A model's job is not to be right; it is to show what you would have to believe. Three "
             "cases for fiscal 2026. In the bear case, two per cent fewer visits, a ticket up one per cent, and the "
             f"acquired businesses growing {100 * C['bear']['other']:.0f} per cent: sales up {S['bear']['growth']:.1f} per "
             f"cent. <bookmark mark='b'/> In the base case, sales up {S['base']['growth']:.1f}. <bookmark mark='c'/> In the "
             f"bull case, {S['bull']['growth']:.1f}. <bookmark mark='d'/> The company's own guidance, "
             f"{get('hd62.g26_lo'):.1f} to {get('hd62.g26_hi'):.1f} per cent in February and about "
             f"{get('hd62.g26_nov'):.1f} by November, sits near the base case. The cases are this series' assumptions, "
             "each with a range in the Register.",
             base=[tag, t[0]], steps=[t[1], t[2], t[3], g])

    def sense(self):
        B = R["model"]["base"]
        c = stat_cards([(bn(B.store_sales / 100, 2), "of sales for each point of ticket or transactions", NEW),
                        (bn(B.sales / 100, 2), "of operating income for each point of margin", CASH),
                        (bn(B.other * 0.10, 1), "of sales for ten points of growth in the acquired businesses", OLD)],
                       y=0.4, size=34, span=12.4)
        tag = estimate_tag("this series' arithmetic on fiscal 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> And it shows which assumption matters. Each point of growth in the ticket or in "
             f"transactions is worth about {B.store_sales / 100:.2f} billion dollars of sales. <bookmark mark='b'/> Each "
             f"point of operating margin is worth about {B.sales / 100:.2f} billion of operating income. "
             f"<bookmark mark='c'/> Ten points of growth in the acquired businesses, about {B.other * 0.10:.1f} billion of "
             "sales. So the argument about this company is an argument about its stores' visits and tickets, and its "
             "margin; the analyst's time should follow the sensitivity.",
             base=[tag], steps=list(c))

    def lesson_(self):
        lesson(self, "The company model",
               [("break sales into drivers: transactions times ticket", CORE),
                ("since 2016 the ticket did the growing, not the visits", NEW),
                ("a model shows what you must believe, case by case", LIVE),
                ("spend the time where the sensitivity is", CASH)],
               "So: <bookmark mark='a'/> a model breaks sales into the drivers you can check: here, visits and the ticket. "
               "<bookmark mark='b'/> It shows that for years the ticket did the growing. <bookmark mark='c'/> Its cases "
               "say what you would have to believe for each outcome. <bookmark mark='d'/> And its sensitivities say where "
               "to spend the next week of work.",
               tag="the Works; this series' reading")
