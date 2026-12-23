from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych49.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.where()
        self.audit()

    def card(self):
        card = chapter_card(14, r"In practice: \ clinics, \ devices and claims", r"Where do these analyses run, \ "
                            r"and how should their claims be checked?", lit=(), part=PART, scale=("brain",),
                            marr=("what",))
        with self.voiceover("Chapter fourteen. In practice: clinics, devices and claims."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def where(self):
        head = heading(r"Where they run")
        items = [
            (r"the clinic", r"mapping language and movement before brain surgery, \ one patient at a time, \ where the "
                            r"pipeline is validated and fixed, \ and a false negative has a cost", SYMP),
            (r"device engineering", r"brain-computer interfaces are tested like medical devices: \ accuracy, \ bit "
                                    r"rate, \ stability over months, \ and the user's own goals", MODEL),
            (r"consumer neurotechnology", r"headbands that claim to measure focus or calm: \ EEG from a few dry "
                                          r"electrodes, \ dominated by muscle and eye movement", AUTH),
            (r"data science", r"large shared datasets of thousands of people, \ with fixed pipelines and held-out "
                              r"samples, \ now the standard for brain-behaviour claims", GOOD),
        ]
        rows = VGroup()
        for name, what, col in items:
            rows.add(VGroup(word_chip(name, col, 21, width=4.0), wrapped_label(what, 8.0, 20, WHITE))
                     .arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, -0.2, 0])
        with self.voiceover(
            "Where do these analyses run? <bookmark mark='a'/> In the clinic: mapping language and movement before "
            "brain surgery, one patient at a time, with a validated, fixed pipeline, where a false negative has a "
            "cost. <bookmark mark='b'/> In device engineering: brain-computer interfaces are tested like medical "
            "devices, for accuracy, bit rate, stability over months, and the user's own goals. <bookmark mark='c'/> "
            "In consumer neurotechnology: headbands that claim to measure focus or calm, from a few dry electrodes "
            "whose signal is dominated by muscle and eye movement. <bookmark mark='d'/> And in data science: large "
            "shared datasets of thousands of people, with fixed pipelines and held-out samples, now the standard for "
            "brain-behaviour claims."
        ) as vo:
            self.play(FadeIn(head))
            for m, r in zip("abcd", rows):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def audit(self):
        with self.voiceover(
            "And here's a checklist for auditing any claim about the brain. <bookmark mark='a'/> Was the pipeline "
            "fixed before the data, and how many paths were tried? <bookmark mark='b'/> Is the test at the level of "
            "people, with a threshold that fits the noise? <bookmark mark='c'/> For a decoder: was every choice made "
            "inside the cross-validation loop, and could a confound carry the label? <bookmark mark='d'/> For a "
            "brain-behaviour claim: how many people, how reliable were the measures, and was it tested in a held-out "
            "sample? <bookmark mark='e'/> For a device: accuracy against chance, bits per minute, in whom, and for how "
            "long? <bookmark mark='f'/> And is the claim about what the method can show, or about what a person "
            "thinks?"
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(B.pic("clipboard"), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"auditing a claim about the brain"),
                B.Panel(B.pair(B.pic("lock"), D.gear(), B.pic("two_paths"), h=2.2, w=3.0, buff=0.6), r"was the pipeline fixed first?"),
                B.Panel(B.pair(B.people(5, "#4CD98A"), B.pic("bell"), h=2.6, w=3.6, buff=0.7), r"tested across people, against real noise?"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("repeat"), B.pic("hollow_mask"), h=2.2, w=3.0, buff=0.6), r"every choice inside the loop? any confound?"),
                B.Panel(B.pair(B.people(5, "#FF9F43"), B.pic("ruler"), B.pic("two_docs"), h=2.2, w=3.0, buff=0.6), r"how many, how reliable, held out?"),
                B.Panel(B.pair(B.pic("target"), B.pic("clock"), D.person(2.4), h=2.2, w=3.0, buff=0.6), r"for a device: how accurate, for whom, how long?"),
                B.Panel(B.pair(B.pic("brain"), B.say_(r"$\neq$", "#FF7AC6"), B.pic("speech"), B.say_("?", "#FF7AC6"), h=1.9, w=2.4), r"the method's claim, or a mind's?"),
            ])
        self.clear_scene()
