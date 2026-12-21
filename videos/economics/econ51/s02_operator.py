from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ51.common import *  # noqa: F403


class Operator(VoiceoverScene):
    def construct(self):
        card(self, 1, r"The Bellman operator as a contraction", r"Why does repeating the equation converge?",
             "Chapter one. The Bellman operator as a contraction.", lit={1957: r"Bellman", 1965: r"Blackwell"},
             scale=("household", "nation"), horizon=("a century",))
        self.equation()
        self.cobweb()
        self.distances()
        self.blackwell()

    def equation(self):
        with self.voiceover(
            "Write the growth model as Bellman did. <bookmark mark='a'/> The value of starting a year with "
            "capital k is the best, over next year's capital, of this year's utility plus the discounted value of "
            "next year. <bookmark mark='b'/> Read the right-hand side as a machine. Put in a guess V, a value for "
            "every capital stock; <bookmark mark='c'/> the machine, the Bellman operator T, returns a new guess. "
            "<bookmark mark='d'/> The answer is the value function the machine leaves unchanged: a fixed point, V "
            "equals T of V. <bookmark mark='e'/> The model is the one of Part twenty-nine: utility with an "
            "elasticity of substitution of a half, a capital share of 0.36, eight percent depreciation, and a "
            "discount factor of 0.96."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.4, color=VALUE), B.pic("two_paths", 2.4), buff=1.0), r"the growth model, as Bellman wrote it", E.ACCENT),
                B.Panel(MathTex(r"V(k) = \max_{k'}\ \big\{ u(c) + \beta V(k') \big\}", font_size=130), r"the best of today, plus tomorrow's worth", VALUE),
                B.Panel(B.row(MathTex("V", font_size=170, color=GREY_B), B.arrow(), D.gear(1.2, color=VALUE), buff=0.8), r"put in a guess", GREY_A),
                B.Panel(B.row(MathTex("V", font_size=170, color=GREY_B), B.arrow(), D.gear(1.2, color=VALUE), B.arrow(), MathTex("TV", font_size=170, color=VALUE), buff=0.7), r"the Bellman operator gives back a new one", VALUE),
                B.Panel(B.row(MathTex("V = TV", font_size=200, color=TRUE), buff=1), r"the answer: the guess it leaves alone", TRUE),
                B.Panel(B.row(*[B.named(label(v, font_size=90, color=c), n, c, 38) for v, n, c in ((r"0.5", r"substitution", GRID), (r"0.36", r"capital's share", GRID), (r"8\%", r"depreciation", GRID), (r"0.96", r"discount factor", GRID))], buff=1.0), r"Part 29's model", GREY_A),
            ])
        self.clear_scene()

    def cobweb(self):
        b, c = 0.6, 0.8                      # a contraction on the line, drawn: x -> b x + c, fixed point 2
        ax = plane([0, 4], [0, 4], center=LEFT * 2.2 + DOWN * 0.2, x_length=5.6, y_length=5.6,
                   xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2, 3, 4], xlabel=r"a guess", ylabel=r"the operator's answer",
                   xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=14)
        diag = seg(ax, 0, 0, 4, 4, GREY_B, 1.6, dashed=True)
        line = seg(ax, 0, c, 4, b * 4 + c, VALUE, 3.0)
        fp = dot(ax, 2, 2, POLICY, 0.09)
        steps = VGroup()
        x = 3.8
        for _ in range(6):
            y = b * x + c
            steps.add(seg(ax, x, x, x, y, WHITE, 1.6), seg(ax, x, y, y, y, WHITE, 1.6))
            x = y
        side = VGroup(
            label(r"a contraction: \\ it brings any two \\ guesses closer, \\ by a factor $\beta < 1$", font_size=20,
                  color=VALUE),
            label(r"so the iterates \\ walk to the one \\ fixed point, \\ from anywhere", font_size=20,
                  color=POLICY),
            label(r"Banach's theorem \ (1922)", font_size=18, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).to_edge(RIGHT, buff=0.6)
        with self.voiceover(
            "Why should repeating the machine settle anywhere? Draw a machine on a line, a cartoon of T. "
            "<bookmark mark='a'/> The dashed diagonal is where the answer equals the guess. The purple line is the machine: "
            "it maps each guess to an answer, and it is flatter than the diagonal, so it brings any two guesses "
            "closer together. That is a contraction. <bookmark mark='b'/> Start anywhere, apply it, apply it again: "
            "the steps walk in to the one point where the line meets the diagonal. <bookmark mark='c'/> Stefan "
            "Banach proved in 1922 that a contraction on a complete space has exactly one fixed point, and that "
            "iterating from any start reaches it. The Bellman operator is such a machine, on the space of value "
            "functions."
        ) as vo:
            self.play(FadeIn(ax), Create(diag))
            vo.wait_until("a")
            self.play(Create(line), FadeIn(side[0]), run_time=1.5)
            vo.wait_until("b")
            self.play(LaggedStart(*[Create(s_) for s_ in steps], lag_ratio=0.5), run_time=4.0)
            self.play(FadeIn(fp, scale=1.5), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
        self.clear_scene()

    def distances(self):
        G = load("growth")
        d = np.array(G["dist"])
        n = len(d)
        ax = plane([0, n], [-7, 1], center=LEFT * 1.6 + DOWN * 0.3, x_length=8.0, y_length=4.6,
                   xticks=[0, 100, 200, 300], yticks=[-6, -4, -2, 0], xlabel=r"round of iteration",
                   ylabel=r"change from the round before, \ $\log_{10}$", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:.0f}", font_size=14)
        curve = path(ax, np.arange(1, n + 1), np.log10(d), VFI, 3.0, smooth=False)
        guide = seg(ax, 1, np.log10(d[0]), n, np.log10(d[0]) + (n - 1) * np.log10(G["beta"]), GREY_B, 1.6,
                    dashed=True)
        r_last = G["ratio"][-1]
        side = VGroup(
            label(r"each round, \\ the change shrinks \\ by the factor $\beta$", font_size=20, color=WHITE),
            label(rf"measured: \ {r_last:.3f}", font_size=20, color=VFI),
            label(rf"to shrink it a million \\ times: \ $\log 10^{{-6}} / \log 0.96$ \\ $\approx 338$ rounds; \ "
                  rf"it took {G['vfi_iters']}", font_size=18, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.35)
        tag = label(r"computed: \ 300 grid points", font_size=13, color=GREY_B).to_corner(DL, buff=0.3)
        with self.voiceover(
            "On the real model, measure it. <bookmark mark='a'/> Each round, record how far the new value "
            "function is from the old, at the worst capital stock, on a log scale. <bookmark mark='b'/> After a few "
            "rounds the points fall on a straight line, and its slope is the discount factor: each round the change "
            f"shrinks by a factor of {r_last:.3f}, <bookmark mark='c'/> exactly the 0.96 the theory promises. "
            "<bookmark mark='d'/> That also says how long it will take: to shrink the change a million times needs "
            f"about three hundred and thirty-eight rounds, and it took {G['vfi_iters']}. Patience is expensive: "
            "with a discount factor of 0.99, as in quarterly models, it would take four times as many."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag))
            vo.wait_until("a")
            self.play(Create(curve), run_time=3.0)
            vo.wait_until("b")
            self.play(Create(guide), FadeIn(side[0]))
            vo.wait_until("c")
            self.play(FadeIn(side[1]))
            vo.wait_until("d")
            self.play(FadeIn(side[2]))
        self.clear_scene()

    def blackwell(self):
        with self.voiceover(
            "How do we know the Bellman operator is a contraction without proving it from scratch each time? David "
            "Blackwell gave two conditions in 1965 that are easy to check. <bookmark mark='a'/> Monotonicity: if "
            "one guess of the future is everywhere better than another, the operator's answers keep that order. "
            "A better future never makes today worse. <bookmark mark='b'/> Discounting: add the same amount to "
            "every future value, and today's value rises by only beta times that amount. <bookmark mark='c'/> "
            "Both are checked here on random guesses: the order is kept, and the discounting holds to the last "
            "digits a computer carries. <bookmark mark='d'/> Together they make T a contraction with modulus beta, "
            "so the value function exists, is unique, and iteration finds it. The rest of this part is about doing "
            "that fast, and accurately."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.person(2.4, color=THEORY), label(r"1965", font_size=130, color=THEORY), buff=0.9), r"David Blackwell's two conditions", E.ACCENT),
                B.Panel(B.row(B.plot((lambda x: 0.45 + 0.4 * x ** 0.5, GAIN), (lambda x: 0.12 + 0.5 * x ** 0.5, GREY_B), w=3.6, h=2.3), B.arrow(), B.plot((lambda x: 0.5 + 0.35 * x ** 0.5, GAIN), (lambda x: 0.28 + 0.42 * x ** 0.5, GREY_B), w=3.6, h=2.3), buff=0.6), r"1. a better future never makes today worse", GAIN),
                B.Panel(B.row(B.named(B.bars([(1, "", "", VALUE)], height=2.3, width=1.2), r"added tomorrow", VALUE, 42), B.arrow(), B.named(B.bars([(0.96, "", "", POLICY)], height=2.3 * 0.96, width=1.2), r"$\beta$ of it today", POLICY, 42), buff=1.0, edge=DOWN), r"2. and the future is discounted", POLICY),
                B.Panel(B.row(B.pic("dice", 2.0), B.arrow(), D.laptop(2.8), B.pic("shield_check", 1.9), buff=0.7), r"both checked here, on random guesses", TRUE),
                B.Panel(B.row(*[Circle(radius=1.3 * 0.62 ** k, stroke_width=10, color=VALUE) for k in range(4)], Dot(radius=0.14, color=TRUE), buff=0.5), r"so one answer exists, and repeating finds it", VALUE),
            ])
        self.clear_scene()
