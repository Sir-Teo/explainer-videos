from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych40.common import *  # noqa: F403


class Chemistry(VoiceoverScene):
    def construct(self):
        self.card()
        self.story()
        self.review()

    def card(self):
        card = chapter_card(9, r"The chemical story", r"Is depression a lack of serotonin?",
                            lit={1965: r"Schildkraut", 2022: r"Moncrieff et al."}, part=PART,
                            scale=("molecule", "person"), marr=("what",))
        with self.voiceover("Chapter nine. The chemical story."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def story(self):
        tag = historical_tag(r"Schildkraut (1965)")
        with self.voiceover(
            "The drugs came first, by accident. <bookmark mark='a'/> In the 1950s, reserpine, a blood-pressure drug "
            "that depletes monoamines, was reported to bring on low mood in some patients. <bookmark mark='b'/> And "
            "iproniazid, a tuberculosis drug that blocks the enzyme that breaks monoamines down, was reported to lift "
            "patients' spirits. <bookmark mark='c'/> From these came the monoamine hypothesis: depression is a "
            "shortage of noradrenaline or serotonin, and antidepressants correct it. <bookmark mark='d'/> It became "
            "the public story of depression as a chemical imbalance, repeated in advertising and in clinics."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.pill_bottle(2.2), B.pic("dice"), h=2.6, w=3.6, buff=0.7), r"the drugs came first, by accident"),
                B.Panel(B.then(B.pair(D.pill_bottle(2.2)), B.pair(B.pic("decay"))), r"a blood-pressure drug, and low mood"),
                B.Panel(B.then(B.pair(D.pill_bottle(2.2)), B.pair(B.pic("growth_line"))), r"a tuberculosis drug, and lifted spirits"),
                B.Panel(B.pair(B.pic("synapse"), B.say_(r"$=$", "#B79CFF"), D.scales(), B.say_("?", "#B79CFF"), h=1.9, w=2.4), r"so: a shortage, and drugs correct it"),
                B.Panel(B.pair(B.pic("megaphone"), B.pic("brain"), D.scales(), h=2.2, w=3.0, buff=0.6), r"the public story: a chemical imbalance"),
            ], tag=tag)
        self.clear_scene()

    def review(self):
        tag = published_tag(r"Moncrieff et al.\ (2022)")
        with self.voiceover(
            "Does the evidence support it? <bookmark mark='a'/> In 2022 Joanna Moncrieff and colleagues published an "
            "umbrella review of the research on serotonin and depression. <bookmark mark='b'/> They found no "
            "consistent evidence that depression is associated with, or caused by, lower serotonin activity. "
            "<bookmark mark='c'/> Critics replied that serotonin may still matter for some people, and that the "
            "drugs' benefit doesn't depend on the deficit story. <bookmark mark='d'/> The logical point stands either "
            "way. That a drug relieves a condition doesn't show the condition is a shortage of what the drug changes. "
            "Aspirin relieves headaches, and headaches aren't a shortage of aspirin. The Ledger marks the serotonin "
            "deficit account, as stated, as failed."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("two_docs"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"does the evidence support it?"),
                B.Panel(B.pair(B.say_(r"2022", "#FF7A7A"), D.umbrella(2.4), h=2.6, w=3.6, buff=0.7), r"a review of all the reviews"),
                B.Panel(B.pair(B.pic("synapse"), B.crossed(B.pic("links")), D.person(2.2), h=2.2, w=3.0, buff=0.6), r"no consistent link to low serotonin"),
                B.Panel(B.pic("two_chairs"), r"critics: for some, it may still matter"),
                B.Panel(B.pair(D.pill_bottle(2.2), B.say_(r"$\neq$", "#FF9F43"), B.crossed(D.drop(1.6)), h=2.2, w=3.0, buff=0.6), r"headaches aren't a shortage of aspirin"),
            ], tag=tag)
        self.clear_scene()
