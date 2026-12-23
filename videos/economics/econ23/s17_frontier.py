from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ23.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ the return on everything", r"What have the world's assets paid over a century and "
             r"a half?", "Chapter fifteen. Frontier: the return on everything.",
             lit={2019: r"Jordà et al.", 2013: r"He and Krishnamurthy", 2014: r"Adrian, Etula, Muir"},
             scale=("world",), horizon=("a century",))
        self.everything()
        self.intermediaries()
        self.open()

    def everything(self):
        rows = [(r"housing", 0.07, 0.08, HOUSE), (r"equities", 0.07, 0.07, STOCK), (r"government bonds", 0.025, 0.025,
                                                                                       BILL),
                (r"bills", 0.01, 0.01, SDF)]
        ax = plane([0.4, 4.6], [0, 0.09], center=LEFT * 1.8 + DOWN * 0.5, x_length=7.6, y_length=4.6, xticks=[],
                   yticks=[0, 0.02, 0.04, 0.06, 0.08], ylabel=r"average real return a year, \ 16 countries, \ "
                   r"1870--2015", yfmt=lambda v: f"{100 * v:.0f}\\%", font_size=15)
        bars = VGroup()
        for k, (name, lo, hi, col) in enumerate(rows):
            x = k + 1
            b = Rectangle(width=ax.ax.c2p(x + 0.3, 0)[0] - ax.ax.c2p(x - 0.3, 0)[0],
                          height=ax.ax.c2p(0, lo)[1] - ax.ax.c2p(0, 0)[1], stroke_width=0, fill_color=col,
                          fill_opacity=0.85).move_to(ax.ax.c2p(x, 0), aligned_edge=DOWN)
            nm = label(name, font_size=18, color=col).next_to(ax.ax.c2p(x, 0), DOWN, buff=0.15)
            txt = (rf"about {100 * lo:.0f}--{100 * hi:.0f}\%" if hi != lo else rf"about {100 * lo:g}\%")
            val = label(txt, font_size=17, color=col).next_to(b, UP, buff=0.08)
            bars.add(VGroup(b, nm, val))
        side = VGroup(
            flush(r"Òscar Jordà, \ Katharina Knoll, \\ Dmitry Kuvshinov, \ Moritz \\ Schularick, \ Alan Taylor, \ "
                  r"2019", font_size=18, color=E.ACCENT),
            flush(r"housing matches equities, \\ with far less volatility", font_size=19, color=HOUSE),
            flush(r"risky returns well above \\ growth for most of the \\ period: \ $r > g$", font_size=19,
                  color=WHITE),
            flush(r"safe returns low, \ and \\ sometimes below growth", font_size=19, color=BILL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        tag = published_tag(r"Jordà, Knoll, Kuvshinov, Schularick and Taylor, QJE 134(3) (2019); \ NBER WP 24112",
                            corner=DR, font_size=12)
        with self.voiceover(
            "The frontier has widened the data from America to the world. <bookmark mark='a'/> Òscar Jordà, "
            "Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor assembled total returns on "
            "housing, equities, government bonds and bills for sixteen rich countries from 1870 to 2015. "
            "<bookmark mark='b'/> Equities returned about seven percent a year after inflation. Housing returned as "
            "much or a little more, about seven to eight, with far less volatility. Bonds about two and a half, "
            "bills about one. <bookmark mark='c'/> The return on risky wealth was well above the growth rate for "
            "most of the period, the inequality that Part forty takes up. <bookmark mark='d'/> The safe rate was "
            "low, and sometimes below growth: Tirole's condition, and Part thirty-two's question of whether "
            "governments can borrow for free."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(*[GrowFromEdge(b[0], DOWN) for b in bars], *[FadeIn(b[1:]) for b in bars])
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def intermediaries(self):
        tag = published_tag(r"He and Krishnamurthy, AER 103(2) (2013); \ Adrian, Etula and Muir, JF 69(6) (2014)",
                            corner=DR, font_size=16)
        with self.voiceover(
            "A second frontier asks whose marginal utility prices assets. <bookmark mark='a'/> For many markets the "
            "marginal buyer is not a household but a bank or a dealer. <bookmark mark='b'/> Then the discount factor "
            "that matters is theirs, and it moves with their capital and leverage. <bookmark mark='c'/> Zhiguo He "
            "and Arvind Krishnamurthy built the theory; Tobias Adrian, Erkko Etula and Tyler Muir found that dealers' "
            "leverage prices a wide range of portfolios. <bookmark mark='d'/> When intermediaries run short of "
            "capital, risk premia jump, as they did in 2008: Parts twenty-six and thirty-three."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.person(2.6, color=CONS), label("?", font_size=170, color=E.ACCENT), buff=0.8), r"whose hunger sets the price?", E.ACCENT),
                B.Panel(B.row(B.crossed(D.house(2.4)), D.bank_building(3.0), buff=1.4), r"often not a household: a bank, or a dealer", FIRM),
                B.Panel(B.row(D.bank_building(2.6), B.stack([(r"capital", 1, VALUE), (r"borrowed", 5, BILL)], height=2.8, width=1.3, size=44), buff=1.0), r"then $m$ moves with their borrowing (schematic)", SDF),
                B.Panel(B.row(D.book(2.0), B.arrow(), B.pic("scatter", 2.8), buff=0.9), r"a theory, then a test on many portfolios", GREY_A),
                B.Panel(B.row(B.crossed(B.coins(4, 1.8, color=VALUE)), B.arrow(1.4), B.bars([(1, "", "", RISK), (4, "", r"2008", RISK)], width=1.2, buff=0.9), buff=1.0), r"capital short, premia jump (schematic)", RISK),
            ], tag=tag)
        self.clear_scene()

    def open(self):
        cards = point_cards([
            (r"which repair?", r"habits, \ long-run risk \\ or disasters, \ or all three?", RISK, "options"),
            (r"whose discount factor?", r"households, \ intermediaries, \\ or beliefs?", SDF, "two_paths"),
            (r"investment and $q$", r"why investment tracks \\ cash flow more than $q$", FIRM, "two_trends"),
            (r"low safe rates", r"$r < g$: \ bubbles, \\ debt and secular stagnation", BILL, "decay"),
        ], width=12.4, cols=2, font_size=22, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"open questions", font_size=34, color=E.ACCENT).to_edge(UP, buff=0.6)
        with self.voiceover(
            "Open questions. <bookmark mark='a'/> Which repair of the puzzle is right: habits, long-run risk, "
            "disasters, or some of each? <bookmark mark='b'/> Whose discount factor prices assets: households', "
            "intermediaries', or simply beliefs that are wrong? <bookmark mark='c'/> Why does investment track cash "
            "flow more closely than q, as the theory says it should not? <bookmark mark='d'/> And what low safe "
            "rates mean for bubbles, for public debt, and for the stagnation that Part thirty-one takes up."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
