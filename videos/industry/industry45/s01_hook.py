from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.coffee()
        self.float_()
        self.paid()
        self.title()

    def coffee(self):
        ship = VGroup(Polygon([-1.6, 0, 0], [1.6, 0, 0], [1.2, -0.6, 0], [-1.2, -0.6, 0], stroke_color=PREM, fill_color=PREM, fill_opacity=0.3),
                      Line([0, 0, 0], [0, 1.6, 0], color=GREY_B), Polygon([0.05, 1.5, 0], [1.0, 0.4, 0], [0.05, 0.4, 0], stroke_color=GREY_A,
                                                                         fill_color=GREY_A, fill_opacity=0.5)).move_to([-3.6, 0.2, 0])
        cup = VGroup(RoundedRectangle(corner_radius=0.08, width=1.0, height=1.0, stroke_color=STOCK, fill_color=STOCK, fill_opacity=0.25),
                     Arc(radius=0.25, start_angle=-PI / 2, angle=PI, color=STOCK).shift(RIGHT * 0.55)).move_to([3.4, 0.2, 0])
        a = tx("a ship and its cargo, at risk at sea", 16, PREM, bold=True).next_to(ship, DOWN, buff=0.3)
        b = tx("a coffee shop by the Thames, 1680s", 16, STOCK, bold=True).next_to(cup, DOWN, buff=0.3)
        note = tx("merchants each took a share of a voyage's risk, for a price paid in advance", 18, WHITE, bold=True).move_to([0, -2.2, 0])
        src = source("Lloyd's, Our history (the market's own account of its origins)", size=12)
        get("ll45.coffee")
        beat(self,
             "<bookmark mark='a'/> A ship leaving London in the sixteen-eighties might come back rich or not at all. "
             "<bookmark mark='b'/> In a coffee shop by the Thames kept by Edward Lloyd, merchants and ship-owners met to share "
             "that risk. <bookmark mark='c'/> Each backer took a slice of a voyage, for a price paid up front, and paid out if the "
             "ship was lost. The market that grew there, Lloyd's, says it founded the modern insurance industry.",
             base=[src], steps=[VGroup(ship, a), VGroup(cup, b), note])

    def float_(self):
        H = R["hook"]
        items = [("2020", H["float20"], FLOAT, bn(H["float20"], 0)), ("2025", H["float25"], FLOAT, bn(H["float25"], 0))]
        bars = vbars(items, base_y=-2.0, height=3.4, width=1.6, gap=1.4, size=20, max_value=200)
        bars.move_to([-2.8, -0.4, 0])
        hd = tx("Berkshire Hathaway's insurance float", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = VGroup(tx("float: premiums received", 17, FLOAT, bold=True), tx("for claims not yet paid", 17, FLOAT, bold=True),
                      tx("money the insurer holds", 17, GREY_A), tx("and invests, but does not own", 17, GREY_A)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.4, 0.0, 0])
        src = source("Berkshire Hathaway, Form 10-K for 2025", size=12)
        beat(self,
             "Three centuries later, the most famous insurer in America is run from Omaha. <bookmark mark='a'/> At the end of "
             f"2025 Berkshire Hathaway's insurance companies held about {H['float25']:.0f} billion dollars of what the firm calls "
             f"float, up from {H['float20']:.0f} billion five years before. <bookmark mark='b'/> Float is the premiums received "
             "for claims that have not yet been paid: money the insurer holds and invests, but will one day pay out.",
             base=[hd, src], steps=[bars, note])

    def paid(self):
        H = R["hook"]
        c = stat_cards([(bn(H["uw25"], 1), "Berkshire's pre-tax underwriting profit, 2025", PROFIT),
                        (bn(H["inv25"], 1), "its insurers' investment income, after tax", FLOAT),
                        (bn(H["cash"], 0), "cash and Treasury bills its insurers held", PREM)], y=0.4, size=40, span=12)
        note = tx("paid to hold other people's money, and paid again to invest it", 19, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        src = source("Berkshire Hathaway, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2025 Berkshire's insurers took in more in premiums than they paid in claims and costs: an "
             f"underwriting profit of {H['uw25']:.1f} billion dollars before tax. <bookmark mark='b'/> On top of that, the float "
             f"earned {H['inv25']:.1f} billion of investment income after tax. <bookmark mark='c'/> At the year's end the "
             f"insurers held {H['cash']:.0f} billion in cash and Treasury bills alone. <bookmark mark='d'/> They were paid to hold "
             "other people's money, and paid again to invest it.",
             base=[src], steps=list(c) + [note])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty-five: insurance. How does a business that expects to pay out most of what "
                            "it takes in last for three centuries?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
