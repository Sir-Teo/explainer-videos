from __future__ import annotations

from explainer import storyboard as B
from explainer.industry import draw as D

from videos.stats.stats36.common import *  # noqa: F403


class Smoking(StatsScene):
    def construct(self):
        self.card()
        self.ask("Fisher suggested a gene behind both smoking and cancer. What answered him?",
                 ["a randomized trial of smoking", "consistency, dose--response, cessation, Cornfield's bound"], 1,
                 say="Fisher suggested that a gene might cause both smoking and lung cancer. What evidence answered "
                     "him?",
                 reveal="Not a trial: nobody randomized cigarettes. Consistency across studies, dose-response, "
                        "falling risk after quitting, and Cornfield's bound. In 1964 the Surgeon General's report "
                        "concluded that smoking causes lung cancer.")
        self.doll()
        self.cohort()
        self.fisher()
        self.cornfield()
        self.hill()
        self.lesson()
        self.answer()

    def card(self):
        self.chapter(13, r"Smoking and lung cancer", r"The argument that settled it", lit=(1950, 1958, 1959, 1965), part=PART, said="Chapter thirteen. Smoking and lung cancer.")

    def doll(self):
        d = load("smoking")
        tag = historical_tag(r"Doll \& Hill, \ \emph{BMJ} (1950)")
        with self.voiceover(
            "<bookmark mark='a'/> In 1950 Richard Doll and Austin Bradford Hill interviewed patients in London hospitals, "
            "comparing those with lung cancer with patients admitted for other diseases. <bookmark mark='b'/> Of six hundred "
            "and forty-nine men with lung cancer, six hundred and forty-seven were smokers. <bookmark mark='c'/> Of six "
            "hundred and forty-nine men with other diseases, six hundred and twenty-two. Almost everyone smoked, but the "
            "difference was decisive: <bookmark mark='d'/> an odds ratio of about fourteen, and the risk climbed steadily "
            "with the amount smoked. Ernst Wynder and Evarts Graham published similar findings in America the same year."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.hospital(2.6), B.pic("speech"), B.say_(r"1950", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"patients in London, asked about smoking"),
                B.Panel(B.pair(B.donut(0.997, "#FF7A7A", says="647"), B.say_(r"$\mathrm{of}\ 649$", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"with lung cancer: smokers"),
                B.Panel(B.pair(B.donut(0.958, "#5AC8FA", says="622"), B.say_(r"$\mathrm{of}\ 649$", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"with other diseases: smokers"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"$14\times$", "#B79CFF")), r"the odds", size=40), B.pic("steps"), D.cigarette_pack(1.4), buff=0.9), r"and the risk climbed with the dose"),
            ], tag=tag)
        self.clear_scene()

    def cohort(self):
        with self.voiceover(
            "<bookmark mark='a'/> A comparison of hospital patients could be biased by who is admitted, who is asked,"
            " and how they remember their habits; Berkson's warning from chapter three applies. <bookmark mark='b'/> "
            "So in 1951 Doll and Hill wrote to every doctor in Britain, asking about their smoking. <bookmark "
            "mark='c'/> About forty thousand doctors initially responded. The landmark fifty-year analysis followed "
            "thirty-four thousand four hundred and thirty-nine male British doctors. <bookmark mark='d'/> Deaths from"
            " lung cancer rose with the number of cigarettes smoked, and doctors who stopped had lower risks than "
            "those who continued."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.hospital(2.4), B.pic("speech"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"memory and admission could mislead"),
                B.Panel(B.pair(B.pic("envelope"), D.stethoscope(2.2), h=2.6, w=3.6, buff=0.7), r"1951: so write to every doctor"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"34{,}439", "#4CD98A")), r"doctors", size=40), B.named(B.pair(B.say_(r"50", "#4CD98A")), r"years", size=40), buff=0.9), r"and follow them"),
                B.Panel(B.pair(B.pic("steps"), D.cigarette_pack(1.4), B.pic("door"), h=2.2, w=3.0, buff=0.6), r"more smoked, more died; those who quit did better"),
            ])
        self.clear_scene()

    def fisher(self):
        G = CausalGraph({"G": (0, 1.4), "S": (-2.2, -0.6), "C": (2.2, -0.6)}, [("G", "S"), ("G", "C")],
                        center=[-3.0, 0.2, 0], colors={"G": MISSC, "S": Y1C, "C": Y0C},
                        labels={"G": r"genes", "S": r"smoke", "C": r"cancer"})
        side = fit_rows(VGroup(
            label(r"R. A. Fisher (1957, \ 1958): \ correlation is not causation", font_size=22),
            label(r"his constitutional hypothesis: \ a genotype causes both", font_size=22, color=MISSC),
            label(r"evidence: \ identical twins smoke alike more than fraternal ones", font_size=22, color=GREY_A),
            label(r"he was right that it was possible; \ the question was whether it was plausible", font_size=22, color=TAUC),
        ), 5.0, 0.42, [3.8, 0.3, 0])
        with self.voiceover(
            "<bookmark mark='a'/> The most famous dissent came from Fisher. Correlation, he wrote in 1957 and 1958, is not "
            "causation; <bookmark mark='b'/> perhaps an inherited constitution makes some people both crave tobacco and "
            "develop cancer. <bookmark mark='c'/> He cited twin studies showing that identical twins are more alike in their "
            "smoking than fraternal twins, so smoking is partly heritable. <bookmark mark='d'/> Fisher was right that such a "
            "confounder was possible; no observational study can rule it out. The question was whether it was plausible, and "
            "that is a question sensitivity analysis can answer. Fisher, it should be said, was also a smoker and a "
            "consultant to the tobacco industry."
        ) as vo:
            self.play(FadeIn(G))
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                self.play(FadeIn(side[k]))
        self.clear_scene()

    def cornfield(self):
        d = load("smoking")
        rows = [
            cmath(r"RR_{\text{smoking}}", r"\approx", r"9 \ \text{for lung cancer deaths}", font_size=32),
            cmath(r"\text{if } U \text{ explains it}", r"\Rightarrow", r"P(U=1 \mid \text{smoker}) / P(U=1 \mid \text{non}) \ge 9", font_size=30),
            cmath(r"\text{heavy smokers}", r":", r"\text{higher risks still: \ more lopsided still}", font_size=30),
            cmath(r"E\text{-value of } 9", r"=", rf"{d['e_value_9']:.1f}", font_size=34),
        ]
        rows[1][-1].set_color(TAUC)
        whys = [why(r"from the cohort studies"), why(r"Cornfield et al. (1959)"),
                why(r"no known trait is so lopsided"), why(r"the same argument, \ in modern form")]
        with self.voiceover(
            "<bookmark mark='a'/> Jerome Cornfield and five colleagues answered in 1959. Smokers' risk of dying of "
            "lung cancer was about nine times that of non-smokers. <bookmark mark='b'/> If a hidden factor explained "
            "all of it, they showed that a binary confounder fully explaining that association would have to be at "
            "least nine times as prevalent among smokers under their model. <bookmark mark='c'/> For heavy smokers, "
            "whose risks were higher still, it would have to be more lopsided still. No known inherited trait is "
            "distributed so unevenly between smokers and non-smokers. <bookmark mark='d'/> In modern terms, the "
            "E-value of a risk ratio of nine is about " + say(d["e_value_9"], 1) + ". Cornfield's inequality was an early formal sensitivity analysis and one part of a much broader "
            "accumulation of causal evidence."
        ) as vo:
            intro=label('Cornfield bounds address a specified hidden-confounding hypothesis',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def hill(self):
        with self.voiceover(
            "<bookmark mark='a'/> In 1965 Bradford Hill listed the considerations that had persuaded him. <bookmark "
            "mark='b'/> Strength of association; consistency across studies; specificity; temporality, the cause preceding "
            "the effect; a biological gradient, more exposure, more disease; plausibility; coherence with other knowledge; "
            "experimental evidence, such as the fall in risk after stopping; and analogy. <bookmark mark='c'/> He called them "
            "viewpoints, not criteria, and wrote that none of them could bring indisputable evidence on its own. Strength is "
            "Cornfield's argument; the gradient and the effect of stopping are the closest an observational study comes to "
            "an experiment."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(B.pic("clipboard"), B.pic("quill")), r"1965: Hill's list"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("growth_line"), B.pic("clock")), r"strength, timing, dose, and more"),
                B.Panel(B.pair(D.scales(), D.gavel()), r"viewpoints, not proof"),
            ])
        self.clear_scene()

    def lesson(self):
        with self.voiceover(
            "<bookmark mark='a'/> Assigning people to prolonged harmful smoking exposure is not an ethical way to "
            "establish this causal effect. Smoking-cessation interventions can, and do, use randomized trials. "
            "<bookmark mark='b'/> The case was made by triangulation: case-control and cohort studies in many "
            "countries, a dose-response gradient, the benefit of stopping, and Cornfield's argument that no plausible"
            " confounder could explain it. <bookmark mark='c'/> In 1964 the United States Surgeon General's report "
            "concluded that cigarette smoking causes lung cancer. <bookmark mark='d'/> Next, treatments that are not "
            "a single decision but a sequence of them."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.crossed(B.pic("dice")), D.cigarette_pack(1.6), h=2.6, w=3.6, buff=0.7), r"nobody may be assigned to smoke"),
                B.Panel(B.pair(B.pic("forest"), B.pic("two_crowds"), B.pic("steps"), B.pic("door"), h=1.9, w=2.4), r"so the case was built from many sides"),
                B.Panel(B.pair(B.say_(r"1964", "#4CD98A"), D.capitol(2.6), h=2.6, w=3.6, buff=0.7), r"smoking causes lung cancer"),
                B.Panel(B.pair(B.pic("calendar"), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"next: decisions that come in sequence"),
            ])
        self.clear_scene()
