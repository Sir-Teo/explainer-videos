from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych15.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.solid()
        self.hidden()
        self.chronic()
        self.predict()

    def card(self):
        card = chapter_card(15, r"Frontier: \ hidden losses and learned pain", r"What can a hearing test not see?",
                            lit={2009: r"Kujawa \& Liberman"}, part=PART, scale=("circuit", "mind"), marr=("how",))
        with self.voiceover("Chapter fifteen. The frontier: hidden losses, and learned pain."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def solid(self):
        with self.voiceover(
            "Here's where things stand. <bookmark mark='a'/> Solid: the cochlea is a bank of tuned filters with an "
            "active amplifier; masking and critical bands are understood well enough to build every audio codec on; "
            "the ears' timing differences are read to about ten microseconds; and pain is gated in the spinal cord and "
            "controlled from the brain. <bookmark mark='b'/> Argued: exactly how pitch is computed; how mammals read "
            "the timing between the ears; how much of the rubber hand is expectation; and how many smells there are. "
            "Three more questions are at the frontier."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.pic("two_paths"), r"where things stand"),
                B.Panel(B.row(B.named(B.pair(B.pic("shield_check")), r"solid", size=40), B.pic("cochlea"), B.pic("mask"), B.pic("door"), buff=0.9), r"filters, masking, microseconds, the gate"),
                B.Panel(B.row(B.named(B.pair(B.pic("two_chairs")), r"argued", size=40), B.say_(r"$10^{12}$", "#4CD98A"), B.pic("owl"), B.pic("hand"), buff=0.9), r"pitch, direction, rubber hands, smells"),
            ])
        self.clear_scene()

    def hidden(self):
        tag = published_tag(archive.KUJAWA_LIBERMAN_2009.cite)
        with self.voiceover(
            "The first is a kind of hearing loss that a hearing test can't see. <bookmark mark='a'/> In 2009, Sharon "
            "Kujawa and Charles Liberman exposed mice to two hours of loud noise, the kind of level a concert can "
            "reach. <bookmark mark='b'/> Their hearing thresholds recovered completely within days: by the audiogram, "
            "nothing was wrong. <bookmark mark='c'/> But many of the synapses between the inner hair cells and the "
            "nerve fibres, up to about half in later studies, were gone for good. <bookmark mark='d'/> If the same "
            "happens in people, it could explain why many adults with normal audiograms struggle to follow speech in "
            "a noisy restaurant. <bookmark mark='e'/> In people the evidence is still mixed, partly because the "
            "synapses can't be counted in a living ear. It's a live question for anyone who goes to loud concerts."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("ear"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"a loss that no hearing test can see"),
                B.Panel(B.row(B.pic("rat"), B.pic("speaker"), B.named(B.pair(B.pic("clock")), r"two hours", size=40), buff=0.9), r"loud as a concert"),
                B.Panel(B.pair(B.pic("growth_line"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"within days, the test said normal"),
                B.Panel(B.pair(B.crossed(B.pic("synapse")), h=3.2, w=6.0), r"but up to half the synapses were gone"),
                B.Panel(B.pair(B.people(5, "#FF9F43"), B.pic("speech"), B.pic("ear"), B.say_("?", "#FF9F43"), h=1.9, w=2.4), r"hard to follow speech in a restaurant?"),
                B.Panel(B.pair(B.pic("lock"), B.pic("ear"), B.say_("?", "#48D6C8"), h=2.2, w=3.0, buff=0.6), r"in people, it can't yet be counted"),
            ], tag=tag)
        self.clear_scene()

    def chronic(self):
        with self.voiceover(
            "The second concerns pain that doesn't go away. <bookmark mark='a'/> Most pain fades as an injury heals. "
            "For some people it doesn't. <bookmark mark='b'/> Chronic pain is common, and it often outlasts any "
            "damage a doctor can find. <bookmark mark='c'/> One mechanism is sensitization: after injury, the spinal "
            "cord and brain can turn up their own gain, holding the gate open. <bookmark mark='d'/> A growing view, "
            "still argued over, treats chronic pain partly as something learned, in the brain's systems for "
            "prediction and value, the same systems that learn which places are dangerous. <bookmark mark='e'/> "
            "Learning and prediction errors are Parts 16 and 17. Treatments, and the evidence for them, are Part 57."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("shock"), B.pic("hourglass"), h=2.6, w=3.6, buff=0.7), r"pain that doesn't go away"),
                B.Panel(B.pair(B.pic("decay"), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"most pain fades; some doesn't"),
                B.Panel(B.pair(D.stethoscope(2.0), B.say_("?", "#4CD98A"), B.pic("shock"), h=2.2, w=3.0, buff=0.6), r"often no damage a doctor can find"),
                B.Panel(B.pair(B.pic("door"), B.pic("megaphone"), h=2.6, w=3.6, buff=0.7), r"the nervous system turns up its gain"),
                B.Panel(B.pair(B.pic("brain"), B.pic("dominoes"), h=2.6, w=3.6, buff=0.7), r"perhaps, partly, learned"),
                B.Panel(B.pair(B.pic("brain"), B.say_(r"$\neq$", "#48D6C8"), B.pic("world"), h=2.2, w=3.0, buff=0.6), r"prediction errors: Parts 16 and 17"),
            ])
        self.clear_scene()

    def predict(self):
        with self.voiceover(
            "The last is about expectation. <bookmark mark='a'/> Play a regular sequence of identical tones, then an "
            "odd one. <bookmark mark='b'/> Even when the listener is reading a book and ignoring the sounds, the brain's "
            "electrical response to the odd tone differs, about a hundred to two hundred milliseconds after it. Risto "
            "Näätänen and colleagues named it the mismatch negativity in 1978. <bookmark mark='c'/> One reading is that "
            "the auditory cortex is constantly predicting the next sound, and signals when the prediction fails. "
            "<bookmark mark='d'/> That's Part 14's priors, running forward in time. Whether the whole brain works this "
            "way is the question of Part 58."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("ear"), B.pic("crystal"), h=2.6, w=3.6, buff=0.7), r"the ear that predicts"),
                B.Panel(B.row(*[Circle(radius=0.42, stroke_width=0, fill_opacity=1, color=k) for k in ("#5AC8FA",) * 4 + ("#FF7A7A",)], buff=0.35), r"the same, the same, the same, and odd"),
                B.Panel(B.pair(D.book(1.8), B.pic("brain"), B.pic("wave"), h=2.2, w=3.0, buff=0.6), r"ignored, and the brain still answers"),
                B.Panel(B.then(B.pair(B.pic("crystal")), B.pair(B.crossed(B.pic("wave")))), r"a prediction, failing"),
                B.Panel(B.pair(B.pic("brain"), B.say_("?", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"does the whole brain work this way?"),
            ])
        self.clear_scene()
