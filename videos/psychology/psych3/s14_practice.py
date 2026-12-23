from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych3.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.everywhere()
        self.five()

    def card(self):
        card = chapter_card(13, r"In practice: \ every score is a measurement", r"Where do these ideas earn a living?",
                            lit=(), part=PART, scale=("person", "group"), marr=("what",))
        with self.voiceover(
            "Chapter thirteen. In practice: every score is a measurement."
        ):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def everywhere(self):
        head = heading(r"Four scores you have met")
        tiles = VGroup()
        for title, rel, val, color in (
                (r"a hiring test", r"Would it rank the same people highly next week?",
                 r"Does it predict how they do in the job?", "#7EC8F5"),
                (r"a satisfaction survey", r"One question, or ten?",
                 r"Does it mean the same in every group that answers it?", "#F2C14E"),
                (r"a clinical questionnaire", r"How big a change is more than error?",
                 r"Does a lower score mean the patient is better?", "#7BD88F"),
                (r"a product metric", r"Does it wobble from week to week?",
                 r"Is it what you care about, or what is easy to count?", "#F2A65A")):
            body = VGroup(
                label(title, font_size=30, color=color),
                label(r"reliability", font_size=20, color=GREY_B), wrapped_label(rel, 2.75, 24, WHITE),
                label(r"validity", font_size=20, color=GREY_B), wrapped_label(val, 2.75, 24, WHITE),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
            box = panel(3.2, 4.3, color=color)
            body.move_to(box)
            tiles.add(VGroup(box, body))
        tiles.arrange(RIGHT, buff=0.2).move_to([0, -0.45, 0])
        with self.voiceover(
            "None of this is confined to the psychology laboratory. Every score attached to a person, or to "
            "something people did, is a measurement, with a reliability and a validity argument. Or without "
            "them. <bookmark mark='a'/> A hiring test. Would it rank the same candidates highly if they sat it "
            "again next week? And does it predict how they'll do in the job, which is the only reason to use it? "
            "<bookmark mark='b'/> A satisfaction survey. You know now why one question is a poor instrument. And "
            "you can ask whether a four means the same thing in every group that answers. <bookmark mark='c'/> "
            "A clinical questionnaire. If a patient's score falls three points, is that more than the standard "
            "error of measurement? And does a lower score mean the patient is better, or better at the "
            "questionnaire? <bookmark mark='d'/> A product metric, like engagement. Does it wobble from week to "
            "week for no reason? And is it the thing you care about, or the thing that was easy to count? Each "
            "of those is a question from this part, in other clothes."
        ) as vo:
            self.play(FadeIn(head))
            for m, t in zip("abcd", tiles):
                vo.wait_until(m)
                self.play(FadeIn(t, shift=UP * 0.2))
        self.clear_scene()

    def five(self):
        ts = load("truescore")
        half = 1.96 * ts["sem"]
        with self.voiceover(
            "So here are five questions to carry away, for the next time someone hands you a score. "
            "<bookmark mark='a'/> One: what kind of scale is it? That tells you which sentences about it mean "
            "something. <bookmark mark='b'/> Two: how much of it is error? A single score is a range, not a "
            f"point. Our thirty-three was thirty-three, give or take {half:.0f}. <bookmark mark='c'/> Three: "
            "consistent across what? Questions, days, or judges. <bookmark mark='d'/> Four: what's the evidence "
            "that it measures what its name says? Other methods of measuring the same thing should agree with "
            "it, and measures of other things shouldn't. <bookmark mark='e'/> And five: is it a new name for an "
            "old thing? <bookmark mark='f'/> These are the working questions of test developers, survey "
            "researchers, clinicians, and the analysts who turn behaviour into numbers. They cost nothing to "
            "ask, and most scores in circulation have never been asked them."
        ) as vo:
            B.storyboard(self, vo, "bcdef", [
                B.Panel(B.pair(B.say_(r"1", "#5AC8FA"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"what kind of scale?"),
                B.Panel(B.named(B.pair(B.say_(rf"$33 \pm {half:.0f}$", "#FF7A7A"), h=2.9, w=5.0), r"our score", size=40), r"two: how much is error?"),
                B.Panel(B.pair(B.say_(r"3", "#4CD98A"), B.pic("calendar"), D.gavel(), h=2.2, w=3.0, buff=0.6), r"three: consistent across what?"),
                B.Panel(B.pair(B.say_(r"4", "#B79CFF"), B.pic("two_docs"), B.pic("target"), h=2.2, w=3.0, buff=0.6), r"four: does it measure what it says?"),
                B.Panel(B.pair(B.say_(r"5", "#FF9F43"), D.price_tag(), h=2.6, w=3.6, buff=0.7), r"five: a new name for an old thing?"),
                B.Panel(B.pair(B.say_(r"\$0", "#48D6C8"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"they cost nothing to ask"),
            ])
        self.clear_scene()
