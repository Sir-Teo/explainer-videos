from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.psychology.psych12.common import *  # noqa: F403
from videos.psychology.psych12.s04_roc import roc_axes


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.solid()
        self.meta()
        self.open()

    def card(self):
        card = chapter_card(14, r"Frontier: \ knowing what you saw", r"How well does your confidence track your accuracy?",
                            lit={2012: r"meta-$d'$"}, part=PART, scale=("mind",), marr=("what",))
        with self.voiceover(
            "Chapter fourteen. The frontier: knowing what you saw."
        ):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def solid(self):
        with self.voiceover(
            "Here's where the theory stands. <bookmark mark='a'/> Solid: sensitivity and criterion come apart, and "
            "payoffs, base rates and confidence ratings all move one line. ROCs curve, so the old threshold, a gate "
            "below which nothing passes, is gone. And the ideal observer gives a yardstick for how close people get "
            "to the best possible decision. <bookmark mark='b'/> Argued: what the evidence axis really is, one number "
            "or many combined; why recognition's curve is lopsided; and how people learn where to put the line, and "
            "why they usually stop short of the optimum. <bookmark mark='c'/> For Kant's third objection, that's a "
            "strong reply. The report does mix seeing with saying. But the mixture can be measured, and taken apart."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pic("two_paths"), r"where the theory stands"),
                B.Panel(B.row(B.named(B.pair(B.pic("shield_check")), r"solid", size=40), B.pic("two_humps"), B.pic("lever"), buff=0.9), r"seeing and saying come apart"),
                B.Panel(B.row(B.named(B.pair(B.pic("two_chairs")), r"argued", size=40), B.pic("ruler"), B.say_("?", "#4CD98A"), buff=0.9), r"what the evidence is, and how the line is learned"),
                B.Panel(B.pair(B.pic("speech"), B.say_(r"$=$", "#B79CFF"), B.pic("eye"), B.say_(r"$+$", "#B79CFF"), B.pic("lock"), h=1.9, w=2.4), r"Kant's objection, answered: take them apart"),
            ])
        self.clear_scene()

    def meta(self):
        d = load("confidence")
        src = archive.MANISCALCO_LAU_2012
        head = heading(r"Detection theory, \ turned on yourself")
        R = roc_axes([-3.4, -0.3, 0], size=4.6, xlabel=r"P(confident $\mid$ wrong)", ylabel=r"P(confident $\mid$ right)")
        rx = R.ax
        diag = DashedLine(rx.c2p(0, 0), rx.c2p(1, 1), color=GREY_C, stroke_width=2)
        cols = [HIT, CRIT, MISS]
        cs = VGroup(*[curve(rx, d[f"{n}_f2"], d[f"{n}_h2"], c, stroke_width=4)
                      for n, c in zip(("perfect", "noisy", "noisier"), cols)])
        lg = legend([(HIT, rf"exact confidence: \ area {d['perfect_area']:.2f}"),
                     (CRIT, rf"some extra noise: \ {d['noisy_area']:.2f}"),
                     (MISS, rf"more noise: \ {d['noisier_area']:.2f}")], font_size=20).move_to(rx.c2p(0.68, 0.17))
        rows = rows_of([
            (r"the first decision: \ was there a signal? \ The second: \ was I right?", WHITE),
            (r"the ``type 2'' ROC: \ confidence when right against confidence when wrong", ROCC),
            (rf"three observers with the same $d' = {d['d']:.1f}$ and the same accuracy, \ {pct(d['accuracy'])}; \ only "
             r"their confidence differs", MODEL),
            (r"meta-$d'$ (Maniscalco and Lau 2012) puts this in $d'$ units: \ how much of the evidence confidence can "
             r"use", DATA),
            (r"used to study metacognition, \ insight in illness, \ and in Part 25 the timing of decisions", THRESH),
        ], 5.2, 25, 0.28).move_to([3.7, 0.0, 0])
        keep_in_frame(rows)
        tags = VGroup(published_tag(src.cite), psyche_tag(r"computed: \ 200{,}000 trials each"))
        with self.voiceover(
            "The newest use of the theory turns it on the observer's own judgement. <bookmark mark='a'/> After the "
            "first decision, was there a signal, comes a second: was I right? Confidence is a detector too, and its "
            "signal is being correct. <bookmark mark='b'/> So plot confidence when right against confidence when "
            "wrong, and you get a second ROC. <bookmark mark='c'/> Here are three of Psyche's observers with the same "
            "eyes and the same accuracy. Only their confidence differs: one reads the evidence exactly, two add noise "
            "of their own. Their second ROCs fall in order. <bookmark mark='d'/> In 2012 Brian Maniscalco and Hakwan "
            "Lau showed how to put this in d prime's units, meta d prime: how much of the evidence the confidence "
            "can use. <bookmark mark='e'/> It's how metacognition is measured now, in studies of insight in "
            "psychiatric illness, of expertise, and, in Part 25, of how decisions unfold in time."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tags), FadeIn(R), Create(diag))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[Create(c) for c in cs], lag_ratio=0.4), FadeIn(lg), FadeIn(rows[2]), run_time=3.0)
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
            vo.wait_until("e")
            self.play(FadeIn(rows[4]))
        self.clear_scene()

    def open(self):
        with self.voiceover(
            "Four questions to carry out of this part. <bookmark mark='a'/> Is the evidence really one number? A "
            "radiologist combines many features of a shadow. How? <bookmark mark='b'/> Why do people set their "
            "criteria short of the optimum, and how do they learn where to put them? <bookmark mark='c'/> What does "
            "recognition's lopsided curve mean? <bookmark mark='d'/> And the starred problem: design a study that "
            "tells chapter eleven's two watchers apart in a single session."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"4", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"four questions to carry out of here"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"1", "#FF7A7A")), r"number", size=40), B.say_("?", "#FF7A7A"), buff=0.9), r"is the evidence really one number?"),
                B.Panel(B.pair(B.pic("lever"), B.pic("target"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"why do people stop short of the best line?"),
                B.Panel(B.pair(B.pic("logistic"), B.say_("?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"what does memory's lopsided curve mean?"),
                B.Panel(B.pair(D.flask(), B.pic("eye"), B.pic("clock"), B.pic("eye"), h=1.9, w=2.4), r"the starred problem: two watchers, one session"),
            ])
        self.clear_scene()
