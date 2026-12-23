from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ21.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 15, r"In practice: \ R\&D policy and productivity analysis", r"How do governments pay for research, "
             r"\ and who measures productivity?", "Chapter fifteen. In practice: R and D policy and productivity "
             "analysis.", lit={2019: r"a toolkit", 2023: r"the UK's threshold"}, scale=("firm", "nation"),
             horizon=("a year", "a decade"))
        self.credits()
        self.jobs()

    def credits(self):
        tag = published_tag(r"Dechezlepr\^etre, Einio, Martin, Nguyen and Van Reenen, AEJ: Policy 15(4) (2023); \ "
                            r"Bloom, Van Reenen and Williams, JEP 33(3) (2019)", corner=DR, font_size=11)
        with self.voiceover(
            "Governments act on the dial mostly through taxes. <bookmark mark='a'/> An R and D tax credit cuts the "
            "cost of research for any firm that does it. Does it work? <bookmark mark='b'/> Britain offered a more "
            "generous scheme to small and medium-sized firms, and in 2008 raised the size threshold for it, a "
            "natural experiment that Antoine Dechezleprêtre and his co-authors analysed as a regression "
            "discontinuity. <bookmark mark='c'/> Firms just below the new threshold did more research and filed "
            "more patents, for up to seven years. <bookmark mark='d'/> The effects were largest for firms short of "
            "finance, and the research spilled over to technologically close firms. <bookmark mark='e'/> Bloom, "
            "Van Reenen and Williams's survey of the tools concludes that tax credits and direct public research "
            "both work, and that expanding the supply of scientists, through universities and immigration, helps "
            "most in the long run, <bookmark mark='f'/> because when the number of scientists is fixed, subsidies "
            "mainly raise their pay."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.capitol(2.8), D.calculator(1.8), buff=1.1), r"governments act mostly through taxes", E.ACCENT),
                B.Panel(B.row(D.flask(2.4), D.price_tag("-%", 2.4), label("?", font_size=150, color=E.ACCENT), buff=0.8), r"make research cheaper: does it work?", IDEA),
                B.Panel(B.row(B.named(D.shop(2.0), r"small: generous", IDEA, 40), DashedLine(UP * 1.5, DOWN * 1.5, stroke_width=8, color=GREY_A), B.arrow(1.2, GREY_A), B.named(D.factory(2.4), r"large: less", GREY_B, 40), buff=0.7), r"Britain, 2008: the line moved", GREY_A),
                B.Panel(B.bars([(2.4, "", r"just below the line", RESEARCH), (1.2, "", r"just above", GREY_B)], width=1.8, buff=2.6), r"more research, more patents, for years (schematic)", RESEARCH),
                B.Panel(B.row(D.shop(2.2), B.crossed(D.bank_building(2.2)), B.arrow(1.2, IDEA), B.many(lambda j: D.shop(1.2), 4, 2, 0.2), buff=0.6), r"most where cash was short, and it spilled over", HOLD),
                B.Panel(B.row(*[B.named(m, t, IDEA, 38) for m, t in ((D.calculator(1.4), r"credits work"), (D.flask(1.8), r"public research works"), (D.mortarboard(2.0), r"more scientists: best"))], buff=1.2), r"a survey of the tools", SKILL),
                B.Panel(B.row(D.person(2.4, color=RESEARCH), B.coins(6, 2.4), buff=0.8), r"with few scientists, subsidies raise their pay", GREY_B),
            ], tag=tag)
        self.clear_scene()

    def jobs(self):
        cards = point_cards([
            (r"statistical agencies", r"productivity statistics: \\ multifactor productivity, \\ by industry", OUTPUT, "table"),
            (r"finance ministries", r"R\&D tax credits: \\ cost, \ take-up, \ evaluation", IDEA, "bank_building"),
            (r"competition authorities", r"misallocation, \ market power \\ and the spread of firms' productivity",
             WEDGE, "scales"),
            (r"firms and consultancies", r"management practices, \\ technology adoption", INST, "factory"),
        ], width=12.6, cols=2, font_size=22, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"who uses this", font_size=34, color=E.ACCENT).to_edge(UP, buff=0.6)
        with self.voiceover(
            "Who does this work? <bookmark mark='a'/> Statistical agencies, which publish multifactor productivity, "
            "the residual, industry by industry. <bookmark mark='b'/> Finance ministries, which design and evaluate "
            "R and D tax credits. <bookmark mark='c'/> Competition authorities, who watch the spread of productivity "
            "and markups across firms, the subject of part forty-three. <bookmark mark='d'/> And firms and "
            "consultancies, measuring management practices and how fast new technology is adopted, part sixty-two's "
            "subject."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
