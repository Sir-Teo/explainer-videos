from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from explainer.stats.board import coverage_board, load_all
from videos.stats.stats33.common import *  # noqa: F403


class FCR(StatsScene):
    def construct(self):
        self.card()
        self.ask(r"Select BH's discoveries; report usual 90\% intervals for each. Their coverage is...",
                 [r"90\%", r"below 90\%"], 1,
                 say="Select the genes Benjamini-Hochberg calls discoveries, and report the usual ninety percent "
                     "interval for each. How do those intervals cover?",
                 reveal="Below ninety percent: the selected effects are the ones that came out large, partly by "
                        "luck. Benjamini and Yekutieli's false coverage rate intervals widen to pay for selection.")
        self.problem()
        self.definition()
        self.whyRm()
        self.sim()
        self.board()
        self.beyond()
        self.answer()
        self.checkpoint([(r"Power 20\%, odds 1:10: share of significant findings true?", r"about 30\%"),
                         ("Usual intervals for selected effects?", "under-cover: use FCR intervals")],
                        narration="Checkpoint. The literature.",
                        answers_narration="About thirty percent. And they under-cover.")

    def card(self):
        self.chapter(12, r"The false coverage rate", r"Intervals for the effects you selected", lit=(2005,), part=PART, said="Chapter twelve. The false coverage rate.")

    def problem(self):
        rows = [
            cmath(r"\text{select}", r":", r"\text{the genes BH calls discoveries}", font_size=32),
            cmath(r"\text{then}", r":", r"\text{report a } 90\% \text{ interval for each selected effect}", font_size=30),
            cmath(r"\text{each interval}", r":", r"\text{correct for a gene chosen in advance}", font_size=30),
            cmath(r"\text{selected}", r"\Rightarrow", r"\text{biased away from 0: \ coverage falls}", font_size=30),
        ]
        rows[3][-1].set_color(FALSEC)
        whys = [why(r"$R$ of $m$"), why(r"what readers want"), why(r"marginally"), why(r"the winner's curse once more")]
        with self.voiceover(
            "<bookmark mark='a'/> After the discoveries come the estimates. Select the genes BH calls discoveries, "
            "<bookmark mark='b'/> and report a ninety percent interval for the effect of each. <bookmark mark='c'/> Each "
            "interval would be right for a gene chosen in advance. <bookmark mark='d'/> But these genes were chosen because "
            "their estimates were large, so they are biased away from zero and the intervals cover less often than "
            "promised."
        ) as vo:
            intro=label('Selecting large estimates changes their interval coverage',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def definition(self):
        rows = [
            cmath(r"\text{FCR}", r"=", r"E\big(\#\{\text{selected intervals missing their } \theta\} / \max(R, 1)\big)", font_size=28),
            cmath(r"\text{BY (2005)}", r":", r"\text{level } 1 - R\alpha/m \text{ for each selected interval}", font_size=30),
            cmath(r"\text{FCR}", r"\le", r"\alpha \ \ \text{simple selection; independent estimates; valid CIs}", font_size=30),
            cmath(r"R = m", r":", r"\text{no adjustment; \ } R = 1: \ \text{Bonferroni's } \alpha/m", font_size=30),
        ]
        rows[1][-1].set_color(BHC)
        whys = [why(r"the false coverage rate"), why(r"Benjamini \& Yekutieli"), why(r"the FDR's analogue for intervals"),
                why(r"the adjustment scales with selection")]
        with self.voiceover(
            "<bookmark mark='a'/> Benjamini and Yekutieli defined the false coverage rate in 2005: the expected share"
            " of the reported intervals that miss their parameter. <bookmark mark='b'/> Their remedy is to widen each"
            " selected interval, building it at level one minus R alpha over m, where R is the number selected. "
            "<bookmark mark='c'/> That controls the false coverage rate at alpha for simple selection rules such as "
            "this BH rule, with independent estimates and valid marginal intervals. Arbitrary selection requires a "
            "different, minimum-selection-count adjustment. <bookmark mark='d'/> If everything is selected, no "
            "adjustment; if one thing is, Bonferroni's."
        ) as vo:
            intro=label('FCR averages the noncoverage proportion across reported families',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def sim(self):
        d = load("fcr")
        hdr = [r"\textbf{1,000 effects, \ 100 real}", r"\textbf{$z$ multiplier}", r"\textbf{mean covered share ($1-$FCR)}"]
        body = [[r"unadjusted 90\% intervals", f"{d['z_unadj']:.2f}", f"{100 * d['unadj']:.1f}\\%"],
                [r"FCR-adjusted \ (BY 2005)", f"{d['z_adj']:.2f}", f"{100 * d['adj']:.1f}\\%"]]
        tb = table_rows([hdr] + body, font_size=26, col_buff=1.0, row_buff=0.35, colors=[GREY_A, FALSEC, BHC])
        tb.move_to([0, 0.9, 0])
        foot = fit_rows(VGroup(
            label(rf"BH at $q = 0.1$ selects about {d['R_mean']:.0f} effects per study", font_size=22),
            label(r"adjusted intervals are 75\% wider, \ and keep their promise", font_size=22, color=BHC),
        ), 12.0, 0.22, [0, -1.8, 0])
        with self.voiceover(
            "<bookmark mark='a'/> A simulation: a thousand effects, a hundred of them real, one estimate each. BH at "
            "ten percent selects about forty-one per study. <bookmark mark='b'/> Unadjusted ninety percent intervals "
            "for the selected effects give a study-averaged covered fraction of about seventy-nine percent. <bookmark"
            " mark='c'/> The FCR-adjusted intervals use a multiplier of two point eight eight instead of one point "
            "six four, three quarters wider, and give a study-averaged covered fraction of ninety-one percent. Empty "
            "reported families have noncoverage zero; the Board displays one minus FCR, not pooled interval coverage."
        ) as vo:
            self.add(seeded_tag())
            vo.wait_until("a")
            self.play(FadeIn(tb[0]), FadeIn(foot[0]))
            vo.wait_until("b")
            self.play(FadeIn(tb[1]))
            vo.wait_until("c")
            self.play(FadeIn(tb[2]), FadeIn(foot[1]))
        self.clear_scene()

    def board(self):
        rows = [r for r in load_all(upto=33) if r.part == 33][4:]
        b = coverage_board(rows, lit_part=33, placeholders=0, font_size=20, row_h=0.62)
        b.scale_to_fit_width(min(b.width, 13.0)).move_to(ORIGIN)
        with self.voiceover(
            "<bookmark mark='a'/> On the Board: unadjusted intervals for selected effects, broken; <bookmark "
            "mark='b'/> FCR-adjusted intervals, slightly conservative. These rows average each study’s covered share;"
            " their uncertainty is calculated across studies."
        ) as vo:
            self.play(FadeIn(b.head), FadeIn(b.axis), FadeIn(b.legend))
            vo.wait_until("a")
            self.play(FadeIn(b.body[0]))
            vo.wait_until("b")
            self.play(FadeIn(b.body[1]))
        self.wait(1.0)
        self.clear_scene()

    def beyond(self):
        with self.voiceover(
            "<bookmark mark='a'/> FCR intervals are honest but wide, and still centred on the biased estimates. "
            "<bookmark mark='b'/> Empirical Bayes shrinkage, through Tweedie's formula from Part 25, corrects the "
            "selection bias of the estimates themselves, as Efron showed in 2011. <bookmark mark='c'/> And intervals "
            "that condition on the selection event, from William Fithian, Dennis Sun and Jonathan Taylor, can be "
            "exact under their specified sampling and selection models. <bookmark mark='d'/> Part 56 develops "
            "inference after selection in full."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(Line([-2.5, 0, 0], [2.5, 0, 0], color="#5AC8FA", stroke_width=22), B.crossed(B.pic("target")), h=2.6, w=3.6, buff=0.7), r"honest, but wide, and off-centre"),
                B.Panel(B.pic("shrink"), r"shrinkage moves the centre"),
                B.Panel(B.pair(B.pic("lock"), B.pic("funnel"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"or condition on having been chosen"),
                B.Panel(B.pair(D.book(1.8), B.say_(r"56", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"in full, in Part 56"),
            ])
        self.clear_scene()

    def whyRm(self):
        rows = [
            cmath(r"\text{selected}", r":", r"R \text{ intervals, \ each at level } 1 - R\alpha/m", font_size=30),
            cmath(r"E\big[\tfrac{V_{\text{CI}}}{R\vee1}\big]", r"\le", r"\textstyle\sum_i \sum_k \tfrac1k P(i \text{ selected}, R = k, \ \theta_i \notin I_i)", font_size=26),
            cmath(r"", r"\le", r"\textstyle\sum_i \sum_k \tfrac1k \cdot \tfrac{k\alpha}{m} P(R^{(i)} = k)", font_size=28),
            cmath(r"", r"=", r"\alpha \ \ \text{(simple selection; independent estimates)}", font_size=32),
        ]
        rows[3][-1].set_color(BHC)
        whys = [why(r"the BY construction"), why(r"split by $i$ and $R$"), why(r"simple selection: $R^{(i)}$ fixed while $i$ remains selected"), why(r"each estimate contributes $\alpha/m$")]
        with self.voiceover(
            "<bookmark mark='a'/> Why R alpha over m? The proof needs the simple-selection property, not independence"
            " alone. Split the expected share of non-covering intervals by parameter and by the number selected. "
            "<bookmark mark='b'/> For each parameter, the chance that it is selected with k selections and its "
            "interval misses <bookmark mark='c'/> is at most the interval's miss rate, k alpha over m, times the "
            "chance of k selections computed without it, by independence and a count fixed by the other coordinates "
            "while this parameter remains selected. <bookmark mark='d'/> The k's cancel and each parameter "
            "contributes at most alpha over m, giving an overall bound of alpha."
        ) as vo:
            intro=label('The R over m adjustment needs the simple-selection property',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()
