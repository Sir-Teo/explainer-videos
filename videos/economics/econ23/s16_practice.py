from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ23.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ capital budgeting, \ valuation, \ pensions", r"Where do these formulas decide "
             r"real money?", "Chapter fourteen. In practice: capital budgeting, valuation, pensions.",
             lit={2011: r"Novy-Marx and Rauh"}, scale=("firm", "nation"), horizon=("years", "decades"))
        self.budgeting()
        self.pensions()
        self.who()

    def budgeting(self):
        with self.voiceover(
            "Where do these formulas decide real money? <bookmark mark='a'/> In every firm's capital budget. A "
            "project is worth building if the present value of its expected cash exceeds its cost. "
            "<bookmark mark='b'/> The discount rate should match the project's own risk, its covariance with bad "
            "times, not the firm's average: that is Modigliani and Miller's lesson applied. "
            "<bookmark mark='c'/> And the option to wait means a positive net present value is necessary, not "
            "sufficient. <bookmark mark='d'/> In valuing a company, analysts forecast cash for a few years and then "
            "put a Gordon formula on everything after. <bookmark mark='e'/> That terminal value is often most of the "
            "answer, and as chapter one showed, one point on the discount rate moves it by a fifth."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.briefcase(2.6), B.coins(6, 2.4), buff=1.0), r"where do these formulas move real money?", E.ACCENT),
                B.Panel(B.row(B.named(B.coins(6, 2.4, color=VALUE), r"cash to come, today", VALUE, 42), label(r"$>$", font_size=130), B.named(B.coins(4, 1.6, color=GREY_B), r"what it costs", GREY_A, 42), buff=1.0, edge=DOWN), r"in every firm's budget: then build", VALUE),
                B.Panel(B.row(B.named(D.shop(2.2), r"steady: a low rate", BILL, 42), B.named(D.rocket(2.4), r"risky: a high rate", RISK, 42), buff=2.0), r"the rate fits the project, not the firm", RISK),
                B.Panel(B.row(label(r"NPV $> 0$", font_size=110, color=VALUE), B.pic("hourglass", 2.4), buff=1.0), r"necessary, not sufficient: you could wait", FIRM),
                B.Panel(B.row(B.bars([(v, "", "", STOCK) for v in (1, 1.15, 1.3, 1.45, 1.6)], width=0.6, buff=0.2, top=3), B.arrow(), MathTex(r"\frac{D}{r-g}", font_size=130, color=VALUE), buff=0.8), r"a few years by hand, then Gordon for ever", STOCK),
                B.Panel(B.row(B.donut(0.2, HOLD, says=r"a fifth"), buff=1), r"one point on the rate takes this much off", HOLD),
            ])
        self.clear_scene()

    def pensions(self):
        tag = published_tag(r"Novy-Marx and Rauh, JF 66(4) (2011): \ 1211--1249, \ and their later summaries",
                            corner=DR, font_size=16)
        with self.voiceover(
            "And in pensions. <bookmark mark='a'/> American state pension funds long discounted the pensions they "
            "had promised at the return they expected to earn on their investments, around eight percent. "
            "<bookmark mark='b'/> But the promises are close to riskless for the people who will receive them, so "
            "the discount factor says to discount them at a near-riskless rate, whatever the fund holds. "
            "<bookmark mark='c'/> Robert Novy-Marx and Joshua Rauh did that calculation: at Treasury rates, the "
            "fifty states' main plans were about three trillion dollars short. <bookmark mark='d'/> The rate chosen "
            "moved the measured gap by trillions. Asset pricing is pension policy."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.person(2.6, color=GREY_B), B.pic("hourglass", 2.4), buff=1.0), r"and in pensions", E.ACCENT),
                B.Panel(B.row(D.capitol(2.8), B.say_(r"8\%", STOCK, 150), buff=1.0), r"discounted at the return states hoped to earn", STOCK),
                B.Panel(B.row(B.pic("shield_check", 2.4), D.certificate(3.0, title="PROMISE"), buff=1.0), r"but a safe promise needs a safe rate", BILL),
                B.Panel(B.say_(r"$-\$3$ trillion", HOLD, 150), r"the gap, at Treasury rates", HOLD),
                B.Panel(B.row(B.pic("gauge_face", 2.6), B.arrow(), B.say_(r"trillions", HOLD, 100), buff=0.8), r"one rate moved it all", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def who(self):
        cards = point_cards([
            (r"corporate finance teams", r"capital budgets, \\ costs of capital", FIRM, "calculator"),
            (r"analysts and investors", r"valuation; \ risk premia \\ and their forecasts", STOCK, "two_trends"),
            (r"pension funds and regulators", r"discounting promises", BILL, "calendar"),
            (r"central banks and treasuries", r"rates, \ house prices \\ and investment", HOUSE, "house"),
        ], width=12.4, cols=2, font_size=22, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"who uses this", font_size=34, color=E.ACCENT).to_edge(UP, buff=0.6)
        with self.voiceover(
            "Who uses this? <bookmark mark='a'/> Corporate finance teams, setting capital budgets and costs of "
            "capital. <bookmark mark='b'/> Analysts and investors, valuing firms and estimating risk premia. "
            "<bookmark mark='c'/> Pension funds and their regulators, discounting promises. <bookmark mark='d'/> And "
            "central banks and treasuries, watching how interest rates move house prices and investment."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
