from __future__ import annotations

from explainer.industry.works import report as W
from videos.industry.industry64.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.series()
        self.template()
        self.next_()
        self.close()

    def recap(self):
        lines = [("demand you can count: deaths, ageing, projected", OLD),
                 ("a product splitting in two: burial and cremation", CREM),
                 ("a local business with mostly fixed costs", CHECK),
                 ("one large consolidator, earning steady returns", NEW),
                 ("growth only if the deaths outrun the cremations", LIVE)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for x in g:
            fit(x)
        beat(self,
             "How, then, does death care work? <bookmark mark='a'/> Its demand can be counted years ahead, because it is "
             "deaths, and the population is ageing. <bookmark mark='b'/> Its product is splitting in two, burial and "
             "cremation, at very different prices. <bookmark mark='c'/> It is a local business with mostly fixed costs, so "
             "volume decides profit. <bookmark mark='d'/> One large consolidator earns steady returns, and thousands of "
             "family firms do the rest. <bookmark mark='e'/> And it grows only if the deaths outrun the cremations.",
             base=[head("Death care, in five lines")], steps=list(g))

    def numbers(self):
        rv, st, Dd = R["revenue"], R["structure"], R["deaths"]
        c1 = stat_cards([(f"${rv['total22']:.1f}bn", "revenue, 2022", BURIAL), (f"{Dd['est'][2024] / 1e6:.2f}m", "deaths, 2024", OLD),
                         (f"{get('sci64.cremation'):.0f}%", "cremations at SCI", CREM)], y=1.1, size=32, span=12.0)
        c2 = stat_cards([(f"{rv['per_death_change']:.0f}%", "real revenue per death, 2012-19", DEAD),
                         (f"{st['sci_share']:.0f}%", "of deaths, the largest firm", NEW)], y=-1.3, size=32, span=9.0)
        src = source("Census Bureau (SAS, estimates, SUSB); BLS CPI; SCI, Form 10-K for 2025", size=12)
        beat(self,
             "And the report in five figures. <bookmark mark='a'/> About "
             f"{rv['total22']:.0f} billion dollars of revenue a year; <bookmark mark='b'/> about three million deaths; "
             "<bookmark mark='c'/> nearly two cremations in every three funerals at the largest operator; "
             f"<bookmark mark='d'/> {-rv['per_death_change']:.0f} per cent less revenue per death, at constant prices, in "
             "seven years; <bookmark mark='e'/> and one death in nine handled by the largest firm.",
             base=[src], steps=list(c1) + list(c2))

    def series(self):
        from explainer.industry import ACTS
        S, C = R["sweep"], R["called"]
        c = stat_cards([("64", "parts", NEW), (f"{S['total_rows']:,}", "Register rows, each with a source and a date", CHECK),
                        (f"{S['extracts']}", "Filing Room extracts", OLD), (f"{C['ours']}", "of our own calls", LIVE)],
                       y=1.7, size=32, span=12.6)
        palette = ["#F6C453", "#C98A4B", "#7EC8F5", "#B58CFF", "#7BD88F", "#F2A65A", "#4FD1C5", "#F29AC1", "#8FB4FF",
                   "#E8554E", "#C9D3E0"]
        grid = VGroup()
        for k, (num, name, a, b) in enumerate(ACTS):
            col = palette[k % len(palette)]
            for p in range(a, b + 1):
                sq = RoundedRectangle(corner_radius=0.05, width=0.34, height=0.34, stroke_width=0, fill_color=col, fill_opacity=0.9)
                lab = tx(str(p), 10, "#0E1117", bold=True).move_to(sq)
                grid.add(VGroup(sq, lab))
        grid.arrange_in_grid(rows=4, cols=16, buff=0.08).move_to([0, -0.9, 0])
        keys = VGroup(*[VGroup(Square(0.16, stroke_width=0, fill_color=palette[k % len(palette)], fill_opacity=0.9),
                               tx(f"{num} {name}", 11, GREY_A)).arrange(RIGHT, buff=0.08) for k, (num, name, a, b) in enumerate(ACTS)])
        keys.arrange_in_grid(rows=2, buff=(0.3, 0.1)).next_to(grid, DOWN, buff=0.25)
        if keys.width > 12.6:
            keys.scale_to_fit_width(12.6)
        src = source("explainer/industry: the Register, the Filing Room, calls.py", size=12)
        beat(self,
             "<bookmark mark='a'/> That was the last of sixty-four parts. Across them, <bookmark mark='b'/> "
             f"{S['total_rows']:,} figures entered in the Register, each with its source, its definition and its date; "
             f"<bookmark mark='c'/> {S['extracts']} extracts of public data saved in the Filing Room; <bookmark mark='d'/> "
             f"and {C['ours']} forecasts of this series' own, each with a rule and a due date, the first due in "
             f"{C['first_due'][:4]}. Some will be wrong. They are written down so that everyone can see which.",
             base=[src, keys], steps=[[c[0], grid], c[1], c[2], c[3]])

    def template(self):
        def tiles(names, cols, w, col):
            out = VGroup()
            for i, k in enumerate(names, 1):
                box = RoundedRectangle(corner_radius=0.08, width=w, height=0.5, stroke_width=0, fill_color="#161B24", fill_opacity=1)
                badge = Circle(radius=0.15, stroke_width=0, fill_color=col, fill_opacity=1)
                num = tx(str(i), 11, "#0E1117", bold=True).move_to(badge)
                lab = tx(k, 12, WHITE)
                if lab.width > w - 0.55:
                    lab.scale_to_fit_width(w - 0.55)
                VGroup(badge, num).move_to(box.get_left() + RIGHT * 0.25)
                lab.next_to(badge, RIGHT, buff=0.12)
                out.add(VGroup(box, badge, num, lab))
            return out.arrange_in_grid(cols=cols, buff=(0.1, 0.1), flow_order="dr")
        t1 = tiles(W.CHECKLIST, 3, 2.3, WHITE)
        t2 = tiles(W.BOARD, 2, 2.55, NEW)
        h1 = VGroup(draw.research_report(0.55, "15", stamp=WHITE), tx("the checklist: what to be able to say", 17, WHITE, bold=True)
                    ).arrange(RIGHT, buff=0.15)
        h2 = VGroup(draw.research_report(0.55, "10", stamp=NEW), tx("the Board: how it compares", 17, NEW, bold=True)
                    ).arrange(RIGHT, buff=0.15)
        c1 = VGroup(h1, t1).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        c2 = VGroup(h2, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        VGroup(c1, c2).arrange(RIGHT, buff=0.45, aligned_edge=UP).move_to([0, 0.1, 0])
        fit(VGroup(c1, c2))
        steps = VGroup(*[tx(s, 13, GREY_A) for s in ("filings and statistics", "the Register", "a model company",
                                                       "the gaps", "forecasts to score")])
        flow_ = VGroup()
        for k, s in enumerate(steps):
            flow_.add(s)
            if k < len(steps) - 1:
                flow_.add(Arrow(LEFT * 0.2, RIGHT * 0.2, buff=0, stroke_width=2, color=GREY_B, max_tip_length_to_length_ratio=0.35))
        flow_.arrange(RIGHT, buff=0.12).next_to(VGroup(c1, c2), DOWN, buff=0.4)
        fit(flow_)
        tag = estimate_tag("python -m explainer.industry.works.report prints this template", size=12)
        beat(self,
             "<bookmark mark='a'/> And the method is yours to keep. Fifteen things to be able to say about any "
             "industry, from its product to how to read its news. <bookmark mark='b'/> Ten rows to compare it with the "
             "others. <bookmark mark='c'/> Start with the filings and the state's statistics, enter every figure with its "
             "source, build a model company and lay it beside the real ones, mark the gaps, and write down forecasts that "
             "can be scored.",
             base=[tag], steps=[c1, c2, flow_])

    def next_(self):
        C = R["called"]
        lines = [("read the Register and the Filing Room as a reading list of primary sources", NEW),
                 (f"watch the calls: {C['ours']} of ours, the first due in {C['first_due'][:4]}", LIVE),
                 ("run the Works: every model company in the series is code you can change", CHECK),
                 ("for the theory: Economics, Built; for the methods: Statistics, Built", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> Where to go next. The Register and the Filing Room are a reading list: every "
                   "figure in sixty-four parts, with the primary source it came from. <bookmark mark='b'/> The calls are "
                   f"a scoreboard that starts filling in {C['first_due'][:4]}; some will be wrong, and the series will say "
                   "so. <bookmark mark='c'/> The Works are code: every model company, from the smartphone to the funeral "
                   "home, can be changed and run again. <bookmark mark='d'/> And for the theory behind the industries, "
                   "and the methods behind the numbers, the sister series on economics and statistics.",
                   lines, "our reading", title="Where to go next")

    def close(self):
        page = Rectangle(width=3.0, height=3.8, stroke_color="#9AA3B2", stroke_width=1.5, fill_color="#F4F6F8",
                         fill_opacity=1).move_to([-3.8, 0.4, 0])
        rep = draw.research_report(1.6, "64", stamp=NEW).move_to([3.8, 0.4, 0])
        arrow = Line([-2.0, 0.4, 0], [2.4, 0.4, 0], stroke_color=GREY_B, stroke_width=3)
        arrow.add_tip(tip_length=0.25)
        end = tx("Industry, Built", 28, NEW, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("A blank page, and a report. Sixty-four times a page like this has been filled. The next "
                            "one is yours: pick an industry that nobody has explained to you, and take it apart. Thank "
                            "you for watching."):
            self.play(FadeIn(page), run_time=1.0)
            self.play(Create(arrow), FadeIn(rep, shift=LEFT * 0.3), run_time=1.5)
            self.play(FadeIn(end))
        self.clear_scene()
