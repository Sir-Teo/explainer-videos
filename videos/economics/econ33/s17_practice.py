from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ33.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 15, r"In practice: \ financial stability", r"Who watches the system for a living?",
             "Chapter fifteen. In practice: financial stability.", lit={2005: r"Rajan at Jackson Hole"},
             scale=("market", "nation"), horizon=("a quarter", "a year"))
        self.jobs()
        self.called()

    def jobs(self):
        tag = published_tag(r"\emph{Quant, \ Built}, \ Parts 40--41: \ risk", corner=DR, font_size=16)
        with self.voiceover(
            "Who does this for a living? <bookmark mark='a'/> Most central banks now have a financial stability "
            "department, which tracks credit gaps, house prices, leverage and how banks fund themselves, and "
            "publishes a report on the risks once or twice a year. <bookmark mark='b'/> Supervisors run stress "
            "tests of every large bank against a severe scenario every year, the descendants of the tests of May "
            "2009. <bookmark mark='c'/> Inside banks and funds, risk managers measure what a portfolio could lose, "
            "set margins and watch liquidity; the series Quant, Built treats their tools in Parts forty and "
            "forty-one. <bookmark mark='d'/> All of them use this part's ideas: leverage, collateral, booms, and "
            "the loops that join them."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.briefcase(2.4), D.bank_building(2.6), buff=1.0), r"who does this for a living?", E.ACCENT),
                B.Panel(B.row(D.bank_building(2.4), B.pic("gauge_face", 2.2), D.newspaper(1.8), buff=0.8), r"central banks watch for risk, and report it", CB),
                B.Panel(B.row(D.storm(2.2), B.arrow(), D.bank_building(2.4), B.pic("clipboard", 2.0), buff=0.7), r"supervisors: a severe storm for every bank, every year", BANK),
                B.Panel(B.row(D.laptop(2.6), B.plot((lambda x: 0.05 + 0.85 * 2.72 ** (-16 * (x - 0.5) ** 2), CRISIS), w=3.4, h=2.1), buff=1.0), r"risk managers: how much could we lose?", CRISIS),
                B.Panel(B.row(*[B.note_(t, c, 46, 2.7) for t, c in ((r"leverage", CREDIT), (r"collateral", HOUSE), (r"booms", OUTPUT), (r"loops", CRISIS))], buff=0.35), r"all with this part's ideas", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def called(self):
        c = calls.CALLS["rajan_2005"]
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=18, tall=4.4).move_to(UP * 0.3)
        tag = published_tag(r"Rajan, \ Jackson Hole symposium (2005), \ NBER WP 11728", corner=DR, font_size=12)
        foot = label(r"the call was about incentives and liquidity, \ not housing or a date: \ the right kind of "
                     r"warning, \ and the hard kind to act on", font_size=20, color=GREY_A).to_edge(DOWN, buff=0.75)
        with self.voiceover(
            "Called it? <bookmark mark='a'/> In August 2005, at the Kansas City Fed's symposium in Jackson Hole, a "
            "gathering in honour of Alan Greenspan, Raghuram Rajan, then the IMF's chief economist, presented a "
            "paper asking whether financial development had made the world riskier. His answer was yes. Managers "
            "paid for beating their peers are drawn to take risks that rarely show, and to herd; in a boom these "
            "behaviours reinforce each other, creating, in his words, a greater, albeit still small, probability "
            "of a catastrophic meltdown. Many in the room thought him wrong. <bookmark mark='b'/> Three years later "
            "the system came close to the meltdown he described: the rare risks came due together, and the markets "
            "everyone relied on to sell in froze. <bookmark mark='c'/> The verdict: right. <bookmark mark='d'/> But "
            "notice what kind of call it was: about incentives and liquidity, with no date and no mention of "
            "housing. The right kind of warning, and the hard kind to act on."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1]), FadeIn(tag))
            vo.wait_until("b")
            self.play(Indicate(cc.right, color=WHITE, scale_factor=1.01))
            vo.wait_until("c")
            self.play(FadeIn(cc.stamp, scale=1.3))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.clear_scene()
