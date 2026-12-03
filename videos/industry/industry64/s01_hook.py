from __future__ import annotations

from videos.industry.industry64.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.blank()
        self.candidates()
        self.choice()
        self.plan()
        self.title()

    def blank(self):
        page = Rectangle(width=4.2, height=5.4, stroke_color="#9AA3B2", stroke_width=1.5, fill_color="#F4F6F8",
                         fill_opacity=1).move_to([-3.4, -0.2, 0])
        lines = VGroup(tx("the sweep", 17, NEW, bold=True), tx("the Register", 17, NEW, bold=True),
                       tx("the unit, the process, the Dollar", 17, CHECK, bold=True),
                       tx("the model company", 17, CHECK, bold=True), tx("the Map, dated", 17, LIVE, bold=True),
                       tx("the Board", 17, LIVE, bold=True), tx("three forecasts with dates", 17, CASH, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([2.6, 0.0, 0])
        tag = estimate_tag("our method", size=12)
        beat(self,
             "<bookmark mark='a'/> Sixty-three parts in, here is the test of everything before it: a blank page, and an "
             "industry this series has not covered. <bookmark mark='b'/> The film is the report being made, in the order "
             "the films have always worked: the sweep of sources; the Register, the ledger where every figure is kept with "
             "its source; the unit and the process; where the money goes; a model company laid beside the filings; the "
             "Map of who owns what, with its date; the Board, the ten rows on which every industry is compared; and "
             "forecasts with dates on them.",
             base=[tag], steps=[page, lines])

    def candidates(self):
        items = (("shipbuilding", "hulls, yards and navies", draw.ship(2.0, boxes=8)),
                 ("funeral services", "funerals, cremation, cemeteries", draw.casket(1.8)),
                 ("farm-equipment dealers", "selling and servicing tractors", draw.tractor(1.6)),
                 ("the lottery", "states selling chances", draw.ticket(1.6, text="LOTTO")),
                 ("testing and inspection", "certifying what others make", draw.magnifier(0.45)))
        tiles = VGroup()
        for name, what, icon in items:
            icon.scale_to_fit_height(min(icon.height, 0.95))
            if icon.width > 2.0:
                icon.scale_to_fit_width(2.0)
            lab = VGroup(tx(name, 15, WHITE, bold=True), tx(what, 12, GREY_A)).arrange(DOWN, buff=0.08)
            body = VGroup(icon, lab).arrange(DOWN, buff=0.25)
            box = RoundedRectangle(corner_radius=0.12, width=2.35, height=2.6, stroke_color="#2A3140", stroke_width=1.5,
                                   fill_color="#161B24", fill_opacity=1)
            body.move_to(box)
            tiles.add(VGroup(box, body))
        tiles.arrange(RIGHT, buff=0.18).move_to([0, 0.35, 0])
        pick = tiles[1]
        ring = SurroundingRectangle(pick, color=NEW, stroke_width=4, buff=0.06, corner_radius=0.14)
        chosen = tx("this report: death care", 18, NEW, bold=True).next_to(ring, DOWN, buff=0.25)
        dims = [t[0].copy().set_stroke(width=0).set_fill("#0E1117", opacity=0.62).set_z_index(2) for k, t in enumerate(tiles) if k != 1]
        hd = tx("Five industries the plan left out", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the candidates named in the series' plan (SYLLABUS, open decisions)", size=12)
        beat(self,
             "<bookmark mark='a'/> The plan named five candidates the series had left out: shipbuilding, funeral services, "
             "farm-equipment dealers, the lottery, and testing and inspection. Which would you take apart, and why? Pick "
             "one before the film does. <bookmark mark='b'/> This report takes "
             "funeral services, with the cemeteries that go with them: death care.",
             base=[tag, hd], steps=[tiles, [ring, chosen, *dims]])

    def choice(self):
        Rv, Dd = R["revenue"], R["deaths"]
        c = stat_cards([(f"{Dd['est'][2024] / 1e6:.2f}m", "deaths in America, the year to mid-2024", OLD),
                        (f"${Rv['total22']:.1f}bn", "funeral homes' and cemeteries' revenue, 2022", NEW),
                        (f"{R['structure']['funeral']['estab']:,}", "funeral homes, 2022", CHECK)], y=1.0, size=34, span=12.4)
        icons = VGroup(draw.hearse(2.4), draw.casket(1.8), draw.urn(1.0), draw.headstone(1.0)).arrange(RIGHT, buff=0.6, aligned_edge=DOWN)
        icons.move_to([0, -1.8, 0])
        src = source("Census Bureau: population estimates (Vintage 2024), Services Annual Survey, Statistics of US Businesses 2022", size=12)
        beat(self,
             "<bookmark mark='a'/> Why it, and why it was left out. About three million Americans die each year, and "
             "nearly every one of those deaths passes through this industry. <bookmark mark='b'/> Yet it is small: about "
             f"{Rv['total22']:.0f} billion dollars of revenue a year, <bookmark mark='c'/> spread over some fifteen "
             "thousand funeral homes, most of them family firms. Small, local, "
             "unglamorous, and almost entirely about one thing that cannot be forecast for anyone and can be forecast very "
             "well for everyone: deaths.",
             base=[src, icons], steps=list(c))

    def plan(self):
        lines = [("everything in the Register, with a source and a date", NEW),
                 ("a model funeral home, laid beside the largest operator's filings", CHECK),
                 ("the Board's ten rows, filled or marked as gaps", LIVE),
                 ("three forecasts, scored by rules written down today", CASH)]
        lines_beat(self,
                   "<bookmark mark='a'/> The rules are the series' own. Every figure goes in the Register, with its source "
                   "and its date. <bookmark mark='b'/> A model funeral home is built and laid beside the largest operator's "
                   "filings. <bookmark mark='c'/> The Board's ten rows are filled, or marked as gaps where no primary source "
                   "exists. <bookmark mark='d'/> And three forecasts are written down, with the rules that will score them.",
                   lines, "our method, applied")

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part sixty-four: the report. Can you take apart an industry the series never "
                            "covered, starting from nothing?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
