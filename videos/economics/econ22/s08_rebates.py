from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ22.common import *  # noqa: F403


class Rebates(VoiceoverScene):
    def construct(self):
        card(self, 7, r"The rebate experiments", r"What did households do with cheques whose timing was random?",
             "Chapter seven. The rebate experiments.", lit={2001: r"rebates", 2008: r"payments", 2020: r"EIPs",
                                                             2003: r"Hsieh", 2018: r"Kueng"},
             scale=("household", "nation"), horizon=("a quarter",))
        self.design()
        self.results()
        self.alaska()
        self.call()

    def design(self):
        sc = study_card(r"Household Expenditure and the Income Tax Rebates of 2001", r"David Johnson, \ Jonathan "
                        r"Parker \ and Nicholas Souleles, \ American Economic Review, \ 2006", [
                            (r"what varied", r"the three months in which the cheque arrived, \ set by the "
                                             r"second-to-last digit of the Social Security number"),
                            (r"the data", r"the Consumer Expenditure Survey: \ households interviewed every three "
                                          r"months, \ with special questions about the rebate"),
                            (r"the comparison", r"the change in spending of households whose cheque came in a given "
                                                r"three months, \ against households whose cheque had not yet come"),
                            (r"why it works", r"the timing is random, \ so early and late households are alike in "
                                              r"everything else"),
                        ], design="RCT", width=12.4, font_size=22).move_to(UP * 0.1)
        with self.voiceover(
            "Back to the cheques. <bookmark mark='a'/> The government's own survey of household spending, the "
            "Consumer Expenditure Survey, interviews each household every three months. In 2001 it added questions "
            "about the rebate: whether it came, and when. <bookmark mark='b'/> Johnson, Parker and Souleles compared "
            "the change in spending of households whose cheque arrived in a given three months with the change for "
            "households whose cheque had not yet come. <bookmark mark='c'/> Because the timing was set by a digit, "
            "the early and the late households are alike in everything else: their incomes, their jobs, the shock "
            "of September the eleventh. Any difference in spending is the cheque."
        ) as vo:
            self.play(FadeIn(sc.card), FadeIn(sc[1][0]), FadeIn(sc[2]))
            vo.wait_until("a")
            self.play(FadeIn(sc.body[0]), FadeIn(sc.body[1]))
            vo.wait_until("b")
            self.play(FadeIn(sc.body[2]))
            vo.wait_until("c")
            self.play(FadeIn(sc.body[3]))
        self.clear_scene()

    def results(self):
        j = tables.MPC_STUDIES.data
        tag = published_tag(r"Johnson, Parker and Souleles (2006); \ Parker, Souleles, Johnson and McClelland, AER "
                            r"103(6) (2013); \ Parker, Schild, Erhard and Johnson, NBER WP 29648 (2022)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "What they found. <bookmark mark='a'/> In 2001, households spent twenty to forty percent of the rebate "
            "on nondurables in the three months it arrived, and about two-thirds of it by the end of the following "
            "three months. <bookmark mark='b'/> The response was largest for households with little liquid wealth, "
            "or low income: just where the buffer-stock line was steep. <bookmark mark='c'/> In 2008 the economic "
            "stimulus payments were again timed by Social Security numbers. On nondurables, twelve to thirty "
            "percent; counting durable goods, mostly vehicles, fifty to ninety. <bookmark mark='d'/> In 2020 the "
            "economic impact payments of the pandemic were larger, and the response smaller: about ten percent on "
            "nondurables and services in the three months of arrival, though about twenty-two percent for "
            "households with little liquid wealth. <bookmark mark='e'/> Many households had cash in hand, and "
            "there were fewer places open to spend it. The propensity to spend is not a constant of nature. It "
            "depends on who gets the money, and when."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.note_bill(3.0), D.magnifier(1.2), buff=1.0), r"what they found", E.ACCENT),
                B.Panel(B.bars([(30, r"20--40\%", r"in 3 months", SAVE), (66.7, r"about $\frac{2}{3}$", r"in 6 months", SAVE)], width=1.8, buff=2.4, top=100), r"2001: the share of the rebate spent", SAVE),
                B.Panel(B.row(B.named(B.coins(1, 0.5), r"little cash: spent most", CASH, 40), B.named(B.coins(6, 2.6), r"plenty: spent less", GREY_A, 40), buff=2.2, edge=DOWN), r"it depends who gets it", CASH),
                B.Panel(B.bars([(21, r"12--30\%", r"nondurables", SPEND), (70, r"50--90\%", r"with durables", SPEND)], width=1.8, buff=2.4, top=100), r"2008: many bought a car", SPEND),
                B.Panel(B.bars([(100 * j["parker2022"]["value"], rf"{100 * j['parker2022']['value']:.0f}\%", r"everyone", HOUSE), (100 * j["parker2022"]["low_liquid"], rf"{100 * j['parker2022']['low_liquid']:.0f}\%", r"short of cash", CASH)], width=1.8, buff=2.4, top=35), r"2020: bigger cheques, smaller response", HOUSE),
                B.Panel(B.row(B.crossed(D.shop(2.8)), B.coins(6, 2.6), buff=1.6), r"few places open, and cash in hand", GREY_A),
            ], tag=tag)
        self.clear_scene()

    def alaska(self):
        tag = published_tag(r"Hsieh, AER 93(1) (2003): \ 397--405; \ Kueng, QJE 133(4) (2018): \ 1693--1751",
                            corner=DR, font_size=16)
        with self.voiceover(
            "Is the rebate special? <bookmark mark='a'/> Alaska pays every resident a dividend each autumn from the "
            "state's oil fund. It is large, it comes every year, and its size is announced months ahead: the "
            "anticipated income change Hall's theory says should not matter. <bookmark mark='b'/> In 2003 "
            "Chang-Tai Hsieh found, in survey data, no response of spending to the dividend, though the same "
            "households did respond to their income-tax refunds. Large, regular, well-known payments seemed to be "
            "smoothed. <bookmark mark='c'/> Then in 2018 Lorenz Kueng looked at account data from a personal-finance "
            "app, which records spending far more accurately than a survey. About twenty-five percent of the "
            "dividend went on nondurables and services within a quarter. <bookmark mark='d'/> And the response "
            "rose with income: above half for high-income households with plenty of liquid assets, who could easily "
            "have smoothed. <bookmark mark='e'/> His reading: for a payment that is small next to a large income, "
            "not bothering to smooth it costs almost nothing. Behaviour that breaks the theory can be nearly "
            "rational."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.note_bill(2.8), label("?", font_size=170, color=E.ACCENT), buff=1.0), r"is the rebate special?", E.ACCENT),
                B.Panel(B.then(D.pumpjack(3.0), B.many(lambda k: D.note_bill(1.2), 6, 3, 0.2), B.people(3, SAVE, 1.4)), r"Alaska pays everyone, every autumn", GREY_A),
                B.Panel(B.bars([(0.02, r"none", r"the dividend", SPEND), (2, r"yes", r"a tax refund", HOLD)], width=1.8, buff=2.6), r"2003, in surveys: it was smoothed (schematic)", SPEND),
                B.Panel(B.row(D.phone(3.0), B.donut(0.25, SAVE), buff=1.6), r"2018, in bank data: a quarter spent at once", SAVE),
                B.Panel(B.row(B.coins(7, 3.0), B.donut(0.5, SAVE, says=r"$> \frac{1}{2}$"), buff=1.6), r"and the rich spent more than half", SAVE),
                B.Panel(B.row(B.coins(9, 3.4), B.coins(1, 0.38, color=SAVE), buff=1.4, edge=DOWN), r"next to a big income, why bother to smooth?", GREY_B),
            ], tag=tag)
        self.clear_scene()

    def call(self):
        c = calls.CALLS["hall_random_walk"]
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=20, tall=4.4).move_to(UP * 0.1)
        tag = published_tag(r"Hall (1978); \ Johnson, Parker and Souleles (2006); \ Hsieh (2003); \ Kueng (2018)",
                            corner=DR, font_size=12)
        with self.voiceover(
            "Called it? <bookmark mark='a'/> Hall's prediction, in 1978: nothing known today, anticipated changes in "
            "income included, should predict how consumption changes next. <bookmark mark='b'/> Randomly timed, "
            "announced payments in 2001 and 2008 raised spending in the quarter they arrived, most for households "
            "short of cash. Alaska's dividend showed no response in survey data, but a clear one in account data. "
            "<bookmark mark='c'/> Partly right. The theory describes households with cash to spare and a reason to "
            "care, and many households are not like that."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1]), FadeIn(tag))
            vo.wait_until("b")
            self.play(Indicate(cc.right, color=WHITE, scale_factor=1.01))
            vo.wait_until("c")
            self.play(FadeIn(cc.stamp, scale=1.3))
        self.clear_scene()
