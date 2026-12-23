from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych15.common import *  # noqa: F403


class Balance(VoiceoverScene):
    def construct(self):
        self.card()
        self.vestibular()
        self.sickness()

    def card(self):
        card = chapter_card(12, r"Balance, \ and the senses together", r"What happens when the senses disagree?",
                            lit={1975: r"Reason \& Brand"}, part=PART, scale=("circuit", "mind"), marr=("what",))
        with self.voiceover("Chapter twelve. Balance, and the senses together."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def vestibular(self):
        head = heading(r"The vestibular sense")
        with self.voiceover(
            "There's a sense organ next to each cochlea that you've probably never thought about. "
            "<bookmark mark='a'/> Three semicircular canals, at right angles to each other, sense the head turning; "
            "two otolith organs sense tilt and acceleration. <bookmark mark='b'/> They use hair cells again, the same "
            "kind that hear, bent by moving fluid or by tiny crystals of calcium carbonate. <bookmark mark='c'/> Their "
            "fastest job is to keep your eyes still in space as your head moves, with a reflex that takes about ten "
            "milliseconds, among the quickest in the body. <bookmark mark='d'/> Try it. Shake your head gently while "
            "reading this line: the words stay readable. Now keep your head still and imagine the screen shaking at "
            "the same speed: the words would blur, because the reflex only knows about your head."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("cochlea"), B.pic("compass"), h=2.6, w=3.6, buff=0.7), r"the organ next door"),
                B.Panel(B.row(*[Circle(radius=0.7, stroke_width=14, color=k) for k in ("#5AC8FA", "#4CD98A", "#FF9F43")], buff=0.3), r"three canals for turning, two organs for tilt"),
                B.Panel(B.then(B.pair(B.pic("crystal"), B.pic("wave")), B.pair(B.pic("neuron"))), r"hair cells again, bent by crystals"),
                B.Panel(B.pair(B.pic("eye"), B.say_(r"$10\,\mathrm{ms}$", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"it holds your eyes still, fast"),
                B.Panel(B.pair(D.person(2.4), D.book(1.8), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"shake your head: the words stay put"),
            ])
        self.clear_scene()

    def sickness(self):
        with self.voiceover(
            "Balance is where conflicts between the senses are felt most. <bookmark mark='a'/> Reading in a moving "
            "car, your inner ear says you're moving and your eyes, fixed on the page, say you're still. "
            "<bookmark mark='b'/> In a virtual-reality game it's the reverse: the eyes say you're flying, the inner "
            "ear says you're sitting down. <bookmark mark='c'/> James Reason and Joseph Brand argued in 1975 that it's "
            "the mismatch, not motion as such, that makes people sick. <bookmark mark='d'/> Most of the time the "
            "senses agree, and the brain combines them by reliability, as in the ventriloquist, the rubber hand and the "
            "McGurk effect. Conflict that can't be resolved is felt as something wrong. <bookmark mark='e'/> Why it's "
            "felt as nausea is not known. One old suggestion is that, in our evolutionary past, senses that suddenly "
            "disagreed often meant poison, and vomiting was the safe response. It's a guess, and hard to test."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("eye"), B.say_(r"$\neq$", "#5AC8FA"), B.pic("compass"), h=2.2, w=3.0, buff=0.6), r"when the senses disagree"),
                B.Panel(B.row(B.named(B.pair(D.car(2.6)), r"moving", size=40), B.say_(r"$\neq$", "#FF7A7A"), B.named(B.pair(D.book(1.8)), r"still", size=40), buff=0.9), r"reading in a car"),
                B.Panel(B.row(B.named(B.pair(D.headset(2.0)), r"flying", size=40), B.say_(r"$\neq$", "#4CD98A"), B.named(B.pair(D.person(2.4)), r"sitting", size=40), buff=0.9), r"in virtual reality, the reverse"),
                B.Panel(B.pair(B.pic("two_docs"), B.pic("outage"), h=2.6, w=3.6, buff=0.7), r"the mismatch makes us sick, not the motion"),
                B.Panel(B.pair(D.scales(), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"most of the time they're combined"),
                B.Panel(B.pair(D.bottle(2.0), B.say_("?", "#48D6C8"), h=2.6, w=3.6, buff=0.7), r"why nausea? perhaps it once meant poison"),
            ])
        self.clear_scene()
