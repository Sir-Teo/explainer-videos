from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ37.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 15, r"In practice: \ planning, \ property and transport", r"Who does this for a living?",
             "Chapter fifteen. In practice: planning, property and transport.", lit={1997: r"Cairncross"},
             scale=("firm", "city"), horizon=("a year", "a decade"))
        self.jobs()
        self.called()

    def jobs(self):
        tag = published_tag(r"Saiz (2010); \ Rosen (1979); \ Roback (1982)", corner=DR, font_size=16)
        with self.voiceover(
            "Who does this for a living? <bookmark mark='a'/> City governments employ planners and housing "
            "economists who estimate what a zoning rule or a new tower will do to supply and to rents. "
            "<bookmark mark='b'/> Property firms employ analysts who price buildings by their features and their "
            "place on the rent gradient, and forecast where a city will grow. <bookmark mark='c'/> Transport "
            "ministries appraise a new line by the time it saves, and some, as in Britain, add the extra "
            "productivity of a denser, better-connected city, using elasticities like this part's dial. "
            "<bookmark mark='d'/> And retailers and logistics firms use gravity models to decide where to put a "
            "shop or a warehouse."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.briefcase(2.4), B.city(3.2), buff=1.0), r"who does this for a living?", E.ACCENT),
                B.Panel(B.row(D.tower_crane(2.8), D.certificate(2.2, title="ZONING"), D.price_tag("RENT", 1.8), buff=0.8), r"city planners: what will a tower do to rents?", CITY),
                B.Panel(B.row(B.tower(1.2), D.price_tag("$ ?", 1.9), B.plot((lambda x: 0.85 * 2.718 ** (-2 * x), RENT), w=3.4, h=2.1), buff=0.8), r"property analysts: what's this address worth? (schematic)", RENT),
                B.Panel(B.row(D.locomotive(2.8), B.pic("clock", 1.7), B.city(2.6), buff=0.8), r"transport ministries: time saved, and a denser city", ROAD),
                B.Panel(B.row(D.shop(2.0), D.warehouse(2.2), D.van(2.2), label("?", font_size=150, color=E.ACCENT), buff=0.7), r"and shops: where should the next one go?", GOLD),
            ], tag=tag)
        self.clear_scene()

    def called(self):
        c = calls.CALLS["cairncross_1997"]
        W = load("wfh")
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=17, tall=4.4).move_to(UP * 0.3)
        tag = published_tag(r"Cairncross (1997); \ Barrero, \ Bloom and Davis, \ via FRED", corner=DR, font_size=12)
        foot = label(r"cheaper communication made the best places more valuable, \ not less", font_size=20,
                     color=GREY_A).to_edge(DOWN, buff=0.7)
        with self.voiceover(
            "Called it? <bookmark mark='a'/> In 1997 Frances Cairncross, a journalist at The Economist, published "
            "The Death of Distance. As communication became nearly free, she argued, distance would stop deciding "
            "its cost, location would matter less to most decisions of business, and more people would work from "
            "home. <bookmark mark='b'/> The cost of communicating did collapse, and after 2020 about a quarter of "
            f"America's paid working days were worked from home, {W['last12']:.0f} percent over the last year of "
            "data. But economic activity kept concentrating in large, expensive cities, and their wage premium "
            "grew. <bookmark mark='c'/> The verdict: partly right. <bookmark mark='d'/> Cheaper communication made "
            "the places where people meet more valuable, not less."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1]), FadeIn(tag))
            vo.wait_until("b")
            self.play(Indicate(cc.right, color=WHITE, scale_factor=1.01))
            vo.wait_until("c")
            self.play(FadeIn(cc.stamp, scale=1.3))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.clear_scene()
