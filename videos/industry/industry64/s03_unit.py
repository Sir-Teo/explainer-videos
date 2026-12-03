from __future__ import annotations

from videos.industry.industry64.common import *  # noqa: F403


class Unit(VoiceoverScene):
    def construct(self):
        card(self, 2, "The unit and the process", "What exactly is sold, and how is it made?",
             "Chapter two. The unit and the process. What exactly is sold, and how is it made?", lit=("unit", "make"))
        self.steps_()
        self.segments()
        self.unit_()
        self.dates()
        self.lesson_()

    def steps_(self):
        names = [("a death", OLD), ("the call and the transfer", CHECK), ("the arrangement", NEW),
                 ("preparation: embalming, or cremation", CASH), ("the service", LIVE), ("burial, or the ashes returned", BET)]
        g = VGroup()
        for i, (n, c) in enumerate(names):
            box = RoundedRectangle(corner_radius=0.08, width=3.6, height=0.8, stroke_color=c, stroke_width=2.5,
                                   fill_color="#1A2130", fill_opacity=1)
            g.add(VGroup(box, tx(n, 15, c, bold=True).move_to(box)))
        top, bot = VGroup(*g[:3]).arrange(RIGHT, buff=0.5), VGroup(*g[3:]).arrange(RIGHT, buff=0.5)
        VGroup(top, bot).arrange(DOWN, buff=0.9).move_to([0, 0.6, 0])
        hearse = draw.hearse(2.0).move_to([-4.5, -2.4, 0])
        urn = draw.urn(0.9).move_to([4.8, -2.3, 0])
        tag = estimate_tag("our summary of a funeral home's work", size=12)
        beat(self,
             "<bookmark mark='a'/> The process, in six steps. A death; a call to a funeral home, which collects the body, "
             "day or night; and a meeting with the family, the arrangement conference, where everything is chosen and "
             "priced. <bookmark mark='b'/> Then preparation: embalming, which preserves the body for a viewing, or "
             "cremation; the service, in the "
             "funeral home, a church or nowhere; and the end, a burial in a cemetery or the ashes returned to the family.",
             base=[tag, hearse, urn], steps=[top, bot])

    def segments(self):
        rows = [["segment", "who", "what is sold"],
                ["funeral homes", "about 15,000 establishments", "the service, the casket or urn, the hearse"],
                ["cemeteries and crematories", "about 5,000", "graves, vaults, niches; cremation for others"],
                ["merchandise", "Matthews and others", "caskets, urns, memorials, cremation equipment"],
                ["preneed", "the operators, with trusts and insurers", "a funeral bought years in advance"]]
        t = ctable(rows, col_x=[-6.2, -2.6, 1.0], top=1.8, row_h=0.72, size=17, colors=[NEW, OLD, WHITE])
        src = source("Census Bureau SUSB 2022 (NAICS 812210, 812220); SCI and Matthews, Forms 10-K", size=12)
        beat(self,
             "<bookmark mark='a'/> The segments. Funeral homes: about fifteen thousand of them in 2022. Cemeteries and "
             "crematories: about five thousand. <bookmark mark='b'/> Behind them, the "
             "makers of caskets, urns and memorials. And a segment the outsider does not expect: preneed, a funeral or a "
             "grave bought years ahead, the money held in trusts or insurance policies until it is needed. Why would "
             "anyone buy a funeral early? The family makes its choices calmly and pays ahead; the operator wins the "
             "customer years before any rival can, and holds the money until the day comes.",
             base=[src, t[0]], steps=[VGroup(t[1], t[2]), VGroup(t[3], t[4])])

    def unit_(self):
        c = stat_cards([(f"${get('sci64.arps'):,.0f}", "SCI: average revenue per funeral, 2025", NEW),
                        (f"${get('csv64.arpc'):,.0f}", "Carriage: average revenue per contract", NEW),
                        (f"{get('sci64.cremation'):.1f}%", "SCI's comparable cremation rate", CREM)], y=0.6, size=36, span=12.0)
        q = tx("'our average revenue for cremations is lower than that for traditional burials' (SCI, 10-K)", 16, OLD).move_to([0, -1.6, 0])
        fit(q)
        src = source("SCI and Carriage Services, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The unit is one funeral. At SCI it brought in about {get('sci64.arps'):,.0f} dollars on "
             "average in 2025, <bookmark mark='b'/> and at Carriage a little more. <bookmark mark='c'/> But the average "
             "hides two products: at SCI, nearly two funerals in three were cremations, "
             "which, the company says, bring in less than traditional burials. That one fact runs through the rest of "
             "this report.",
             base=[src, q], steps=list(c))

    def dates(self):
        ev = [("1962", "SCI incorporated in Texas, to share costs across a 'cluster' of funeral homes", NEW),
              ("1994", "the FTC's Funeral Rule in its current form: prices item by item", CHECK),
              ("1999", "SCI cuts its acquisitions: prices for funeral homes had driven returns down", CASH),
              ("2021", f"{R['deaths']['est'][2021] / 1e6:.2f} million deaths in the year to June 2021, "
                       f"{R['deaths']['jump']:.0f}% more than two years before", DEAD),
              ("2022", "the FTC opens a review of the Funeral Rule", OLD)]
        g = VGroup()
        for d, what, col in ev:
            g.add(VGroup(tx(d, 20, col, bold=True), tx(what, 16, WHITE)).arrange(RIGHT, buff=0.5, aligned_edge=UP))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, -0.1, 0])
        x = max(row[0].get_right()[0] for row in g) + 0.5
        for row in g:
            row[1].move_to([x + row[1].width / 2, row[0].get_center()[1], 0])
        g.move_to([0, -0.1, 0])
        fit(g)
        hd = tx("Five dates", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("SCI, Form 10-K for 2025 (history); 16 CFR 453; Census Bureau estimates; Federal Register", size=12)
        beat(self,
             "<bookmark mark='a'/> Five dates explain today's structure. 1962: SCI is founded on an idea, sharing "
             "embalming, vehicles and offices across clusters of funeral homes in a city. <bookmark mark='b'/> 1994: the "
             "Funeral Rule takes its current form, requiring prices item by item. <bookmark mark='c'/> 1999: after "
             "a decade of buying, SCI cuts back, because competition for funeral homes had pushed prices up and returns "
             "down. <bookmark mark='d'/> 2021: the pandemic, with a fifth more deaths than two years before. "
             "<bookmark mark='e'/> And 2022: the FTC opens a review of its rule.",
             base=[hd, src], steps=[VGroup()] + list(g))

    def lesson_(self):
        lesson(self, "The unit and the process",
               [("the unit: one funeral, about $5,800 at the largest operator", NEW),
                ("two products inside it: burial and cremation", CREM),
                ("four segments: homes, cemeteries, merchandise, preneed", CHECK),
                ("a local trade, consolidated only partly, since 1962", OLD)],
               "The unit, then. <bookmark mark='a'/> One funeral, about 5,800 dollars at the largest operator. "
               "<bookmark mark='b'/> Inside it are two products, burial and cremation, at very different prices. "
               "<bookmark mark='c'/> Four segments: funeral homes, cemeteries, merchandise and preneed. "
               "<bookmark mark='d'/> And a local trade that the largest firm has been consolidating, partly, since 1962.",
               tag="our reading")
