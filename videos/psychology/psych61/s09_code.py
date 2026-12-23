from __future__ import annotations

from videos.psychology.psych61.common import *  # noqa: F403


class Code(VoiceoverScene):
    def construct(self):
        card_section(self, 8, r"Theory as code", r"What would it take for a theory to be derivable?", marr=("what",))
        self.verbal()
        self.worked()
        self.method()

    def verbal(self):
        board_section(self, [
            ("cloud speech", r"vague", AUTH),
            ("speech swap", r"flexible", AUTH),
            ("laptop target", r"formal", GOOD),
            ("robot_head brain", r"this series", MODEL),
        ], narration="What would it take for a theory to be derivable? <bookmark mark='a'/> Verbal theories are vague. "
           "Anxiety biases attention to threat predicts a direction, not a size, a time course, or a boundary. "
           "<bookmark mark='b'/> They're flexible: almost any result can be reconciled with them after the fact. "
           "<bookmark mark='c'/> A model written as code makes predictions you can compute, including surprising "
           "ones. <bookmark mark='d'/> And this series is that idea: Psyche computes every chapter's claim from a "
           "model whose code you can read.")

    def method(self):
        board_section(self, [
            ("shield_check > gear", r"start from facts that hold, build a machine", WHITE),
            ("gear ? > flask", r"can it even produce the behaviour?", MODEL),
            ("quill reject lock", r"then write down what it forbids", GOOD),
            ("person laptop = person laptop", r"anyone can run it, and get the same", YOU),
        ], narration="Theory construction can be a method. <bookmark mark='a'/> Denny Borsboom and colleagues propose starting "
           "from robust phenomena, building a formal model that would produce them, and checking that it does. "
           "<bookmark mark='b'/> Iris van Rooij and Giosue Baggio argue for theory before the test: ask whether a "
           "theory can even produce the behaviour, before testing it on data. <bookmark mark='c'/> Then comes the "
           "risky prediction: a result the theory forbids, written down before the study. That's Part 62's "
           "registered report. <bookmark mark='d'/> And what counts as a derivation? Another person runs the code "
           "and gets the prediction.", tag=published_tag(r"Borsboom et al.\ (2021)"))

    def worked(self):
        board_section(self, [
            ("speech dumbbell", r"``practice makes you faster, but less and less''", WHITE),
            ("two_paths ?", r"the code must choose: which curve?", MODEL),
            ("decay vs two_trends", r"the same at first, different later", PERSON),
            ("calendar*3 person", r"so practise longer, one person at a time", GOOD),
        ], narration="Here is what writing a theory as code does. <bookmark mark='a'/> The verbal version: practice makes "
           "people faster, with diminishing returns. <bookmark mark='b'/> As code, the sentence has to choose. A "
           "power law, or an exponential? That was Part 48's law that turned out to be an average. "
           "<bookmark mark='c'/> The two predict the same early trials and different late ones. The power law keeps "
           "improving after a thousand trials, and the exponential has stopped. <bookmark mark='d'/> Writing it down "
           "exposes the choice the sentence hid, and names the experiment that settles it: long practice, fitted "
           "person by person.")
