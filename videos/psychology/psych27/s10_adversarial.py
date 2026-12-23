from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych27.common import *  # noqa: F403


class Adversarial(VoiceoverScene):
    def construct(self):
        self.card()
        self.design()
        self.results()

    def card(self):
        card = chapter_card(9, r"An adversarial collaboration", r"Can rival theories agree on how to lose?",
                            lit={2021: r"Melloni et al.", 2023: r"first results", 2025: r"Cogitate Consortium"},
                            part=PART, scale=("mind", "brain"), marr=("what",))
        with self.voiceover("Chapter nine. An adversarial collaboration."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def design(self):
        tag = published_tag(r"Melloni et al.\ (2021); \ Cogitate Consortium (2025)")
        with self.voiceover(
            "In 2019 the Templeton World Charity Foundation funded something unusual. <bookmark mark='a'/> The "
            "authors of the workspace and integrated information theories agreed, in advance and in writing, on a "
            "set of experiments and on which results would count against each theory. Lucia Melloni and colleagues "
            "published the plan in 2021. <bookmark mark='b'/> People watched faces, objects, letters and meaningless "
            "symbols, shown for half a second up to a second and a half, some relevant to their task and some not. "
            "<bookmark mark='c'/> Several laboratories recorded them with fMRI, with MEG, and with electrodes "
            "implanted in patients being treated for epilepsy. <bookmark mark='d'/> The workspace predicted ignition "
            "in prefrontal cortex when a stimulus appeared and again when it disappeared, with its content readable "
            "there. Integrated information predicted activity in the back of the brain sustained for as long as the "
            "stimulus was seen, and sustained synchrony within it."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("two_chairs"), D.coin_stack(4, 0.3), h=2.6, w=3.6, buff=0.7), r"2019: something unusual gets funded"),
                B.Panel(B.pair(B.pic("two_docs"), D.certificate(2.8, title="AGREED"), h=2.6, w=3.6, buff=0.7), r"agreed in writing: what would count against you"),
                B.Panel(B.pair(B.pic("eye"), D.person(2.4), B.pic("teacup"), B.bubble(r"A", "#4CD98A", 60), h=1.9, w=2.4), r"faces, objects, letters, symbols"),
                B.Panel(B.pair(D.scanner(2.4), D.headset(2.0), B.pic("brain"), h=2.2, w=3.0, buff=0.6), r"three ways of recording"),
                B.Panel(B.row(B.named(B.pair(B.pic("explosion")), r"on, and off", size=40), B.say_(r"or", "#FF9F43"), B.named(B.pair(B.pic("plateau")), r"all through", size=40), buff=0.9), r"bursts at the front, or a hold at the back?"),
            ], tag=tag)
        self.clear_scene()

    def results(self):
        tag = published_tag(r"Cogitate Consortium (2025)")
        with self.voiceover(
            "The first results were announced in 2023, and the full paper appeared in Nature in 2025. "
            "<bookmark mark='a'/> For the workspace, there was no burst of ignition in prefrontal cortex when the "
            "stimulus went off, and while some of its content, like its category, could be read out there, some, "
            "like its orientation, could not. <bookmark mark='b'/> For integrated information, content was sustained "
            "in the back of the brain, as predicted, but the sustained synchrony within it was not found. "
            "<bookmark mark='c'/> So neither theory won, and each lost something it had staked in advance. "
            "<bookmark mark='d'/> The lasting result may be the method itself: theories made to risk being wrong, on "
            "terms they set themselves. More such collaborations are under way."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.newspaper(), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"announced 2023, published 2025"),
                B.Panel(B.row(B.named(B.pair(B.pic("explosion")), r"on", size=40), B.named(B.pair(B.crossed(B.pic("explosion"))), r"off", size=40), buff=0.9), r"the workspace: no burst when it went off"),
                B.Panel(B.row(B.named(B.pair(B.pic("plateau")), r"held", size=40), B.named(B.pair(B.crossed(B.pic("wave"))), r"in step", size=40), buff=0.9), r"integration: held at the back, but not in step"),
                B.Panel(B.pair(B.crossed(D.trophy()), h=3.2, w=6.0), r"neither theory won"),
                B.Panel(B.then(B.pair(B.pic("two_chairs")), B.pair(D.flask())), r"the method is the lasting result"),
            ], tag=tag)
        self.clear_scene()
