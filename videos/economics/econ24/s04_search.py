from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ24.common import *  # noqa: F403


class Search(VoiceoverScene):
    def construct(self):
        card(self, 3, r"Search: \ the reservation wage", r"What is the best rule, \ and what moves it?",
             "Chapter three. Search: the reservation wage.", lit={1961: r"Stigler", 1970: r"McCall",
                                                                  1990: r"Katz and Meyer"},
             scale=("person",), horizon=("months",))
        self.stigler()
        self.derive()
        self.picture()
        self.statics()
        self.evidence()

    def stigler(self):
        tag = published_tag(r"Stigler, JPE 69(3) (1961): \ 213--225; \ McCall, QJE 84(1) (1970): \ 113--126",
                            corner=DR, font_size=16)
        with self.voiceover(
            "The economics of looking begins with George Stigler in 1961. <bookmark mark='a'/> Prices for the same "
            "thing differ from shop to shop, he observed, and finding the low one takes time. "
            "<bookmark mark='b'/> His searcher decides in advance how many shops to visit, then buys at the cheapest. "
            "<bookmark mark='c'/> In 1970 John McCall turned it into the problem you just played: decide after each "
            "offer whether to stop. <bookmark mark='d'/> In both, the spread of prices or wages, and the time spent "
            "unemployed, are not mistakes. They are what looking costs, chosen by people doing the best they can."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.person(2.4, color=WORKER), D.magnifier(1.2), buff=0.8), r"the economics of looking", E.ACCENT),
                B.Panel(B.row(*[VGroup(D.shop(2.2), D.price_tag(t, 1.5)).arrange(DOWN, buff=0.3) for t in ("$12", "$9", "$11")], buff=1.2), r"Stigler, 1961: the same thing, different prices (an example)", GREY_A),
                B.Panel(B.then(D.shop(1.9), D.shop(1.9), D.shop(1.9), D.price_tag("$9", 1.8)), r"visit a fixed number, then buy the cheapest", JOB),
                B.Panel(B.row(B.note_(r"offer", GREY_B, 52), B.arrow(), B.note_(r"stop?", WORKER, 52), B.arrow(), B.note_(r"offer", GREY_B, 52), B.arrow(), B.note_(r"stop?", WORKER, 52), buff=0.35), r"McCall, 1970: decide after every one", WORKER),
                B.Panel(B.row(B.pic("clock", 2.6), D.magnifier(1.1), buff=1.0), r"unemployment is partly what looking costs", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def derive(self):
        with self.voiceover(
            "Here is the best rule. <bookmark mark='a'/> A job at wage w, kept for ever, is worth w this month, beta "
            "w next month, and so on: w over one minus beta. <bookmark mark='b'/> Looking is worth the benefit now, "
            "plus, discounted, the better of two things next month: the job you are offered, or looking on. "
            "<bookmark mark='c'/> Since a job's value rises with its wage and looking's does not, there is a wage "
            "w star at which you are indifferent: the reservation wage. Take any offer above it, refuse any below. "
            "<bookmark mark='d'/> Rearranging gives its condition. On the left, what one more month of looking "
            "costs: the reservation wage you could have had, less the benefit. On the right, what it gains: the "
            "expected amount by which next month's offer beats the reservation wage, valued for ever. Stop when "
            "the two are equal."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.named(D.briefcase(2.4), r"take it", WAGE, 42), D.scales(2.8), B.named(D.magnifier(1.0), r"look on", WORKER, 42), buff=1.0), r"weigh the job against looking on", E.ACCENT),
                B.Panel(MathTex(r"W(w) = \frac{w}{1-\beta}", font_size=140, color=WAGE), r"a job, kept for ever", WAGE),
                B.Panel(MathTex(r"U = b + \beta\, \mathbb{E}\big[\max\{W(w'),\, U\}\big]", font_size=100, color=WORKER), r"looking: the benefit now, then the better of two", WORKER),
                B.Panel(B.plot((lambda x: 0.95 * x, WAGE), (lambda x: 0.5, WORKER), names=((r"$w^*$", 0.53, 0.3, E.ACCENT), (r"a job", 1.0, 0.95, WAGE), (r"looking", 1.0, 0.5, WORKER))), r"they cross once: the reservation wage", E.ACCENT),
                B.Panel(MathTex(r"w^* - b = \frac{\beta}{1-\beta} \int_{w^*} (w - w^*)\, dF(w)", font_size=92, color=E.ACCENT), r"one more month's cost = one more offer's gain", E.ACCENT),
            ])
        self.clear_scene()

    def picture(self):
        p = load("playit")
        lo, hi, b, bt = p["low"], p["high"], p["b"], p["beta"]
        ax = plane([50, 150], [0, 200], center=LEFT * 2.0 + DOWN * 0.3, x_length=7.2, y_length=5.0,
                   xticks=[50, 75, 100, 125, 150], yticks=[0, 50, 100, 150, 200], xlabel=r"a candidate reservation "
                   r"wage $w^*$", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=16)
        xs = np.linspace(50, 150, 201)
        cost = path(ax, xs, xs - b, color=BENEFIT, width=4, yr=(0, 200))
        gain = path(ax, xs, bt / (1 - bt) * (hi - xs) ** 2 / (2 * (hi - lo)), color=JOB, width=4, yr=(0, 200))
        ws = p["reservation"]
        star = dot(ax, ws, ws - b, color=E.ACCENT, r=0.1)
        drop = seg(ax, ws, 0, ws, ws - b, color=E.ACCENT, width=2, dashed=True)
        side = VGroup(
            label(r"cost of looking on: \\ $w^* - b$", font_size=21, color=BENEFIT),
            label(r"expected gain from \\ one more offer", font_size=21, color=JOB),
            label(rf"they cross at \\ $w^* = {ws:.1f}$", font_size=24, color=E.ACCENT),
            label(rf"chance an offer clears it: \\ {100 * p['accept']:.0f}\%; \ expected search: \\ "
                  rf"{p['duration']:.1f} months", font_size=20, color=WORKER),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).to_edge(RIGHT, buff=0.4)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            "Draw both sides. <bookmark mark='a'/> The cost of looking on rises one for one with the reservation "
            "wage. <bookmark mark='b'/> The expected gain from one more offer falls: the choosier you already are, "
            "the less likely another offer is to beat your standard, and the less it beats it by. "
            f"<bookmark mark='c'/> They cross at {ws:.1f}, the rule from the game. <bookmark mark='d'/> About "
            f"{100 * p['accept']:.0f} percent of offers clear it, so a searcher expects to look for about "
            f"{p['duration']:.1f} months. That time is unemployment, and none of it is a mistake."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), run_time=0.8)
            vo.wait_until("a")
            self.play(Create(cost), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(gain), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(GrowFromCenter(star), Create(drop), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def statics(self):
        m = load("mccall")
        p = load("playit")
        ax1 = plane([0, 120], [100, 145], center=LEFT * 3.4 + DOWN * 0.2, x_length=5.2, y_length=4.4,
                    xticks=[0, 40, 80, 120], yticks=[100, 115, 130, 145], xlabel=r"benefit $b$",
                    ylabel=r"reservation wage", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=15)
        ax2 = plane([0.5, 1.0], [60, 145], center=RIGHT * 3.2 + DOWN * 0.2, x_length=5.2, y_length=4.4,
                    xticks=[0.5, 0.75, 1.0], yticks=[60, 80, 100, 120, 140], xlabel=r"patience $\beta$",
                    xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.0f}", font_size=15)
        c1 = path(ax1, m["b"], m["res_b"], color=BENEFIT, width=4)
        c2 = path(ax2, m["beta"], m["res_beta"], color=WORKER, width=4)
        here1 = dot(ax1, p["b"], p["reservation"], color=E.ACCENT)
        here2 = dot(ax2, p["beta"], p["reservation"], color=E.ACCENT)
        l1 = label(rf"search lasts {m['dur_b'][0]:.1f} months at $b=0$, \\ {m['dur_b'][-1]:.1f} at $b=120$",
                   font_size=19, color=BENEFIT).next_to(ax1, UP, buff=0.25)
        l2 = label(rf"{m['dur_beta'][0]:.1f} months at $\beta = 0.5$, \\ {m['dur_beta'][-1]:.1f} at $\beta = 0.99$",
                   font_size=19, color=WORKER).next_to(ax2, UP, buff=0.25)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            "What moves the rule? <bookmark mark='a'/> A bigger benefit makes looking cheaper, so the searcher "
            f"holds out for more: with no benefit at all, searchers on the Island accept anything above "
            f"{m['res_b'][0]:.0f}, and with a benefit of a hundred and twenty, only offers above "
            f"{m['res_b'][-1]:.0f}. Expected search more than doubles, from {m['dur_b'][0]:.1f} months to "
            f"{m['dur_b'][-1]:.1f}. <bookmark mark='b'/> Patience works the same way. A searcher who discounts next "
            f"month heavily takes almost anything; one who barely discounts it waits for the top of the "
            "distribution. <bookmark mark='c'/> So unemployment insurance has a cost, in longer spells, as well as "
            "a benefit, in better matches and in protecting people who lose their jobs. How big is the cost?"
        ) as vo:
            self.play(FadeIn(ax1), FadeIn(tag), Create(c1), FadeIn(here1), run_time=1.5)
            vo.wait_until("a")
            self.play(FadeIn(l1))
            vo.wait_until("b")
            self.play(FadeIn(ax2), Create(c2), FadeIn(here2), FadeIn(l2), run_time=1.5)
            vo.wait_until("c")
            self.play(Indicate(l1), Indicate(l2))
        self.clear_scene()

    def evidence(self):
        tag = published_tag(r"Katz and Meyer, J.\ Public Econ.\ 41(1) (1990): \ 45--72; \ Card, Chetty and Weber, "
                            r"QJE 122(4) (2007): \ 1511--1560", corner=DR, font_size=16)
        with self.voiceover(
            "The evidence agrees with the sign. <bookmark mark='a'/> Lawrence Katz and Bruce Meyer used the records "
            "of unemployment insurance in twelve American states. <bookmark mark='b'/> They found that one more "
            "week of potential benefits lengthened spells by about a sixth to a fifth of a week. "
            "<bookmark mark='c'/> David Card, Raj Chetty and Andrea Weber studied more than half a million job "
            "losers in Austria, where severance pay depends sharply on tenure. <bookmark mark='d'/> Workers who "
            "received a payment worth two months of earnings found jobs more slowly. "
            "<bookmark mark='e'/> A lump sum does not change the reward for taking a job, so that is not the "
            "incentive at work: it is cash. Workers with money in hand can afford to wait for a better offer, "
            "the same lesson as Part twenty-two's households. <bookmark mark='f'/> How to design insurance with "
            "both effects in mind waits for Part forty-two."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.magnifier(1.3), D.folder(3.0), buff=1.0), r"does the evidence agree?", E.ACCENT),
                B.Panel(B.row(D.folder(2.6), label(r"12 states", font_size=100, color=GREY_A), buff=1.0), r"Katz and Meyer, 1990: insurance records", GREY_A),
                B.Panel(B.bars([(1, r"+1 week", r"of benefits", BENEFIT), (0.18, r"+0.16 to 0.20", r"of unemployment", WORKER)], width=1.8, buff=2.8), r"each extra week lengthens a spell a little", BENEFIT),
                B.Panel(B.row(B.people(24, GREY_B, 0.8, 8, buff=0.12), label(r"500{,}000+", font_size=100), buff=1.0), r"2007: half a million Austrian job losers", GREY_A),
                B.Panel(B.then(B.coins(2, 1.0), D.person(2.0, color=WORKER), B.pic("clock", 2.2)), r"two months' pay in hand: a slower search", WORKER),
                B.Panel(B.row(D.person(2.6, color=WORKER), B.coins(4, 1.8), B.bubble(r"I can wait", WORKER, 46), buff=0.5), r"not the incentive: the cash", E.ACCENT),
                B.Panel(B.row(D.umbrella(2.8, color=BENEFIT), label(r"Part 42", font_size=90, color=GREY_B), buff=1.0), r"designing insurance with both in mind", GREY_B),
            ], tag=tag)
        self.clear_scene()
