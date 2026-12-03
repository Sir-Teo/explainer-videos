from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.rockets()
        self.one()
        self.curve()
        self.tyres()
        self.units()
        self.question()
        self.title()

    def rockets(self):
        H = R["hook"]
        rk = VGroup(*[draw.rocket(1.0) for _ in range(7)]).arrange(RIGHT, buff=0.55).move_to([0, 0.6, 0])
        c = stat_cards([(f"{H['orgs']}", f"organizations that tried to reach orbit in {H['year']}", NEW),
                        (f"{H['att']}", "orbital launch attempts that year", CORE)], y=-1.9, size=40, span=9.0)
        src = source("J. McDowell, General Catalog of Artificial Space Objects (GCAT, CC BY 4.0)", size=12)
        beat(self,
             f"Somewhere on Earth, on average about every {24 * 365 / H['att']:.0f} hours, a rocket stands on a pad with its "
             "fuel loading and a countdown running. "
             f"<bookmark mark='a'/> In {H['year']}, {H['orgs']} different organizations tried to put something into orbit: "
             "national space agencies, old aerospace companies and a crowd of young companies from America, China, Europe, "
             f"Korea and Australia. <bookmark mark='b'/> Between them they made {H['att']} attempts, about four times as "
             f"many as ten years earlier.",
             base=[src], steps=[rk, c])

    def one(self):
        H = R["hook"]
        c = stat_cards([(f"{H['spx15']} of {H['att15']}", "SpaceX's orbital launches in 2015", SPX),
                        (f"{H['spx_share']:.0f}%", f"its share of launches in {H['year']}", SPX),
                        (f"{H['spx_pay']:.0f}%", f"its share of the payload mass put into orbit, {H['year']}", SPX)],
                       y=0.6, size=40, span=12.0)
        src = source("GCAT (orbital launch attempts and payload mass by organization); this series' shares", size=12)
        beat(self,
             "<bookmark mark='a'/> But one of them did most of it. In 2015 SpaceX made only a handful of the world's orbital "
             f"launches. <bookmark mark='b'/> In {H['year']} it made about half of them, <bookmark mark='c'/> and carried "
             f"{H['spx_pay']:.0f} per cent of all the mass put into orbit. A crowd rushing in, and one company pulling away: "
             "the start of a pattern the history of industry has seen before.",
             base=[src], steps=list(c))

    def curve(self):
        C = R["cycle"]
        ser = {"producers": ({float(t): v for t, v in enumerate(C["firms"])}, NEW)}
        ch = line_chart(ser, x=(0, len(C["firms"]) - 1), y=(0, 80), xticks=[0, 10, 20, 30, 40, 50, 59], yticks=[0, 20, 40, 60, 80],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.0f}", ylabel="producers in the Works' new industry",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        m = marker(ch.ax, C["peak_year"], C["peak"], f"peak: {C['peak']}", NEW, side=UP)
        tag = estimate_tag("the Works (works/lifecycle.py): an illustration, every figure this series' assumption", size=12)
        beat(self,
             "<bookmark mark='a'/> To see the pattern whole, we use the Works, the model companies earlier parts built in "
             "code, whose numbers come from simulating how they operate. Here the Works grows a whole new industry from its "
             f"first year. Producers rush in, <bookmark mark='b'/> to a peak of {C['peak']} in year {C['peak_year']}, then "
             f"fall away until {C['survivors']} are left, making most of the output. Rockets are near the start of that "
             "curve; cars and tyres went down it a century ago.",
             base=[ch.frame, tag], steps=[ch.lines["producers"], m])

    def tyres(self):
        q = quote(["'The number of producers in the U.S. tire industry grew for 25 years", "and then declined sharply, and the industry",
                   "evolved to be an oligopoly.'"], "Klepper and Simons, Journal of Political Economy (2000)", size=24).move_to([0, 0.4, 0])
        src = source("Klepper and Simons (2000), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> And here it is in the record. Steven Klepper and Kenneth Simons followed every American tyre "
             "maker: the number of producers grew for twenty-five years, then fell sharply, and the industry became an "
             "oligopoly. Klepper and others reported the same shape for other new products too.",
             base=[src], steps=[q])

    def units(self):
        lines = [("the unit: a firm-year of survival", NEW),
                 ("most entrants get few of them; a handful get many", DEAD),
                 ("the dollar: mostly investors' money, not customers'", CASH),
                 ("the question: whose money lasts until the market arrives", CORE)]
        lines_beat(self,
                   "<bookmark mark='a'/> This part counts in an unusual unit: a firm-year of survival. <bookmark mark='b'/> Most "
                   "entrants to a new industry get few of them, and a handful get many. <bookmark mark='c'/> And its dollar is "
                   "unusual too: in a newborn industry most of the money spent comes from investors, not customers. "
                   "<bookmark mark='d'/> So the question at birth is whose money lasts until the market arrives.",
                   lines, "this series' units for the part")

    def question(self):
        lines = VGroup(tx("why does a new industry attract a crowd?", 21, NEW, bold=True),
                       tx("why do most of the crowd fail, and which ones survive?", 19, DEAD, bold=True),
                       tx("and which of today's industries are on the first half of the curve?", 19, CORE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("the questions of this part", size=12)
        beat(self,
             "<bookmark mark='a'/> So this part asks why a new industry attracts a crowd, <bookmark mark='b'/> why most of the "
             "crowd fail and which ones survive, <bookmark mark='c'/> and which of today's industries, rockets, robotaxis, "
             "quantum computers, new medicines, are on the first half of that curve.",
             base=[tag], steps=list(lines))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty-nine: birth. How does a new industry begin, and why do most of its "
                            "first companies die?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
