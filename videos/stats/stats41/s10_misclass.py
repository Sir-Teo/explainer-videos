from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.stats.stats41.common import *  # noqa: F403


class Misclassification(StatsScene):
    def construct(self):
        self.card()
        self.ask("Nondifferential misclassification of a binary exposure biases an odds ratio...",
                 ["usually toward 1", "away from 1"], 0,
                 say="A binary exposure misclassified the same way in cases and controls. Which way does it usually "
                     "bias the odds ratio?",
                 reveal="Toward one: errors blur the two groups together. Usually, not always, and differential "
                        "errors can push either way.")
        self.setup_study()
        self.matrix()
        self.curve()
        self.tables()
        self.differential()
        self.outcomes()
        self.validation()
        self.lessons()
        self.answer()
        self.checkpoint([("Reliability 0.5: the slope?", "halved"),
                         ("Nondifferential misclassification usually biases an OR?", "toward 1")],
                        narration="Checkpoint. Errors in what we see.",
                        answers_narration="Halved. And toward one.")

    def card(self):
        self.chapter(9, r"Misclassification", r"When the category itself is wrong", lit=(1904,), part=PART, said="Chapter nine. Misclassification.")

    def setup_study(self):
        with self.voiceover(
            "<bookmark mark='a'/> Misclassification is measurement error for categories. A seeded case-control study: a "
            "thousand cases and a thousand controls, each asked whether they were exposed. <bookmark mark='b'/> Memory is "
            "imperfect: eighty percent of the exposed say yes, and ninety percent of the unexposed say no. <bookmark "
            "mark='c'/> The true odds ratio is two point five, and two point two nine in this particular sample. <bookmark "
            "mark='d'/> At first, everyone misremembers in the same way: nondifferential misclassification."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.named(B.pair(B.say_(r"1000", "#5AC8FA")), r"ill", size=40), B.named(B.pair(B.say_(r"1000", "#5AC8FA")), r"well", size=40), B.pic("speech"), buff=0.9), r"were you exposed?"),
                B.Panel(B.row(B.named(B.pair(B.donut(0.8, "#4CD98A", says=r"80\%")), r"exposed say yes", size=40), B.named(B.pair(B.donut(0.9, "#5AC8FA", says=r"90\%")), r"others say no", size=40), buff=0.9), r"memory slips"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"2.5", "#4CD98A")), r"the truth", size=40), B.named(B.pair(B.say_(r"2.29", "#4CD98A")), r"this sample", size=40), buff=0.9), r"the odds ratio"),
                B.Panel(B.pair(B.pic("cloud_head"), B.say_(r"$=$", "#B79CFF"), B.pic("cloud_head"), h=2.2, w=3.0, buff=0.6), r"at first, all forget alike"),
            ])
        self.clear_scene()

    def matrix(self):
        rows = [
            cmath(r"P(\text{say exposed})", r"=", r"\text{Se}\, p + (1 - \text{Sp})(1 - p)", font_size=30),
            cmath(r"\Rightarrow p", r"=", r"\dfrac{P(\text{say exposed}) - (1 - \text{Sp})}{\text{Se} + \text{Sp} - 1}", font_size=30),
            cmath(r"\text{apply}", r":", r"\text{to cases and controls separately, \ then form the odds ratio}", font_size=30),
            cmath(r"\text{needs}", r":", r"\text{Se and Sp, \ from a validation study}", font_size=30),
        ]
        rows[1][-1].set_color(MIC)
        whys = [why(r"what we see"), why(r"invert it"), why(r"the matrix method"), why(r"Barron (1977)")]
        with self.voiceover(
            "<bookmark mark='a'/> The share who say they were exposed mixes the truly exposed who remember with the "
            "unexposed who wrongly say yes. <bookmark mark='b'/> If sensitivity and specificity are known, this inverts: the "
            "true share is the reported share, minus the false positives, divided by the sum of sensitivity and "
            "specificity minus one. <bookmark mark='c'/> Correct cases and controls separately, then form the odds ratio. "
            "<bookmark mark='d'/> The catch is the same as before: the error rates must come from a validation study, here "
            "perhaps medical records for a subsample."
        ) as vo:
            heading = label('Misclassification correction requires informative error rates', font_size=36).move_to([0,3.3,0])
            if heading.width > 12.5: heading.width = 12.5
            self.play(FadeIn(heading))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def curve(self):
        d = load("misclass")
        ses = np.asarray(d["ses"], float)
        A = axes([0.5, 1.0], [1, 2.6], x_length=7.4, y_length=4.2, xlabel=r"sensitivity of recall", ylabel=r"OR of expected observed proportions",
                 xticks=[0.5, 0.6, 0.7, 0.8, 0.9, 1.0], yticks=[1, 1.5, 2, 2.5], xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}", center=[-2.5, 0.2, 0])
        ax = A.ax
        c1 = polyline(ax, ses, np.asarray(d["exp_or"], float), MNC, 3)
        c2 = polyline(ax, ses, np.asarray(d["exp_or_sp1"], float), IPWC, 3)
        truth = DashedLine(ax.c2p(0.5, 2.5), ax.c2p(1.0, 2.5), color=TRUEC, stroke_width=2.5)
        one = DashedLine(ax.c2p(0.5, 1), ax.c2p(1.0, 1), color=GREY_D, stroke_width=1.5)
        side = fit_rows(VGroup(
            label(r"gold: \ the true OR, \ 2.5", font_size=22, color=TRUEC),
            label(r"orange: \ specificity 0.9", font_size=22, color=MNC),
            label(r"purple: \ perfect specificity", font_size=22, color=IPWC),
            label(r"nondifferential error pulls toward 1", font_size=22, color=GREY_A),
            label(r"false positives hurt more \ if exposure is rare", font_size=22, color=GREY_A),
        ), 4.6, 0.42, [4.45, 0.4, 0])
        with self.voiceover(
            "<bookmark mark='a'/> How much is the odds ratio diluted? The truth is two point five. <bookmark "
            "mark='b'/> With specificity ninety percent, the odds ratio formed from expected observed cell "
            "proportions falls steadily as sensitivity drops, <bookmark mark='c'/> and with perfect specificity it "
            "falls much more slowly. <bookmark mark='d'/> Nondifferential misclassification of a binary exposure "
            "pulls the population odds ratio toward one in this simple unconfounded setting with common error rates "
            "and sensitivity plus specificity greater than one. It is not a statement about every finite-sample "
            "estimate, <bookmark mark='e'/> and when the exposure is uncommon, false positives among the many "
            "unexposed do more damage than missed exposures."
        ) as vo:
            self.add(seeded_tag())
            vo.wait_until("a")
            self.play(FadeIn(A), Create(truth), FadeIn(one), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(c1), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Create(c2), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def tables(self):
        d = load("misclass")
        t, nd = d["true"], d["nd"]
        rows = [[r"", r"cases exposed", r"controls exposed", r"odds ratio"],
                [r"truth \ (this sample)", f"{t[0]}", f"{t[2]}", f"{d['true_or']:.2f}"],
                [r"as recalled \ (Se 0.8, \ Sp 0.9)", f"{nd[0]}", f"{nd[2]}", f"{d['nd_or']:.2f}"],
                [r"corrected by the matrix method", r"", r"", f"{d['corr_or']:.2f}"]]
        tab = table_rows(rows, font_size=28, col_buff=1.0, row_buff=0.36, colors=[GREY_A, TRUEC, MNC, MIC]).move_to([0, 0.8, 0])
        foot = label(r"point correction only; propagate sampling and error-rate uncertainty for intervals", font_size=24, color=GREY_A).move_to([0, -1.5, 0])
        with self.voiceover(
            "<bookmark mark='a'/> The study's tables. <bookmark mark='b'/> In truth, " + str(t[0]) + " cases and " + str(t[2])
            + " controls were exposed. <bookmark mark='c'/> As recalled, the counts are blurred, and the odds ratio drops to "
            + say(d["nd_or"], 2) + ". <bookmark mark='d'/> Correcting with the known error rates gives " + say(d["corr_or"], 2)
            + ", back near the truth, as a point correction. We have not computed an interval here; uncertainty must "
            "propagate sampling variation and any estimated error rates. Incompatible error-rate assumptions can even"
            " imply corrected proportions outside zero and one, requiring a constrained model rather than blind "
            "clipping."
        ) as vo:
            self.add(seeded_tag())
            vo.wait_until("a")
            self.play(FadeIn(tab[0]), FadeIn(foot))
            for k, m_ in enumerate("bcd"):
                vo.wait_until(m_)
                self.play(FadeIn(tab[k + 1]))
        self.clear_scene()

    def differential(self):
        d = load("misclass")
        with self.voiceover(
            "<bookmark mark='a'/> Real case-control studies have a worse problem, recall bias: people who have a disease "
            "search their memories harder for possible causes. <bookmark mark='b'/> Suppose cases recall an exposure ninety "
            "percent of the time and controls seventy. <bookmark mark='c'/> The observed odds ratio is now "
            + say(d["dif_or"], 2) + ", above the truth: differential error can exaggerate an effect, or invent one. "
            "<bookmark mark='d'/> Correction is still possible, but only with separate error rates for cases and controls."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.person(2.2), D.magnifier(), B.pic("cloud_head"), h=2.2, w=3.0, buff=0.6), r"the ill search their memories harder"),
                B.Panel(B.row(B.named(B.pair(B.donut(0.9, "#FF7A7A", says=r"90\%")), r"ill recall", size=40), B.named(B.pair(B.donut(0.7, "#5AC8FA", says=r"70\%")), r"well recall", size=40), buff=0.9), r"not the same"),
                B.Panel(B.row(B.named(B.pair(B.say_(rf"{d['dif_or']:.2f}", "#4CD98A")), r"it seems", size=40), B.named(B.pair(B.say_(r"2.5", "#4CD98A")), r"the truth", size=40), buff=0.9), r"an effect, exaggerated"),
                B.Panel(B.pair(B.pic("two_docs"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"fixable, with a rate for each group"),
            ])
        self.clear_scene()

    def lessons(self):
        with self.voiceover(
            "<bookmark mark='a'/> A common reassurance says that nondifferential error only biases toward the null. "
            "For a binary exposure in the simple informative, nondifferential error model, it describes the "
            "population odds-ratio limit, rather than the exact expectation of a finite-sample ratio. <bookmark "
            "mark='b'/> But not necessarily in a single study, not for exposures with three or more categories, and "
            "not when confounders are mismeasured too, as Sander Greenland and others have stressed. <bookmark "
            "mark='c'/> And a small estimated effect, explained away as dilution, is not evidence that the true "
            "effect is large. <bookmark mark='d'/> The modern approach, probabilistic bias analysis, puts "
            "distributions on the error rates and simulates the range of corrected answers."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("speech"), B.pic("decay"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"``error only weakens the effect''"),
                B.Panel(B.pair(B.crossed(B.pic("shield_check")), B.pic("dice"), h=2.6, w=3.6, buff=0.7), r"not in one study, nor in every design"),
                B.Panel(B.pair(B.say_(r"1.1", "#4CD98A"), B.say_(r"$\neq$", "#4CD98A"), B.say_(r"3", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"a small effect isn't a large one hidden"),
                B.Panel(B.pair(B.pic("dice"), B.pic("lever"), B.pic("bell"), h=2.2, w=3.0, buff=0.6), r"so simulate the errors, and show the range"),
            ])
        self.clear_scene()

    def outcomes(self):
        with self.voiceover(
            "<bookmark mark='a'/> Outcomes are misclassified too: a disease defined from billing codes, a cause of "
            "death from a certificate. <bookmark mark='b'/> If some non-cases are counted as cases, with common "
            "informative error rates in both groups, population risk ratios are pulled toward one. <bookmark "
            "mark='c'/> But if the definition is perfectly specific, missing some true cases equally in both groups "
            "preserves the population risk ratio, because the same fraction of cases is lost from each. <bookmark "
            "mark='d'/> So in studies of risk, specificity can be especially valuable for a risk-ratio estimand, "
            "while sensitivity, precision and the study’s purpose still matter."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.hospital(2.4), B.pic("clipboard"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"illness, as the billing code has it"),
                B.Panel(B.then(B.pair(B.crossed(B.pic("shield_check"))), B.pair(B.pic("decay"))), r"false alarms shrink the ratio"),
                B.Panel(B.pair(D.scales(), B.people(5, "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"missed cases, if equal, cancel out"),
                B.Panel(B.pair(B.pic("target"), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"so avoid false alarms first"),
            ])
        self.clear_scene()


    def validation(self):
        rows = fit_rows(VGroup(
            label(r"a validation substudy: \ the gold standard on a few hundred", font_size=26, color=TAUC),
            label(r"estimates Se and Sp, \ or the calibration of $W$ on $X$", font_size=26, color=None),
            label(r"choose the substudy at random within strata, \ and analyse it with the main study", font_size=26, color=MIC),
            label(r"the same logic as two-phase sampling \ (Part 18) \ and MI for the unvalidated", font_size=26, color=GREY_A),
        ), 12.4, 0.6, [0, 0, 0])
        with self.voiceover(
            "<bookmark mark='a'/> All these corrections rest on a validation substudy: the expensive gold-standard measurement "
            "on a few hundred people. <bookmark mark='b'/> It estimates the sensitivity and specificity, or the calibration "
            "of the error-prone measure on the true one. <bookmark mark='c'/> Choose it at random, perhaps within strata, "
            "and analyse it together with the main study. <bookmark mark='d'/> It is two-phase sampling, from Part "
            "eighteen, and the unvalidated majority can even be multiply imputed: missing data and measurement error are "
            "one subject."
        ) as vo:
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                self.play(FadeIn(rows[k], shift=RIGHT * 0.2))
        self.clear_scene()

