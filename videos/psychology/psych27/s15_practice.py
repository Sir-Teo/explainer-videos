from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych27.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.anaesthesia()
        self.diagnosis()
        self.machines()

    def card(self):
        card = chapter_card(14, r"In practice: \ anaesthesia, \ injury and machines", r"Where does a theory of "
                            r"consciousness change what people do?",
                            lit={2004: r"Myles et al.", 2009: r"Schnakers et al.", 2023: r"Butlin et al."},
                            part=PART, scale=("brain", "society"), marr=("what",))
        with self.voiceover("Chapter fourteen. In practice: anaesthesia, injury and machines."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def anaesthesia(self):
        tag = published_tag(r"Myles et al.\ (2004); \ Avidan et al.\ (2008); \ Pandit et al.\ (2014)")
        with self.voiceover(
            "General anaesthesia is the one setting where consciousness is switched off on purpose, millions of "
            "times a day. <bookmark mark='a'/> Occasionally it isn't fully off. <bookmark mark='b'/> Accidental "
            "awareness is rare, but a patient may be paralysed by the muscle relaxant and in pain, unable to signal. "
            "A large UK audit in 2014, counting what patients reported, found about one case in twenty thousand "
            "anaesthetics, and prospective interviews find more. <bookmark mark='c'/> Monitors that turn the EEG "
            "into a single number were meant to prevent it. In one large trial in 2004 they reduced awareness in "
            "high-risk patients; in another in 2008 they did no better than simply monitoring the anaesthetic gas. "
            "<bookmark mark='d'/> And with the isolated forearm technique, a cuff keeps one arm free of the muscle "
            "relaxant, and some patients who seemed unconscious will squeeze a hand when asked, the operating "
            "theatre's own version of covert awareness."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.iv_drip(2.4), D.bed(2.6), h=2.6, w=3.6, buff=0.7), r"consciousness, switched off on purpose"),
                B.Panel(B.pair(B.pic("eye"), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"awake, and unable to signal"),
                B.Panel(B.say_(r"$\frac{1}{20{,}000}$", "#4CD98A"), r"reported cases, UK audit, 2014"),
                B.Panel(B.then(B.pair(B.pic("wave")), B.pair(B.say_(r"40", "#B79CFF"), B.say_("?", "#B79CFF"))), r"a monitor's number: helped once, not twice"),
                B.Panel(B.then(B.pair(B.pic("hand")), B.pair(B.pic("hand"))), r"some squeeze a hand when asked"),
            ], tag=tag)
        self.clear_scene()

    def diagnosis(self):
        tag = published_tag(r"Schnakers et al.\ (2009); \ Giacino et al.\ (2018); \ Kondziella et al.\ (2020)")
        with self.voiceover(
            "After brain injury, the questions of this part decide treatment. <bookmark mark='a'/> In 2009 Caroline "
            "Schnakers and colleagues found that about four in ten patients diagnosed as vegetative were in fact "
            "minimally conscious when examined with a standardized scale. <bookmark mark='b'/> That scale, the Coma "
            "Recovery Scale, repeated over days, is the bedside standard. <bookmark mark='c'/> American guidelines in "
            "2018 and European guidelines in 2020 now recommend brain-based tests like those of chapter eleven for "
            "patients who can't follow commands. <bookmark mark='d'/> The stakes are pain relief, rehabilitation, "
            "prognosis, and decisions about life support."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("brain"), B.pic("clipboard"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"the diagnosis decides the treatment"),
                B.Panel(B.people(10, "#FF7A7A", 1.1, cols=5, lit=range(4)), r"four in ten were misjudged"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("repeat"), B.pic("calendar"), h=2.2, w=3.0, buff=0.6), r"the standard: a scale, repeated over days"),
                B.Panel(B.pair(D.scanner(2.6), B.pic("world"), h=2.6, w=3.6, buff=0.7), r"guidelines now add brain-based tests"),
                B.Panel(B.pair(B.pic("heart"), D.pill_bottle(2.0), D.scales(), h=2.2, w=3.0, buff=0.6), r"pain relief, rehabilitation, life support"),
            ], tag=tag)
        self.clear_scene()

    def machines(self):
        tag = published_tag(r"Butlin, \ Long et al.\ (2023)")
        with self.voiceover(
            "The newest practical question is about machines. <bookmark mark='a'/> In 2023 Patrick Butlin, Robert "
            "Long and colleagues proposed deriving indicator properties from the scientific theories, such as a "
            "global workspace, recurrent processing, metacognition and agency, and checking artificial systems for "
            "them. <bookmark mark='b'/> On the workspace and higher-order theories, the right architecture would be "
            "enough. <bookmark mark='c'/> On integrated information, no conventional computer is conscious, whatever "
            "it computes. <bookmark mark='d'/> So the answer depends on which theory is right, which is why the "
            "adversarial tests matter outside the laboratory. Part 60 returns to it."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("robot_head"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"could a machine be conscious?"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"check it against each theory's list"),
                B.Panel(B.pair(D.blueprint(), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"on some theories, the right design is enough"),
                B.Panel(B.pair(D.laptop(2.4), B.crossed(B.pic("brain")), h=2.6, w=3.6, buff=0.7), r"on another, no ordinary computer ever is"),
                B.Panel(B.pair(B.pic("two_paths"), B.pic("two_chairs"), h=2.6, w=3.6, buff=0.7), r"it depends on which theory is right"),
            ], tag=tag)
        self.clear_scene()
