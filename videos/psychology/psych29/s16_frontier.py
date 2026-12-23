from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych29.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.body()
        self.animals()
        self.machines()
        self.open_()

    def card(self):
        card = chapter_card(15, r"Frontier: \ the body, \ animals and machines", r"What is open?",
                            lit={2013: r"Seth", 2014: r"Anderson \& Adolphs", 2015: r"Gibson et al."},
                            part=PART, scale=("brain", "mind"), marr=("what", "how"))
        with self.voiceover("Chapter fifteen. Frontier: the body, animals and machines."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def body(self):
        tag = published_tag(r"Seth (2013); \ Barrett \& Simmons (2015); \ Zamariola et al.\ (2018)")
        with self.voiceover(
            "Three frontiers. The first joins this part's two halves. <bookmark mark='a'/> In 2013 Anil Seth, and in "
            "2015 Lisa Feldman Barrett and Kyle Simmons, proposed that the brain predicts the body's internal "
            "signals, the way Part 14's vision predicts the world. <bookmark mark='b'/> A feeling, on this view, is "
            "the brain's best guess at the causes of those signals: James's body and chapter two's attribution in a "
            "single model. <bookmark mark='c'/> Testing it needs a measure of how well people sense their own "
            "bodies. The standard one asks you to count your heartbeats without touching your pulse, and compares "
            "your count with the true one. <bookmark mark='d'/> In 2018 Zamariola and her colleagues "
            "showed that the scores track people's heart rate and their beliefs about it, not only "
            "perception, and the debate about the measure continues."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("brain"), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"a feeling as a best guess"),
                B.Panel(B.then(B.pair(B.pic("brain")), B.pair(B.pic("heart"))), r"the brain predicts the body, as it does the world"),
                B.Panel(B.then(B.pair(B.pic("heart"), B.say_("?", "#4CD98A")), B.named(B.pair(B.pic("brain")), r"best guess", size=40)), r"what caused these signals?"),
                B.Panel(B.pair(B.pic("heart"), B.pic("clock"), B.say_(r"$=$", "#B79CFF"), B.say_("?", "#B79CFF"), h=1.9, w=2.4), r"the test: count your heartbeats"),
                B.Panel(B.pair(B.crossed(B.pic("target")), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"scores track heart rate and beliefs too"),
            ], tag=tag)
        self.clear_scene()

    def animals(self):
        tag = published_tag(r"Panksepp \& Burgdorf (2003); \ Anderson \& Adolphs (2014); \ Gibson et al.\ (2015)")
        with self.voiceover(
            "The second: do animals have emotions? <bookmark mark='a'/> Jaak Panksepp argued for seven primary "
            "emotional systems, in circuits below the cortex shared by all mammals: seeking, rage, fear, lust, care, "
            "panic and grief, and play. <bookmark mark='b'/> In 2003 he and Jeffrey Burgdorf reported that young "
            "rats chirp ultrasonically, at about fifty kilohertz, when they are tickled, and seek out the "
            "tickling hand. <bookmark mark='c'/> LeDoux's reply, from chapter eight: those are survival circuits, "
            "and whether they come with feelings is a separate question. <bookmark mark='d'/> David Anderson and "
            "Ralph Adolphs proposed a way forward in 2014: study the measurable properties of an emotional state, "
            "such as persistence, scalability, valence and generalization, in any animal. "
            "<bookmark mark='e'/> In 2015 William Gibson, in Anderson's laboratory, passed a shadow repeatedly over "
            "fruit flies. They entered a graded, lasting state of defensive arousal. Whether the flies feel "
            "anything, the authors said, their experiments cannot tell."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("bear"), B.pic("pigeon"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"do animals have emotions?"),
                B.Panel(B.row(B.pic("brain"), B.named(B.pair(B.say_(r"7", "#FF7A7A")), r"systems", size=40), buff=0.9), r"seeking, rage, fear, lust, care, grief, play"),
                B.Panel(B.pair(B.pic("rat"), B.pic("hand"), B.pic("speaker"), B.say_(r"$50\,\mathrm{kHz}$", "#4CD98A"), h=1.9, w=2.6, buff=0.45), r"tickled rats chirp, and come back for more"),
                B.Panel(B.pair(B.pic("shield_check"), B.say_(r"$\neq$", "#B79CFF"), B.pic("heart"), h=2.2, w=3.0, buff=0.6), r"the reply: survival circuits, not feelings"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"measure the state: does it last, does it scale?"),
                B.Panel(B.then(B.pair(B.pic("hand")), B.pair(VGroup(*[Dot([0.5 * x, 0.35 * y, 0], radius=0.11, color="#48D6C8") for x, y in ((-2, 0), (-1, 1), (0, -1), (1, 1), (2, 0), (0.3, 0.4))]))), r"flies stay alarmed after a shadow"),
            ], tag=tag)
        self.clear_scene()

    def machines(self):
        tag = published_tag(r"Picard (1997)")
        with self.voiceover(
            "And the third: machines. <bookmark mark='a'/> In her 1997 book, Affective Computing, Rosalind Picard set "
            "out a field: machines that recognize, express and model emotion. <bookmark mark='b'/> Today's language "
            "models, trained on text written by people, describe emotions fluently, and can apply appraisal rules like "
            "the ones in chapter seven. <bookmark mark='c'/> So the questions of this part return in a new form: an "
            "emotion word without a body, a label with no arousal to explain. <bookmark mark='d'/> Whether such a "
            "system feels anything is Part 27's question, and its tests don't yet apply. <bookmark mark='e'/> What can "
            "be asked now is whether its descriptions of feelings are accurate, and whether it is used to manipulate "
            "ours. Part 60 returns to both."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("robot_head"), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"the third frontier: machines"),
                B.Panel(B.pair(D.book(1.8), B.pic("robot_head"), h=2.6, w=3.6, buff=0.7), r"Affective Computing, 1997"),
                B.Panel(B.then(B.pair(B.pic("two_docs")), B.pair(B.pic("speech"))), r"trained on our words, fluent about feeling"),
                B.Panel(B.pair(B.pic("speech"), B.say_(r"$\neq$", "#B79CFF"), B.pic("heart"), h=2.2, w=3.0, buff=0.6), r"an emotion word without a body"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("heart"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"does it feel? no test applies yet"),
                B.Panel(B.pair(D.magnifier(), B.pic("speech"), B.crossed(B.pic("lever")), h=2.2, w=3.0, buff=0.6), r"is it accurate? does it manipulate?"),
            ], tag=tag)
        self.clear_scene()

    def open_(self):
        with self.voiceover(
            "Four open problems. <bookmark mark='a'/> Are fear, anger and joy natural kinds with their own circuits, "
            "or categories the brain builds? And what result would settle it? <bookmark mark='b'/> How good are "
            "people at sensing their own bodies, and how would we measure it well? <bookmark mark='c'/> Does the "
            "appraisal come before the feeling, or are both built at once? <bookmark mark='d'/> And which "
            "regulation strategies help which people, in daily life rather than in the laboratory?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"4", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"four open problems"),
                B.Panel(B.pair(B.pic("brain"), B.pic("blocks_tower"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"found in the brain, or built by it?"),
                B.Panel(B.pair(B.pic("heart"), B.pic("ruler"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"how well do we sense our bodies?"),
                B.Panel(B.pair(B.pic("light_bulb"), B.pic("heart"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"does appraisal come first?"),
                B.Panel(B.pair(B.pic("key"), B.people(4, "#B79CFF", 1.5), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"which strategy helps whom?"),
            ])
        self.clear_scene()
