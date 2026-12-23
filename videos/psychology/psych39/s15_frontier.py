from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych39.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.equivalence()
        self.open_questions()

    def card(self):
        card = chapter_card(14, r"Frontier: \ networks, \ persons and biology", r"What would a valid "
                            r"classification look like?", lit={2016: r"Kruis \& Maris"}, part=PART,
                            scale=("brain", "person"), marr=("what", "how"))
        with self.voiceover("Chapter fourteen. Frontier: networks, persons and biology."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def equivalence(self):
        tag = published_tag(r"Kruis \& Maris (2016)")
        with self.voiceover(
            "At the frontier, three questions. <bookmark mark='a'/> In 2016 Joost Kruis and Gunter Maris showed that "
            "the network model of chapter eight, a latent-variable model and a common-cause model can give exactly "
            "the same distribution of symptoms. <bookmark mark='b'/> So fitting data can't by itself decide whether "
            "a disorder is a cause or a system. That takes interventions, and time. <bookmark mark='c'/> Second, "
            "idiographic networks: symptoms tracked several times a day in one person, to estimate that person's own "
            "network. Part 47 takes this up. <bookmark mark='d'/> Third, a biological classification would need "
            "markers that replicate, predict course or treatment, and beat the interview. None does yet."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"3", "#5AC8FA"), B.say_(r"?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"three questions still open"),
                B.Panel(B.pair(B.pic("graph"), B.say_(r"$=$", "#FF7A7A"), B.pic("latent"), h=2.2, w=3.0, buff=0.6), r"different models, the same symptoms"),
                B.Panel(B.pair(B.pic("lever"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"data alone can't choose: change something, and wait"),
                B.Panel(B.pair(D.phone(2.4), B.pic("graph"), h=2.6, w=3.6, buff=0.7), r"one person's own network, day by day"),
                B.Panel(B.pair(B.pic("helix"), D.flask(2.4), B.say_(r"?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"a marker that beats the interview? none yet"),
            ], tag=tag)
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "So, open questions. Are any common mental disorders natural kinds, or are all of them conventions on "
            "continua? <bookmark mark='b'/> What does the p factor stand for: a cause, a severity, or a statistical "
            "summary? <bookmark mark='c'/> Can a network estimated in one person predict that person's next episode? "
            "<bookmark mark='d'/> Why hasn't more treatment lowered prevalence? <bookmark mark='e'/> And who should "
            "decide where the threshold for a diagnosis lies, and on what evidence?"
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.pair(B.pic("tiles"), B.say_(r"or", "#5AC8FA"), B.pic("bell"), B.say_("?", "#5AC8FA"), h=1.9, w=2.4), r"open: natural kinds, or conventions?"),
                B.Panel(B.pair(B.say_(r"$p$", "#FF7A7A"), B.say_("?", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"what does the p factor stand for?"),
                B.Panel(B.then(B.pair(B.pic("links")), B.pair(B.pic("calendar"), B.say_("?", "#4CD98A"))), r"can a network foresee the next episode?"),
                B.Panel(B.pair(D.hospital(2.6), B.pic("straight"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"why hasn't treatment lowered the total?"),
                B.Panel(B.pair(B.pic("quill"), B.pic("two_paths"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"and who should draw the line?"),
            ])
        self.clear_scene()
