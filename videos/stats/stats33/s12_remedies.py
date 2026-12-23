from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.stats.stats33.common import *  # noqa: F403


class Remedies(StatsScene):
    def construct(self):
        self.card()
        self.ask("A registered report is accepted for publication...",
                 ["after the results are in", "before the results, on its question and design"], 1,
                 say="Registered reports change when a journal decides. When is a registered report accepted?",
                 reveal="Before the results exist, on its question and design. Then the result, whatever it is, "
                        "gets published.")
        self.prereg()
        self.registered()
        self.alpha005()
        self.bayes()
        self.abandon()
        self.asa()
        self.position()
        self.answer()

    def card(self):
        self.chapter(11, r"Remedies argued", r"What should change, \ and who disagrees", lit=(2016,), part=PART, said="Chapter eleven. Remedies, argued.")

    def prereg(self):
        with self.voiceover(
            "<bookmark mark='a'/> The first remedy is preregistration: write down the hypotheses, outcomes, sample "
            "size and analysis plan before collecting the data. <bookmark mark='b'/> Since 2005, ICMJE journals have "
            "required prospective registration for trial publication; legal requirements depend on jurisdiction and "
            "trial type. <bookmark mark='c'/> Robert Kaplan and Veronica Irvin found that among large trials funded "
            "by the US heart, lung and blood institute, the share reporting a benefit on the primary outcome fell "
            "from fifty-seven percent before registration became mandatory in 2000 to eight percent after. <bookmark "
            "mark='d'/> That before-and-after comparison does not isolate a causal effect of registration. A "
            "detailed, adhered-to plan limits undisclosed flexibility; exploratory analysis remains allowed, as long "
            "as it is labelled as such."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("lock"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"write the plan before the data"),
                B.Panel(B.pair(D.newspaper(2.4), B.say_(r"2005", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"journals began to require it"),
                B.Panel(B.bars([(57, r"57\%", r"before 2000", "#4CD98A"), (8, r"8\%", r"after", "#B79CFF")], width=1.5, buff=1.6, size=48), r"big heart trials showing a benefit"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("compass"), h=2.6, w=3.6, buff=0.7), r"not proof, but a plan limits wandering"),
            ])
        self.clear_scene()

    def registered(self):
        with self.voiceover(
            "<bookmark mark='a'/> Registered reports, championed by Chris Chambers from 2013, go further: the study "
            "is peer reviewed on its question and methods before any results exist, <bookmark mark='b'/> and the "
            "journal gives in-principle acceptance conditional on an approved protocol and other stated publication "
            "requirements. <bookmark mark='c'/> Anne Scheel and colleagues found that forty-four percent of "
            "registered reports in psychology supported their first hypothesis, against ninety-six percent of "
            "comparable standard papers. <bookmark mark='d'/> Acceptance based on the question and protocol reduces "
            "results-dependent publication, although attrition and reporting still matter."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("clipboard"), B.pic("shield_check"), B.pic("hourglass"), h=2.2, w=3.0, buff=0.6), r"reviewed before there are results"),
                B.Panel(B.pair(B.pic("envelope"), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"accepted in principle"),
                B.Panel(B.bars([(96, r"96\%", r"ordinary papers", "#4CD98A"), (44, r"44\%", r"registered", "#B79CFF")], width=1.5, buff=1.6, size=48), r"first hypothesis supported"),
                B.Panel(B.pair(B.pic("light_bulb"), D.scales(), h=2.6, w=3.6, buff=0.7), r"judged on the question, not the answer"),
            ])
        self.clear_scene()

    def alpha005(self):
        rows = [
            cmath(r"\text{proposal}", r":", r"\text{call } p < 0.005 \text{ `significant', \ } p < 0.05 \text{ `suggestive'}", font_size=28),
            cmath(r"p = 0.05", r"\approx", r"\text{Bayes factor of only } 2.5\text{--}3.4 \text{ at best}", font_size=30),
            cmath(r"\text{PPV}", r"\uparrow", r"\text{fewer false positives for the same priors}", font_size=30),
            cmath(r"\text{objections}", r":", r"\text{larger samples, \ the same dichotomy, \ hacking at a new line}", font_size=28),
        ]
        rows[0][-1].set_color(BHC)
        whys = [why(r"Benjamin et al. (2018), \ 72 authors"), why(r"Part 26's bounds"), why(r"chapter nine's formula"),
                why(r"Lakens et al. (2018): \ `justify your alpha'")]
        with self.voiceover(
            "<bookmark mark='a'/> In 2018 seventy-two researchers, led by Daniel Benjamin, proposed redefining "
            "statistical significance: call p below point oh oh five significant, and between that and point oh five "
            "merely suggestive. <bookmark mark='b'/> Their argument: a p-value of point oh five corresponds at best "
            "to a Bayes factor of about two and a half to three and a half, weak evidence, under the calibration "
            "classes and assumptions discussed in Part 26; a p-value alone does not determine a Bayes factor. "
            "<bookmark mark='c'/> A stricter line raises the positive predictive value. <bookmark mark='d'/> "
            "Eighty-eight others, led by Daniël Lakens, replied: justify your alpha instead. A new line needs larger "
            "samples, keeps the false dichotomy, and invites hacking just below it."
        ) as vo:
            intro=label('Changing the significance threshold changes costs and power',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def abandon(self):
        with self.voiceover(
            "<bookmark mark='a'/> Others want no line at all. Blakeley McShane, Andrew Gelman and colleagues argued in 2019 "
            "for abandoning statistical significance, <bookmark mark='b'/> and Valentin Amrhein, Sander Greenland and "
            "McShane's comment in Nature gathered eight hundred signatures. <bookmark mark='c'/> Report estimates with "
            "intervals, treat the p-value as one continuous measure among others, and draw no bright lines. "
            "<bookmark mark='d'/> Critics answer that many decisions are binary whatever we call them, and that a threshold "
            "fixed in advance disciplines the hopeful. The debate is not settled."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(Line([0, -1.2, 0], [0, 1.2, 0], color="#FFD166", stroke_width=16), B.crossed(B.say_(r"0.05", "#5AC8FA")), h=2.6, w=3.6, buff=0.7), r"some want no line at all"),
                B.Panel(B.row(B.pic("quill"), B.named(B.pair(B.say_(r"800", "#FF7A7A")), r"signatures", size=40), buff=0.9), r"2019: in Nature"),
                B.Panel(B.pair(B.pic("bell"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"show the estimate, and its interval"),
                B.Panel(B.pair(B.pic("two_chairs"), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"but decisions are yes or no: still argued"),
            ])
        self.clear_scene()

    def asa(self):
        with self.voiceover(
            "<bookmark mark='a'/> The American Statistical Association weighed in, for the first time in its history, with a "
            "statement on p-values in 2016, already met in Part 10. <bookmark mark='b'/> Among selected principles: a "
            "p-value is not the probability that the hypothesis is true; <bookmark mark='c'/> conclusions should not rest "
            "only on whether it passes a threshold; <bookmark mark='d'/> proper inference requires full reporting; "
            "<bookmark mark='e'/> the p-value does not measure the size of an effect; <bookmark mark='f'/> and by itself it "
            "is not a good measure of evidence."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(B.pic("megaphone"), B.say_(r"2016", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"the statisticians' first statement on $p$"),
                B.Panel(B.pair(B.crossed(B.say_(r"$P(H_0)$", "#FF7A7A")), h=3.2, w=6.0), r"not the chance that the null is true"),
                B.Panel(B.pair(B.crossed(B.pic("barrier")), B.say_(r"0.05", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"don't decide by a threshold alone"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("eye"), h=2.6, w=3.6, buff=0.7), r"report everything you tried"),
                B.Panel(B.pair(B.crossed(B.pic("ruler")), B.say_(r"$p$", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"it doesn't measure the size of an effect"),
                B.Panel(B.pair(B.crossed(D.scales()), B.say_(r"$p$", "#48D6C8"), h=2.6, w=3.6, buff=0.7), r"alone, a poor measure of evidence"),
            ])
        self.clear_scene()

    def position(self):
        with self.voiceover(
            "<bookmark mark='a'/> This course's position, for what it is worth. <bookmark mark='b'/> Count your questions, "
            "including the analyses you tried and did not report. <bookmark mark='c'/> Control an error rate that matches "
            "the use: family-wise to confirm, false discovery to discover. <bookmark mark='d'/> Report estimates with honest "
            "intervals, and register what you can. <bookmark mark='e'/> And for evidence that stays valid however often you "
            "look, Part 58 builds e-values."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("hand"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"where this course stands"),
                B.Panel(B.pair(D.calculator(1.8), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"count every question you asked"),
                B.Panel(B.row(B.named(B.pair(B.pic("lock")), r"to confirm", size=40), B.named(B.pair(B.pic("compass")), r"to explore", size=40), buff=0.9), r"match the promise to the use"),
                B.Panel(B.pair(B.pic("bell"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"honest intervals, registered plans"),
                B.Panel(B.pair(B.pic("eye"), B.pic("repeat"), h=2.6, w=3.6, buff=0.7), r"and to look often: Part 58"),
            ])
        self.clear_scene()

    def bayes(self):
        rows = [
            cmath(r"\text{Bayes factor}", r":", r"\text{evidence, \ graded, \ for both hypotheses}", font_size=30),
            cmath(r"\text{estimation}", r":", r"\text{effect sizes with intervals; \ plan for precision}", font_size=30),
            cmath(r"\text{equivalence tests}", r":", r"\text{show an effect is negligibly small}", font_size=30),
            cmath(r"\text{all need}", r":", r"\text{the same honesty about forking paths}", font_size=30),
        ]
        rows[1][-1].set_color(BHC)
        whys = [why(r"Part 26"), why(r"Cumming (2014): \ the new statistics"), why(r"Schuirmann (1987); \ Lakens (2017)"), why(r"no method fixes selection")]
        with self.voiceover(
            "<bookmark mark='a'/> Other proposals replace the p-value's role. Bayes factors grade the evidence for "
            "both hypotheses, as in Part 26. <bookmark mark='b'/> Estimation-based reporting, Geoff Cumming's new "
            "statistics, puts effect sizes and their intervals first, and plans studies for precision rather than "
            "significance. <bookmark mark='c'/> Equivalence tests can show that an effect is too small to matter, "
            "something a non-significant p-value cannot. <bookmark mark='d'/> But every one of these needs the same "
            "honesty about the forking paths: no statistic is immune to selective reporting."
        ) as vo:
            intro=label('Alternative summaries still require transparent selection and reporting',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()
