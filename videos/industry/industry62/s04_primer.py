from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403

CHECKLIST = ["the product and its segments", "five dates", "the process", "unit economics", "cost structure",
             "demand", "pricing", "the chain and the Dollar", "structure and returns", "the state",
             "the cycle and the risks", "the landscape, dated", "labour", "what is changing", "how to read it"]


class Primer(VoiceoverScene):
    def construct(self):
        card(self, 3, "The primer", "What does the first report on an industry contain?",
             "Chapter three. The primer. What does the first report on an industry contain?", lit=("unit", "make", "moat"))
        self.initiation()
        self.checklist()
        self.tenk()
        self.told()
        self.comps()
        self.lesson_()

    def initiation(self):
        rep = draw.research_report(2.0, "BUY").move_to([-4.4, 0.0, 0])
        lines = [("how the industry works: a primer", CORE),
                 ("the company: history, segments, managers", NEW),
                 ("the model: every line, three years out", LIVE),
                 ("the value, and a target price", CASH),
                 ("what could go wrong", DEAD),
                 ("a rating: buy, hold or sell", OLD)]
        g = VGroup(*[tx(t, 18, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([2.0, 0.0, 0])
        tag = estimate_tag("this series' summary of an initiation report", size=12)
        beat(self,
             "<bookmark mark='a'/> When a broker's analyst starts covering a company, the first report, called an "
             "initiation, is the longest they will write about it. <bookmark mark='b'/> It usually opens with a primer on "
             "the industry: how the business works, who buys, what drives the price. <bookmark mark='c'/> Then the company: "
             "its history, its segments and its managers. <bookmark mark='d'/> Then the model, every line of the accounts "
             "forecast for two or three years. <bookmark mark='e'/> Then a value and a target price, <bookmark mark='f'/> "
             "what could go wrong, <bookmark mark='g'/> and the rating on the cover.",
             base=[tag], steps=[rep] + list(g))

    def checklist(self):
        def tile(i, k, col):
            box = RoundedRectangle(corner_radius=0.08, width=4.0, height=0.62, stroke_width=0, fill_color="#161B24", fill_opacity=1)
            badge = Circle(radius=0.17, stroke_width=0, fill_color=col, fill_opacity=1)
            num = tx(str(i), 12, "#0E1117", bold=True).move_to(badge)
            lab = tx(k, 15, WHITE)
            if lab.width > 3.35:
                lab.scale_to_fit_width(3.35)
            VGroup(badge, num).move_to(box.get_left() + RIGHT * 0.3)
            lab.next_to(badge, RIGHT, buff=0.15)
            return VGroup(box, badge, num, lab)
        tiles = VGroup(*[tile(i + 1, t, NEW if i < 8 else CORE) for i, t in enumerate(CHECKLIST)])
        tiles.arrange_in_grid(rows=5, cols=3, buff=(0.14, 0.14), flow_order="dr").move_to([0, -0.25, 0])
        col1 = VGroup(*tiles[:8])
        col2 = VGroup(*tiles[8:])
        hd = tx("This series' coverage checklist: what every part covers", 21, NEW, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' standard (SYLLABUS 1.1), modelled on the industry primer", size=12)
        beat(self,
             "<bookmark mark='a'/> These films borrowed that primer's shape. Every part has covered the same fifteen "
             "things: what is sold, five dates, how it is made, the economics of one unit, the costs, demand, pricing and "
             "the chain the money travels down. <bookmark mark='b'/> Then the structure and its returns, the state, the "
             "cycle and the risks, the landscape on a stated date, the workers, what is changing, and how to read the "
             "industry's own numbers. It is a checklist, so that nothing important is left out because it was dull.",
             base=[hd, tag], steps=[col1, col2])

    def tenk(self):
        items = [("Item 1, Business", "what is sold, to whom, where; stores, segments, competition", NEW),
                 ("Item 1A, Risk factors", "what the managers' lawyers fear", DEAD),
                 ("Item 7, Management's discussion", "why sales and margins moved; the measures", CORE),
                 ("Item 8, Financial statements", "the three statements and their notes", LIVE),
                 ("Form 8-K, earnings release", "each quarter's results, and the guidance", CASH)]
        g = VGroup()
        for i, (name, what, col) in enumerate(items):
            tab = RoundedRectangle(corner_radius=0.06, width=4.2, height=0.62, stroke_color=col, stroke_width=2.5,
                                   fill_color="#1A2130", fill_opacity=1)
            t = tx(name, 16, col, bold=True).move_to(tab)
            d = tx(what, 15, WHITE).next_to(tab, RIGHT, buff=0.35)
            g.add(VGroup(tab, t, d))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([-0.3, -0.1, 0])
        hd = tx("Where the answers are: a company's filings", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("SEC Form 10-K and Form 8-K, item structure; The Home Depot's filings", size=12)
        beat(self,
             "<bookmark mark='a'/> Most of the answers are in the company's filings, if you know where. Item one of the "
             "annual report, the business: what is sold, to whom, and where. <bookmark mark='b'/> Item one A, the risk "
             "factors. <bookmark mark='c'/> Item seven, the managers' discussion of why sales and margins moved, with the "
             "industry's own measures. <bookmark mark='d'/> Item eight, the statements and their notes, where the "
             "surprises usually are. <bookmark mark='e'/> And each quarter, a short filing with the results and, for many "
             "companies, a forecast of the year.",
             base=[hd, src], steps=list(g))

    def told(self):
        c1 = stat_cards([(bn(get("hd62.week53"), 1), "added by the 53rd week of fiscal 2024", CASH),
                         (bn(get("hd62.srs24"), 1), "of sales from SRS in fiscal 2024", DEAD)], y=1.1, size=34, span=9.0)
        c2 = stat_cards([(bn(get("hd62.gms"), 1), "paid for GMS, September 2025", BET),
                         (bn(get("hd62.acq25"), 1), "of extra sales in fiscal 2025 from the two", NEW)], y=-1.2, size=34, span=9.0)
        src = source("The Home Depot, Forms 10-K for fiscal 2024 and 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Consider what The Home Depot's annual reports told chapter one's forecaster that no data "
             f"series could. Fiscal 2024 had a fifty-third week, which added about {get('hd62.week53'):.1f} billion "
             f"dollars of sales. <bookmark mark='b'/> SRS, bought that June, added {get('hd62.srs24'):.1f} billion. "
             f"<bookmark mark='c'/> In September 2025 SRS bought GMS, a distributor of drywall and ceilings, for about "
             f"{get('hd62.gms'):.1f} billion dollars, debt included. <bookmark mark='d'/> Together the two acquisitions "
             f"added about {get('hd62.acq25'):.1f} billion dollars of sales in fiscal 2025. Each is a paragraph in a long "
             "document, and each moved a quarter's sales by several per cent.",
             base=[src], steps=list(c1) + list(c2))

    def comps(self):
        ys = (2023, 2024, 2025)
        tot = {2023: get("hd62.a23"), 2024: get("hd62.a24"), 2025: get("hd62.a25")}
        comp = {2023: get("hd62.comp23"), 2024: get("hd62.comp24"), 2025: get("hd62.comp25")}
        ax = Axes(x_range=[0, 3, 1], y_range=[-4, 6, 2], x_length=7.0, y_length=4.0, tips=False,
                  axis_config={"stroke_color": GREY_B, "stroke_width": 1.5, "include_ticks": False}).move_to([-0.8, -0.3, 0])
        zero = Line(ax.c2p(0, 0), ax.c2p(3, 0), stroke_color=GREY_B, stroke_width=1.5)
        bars_t, bars_c, labs = VGroup(), VGroup(), VGroup()
        for i, y in enumerate(ys):
            for v, grp, col, dx in ((tot[y], bars_t, NEW, -0.17), (comp[y], bars_c, CORE, 0.17)):
                x = i + 0.5 + dx
                b = Rectangle(width=0.62, height=abs(ax.c2p(0, v)[1] - ax.c2p(0, 0)[1]), stroke_width=0, fill_color=col,
                              fill_opacity=0.9)
                b.move_to(ax.c2p(x, v / 2))
                t = tx(f"{v:+.1f}%", 15, col, bold=True).next_to(b, UP if v >= 0 else DOWN, buff=0.08)
                grp.add(VGroup(b, t))
            labs.add(tx(f"fiscal {y}", 16, WHITE).move_to(ax.c2p(i + 0.5, -4.6)))
        key = VGroup(tx("total sales", 17, NEW, bold=True), tx("comparable sales", 17, CORE, bold=True)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([4.8, 1.0, 0])
        src = source("The Home Depot, earnings releases of February 2024, 2025 and 2026; Form 10-K for fiscal 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> The last item on the checklist, how to read the industry's own numbers, matters most "
             "here. Retailers report comparable sales: sales at stores and websites open more than a year, compared with "
             "the same weeks a year before. <bookmark mark='b'/> In fiscal 2024 The Home Depot's total sales grew "
             f"{get('hd62.a24'):.1f} per cent while its comparable sales fell {abs(get('hd62.comp24')):.1f}. The gap is the "
             "extra week and SRS. <bookmark mark='c'/> Comparable sales show the stores' health; total sales show the "
             "company's size. The company's own annual report adds a warning: 'The method of calculating comparable sales "
             "varies across the retail industry.' Read the definition before the number.",
             base=[ax, zero, labs, src, key], steps=[VGroup(), VGroup(bars_t, bars_c), VGroup()])

    def lesson_(self):
        lesson(self, "The primer",
               [("a first report: industry, company, model, value, risks, rating", CORE),
                ("this series' fifteen-item checklist is that primer's shape", NEW),
                ("the filings hold most answers, if you know the items", LIVE),
                ("read a measure's definition before its number", CASH)],
               "<bookmark mark='a'/> The first report on a company covers the industry, the company, a model, a value, "
               "the risks and a rating. <bookmark mark='b'/> The checklist behind these films has the same shape. "
               "<bookmark mark='c'/> Most of the answers are in the filings, if you know which item to open. "
               "<bookmark mark='d'/> And every industry's favourite measure has a definition, which you read first.")
