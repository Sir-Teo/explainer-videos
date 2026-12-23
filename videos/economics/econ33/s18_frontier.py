from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ33.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 16, r"Frontier: \ crises in models and in new places", r"Where will the next one come from?",
             "Chapter sixteen. Frontier: crises in models and in new places.",
             lit={2014: r"Brunnermeier and Sannikov", 2020: r"the dash for cash"}, scale=("market", "world"),
             horizon=("a year", "a decade"))
        self.paradox()
        self.nonbanks()
        self.questions()

    def paradox(self):
        tag = published_tag(r"Brunnermeier and Sannikov, \ \emph{AER} 104(2) (2014)", corner=DR, font_size=16)
        with self.voiceover(
            "Where is the research now? <bookmark mark='a'/> The models of Parts twenty-nine and thirty are usually "
            "solved near their steady state, where a crisis can only be a large shock. <bookmark mark='b'/> Markus "
            "Brunnermeier and Yuliy Sannikov solved a model with a financial sector globally, and found two "
            "regimes. <bookmark mark='c'/> Near normal times the economy is stable. After losses push experts' net "
            "worth down, prices, leverage and volatility feed on each other, the loops of chapters four to six, "
            "and the economy can stay in the bad region for a long time. <bookmark mark='d'/> And a volatility "
            "paradox: when measured risk is low, the experts borrow more, so the system is most fragile when it "
            "looks safest. Minsky's idea, as an equation."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.4), D.laptop(2.8), buff=1.0), r"where is the research now?", E.ACCENT),
                B.Panel(VGroup(B.plot((lambda x: 0.12 + 2.4 * (x - 0.5) ** 2, GREY_B)), Dot([3.3, 0.2 * 3.5, 0], radius=0.22, color=OUTPUT)), r"the usual models live near calm", GREY_A),
                B.Panel(VGroup(B.plot((lambda x: 0.2 + 5.0 * (x - 0.25) ** 2 if x < 0.5 else 0.12 + 5.2 * (x - 0.78) ** 2 * (1 if x > 0.78 else 0.98), CALM)), Dot([0.25 * 6.6, 0.29 * 3.5, 0], radius=0.2, color=OUTPUT), Dot([0.78 * 6.6, 0.21 * 3.5, 0], radius=0.2, color=CRISIS)), r"solved in full, there are two regimes (schematic)", CALM),
                B.Panel(B.row(B.pic("repeat", 2.4), *[B.note_(t, CRISIS, 46, 2.6) for t in (r"prices", r"leverage", r"volatility")], buff=0.45), r"after losses, each feeds the others, for years", CRISIS),
                B.Panel(B.row(B.named(D.sun(0.9), r"looks safest", CALM, 46), B.arrow(), B.named(B.coins(8, 2.4, color=CREDIT), r"borrows most", CREDIT, 46), B.arrow(), B.named(D.storm(1.9), r"most fragile", CRISIS, 46), buff=0.7), r"the volatility paradox: Minsky, as an equation", CRISIS),
            ], tag=tag)
        self.clear_scene()

    def nonbanks(self):
        F = load("frontier")
        ax = plane([2000, 2027], [0, 9], center=LEFT * 1.8 + DOWN * 0.4, x_length=9.0, y_length=4.4,
                   xticks=[2000, 2005, 2010, 2015, 2020, 2025], yticks=[0, 3, 6, 9],
                   ylabel=r"money market funds' assets, \ \$ trillion", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:.0f}", font_size=14)
        ln = path(ax, F["t"], F["mmf"], CB, 3.2, xr=(2000, 2027), smooth=False)
        side = VGroup(
            label(rf"2008: \ \${F['peak08']:.1f} trillion", font_size=20, color=CB),
            label(rf"{F['last_date'][:4]}: \ \${F['last']:.1f} trillion", font_size=20, color=CB),
            flush(r"runnable money \\ outside the banks: \\ rescued in 2008, \\ and again in March 2020", font_size=19,
                  color=CRISIS),
            flush(r"the new questions: \\ funds, \ insurers, \ private credit, \\ stablecoins; \ climate and \\ "
                  r"cyber risk", font_size=19, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.3)
        tag = data_tag(r"Board of Governors, \ Financial Accounts (Z.1), \ via FRED: \ MMMFFAQ027S", corner=DR,
                       font_size=12)
        with self.voiceover(
            "Second, the next crisis may not start in a bank. <bookmark mark='a'/> Money market funds, whose shares "
            "behave like deposits without being insured, held "
            f"{F['peak08']:.1f} trillion dollars in 2008, when one broke the buck. <bookmark mark='b'/> They now "
            f"hold {F['last']:.1f} trillion. <bookmark mark='c'/> In March 2020, in the dash for cash at the start "
            "of the pandemic, they had to be rescued again, and even the market for Treasury bonds came under severe "
            "strain. <bookmark mark='d'/> Regulators are now asking the questions of this part about investment "
            "funds, insurers, private credit and stablecoins, and about risks that are new: a changing climate that "
            "reprices whole classes of assets, and a cyber attack that stops payments."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag))
            vo.wait_until("a")
            self.play(Create(ln), FadeIn(side[0]), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def questions(self):
        tag = published_tag(r"Brunnermeier and Sannikov (2014); \ Jord\`a, \ Schularick and Taylor (2013); \ "
                            r"Greenwood et al. (2022)", corner=DR, font_size=16)
        with self.voiceover(
            "The open questions. <bookmark mark='a'/> When to lean against a boom, and with which tool, given how "
            "often booms end quietly. <bookmark mark='b'/> How much of a crisis's cost is the crisis itself, and "
            "how much the boom and misallocation that came before it. <bookmark mark='c'/> Whether rescues that "
            "everyone now expects make the next boom bigger. <bookmark mark='d'/> Where the leverage has gone, now "
            "that so much lending happens outside banks. <bookmark mark='e'/> And the Queen's question, which has "
            "not gone away: why the many bright people inside a system find it so hard to see the risk of the "
            "whole."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.6), label("?", font_size=190, color=E.ACCENT), buff=0.8), r"the open questions", E.ACCENT),
                B.Panel(B.row(D.wrench(2.0), B.plot((lambda x: 0.1 + 0.75 * x ** 1.5, CREDIT), w=3.6, h=2.3), buff=0.9), r"when to lean on a boom, if many end quietly?", CREDIT),
                B.Panel(B.row(B.named(B.plot((lambda x: 0.8 - 0.6 * x, CRISIS), w=2.6, h=1.8), r"the crisis?", CRISIS, 46), label(r"or", font_size=60), B.named(B.plot((lambda x: 0.2 + 0.6 * x, CREDIT), w=2.6, h=1.8), r"the boom?", CREDIT, 46), buff=1.2), r"which one does the damage?", CRISIS),
                B.Panel(B.row(D.umbrella(2.4), B.arrow(), B.coins(8, 2.6, color=CREDIT), buff=1.0), r"do expected rescues grow the next boom?", CB),
                B.Panel(B.row(B.crossed(D.bank_building(2.2)), B.arrow(), D.magnifier(1.1), label("?", font_size=160, color=E.ACCENT), buff=0.7), r"where has the leverage gone?", CREDIT),
                B.Panel(B.row(B.people(8, GREY_B, 1.2, 4), B.pic("eye_crossed", 2.2), buff=1.0), r"why do bright people inside not see the whole?", HOLD),
            ], tag=tag)
        self.clear_scene()
