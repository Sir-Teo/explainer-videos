from __future__ import annotations

from videos.industry.industry33.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: a distributor for a year", "Five billion dollars of medicines on a margin of four cents. How much do you stock?",
             "Chapter one. Run it. You run a regional drug wholesaler for a year: thousands of medicines bought from the "
             "makers, held in a warehouse, and delivered every day to hundreds of pharmacies.", lit=("unit", "make"))
        self.picture()
        self.dollar()
        self.money()
        self.choose()
        self.service()
        self.drop()
        self.lesson()

    def picture(self):
        U = R["run"]
        makers = VGroup(*[draw.factory(1.0) for _ in range(3)]).arrange(DOWN, buff=0.35).move_to([-5.4, 0.5, 0])
        wh = draw.warehouse(3.0, docks=5, trucks=1).move_to([0, 0.6, 0])
        shops = VGroup(*[draw.shop(0.7, color=DRUG) for _ in range(8)]).arrange_in_grid(4, 2, buff=0.25).move_to([5.2, 0.5, 0])
        a1 = Arrow([-4.6, 0.5, 0], [-1.7, 0.6, 0], color=GOODS, buff=0.1)
        a2 = Arrow([1.7, 0.6, 0], [4.2, 0.5, 0], color=DRUG, buff=0.1)
        t1 = tx("pallets, every week or two", 15, GOODS).next_to(a1, UP, buff=0.1)
        t2 = tx("totes, every day", 15, DRUG).next_to(a2, UP, buff=0.1)
        c = stat_cards([(f"${U['sales'] / 1e9:.0f}bn", "sales a year", ALL), (f"{100 * U['gm']:.1f}c", "kept of each dollar after the goods", GOOD)],
                       y=-2.2, size=30, span=8)
        tag = estimate_tag("the Works: a distributor with McKesson's margins and payment terms (explainer/industry/works/distributor.py)", size=12)
        beat(self,
             "The business is simple to draw. It lives in the Works, the model companies these films build in code, so that every "
             "choice can be tried; this one has McKesson's own margins and payment terms. <bookmark mark='a'/> Makers "
             "ship you pallets of medicine every week or two. "
             "<bookmark mark='b'/> You hold it in one warehouse. <bookmark mark='c'/> And every day your vans take small "
             "totes to pharmacies, a few boxes of this and a few of that, so that none of them needs a stockroom. "
             f"<bookmark mark='d'/> You sell {U['sales'] / 1e9:.0f} billion dollars a year and keep "
             f"{100 * U['gm']:.1f} cents of each dollar after paying the makers: McKesson's own gross margin.",
             base=[tag], steps=[VGroup(makers, a1, t1), wh, VGroup(shops, a2, t2), c])

    def dollar(self):
        U = R["run"]
        b = U["base"]
        parts = [("the medicines", 1 - U["gm"], GOODS), ("warehouse, vans, people", U["opex"], DRUG), ("operating profit", U["gm"] - U["opex"], GOOD)]
        bar = viz.bar_split(parts, 1.0, width=12.4, height=0.9).move_to([0, 1.3, 0])
        l0 = tx(f"{100 * parts[0][1]:.1f}c: the medicines", 20, GOODS, bold=True).next_to(bar[0], DOWN, buff=0.25)
        tail = parts[1][1] + parts[2][1]
        zoom = viz.bar_split(parts[1:], tail, width=8.0, height=0.9).move_to([0, -1.2, 0])
        guide = VGroup(DashedLine(bar[1].get_corner(DL), zoom.get_corner(UL), color=GREY_B, stroke_width=1.5),
                       DashedLine(bar[2].get_corner(DR), zoom.get_corner(UR), color=GREY_B, stroke_width=1.5))
        l1 = VGroup(tx(f"{100 * parts[1][1]:.1f}c", 20, DRUG, bold=True), tx("warehouse, vans, people", 14, GREY_A)).arrange(DOWN, buff=0.06).next_to(zoom[0], DOWN, buff=0.2)
        l2 = VGroup(tx(f"{100 * parts[2][1]:.1f}c", 20, GOOD, bold=True), tx("operating profit", 14, GREY_A)).arrange(DOWN, buff=0.06).next_to(zoom[1], DOWN, buff=0.2)
        cap = tx(f"the last {100 * tail:.1f} cents, magnified: about ${b['op'] / 1e6:.0f}m of operating profit", 17, WHITE, bold=True).to_edge(DOWN, buff=0.85)
        hd = tx("a dollar through the Works' distributor", 20, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works: McKesson's gross and operating margins, fiscal 2026", size=12)
        beat(self,
             f"Follow a dollar. <bookmark mark='a'/> {100 * parts[0][1]:.1f} cents goes straight to the maker of the "
             f"medicine. <bookmark mark='b'/> Magnify the rest. {100 * parts[1][1]:.1f} cents pays for the warehouse, the "
             f"vans, the drivers and the people who pick each order. <bookmark mark='c'/> {100 * parts[2][1]:.1f} cents is "
             "left. <bookmark mark='d'/> That sliver is the whole business. But a sliver of a very large number is still "
             "a large number: because you serve a whole region rather than one street, it comes to about "
             f"{b['op'] / 1e6:.0f} million dollars of operating profit.",
             base=[hd, tag], steps=[VGroup(bar[0], l0), VGroup(bar[1], guide, zoom[0], l1), VGroup(bar[2], zoom[1], l2), cap])

    def money(self):
        U = R["run"]
        b = U["base"]
        items = [("medicines on the shelves", b["inventory"] / 1e6, GOODS, m(b["inventory"])),
                 ("owed to you by pharmacies", b["receivables"] / 1e6, DRUG, m(b["receivables"])),
                 ("owed by you to the makers", -b["payables"] / 1e6, BAD, m(-b["payables"])),
                 ("money you need", b["capital"] / 1e6, GOOD, m(b["capital"]))]
        rows = hbars(items, max_value=800, x0=0.4, top=1.6, row=0.95, length=5.2, size=17, bar_h=0.5)
        hd = tx("the Works' distributor: money tied up at the end of the year", 20, WHITE, bold=True).to_edge(UP, buff=0.8)
        days = tx(f"stock {b['stock_days']:.0f} days; pharmacies pay in {U['recv']:.0f}; you pay makers in {U['pay']:.0f}", 17, GREY_A).to_edge(DOWN, buff=0.75)
        tag = estimate_tag("the Works: payment days are McKesson's, from its balance sheet at March 2026", size=12)
        beat(self,
             "Then the money. <bookmark mark='a'/> You hold about "
             f"{b['stock_days']:.0f} days of stock: {b['inventory'] / 1e6:.0f} million dollars of medicine on the shelves. "
             f"<bookmark mark='b'/> Pharmacies take {U['recv']:.0f} days to pay you, so they owe you {b['receivables'] / 1e6:.0f} "
             f"million. <bookmark mark='c'/> But you take {U['pay']:.0f} days to pay the makers, so you owe them "
             f"{b['payables'] / 1e6:.0f} million. <bookmark mark='d'/> Add it up and the business needs less than nothing: "
             f"the makers' money funds your stock and your customers' credit, with {abs(b['capital']) / 1e6:.0f} million to "
             "spare. A penny of profit on almost no capital is a very good return.",
             base=[rows.axis, hd, days, tag], steps=[rows[0], rows[1], rows[2], rows[3]])

    def choose(self):
        U = R["run"]
        base, bz, full = U["base"], U["best"], U["full"]
        c = stat_cards([(f"{base['stock_days']:.0f} days", "run lean: a few orders in a hundred go unfilled", DRUG),
                        (f"{bz['stock_days']:.0f} days", "a little more: nearly every line filled", GOOD),
                        (f"{full['stock_days']:.0f} days", "never run out of anything", GOODS),
                        ("none", "hold nothing: the maker ships each order", TRADE)], y=0.9, size=34, span=12.6)
        shelves = VGroup(*[draw.shelf(2.4, rows=3, n=6) for _ in range(3)]).arrange(RIGHT, buff=0.5).move_to([0, -1.9, 0])
        hd = tx("Your decision: how much medicine to keep on the shelves", 21, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works: days of stock, measured against what the medicines cost you", size=12)
        beat(self,
             "Now your one big decision: how much medicine do you keep on the shelves? Too little, and a pharmacist who "
             "cannot get an order from you tries a rival, and may not come back. Too much, and the shelves tie up money "
             f"that earns nothing. <bookmark mark='a'/> You could run lean, with about {base['stock_days']:.0f} days of "
             "stock, and let a few orders in a hundred go unfilled. <bookmark mark='b'/> You could hold a couple of days "
             f"more, about {bz['stock_days']:.0f}, enough to fill nearly every line. <bookmark mark='c'/> You could make "
             f"sure you never run out, with {full['stock_days']:.0f} days. <bookmark mark='d'/> Or you could hold nothing "
             "at all, and have the makers ship each order straight to the pharmacy. Which earns you the most in a year? "
             "Stop the film and pick one before you see.",
             base=[hd, shelves, tag], steps=[c[0], c[1], c[2], c[3]])

    def service(self):
        U = R["run"]
        Z = U["by_z"]
        days = {s["stock_days"]: s["profit"] / 1e6 for s in Z.values()}
        ch = line_chart({"profit": (days, GOOD)}, x=(8, 26), y=(-20, 100), xticks=[8, 12, 16, 20, 24], yticks=[-20, 0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{v:.0f} days", yfmt=lambda v: f"${v:.0f}m",
                        ylabel="the Works: a year's profit, after the cost of capital, by days of stock held", width=8.6, height=4.3,
                        center=(-1.0, -0.45), label_end=False)
        zero = DashedLine(ch.ax.c2p(8, 0), ch.ax.c2p(26, 0), color=GREY_B, stroke_width=1.5)
        bz, base, full = U["best"], U["base"], U["full"]
        lo = Z[min(Z)]
        m00 = marker(ch.ax, lo["stock_days"], lo["profit"] / 1e6, f"{100 * lo['fill']:.0f}% of lines filled", BAD, side=RIGHT)
        m0 = marker(ch.ax, base["stock_days"], base["profit"] / 1e6, f"{100 * base['fill']:.1f}% filled: ${base['profit'] / 1e6:.0f}m", DRUG, side=DOWN + RIGHT)
        m1 = marker(ch.ax, bz["stock_days"], bz["profit"] / 1e6, f"{100 * bz['fill']:.0f}%: ${bz['profit'] / 1e6:.0f}m", GOOD, side=UP)
        m2 = marker(ch.ax, full["stock_days"], full["profit"] / 1e6, f"{100 * full['fill']:.2f}%: ${full['profit'] / 1e6:.0f}m", BAD, side=DOWN + LEFT)
        tag = estimate_tag("the Works: each point of orders filled below 99% loses 2% of sales; stock costs 8% a year", size=12)
        beat(self,
             "Here are the first three, played out over the year. <bookmark mark='a'/> The curve is profit after "
             "the cost of the money tied up in stock. Very lean and the business collapses, because unfilled orders drive "
             f"the pharmacies away. Run lean and you fill {100 * base['fill']:.1f} per cent of lines: respectable, but every "
             f"missed line costs you custom, and profit is {base['profit'] / 1e6:.0f} million dollars. <bookmark mark='b'/> "
             "A couple of days more and you keep every customer, for the most profit of all, "
             f"{bz['profit'] / 1e6:.0f} million. <bookmark mark='c'/> Never running out costs another week of shelves "
             "that sell nothing extra, because the customers were already staying, and profit falls back. A distributor "
             "sells availability, and the art is knowing how much is enough.",
             base=[ch.frame, zero, tag], steps=[VGroup(ch.lines["profit"], m00, m0), m1, m2])

    def drop(self):
        U = R["run"]
        a, d = U["best"], U["drop"]
        rows = [["", "hold the stock", "drop-ship from the maker"],
                ["sales a year", f"${a['sales'] / 1e9:.1f}bn", f"${d['sales'] / 1e9:.2f}bn"],
                ["kept of each dollar", f"{100 * (a['gp'] / a['sales']):.1f}c", f"{100 * (d['gp'] / d['sales']):.1f}c"],
                ["stock on the shelves", m(a["inventory"]), "none"],
                ["profit after capital", m(a["profit"]), m(d["profit"])]]
        cols = [None, [WHITE, GOOD, BAD], [WHITE, GOOD, BAD], [WHITE, GOODS, GREY_A], [WHITE, GOOD, BAD]]
        t = table(rows, col_x=[-6.0, -1.0, 2.6], top=1.6, row_h=0.8, size=19, colors=cols)
        tag = estimate_tag("the Works: drop-shipped orders take four days, and pharmacies that need them tomorrow go elsewhere", size=12)
        beat(self,
             "And the fourth choice, holding nothing. <bookmark mark='a'/> Some distributors really do drop-ship: they "
             "take the order and the maker sends it straight to the customer. <bookmark mark='b'/> But the order takes "
             "four days instead of one, "
             f"and a pharmacy with a patient waiting cannot wait; in the Works it keeps only {100 * get('wk33.dropkeep'):.0f} "
             "per cent of its custom. And a firm that only passes orders on earns a thinner margin, because it adds less. "
             f"<bookmark mark='c'/> There is no stock to pay for, <bookmark mark='d'/> but profit falls from "
             f"{a['profit'] / 1e6:.0f} million to {d['profit'] / 1e6:.0f} million. The stock is not a burden the middleman "
             "carries; it is the product.",
             base=[t[0], tag], steps=[t[1], t[2], t[3], t[4]])

    def lesson(self):
        g = VGroup(tx("What Run it shows", 22, WHITE, bold=True),
                   tx("the distributor keeps a few cents of each dollar, and spends most of them on warehouses and vans", 18, DRUG),
                   tx("but the makers' credit pays for its stock: it needs almost no money of its own", 18, GOOD),
                   tx("it sells availability: fill nearly every order, but not every last one", 18, GOODS),
                   tx("holding the stock earns more than passing the order on", 18, TRADE)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' summary of the Works' distributor", size=12)
        beat(self,
             "What did the year teach? <bookmark mark='a'/> A distributor keeps a few cents of each dollar and spends "
             "most of them on warehouses and vans. <bookmark mark='b'/> Its suppliers' credit pays for its stock, so it "
             "needs almost no money of its own. <bookmark mark='c'/> What it really sells is availability: the medicine "
             "is there when the pharmacist asks. <bookmark mark='d'/> And holding the stock is the job, not a cost to be "
             "cut. The rest of this film asks why a few such companies end up handling so much of the economy.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])
