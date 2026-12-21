from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ23.common import *  # noqa: F403


class MM(VoiceoverScene):
    def construct(self):
        card(self, 4, r"Modigliani and Miller: \ the pie and its slices", r"Does it matter how a firm is financed?",
             "Chapter four. Modigliani and Miller: the pie and its slices.",
             lit={1958: r"Modigliani and Miller", 1984: r"Myers and Majluf"}, scale=("firm",), horizon=("years",))
        self.pie()
        self.leverage()
        self.breaks()

    def pie(self):
        def pie(debt_share, center):
            g = VGroup(Circle(radius=1.3, color=GREY_B, stroke_width=2).move_to(center))
            if debt_share > 0:
                g.add(Sector(radius=1.3, angle=TAU * debt_share, start_angle=PI / 2, arc_center=center,
                             color=BILL, fill_opacity=0.75, stroke_width=0))
            g.add(Sector(radius=1.3, angle=TAU * (1 - debt_share), start_angle=PI / 2 + TAU * debt_share,
                         arc_center=center, color=STOCK, fill_opacity=0.75, stroke_width=0))
            return g
        p1 = pie(0.0, LEFT * 3.5 + UP * 0.3)
        p2 = pie(0.5, RIGHT * 3.5 + UP * 0.3)
        l1 = label(r"all equity", font_size=22, color=STOCK).next_to(p1, DOWN, buff=0.3)
        l2 = label(r"half debt, \ half equity", font_size=22, color=GREY_A).next_to(p2, DOWN, buff=0.3)
        same = label(r"the same factories, \ the same cash flows: \ the same pie", font_size=25,
                     color=E.ACCENT).to_edge(UP, buff=0.6)
        rule = label(r"in a perfect market, \ the firm's value does not depend on how it is sliced", font_size=24,
                     color=WHITE).to_edge(DOWN, buff=1.0)
        tag = published_tag(r"Modigliani and Miller, AER 48(3) (1958): \ 261--297", corner=DR, font_size=12)
        with self.voiceover(
            "In 1958 Franco Modigliani and Merton Miller asked whether it matters how a firm pays for its capital. "
            "<bookmark mark='a'/> A firm is its factories and the cash they produce: a pie. Financing decides only "
            "how the pie is sliced between lenders and shareholders. <bookmark mark='b'/> All equity, or half debt "
            "and half equity: the same factories, the same cash. <bookmark mark='c'/> In a perfect market, with no "
            "taxes, no costs of bankruptcy and everyone equally informed, the value of the firm cannot depend on the "
            "slicing. If it did, an investor could buy the cheaper firm, borrow or lend on the side to copy the "
            "other's slicing, and pocket the difference."
        ) as vo:
            self.play(FadeIn(p1), FadeIn(l1), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(same))
            vo.wait_until("b")
            self.play(FadeIn(p2), FadeIn(l2))
            vo.wait_until("c")
            self.play(FadeIn(rule))
        self.clear_scene()

    def leverage(self):
        with self.voiceover(
            "The theorem has a second half that every finance student learns. <bookmark mark='a'/> The return "
            "shareholders require rises with leverage: the return on the firm's assets, plus the debt-to-equity "
            "ratio times the gap between that and the rate on debt. <bookmark mark='b'/> Borrowing makes the "
            "remaining equity riskier, so shareholders demand more. <bookmark mark='c'/> The weighted average cost "
            "of capital does not change: debt that looks cheap only makes equity dearer. <bookmark mark='d'/> If "
            "the assets earn eight percent and debt costs four, a firm financed half by debt has equity that must "
            "earn twelve; the average is still eight."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.book(2.2), B.say_(r"part 2", GREY_A, 80), buff=0.9), r"the half every finance student learns", E.ACCENT),
                B.Panel(MathTex(r"r_E = r_A + \frac{D}{E}\,(r_A - r_D)", font_size=130), r"what shareholders require rises with debt", STOCK),
                B.Panel(B.row(B.named(B.stack([(r"shares", 5, STOCK), (r"debt", 1, BILL)], height=2.8, width=1.2, size=40), r"calm", GREY_A, 42), B.named(B.stack([(r"shares", 1.6, STOCK), (r"debt", 4.4, BILL)], height=2.8, width=1.2, size=40), r"riskier", HOLD, 42), buff=1.6), r"a thinner slice takes all the risk", HOLD),
                B.Panel(B.plot((lambda x: 0.25, BILL), (lambda x: 0.45, WHITE), (lambda x: 0.45 + 0.45 * x * x, STOCK), names=((r"shares", 1.0, 0.9, STOCK), (r"average", 1.0, 0.45, WHITE), (r"debt", 1.0, 0.25, BILL))), r"cheap debt only makes shares dearer (schematic)", E.ACCENT),
                B.Panel(B.bars([(4, r"4\%", r"debt", BILL), (8, r"8\%", r"the average", WHITE), (12, r"12\%", r"shares", STOCK)], width=1.6, buff=1.6), r"half and half: the average doesn't move", WHITE),
            ])
        self.clear_scene()

    def breaks(self):
        tag = published_tag(r"Myers and Majluf, JFE 13(2) (1984)", corner=DR, font_size=16)
        with self.voiceover(
            "The theorem is false in practice, and that is its use. <bookmark mark='a'/> It tells you exactly what "
            "must be true for financing to matter. <bookmark mark='b'/> Taxes: interest is deductible and dividends "
            "are not, so debt saves tax. <bookmark mark='c'/> Bankruptcy: too much debt brings costly distress. "
            "<bookmark mark='d'/> Information: managers know more than investors, so a share issue signals that the "
            "shares are dear, as Stewart Myers and Nicholas Majluf argued. <bookmark mark='e'/> Agency: debt "
            "disciplines managers, and tempts shareholders to gamble with lenders' money, as in Part fourteen. "
            "Each failure is a reason financing matters, and Parts twenty-six and thirty-three build on them."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.crossed(D.certificate(3.6, title="THEOREM")), r"false in practice: that is its use", E.ACCENT),
                B.Panel(B.row(D.magnifier(1.3), B.stack([(r"shares", 3, STOCK), (r"debt", 3, BILL)], height=2.8, width=1.3, size=44), buff=1.0), r"it says what must be true for debt to matter", GREY_A),
                B.Panel(B.row(D.invoice(2.8), D.price_tag("-TAX", 2.8), buff=1.0), r"1. taxes: interest is deductible", BILL),
                B.Panel(B.row(D.factory(2.8), D.gavel(2.4), buff=1.0), r"2. bankruptcy: distress is costly", HOLD),
                B.Panel(B.row(D.person(2.4, color=FIRM), B.bubble(r"we're selling shares!", FIRM, 46), D.person(2.0, color=GREY_B), label("?", font_size=130, color=HOLD), buff=0.4), r"3. information: are they too dear, then?", FIRM),
                B.Panel(B.row(D.person(2.4, color=RISK), B.pic("dice", 2.2), B.coins(5, 2.0, color=BILL), buff=0.8), r"4. agency: gambling with lenders' money", RISK),
            ], tag=tag)
        self.clear_scene()
