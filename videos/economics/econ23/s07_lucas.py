from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ23.common import *  # noqa: F403


class Lucas(VoiceoverScene):
    def construct(self):
        card(self, 6, r"The Lucas tree and the stochastic discount factor", r"Where do the 0.8 and the 1.2 come from?",
             "Chapter six. The Lucas tree and the stochastic discount factor.", lit={1978: r"Lucas"},
             scale=("market", "nation"), horizon=("a year",))
        self.tree()
        self.sdf()
        self.riskfree()

    def tree(self):
        rows = VGroup(
            history_card(1978, r"Robert Lucas", r"\emph{Asset Prices in an Exchange Economy}, \ Econometrica",
                         color=STOCK, width=10.6, font_size=22, pic="loaf"),
            label(r"an economy of identical households and fruit trees; \ the fruit cannot be stored", font_size=24,
                  color=GREY_A),
            label(r"so in equilibrium everyone eats the fruit: \ consumption equals dividends", font_size=24,
                  color=CONS),
            label(r"prices must make people content to hold the trees, \ neither buying nor selling", font_size=24,
                  color=WHITE),
            label(r"that is the Euler equation of Part 7, \ applied to a share of a tree", font_size=24,
                  color=E.ACCENT),
        ).arrange(DOWN, buff=0.45).move_to(UP * 0.1)
        tag = published_tag(r"Lucas, Econometrica 46(6) (1978): \ 1429--1445", corner=DR, font_size=12)
        with self.voiceover(
            "In 1978 Robert Lucas built the economy that asset pricing still starts from. <bookmark mark='a'/> "
            "Identical households own fruit trees. The fruit falls each period, in a random amount, and cannot be "
            "stored. <bookmark mark='b'/> So in equilibrium everyone eats exactly what falls: consumption equals "
            "dividends. <bookmark mark='c'/> Prices cannot change what is eaten. They must instead make every "
            "household content to hold the trees it has, neither buying nor selling. <bookmark mark='d'/> That "
            "condition is Part seven's Euler equation, applied to a share in a tree."
        ) as vo:
            self.play(FadeIn(rows[0]), FadeIn(tag))
            for mk, r_ in zip("abcd", rows[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(r_, shift=UP * 0.1))
        self.clear_scene()

    def sdf(self):
        with self.voiceover(
            "Write it down. <bookmark mark='a'/> Buying a share costs its price, valued at today's marginal utility. "
            "It returns tomorrow's price plus the fruit, valued at tomorrow's marginal utility, discounted by beta. "
            "At the right price the two sides balance. <bookmark mark='b'/> Rearranged: today's price is the "
            "expected value of what the asset pays tomorrow, x, times a number m. <bookmark mark='c'/> m is the "
            "stochastic discount factor: beta times the ratio of marginal utilities. It is high in bad times, when "
            "consumption is low and an extra coconut is precious, and low in good times. <bookmark mark='d'/> This "
            "one formula prices every asset there is: trees, bonds, insurance, options. Only the payoff x changes. "
            "<bookmark mark='e'/> The Island's 0.8 and 1.2 in the game were m in a good year and in a bad one."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.4, color=CONS), B.pic("clipboard", 2.6), buff=0.9), r"write it down", E.ACCENT),
                B.Panel(MathTex(r"u'(c_t)\, p_t = \mathbb{E}\big[\beta\, u'(c_{t+1})\,(p_{t+1} + d_{t+1})\big]", font_size=90), r"what it costs today, what it brings tomorrow", STOCK),
                B.Panel(MathTex(r"p = \mathbb{E}[\,m\,x\,]", font_size=200), r"tomorrow's payoff $x$, times a number $m$", SDF),
                B.Panel(B.row(B.named(B.bars([(3, "", "", HOLD)], height=2.6, width=1.4, top=3), r"bad times: high", HOLD, 44), B.named(B.bars([(1.4, "", "", CONS)], height=2.6, width=1.4, top=3), r"good times: low", CONS, 44), buff=2.4), r"$m$: how precious one more coconut is (schematic)", SDF),
                B.Panel(B.row(*[B.named(m, t, STOCK, 40) for m, t in ((palm(2.2), r"trees"), (D.certificate(2.2, title="BOND"), r"bonds"), (D.umbrella(1.8), r"insurance"), (D.ticket(2.2, text="OPTION"), r"options"))], buff=1.0), r"one formula: only $x$ changes", E.ACCENT),
                B.Panel(B.bars([(0.8, r"0.8", r"a good year", CONS), (1.2, r"1.2", r"a bad year", HOLD)], width=1.8, buff=2.6), r"the game's two numbers were $m$", SDF),
            ])
        self.clear_scene()

    def riskfree(self):
        with self.voiceover(
            "Two consequences follow in a line each. <bookmark mark='a'/> A safe asset pays the same in every state, "
            "so its gross return is one over the expected discount factor. <bookmark mark='b'/> The safe rate is set "
            "by patience and by how fast consumption is expected to grow. <bookmark mark='c'/> For a risky asset, "
            "its expected excess return equals minus the safe return times the covariance of m with the asset's "
            "return. <bookmark mark='d'/> An asset that pays well when m is low, in good times, must offer a premium "
            "to be held. Insurance, which pays in bad times, can return less than a safe bond and still be bought. "
            "<bookmark mark='e'/> Risk is priced by its covariance with bad times, not by its variance. A share whose "
            "price jumps around for reasons unrelated to the economy carries no premium at all."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(*[B.note_(t, SDF, 90, 1.8) for t in "12"], buff=1.4), r"two consequences, a line each", E.ACCENT),
                B.Panel(MathTex(r"R_f = \frac{1}{\mathbb{E}[m]}", font_size=180), r"a safe asset pays the same in every state", BILL),
                B.Panel(B.row(B.named(B.pic("hourglass", 2.4), r"patience", BILL, 46), B.named(B.plot((lambda x: 0.1 + 0.75 * x, CONS), w=3.4, h=2.2), r"growth ahead", CONS, 46), buff=2.0), r"what sets the safe rate", BILL),
                B.Panel(MathTex(r"\mathbb{E}[R] - R_f = -R_f \,\mathrm{Cov}(m, R)", font_size=120), r"the premium: how it moves with $m$", RISK),
                B.Panel(B.row(B.named(D.sun(0.8), r"pays in good times: a premium", STOCK, 42), B.named(D.umbrella(1.8), r"pays in bad times: none needed", RISK, 42), buff=1.6), r"when does it pay?", E.ACCENT),
                B.Panel(B.row(B.crossed(B.plot((lambda x: 0.5 + 0.35 * np.sin(23 * x) * np.cos(9 * x), HOLD), w=4.4, h=2.6)), label(r"\$0", font_size=130, color=GREY_A), buff=1.0), r"mere jumpiness earns nothing", HOLD),
            ])
        self.clear_scene()
