from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych15.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.aids()
        self.implants()
        self.codecs()
        self.haptics()

    def card(self):
        card = chapter_card(14, r"In practice: \ hearing aids, \ codecs and haptics",
                            r"Where does the science of the senses earn its keep?", lit={1993: r"MPEG Layer III"},
                            part=PART, scale=("mind",), marr=("what",))
        with self.voiceover("Chapter fourteen. In practice: hearing aids, codecs and haptics."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def aids(self):
        with self.voiceover(
            "Start with the commonest sensory disability. <bookmark mark='a'/> Most hearing loss is the loss of outer "
            "hair cells, the cochlear amplifier of chapter two. <bookmark mark='b'/> Without it, quiet sounds vanish, "
            "but loud sounds are nearly as loud as ever, so loudness grows abnormally fast between the two. "
            "<bookmark mark='c'/> That's why simply turning everything up fails: by the time speech is audible, loud "
            "sounds hurt. <bookmark mark='d'/> Modern hearing aids compress instead, giving a lot of gain to quiet "
            "sounds and little to loud ones, separately in each band of frequencies: an electronic stand-in for the "
            "lost amplifier. <bookmark mark='e'/> What they can't restore is the sharp tuning. The ear's filters stay "
            "broad, and a voice in a noisy room stays hard to separate, which is the complaint hearing-aid users make "
            "most."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("ear"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"why not just turn it up?"),
                B.Panel(B.pair(B.crossed(B.pic("cochlea")), h=3.2, w=6.0), r"the amplifier is what's lost"),
                B.Panel(B.bars([(0, r"0", r"quiet", "#4CD98A"), (3, r"3", r"loud", "#B79CFF")], width=1.5, buff=1.6, size=48), r"quiet sounds vanish; loud ones stay (schematic)"),
                B.Panel(B.pair(B.pic("megaphone"), B.pic("explosion"), B.pic("ear"), h=2.2, w=3.0, buff=0.6), r"turn it all up, and loud sounds hurt"),
                B.Panel(B.pair(D.headset(2.0), B.pic("plateau"), h=2.6, w=3.6, buff=0.7), r"compress: lift the quiet, spare the loud"),
                B.Panel(B.pair(B.people(5, "#48D6C8"), B.pic("speech"), B.pic("ear"), B.say_("?", "#48D6C8"), h=1.9, w=2.4), r"what it can't restore: a voice in a crowd"),
            ])
        self.clear_scene()

    def implants(self):
        with self.voiceover(
            "When the hair cells are gone entirely, there's another way in. <bookmark mark='a'/> A cochlear implant "
            "threads a row of electrodes into the cochlea and stimulates the auditory nerve directly. "
            "<bookmark mark='b'/> Each of a dozen to two dozen contacts drives the nerve fibres at one place, carrying "
            "the sound's energy in one band of frequencies: Greenwood's place map, built in hardware. "
            "<bookmark mark='c'/> The American National Institutes of Health counted about seven hundred and forty "
            "thousand implants registered worldwide by 2019. <bookmark mark='d'/> Many users understand speech well, "
            "even on the phone. Music is harder: with so few channels, and little of the fine timing that chapter four "
            "showed pitch depends on, melodies are often hard to follow."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.crossed(B.pic("cochlea")), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"when the hair cells are gone"),
                B.Panel(B.pair(B.pic("cochlea"), B.pic("shock"), h=2.6, w=3.6, buff=0.7), r"electrodes, straight to the nerve"),
                B.Panel(B.pair(B.pic("cochlea"), B.pic("bars_cell"), h=2.6, w=3.6, buff=0.7), r"each contact is one band of sound"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"740{,}000", "#B79CFF")), r"by 2019", size=40), B.pic("world"), buff=0.9), r"implants registered worldwide"),
                B.Panel(B.row(B.named(B.pair(D.phone(2.2)), r"speech: well", size=40), B.named(B.pair(B.crossed(D.vinyl(1.2))), r"music: hard", size=40), buff=0.9), r"too few channels for a melody"),
            ])
        self.clear_scene()

    def codecs(self):
        with self.voiceover(
            "Psychoacoustics is also the reason your music fits on your phone. <bookmark mark='a'/> A compact disc "
            "sends about fourteen hundred kilobits of data a second. A good MP3 uses around a tenth of that. "
            "<bookmark mark='b'/> The encoder contains a model of hearing: the threshold in quiet, the formula from "
            "chapter one, and the masking of chapter three. <bookmark mark='c'/> In every few milliseconds of sound and "
            "every band of frequencies, it works out what a listener could not hear under the louder sounds nearby, and "
            "spends almost no bits on it. <bookmark mark='d'/> This is perceptual coding. It made the MP3 in the "
            "nineteen-nineties, and its descendants carry nearly all the music people stream and the calls they make."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.phone(2.4), D.headset(2.0), h=2.6, w=3.6, buff=0.7), r"why your music fits on your phone"),
                B.Panel(B.bars([(1400, r"1400", r"CD", "#FF7A7A"), (140, r"140", r"MP3", "#4CD98A")], width=1.5, buff=1.6, size=48), r"kilobits a second"),
                B.Panel(B.pair(B.pic("ear"), D.gear(), h=2.6, w=3.6, buff=0.7), r"inside it: a model of hearing"),
                B.Panel(B.pair(D.magnifier(), B.crossed(B.pic("wave")), h=2.6, w=3.6, buff=0.7), r"what you couldn't hear gets almost no bits"),
                B.Panel(B.pair(D.phone(2.2), B.pic("world"), h=2.6, w=3.6, buff=0.7), r"nearly all the music people stream"),
            ])
        self.clear_scene()

    def haptics(self):
        with self.voiceover(
            "Last, the skin. <bookmark mark='a'/> The vibration motor in your phone buzzes at around one hundred and "
            "fifty to two hundred and fifty hertz, close to where the Pacinian endings are most sensitive. "
            "<bookmark mark='b'/> Braille cells and touch displays are designed around the fingertip's resolution of a "
            "few millimetres. <bookmark mark='c'/> Pain clinics use the gate and the brain's control over it: "
            "electrical stimulation of the large fibres, graded movement, and psychological treatments aimed at the "
            "fear and expectation that hold the gate open. <bookmark mark='d'/> And virtual-reality systems add "
            "vibration and sound to keep the senses agreeing, because, as chapter twelve showed, disagreement makes "
            "people sick."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pic("hand"), r"last, the skin"),
                B.Panel(B.pair(D.phone(2.4), B.pic("wave"), h=2.6, w=3.6, buff=0.7), r"buzzing where the skin is keenest"),
                B.Panel(B.pair(B.pic("hand"), B.row(*[VGroup(*[Dot(radius=0.16, color="#5AC8FA") for _ in range(3)]).arrange(DOWN, buff=0.25) for _ in range(4)], buff=0.35), h=2.6, w=3.6, buff=0.7), r"Braille, sized to the fingertip"),
                B.Panel(B.pair(B.pic("door"), D.stethoscope(2.0), h=2.6, w=3.6, buff=0.7), r"clinics use the gate, and the mind over it"),
                B.Panel(B.pair(D.headset(2.0), B.pic("hand"), B.pic("speaker"), h=2.2, w=3.0, buff=0.6), r"keep the senses agreeing"),
            ])
        self.clear_scene()
