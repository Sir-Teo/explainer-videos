from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych43.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.project()
        self.untested()
        self.choose()
        self.question()
        self.part()

    def project(self):
        with self.voiceover(
            "A degree ends with a project. <bookmark mark='a'/> Forty-two parts have built a model subject, a "
            "laboratory, a measurement library, a false-positive lab, and a Ledger of findings. "
            "<bookmark mark='b'/> A degree ends the way research begins: with one study, done properly, from the "
            "choice of target to the report. <bookmark mark='c'/> This part replicates two classic effects, on "
            "screen, with every tool the series has built. <bookmark mark='d'/> The plan is written down before the "
            "data are read, and the narration of the results is computed from them."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.mortarboard(2.6), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"the degree ends with a project"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"42", "#FF7A7A")), r"parts", size=40), D.gear(), B.pic("ruler"), D.flask(), D.book(1.8), buff=0.9), r"what the series has built"),
                B.Panel(B.then(B.pair(B.pic("target")), B.pair(B.pic("two_docs"))), r"now one study, done properly"),
                B.Panel(B.pair(B.pic("face"), B.pic("hourglass"), B.pic("repeat"), h=2.2, w=3.0, buff=0.6), r"two classic effects, run again"),
                B.Panel(B.then(B.pair(B.pic("lock")), B.pair(D.magnifier())), r"the plan first, then the data"),
            ])
        self.clear_scene()

    def untested(self):
        head = heading(r"A row never tested")
        card = ledger_card({f.key: f for f in ledger.rows(part=29)}["bridge_misattribution"], width=12.4, font_size=20)
        card.move_to([0, 0.6, 0])
        rows = rows_of([
            (r"four rows of the Ledger are marked ``not directly tested''; \ the fear bridge of Part 29 is one", WHITE),
            (r"a good target is important, \ genuinely uncertain, \ and feasible: \ a frightening bridge, \ and an "
             r"interviewer to fall for, \ are hard to standardize", AUTH),
        ], 12.4, 21, 0.3).move_to([0, -2.5, 0])
        with self.voiceover(
            "Where to start? <bookmark mark='a'/> Four rows of the Ledger are marked not directly tested. The fear "
            "bridge of Part 29 is one: men who met a woman on a frightening bridge were said to be more attracted to "
            "her. <bookmark mark='b'/> A good target is important, genuinely uncertain, and feasible. A frightening "
            "bridge, and an interviewer to fall for, are hard to standardize across laboratories, so it's left for "
            "someone with a bridge."
        ) as vo:
            self.play(FadeIn(head), FadeIn(card.box), FadeIn(card.tag), FadeIn(card.claim), FadeIn(card.original),
                      FadeIn(card.status))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
        self.clear_scene()

    def choose(self):
        head = heading(r"Two targets")
        left = VGroup(word_chip(r"expected to hold", color=GOOD, font_size=20, width=4.2),
                      wrapped_label(r"verbal overshadowing (Part 21): \ describing a face you have just seen makes you "
                                    r"worse at picking it from a line-up", 5.0, 20, WHITE))
        right = VGroup(word_chip(r"in doubt", color=AUTH, font_size=20, width=4.2),
                       wrapped_label(r"ego depletion (Part 28): \ a demanding task leaves less self-control for the next "
                                     r"one", 5.0, 20, WHITE))
        for g in (left, right):
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        VGroup(left, right).arrange(RIGHT, buff=1.0, aligned_edge=UP).move_to([0, 0.9, 0])
        rows = rows_of([
            (r"both have open, \ lab-by-lab data from registered multi-lab replications, \ so the film's numbers are "
             r"real and fixed", MODEL),
            (r"and you can take part in a third: \ the Stroop task, \ on the course site, \ whose effect no one "
             r"doubts", YOU),
        ], 12.4, 22, 0.36).move_to([0, -1.8, 0])
        with self.voiceover(
            "So two targets are chosen. <bookmark mark='a'/> One expected to hold: verbal overshadowing, from Part 21. "
            "Describing a face you've just seen makes you worse at picking it out of a line-up. "
            "<bookmark mark='b'/> And one in doubt: ego depletion, from Part 28. A demanding task leaves less "
            "self-control for the next one. <bookmark mark='c'/> Both have open, lab-by-lab data from registered "
            "multi-lab replications, so the numbers in this film are real and fixed. <bookmark mark='d'/> And you can "
            "take part in a third, on the course site: the Stroop task, whose effect no one doubts."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(left))
            vo.wait_until("b")
            self.play(FadeIn(right))
            for m, r in zip("cd", rows):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks whether you can run a study that deserves to be believed. <bookmark mark='a'/> What "
            "counts as the same study, and how many people it needs. <bookmark mark='b'/> The plan, written as code "
            "and tested on simulated data. <bookmark mark='c'/> The experiment, the ethics, and the data. "
            "<bookmark mark='d'/> And then the confirmatory test, the verdict, the exploration, and the report."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.flask(), B.pic("shield_check"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"a study that deserves to be believed?"),
                B.Panel(B.pair(B.pic("two_docs"), B.say_(r"$=$", "#FF7A7A"), B.pic("two_docs"), B.people(5, "#FF7A7A"), h=1.9, w=2.4), r"what counts as the same, and how many people"),
                B.Panel(B.pair(B.pic("code_page"), D.laptop(2.4), h=2.6, w=3.6, buff=0.7), r"the plan, written as code"),
                B.Panel(B.pair(B.people(5, "#B79CFF"), D.scales(), B.pic("hist"), h=2.2, w=3.0, buff=0.6), r"the experiment, the ethics, the data"),
                B.Panel(B.pair(B.pic("target"), B.pic("compass"), D.newspaper(2.4), h=2.2, w=3.0, buff=0.6), r"the test, the exploration, the report"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 43", font_size=34, color=GREY_B), label(r"The Replication", font_size=56))
        title_art("psych43", head, 0.25)
        with self.voiceover(
            "This is Part 43 of Psychology, Built: the replication."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
