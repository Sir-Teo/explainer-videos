from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.stats.stats26.common import *  # noqa: F403


class Lindley(StatsScene):
    def construct(self):
        self.card()
        self.ask(r"$10^8$ trials, $p = 0.0003$, a tiny deviation from 50\%. With a broad prior under $H_1$, the Bayes factor can favour...",
                 ["$H_1$ strongly", "$H_0$"], 1,
                 say="Princeton's anomalies lab: over a hundred million trials, a deviation from fifty percent of "
                     "about two in ten thousand, p about point zero zero zero three. With a broad prior under the "
                     "alternative, which way can the Bayes factor point?",
                 reveal="Toward the null. A tiny effect is better predicted by no effect than by a broad "
                        "alternative. Significant, and evidence for the null: Lindley's paradox.")
        self.pear()
        self.two_answers()
        self.why()
        self.growth()
        self.bound()
        self.lessons()
        self.answer()
        self.checkpoint([("A Bayes factor compares?", "how well each hypothesis predicted the data"),
                         ("Huge $n$, tiny $p$, broad $H_1$ prior: the Bayes factor can favour?", "$H_0$: Lindley's paradox")],
                        narration="Checkpoint. Evidence.",
                        answers_narration="How well each predicted the data. And the null.")

    def card(self):
        self.chapter(7, r"Lindley's paradox", r"Significant, \ and evidence for the null", lit=(1957,), part=PART, said="Chapter seven. Lindley's paradox.")

    def pear(self):
        d = load("lindley")
        hc = history_card(1987, r"Princeton Engineering Anomalies Research",
                          r"operators sat before an electronic random event generator and tried, \ by intention alone, \ to "
                          r"push its output towards 1. \ Over years of sessions the machine produced 104,490,000 binary "
                          r"events.", color=PATH, width=11.0, font_size=23, pic="dice").move_to([0, 1.4, 0])
        rows = fit_rows(VGroup(
            label(rf"successes: \ {d['s']:,} \ of \ {d['n']:,}", font_size=26),
            label(rf"proportion: \ {d['phat']:.7f}", font_size=26, color=PATH),
            label(r"chance alone: \ 0.5", font_size=26, color=GREY_A),
        ), 12.0, 0.3, [0, -1.5, 0])
        with self.voiceover(
            "<bookmark mark='a'/> At Princeton in the 1980s, the Engineering Anomalies Research laboratory sat volunteers in "
            "front of an electronic random event generator and asked them to push its output towards ones, by intention "
            "alone. Over years of sessions the machine produced a hundred and four million, four hundred and ninety thousand "
            "binary events. <bookmark mark='b'/> The share of ones was point five zero zero one seven seven, <bookmark mark='c'/> "
            "against the point five that chance predicts."
        ) as vo:
            self.add(pear_tag())
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2), FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
        self.clear_scene()

    def two_answers(self):
        d = load("lindley")
        rows = [
            cmath(r"z", r"=", rf"\frac{{s - n/2}}{{\sqrt{{n/4}}}} = {d['z']:.2f}", font_size=32),
            cmath(r"p", r"=", rf"{d['p']:.4f}: \ \text{{small iid-binomial null tail area}}", font_size=30),
            cmath(r"BF_{01}", r"=", rf"\frac{{\binom{{n}}{{s}} 2^{{-n}}}}{{1/(n + 1)}} = {d['bf01']:.1f}", font_size=30),
            cmath(r"P(H_0 \mid y)", r"=", rf"{d['post_h0']:.2f} \ \text{{from even prior odds}}", font_size=30),
        ]
        rows[1][2].set_color(RES)
        rows[3][2].set_color(SHRUNK)
        whys = [why(r"the binomial's normal approximation"), why(r"two-sided"),
                why(r"Jefferys (1990): \ uniform prior on $p$ under $H_1$"), why(r"the same data favour the null 12 to 1")]
        intro = label('The same data can give a small tail area and favor a specified null', font_size=36).move_to([0, 3.3, 0])
        if intro.width > 12.5:
            intro.width = 12.5
        with self.voiceover(
            "<bookmark mark='a'/> Treating the recorded binary events as independent Bernoulli trials with a fixed "
            "probability, the excess is three point six one null standard errors. <bookmark mark='b'/> Its two-sided "
            "normal-approximation p-value is about point oh oh oh three. This tail area is not posterior odds or a "
            "causal test of intention. <bookmark mark='c'/> Compare the point null p equals a half with the specified"
            " uniform alternative. The data favor this null over that alternative by about twelve to one. <bookmark "
            "mark='d'/> Equal prior model odds then give a null posterior probability of point nine two, conditional "
            "on those models and sampling assumptions."
        ) as vo:
            self.add(intro)
            self.add(pear_tag())
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def why(self):
        A = axes([0.4995, 0.5005], [0, 1.1], x_length=8.6, y_length=4.2, xlabel=r"the machine's proportion $p$",
                 ylabel=r"scaled", xticks=[0.4995, 0.5, 0.5005], yticks=[], center=[-1.6, 0.3, 0],
                 xfmt=lambda v: f"{v:.4f}")
        ax = A.ax
        d = load("lindley")
        se = 0.5 / np.sqrt(d["n"])
        xs = np.linspace(0.4995, 0.5005, 400)
        like = np.exp(-0.5 * ((xs - d["phat"]) / se) ** 2)
        lc = curve(ax, xs, like, LIKE, 3.5)
        null = Line(ax.c2p(0.5, 0), ax.c2p(0.5, 1.05), color=TRUE, stroke_width=4)
        unif = Line(ax.c2p(0.4995, 0.05), ax.c2p(0.5005, 0.05), color=PRIOR, stroke_width=4)
        rows = fit_rows(VGroup(
            label(r"green: \ the likelihood, \ SE 0.00005", font_size=22, color=LIKE),
            label(r"gold: \ $H_0$ puts all its mass at 0.5", font_size=22, color=TRUE),
            label(r"purple, schematic height: \ uniform prior on $[0,1]$", font_size=22, color=PRIOR),
            label(r"only about 2 parts in 10{,}000 of it land under the likelihood", font_size=22, color=RES),
            label(r"$H_0$ predicted the data better than $H_1$ did", font_size=22, color=SHRUNK),
        ), 3.8, 0.42, [5.0, 0.3, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Why? With a hundred million trials, the likelihood is extremely narrow, a few ten-thousandths "
            "wide around point five zero zero one eight. <bookmark mark='b'/> The null puts all its probability at exactly a "
            "half, close by: near the likelihood's edge, but near it. <bookmark mark='c'/> The alternative spreads its "
            "probability over every proportion from zero to one, <bookmark mark='d'/> so only a couple of parts in ten "
            "thousand of it fall anywhere near the data. <bookmark mark='e'/> Judged as predictions, the null did far better: it "
            "said 'very close to a half', and that is what happened. The alternative said 'anything at all'."
        ) as vo:
            self.add(pear_tag())
            self.play(FadeIn(A))
            vo.wait_until("a")
            self.play(Create(lc), FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(Create(null), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(Create(unif), FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
            vo.wait_until("e")
            self.play(FadeIn(rows[4]))
        self.clear_scene()

    def growth(self):
        d = load("lindley")
        ns, bf = np.asarray(d["ns"]), np.asarray(d["bf_n"])
        A = axes([1, 8], [-1, 3], x_length=7.4, y_length=4.4, xlabel=r"sample size $n$ \ (log scale)", ylabel=r"$BF_{01}$ at $p = 0.05$ \ (log scale)",
                 xticks=[1, 2, 3, 4, 5, 6, 7, 8], yticks=[-1, 0, 1, 2, 3], xfmt=lambda v: f"10^{{{int(v)}}}",
                 yfmt=lambda v: f"10^{{{int(v)}}}", center=[-2.0, 0.3, 0])
        ax = A.ax
        c = curve(ax, np.log10(ns), np.log10(bf), SHRUNK, 3.5)
        one = DashedLine(ax.c2p(1, 0), ax.c2p(8, 0), color=GREY_B, stroke_width=1.5)
        rows = fit_rows(VGroup(
            label(r"hold the result at exactly $p = 0.05$ \ ($z = 1.96$)", font_size=22),
            label(r"let $n$ grow; \ $H_1$: \ $\mu \sim N(0, \sigma^2)$", font_size=22, color=GREY_A),
            label(r"$BF_{01} \approx \sqrt n\, e^{-1.92}$: \ grows without bound", font_size=22, color=SHRUNK),
            label(r"Lindley (1957): \ with enough data, \ `significant' favours $H_0$", font_size=22, color=RES),
        ), 4.3, 0.42, [4.5, 0.3, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Dennis Lindley's 1957 paper made the point in general. Hold the test result fixed at "
            "exactly p equals point oh five, <bookmark mark='b'/> and let the sample size grow, with a fixed normal prior "
            "under the alternative. <bookmark mark='c'/> The Bayes factor for the null grows like the square root of n, "
            "without bound. <bookmark mark='d'/> At ten observations a p of point oh five mildly favours the alternative; "
            "by a thousand it favours the null; by ten million, hundreds to one. A fixed significance level means very "
            "different evidence at different sample sizes."
        ) as vo:
            self.play(FadeIn(A), Create(one))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(Create(c), FadeIn(rows[2]), run_time=2.0)
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def bound(self):
        d = load("lindley")
        hdr = [r"\textbf{$p$-value}", r"\textbf{$BF_{01}$ at least}", r"\textbf{$P(H_0 \mid y)$ at least}"]
        body = [[f"{p:g}", f"{b:.3f}", f"{m:.2f}"] for p, b, m in zip(d["ps"], d["sbb"], d["min_post"])]
        tb = table_rows([hdr] + body, font_size=26, col_buff=0.9, row_buff=0.3, colors=[GREY_A] + [None] * 5)
        for r in tb[1:]:
            r[2].set_color(RES)
        tb.move_to([0, 0.8, 0])
        foot = fit_rows(VGroup(
            label(r"Sellke, Bayarri \& Berger (2001): \ $BF_{01} \ge -e\,p\log p$ \ for the stated Beta-mixture p-value alternatives", font_size=22),
            label(r"$p=0.05$: \ bound 29\% within this class, \ with equal prior model odds", font_size=22, color=RES),
        ), 12.0, 0.22, [0, -1.9, 0])
        with self.voiceover(
            "<bookmark mark='a'/> A useful Sellke–Bayarri–Berger calibration has explicit conditions: a continuous "
            "uniform null p-value and alternatives whose p-value densities are mixtures of Beta distributions with "
            "shape xi and one, where xi lies between zero and one. In that class the null Bayes factor is at least "
            "minus e p log p for p below one over e. <bookmark mark='b'/> At point oh five that lower bound is point "
            "four one; equal prior model odds give a null posterior probability of at least twenty-nine percent. "
            "<bookmark mark='c'/> This is a calibration within a specified alternative class, not a universal "
            "conversion of any p-value into a probability that the null is true."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(foot[0]), FadeIn(tb[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r) for r in tb[1:]], lag_ratio=0.3))
            vo.wait_until("c")
            self.play(FadeIn(foot[1]))
        self.clear_scene()

    def lessons(self):
        with self.voiceover(
            "<bookmark mark='a'/> Neither answer is a mistake; they answer different questions. <bookmark mark='b'/> The "
            "p-value asks whether the data would be surprising if the null were exactly true. <bookmark mark='c'/> The Bayes "
            "factor asks which hypothesis predicted the data better, and depends on what the alternative predicted. "
            "<bookmark mark='d'/> For PEAR, both readings are compatible with a third story: a real but tiny bias, two "
            "parts in ten thousand, that could come from the equipment rather than the operators. <bookmark mark='e'/> Which "
            "is why the size of an effect, with its interval, should always be reported alongside any test."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("two_docs"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"neither answer is a mistake"),
                B.Panel(B.pair(B.say_(r"$p$", "#FF7A7A"), B.say_("?", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"would these data be surprising under the null?"),
                B.Panel(B.pair(D.scales(), h=3.2, w=6.0), r"which hypothesis predicted them better?"),
                B.Panel(B.pair(B.pic("dice"), B.pic("lever"), B.say_(r"0.0002", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"a third story: a tiny bias in the machine"),
                B.Panel(B.pair(B.pic("ruler"), B.say_(r"$[\ \cdot\ ]$", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"always report the size, with its interval"),
            ])
        self.clear_scene()
