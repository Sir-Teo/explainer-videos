from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych43.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.licenses()
        self.open_questions()

    def card(self):
        card = chapter_card(15, r"Frontier: \ what a failure licenses", r"What does a failed replication show?",
                            lit={2016: r"Van Bavel et al.", 2020: r"Nosek \& Errington"}, part=PART,
                            scale=("person", "society"), marr=("what",))
        with self.voiceover("Chapter fifteen. Frontier: what a failure licenses."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def licenses(self):
        tag = published_tag(r"Nosek \& Errington (2020); \ Van Bavel et al.\ (2016)")
        with self.voiceover(
            "What does a failed replication license? <bookmark mark='a'/> In 2020 Brian Nosek and Timothy Errington "
            "defined a replication as a study whose outcome would count as evidence about a claim. What it shows "
            "depends on the theory that says the two studies are the same. <bookmark mark='b'/> Hidden moderators: a "
            "failure might mean the effect depends on a setting. But Many Labs 2 found little variation across "
            "settings for most effects, so the burden is on whoever names the moderator. <bookmark mark='c'/> "
            "Replication at scale: many small labs running one protocol, as here, give power that no single lab has. "
            "<bookmark mark='d'/> And a failed replication licenses less confidence in a claim, not the claim's "
            "opposite."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.crossed(B.pic("repeat")), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"what does a failure tell you?"),
                B.Panel(B.pair(B.pic("two_docs"), B.say_(r"$=$", "#FF7A7A"), B.pic("two_docs"), B.say_("?", "#FF7A7A"), h=1.9, w=2.4), r"``the same study'' depends on the theory"),
                B.Panel(B.pair(B.pic("lock"), B.pic("door"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"a hidden cause? then name it"),
                B.Panel(B.pair(D.flask(), D.flask(), D.flask(), B.say_(r"$=$", "#B79CFF"), B.pic("shield_check"), h=1.9, w=2.4), r"many small labs make one strong one"),
                B.Panel(B.pair(B.pic("decay"), B.say_(r"$\neq$", "#FF9F43"), B.crossed(B.pic("shield_check")), h=2.2, w=3.0, buff=0.6), r"less confidence, not the opposite claim"),
            ], tag=tag)
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "So, open questions. Which findings deserve the cost of a multi-lab replication, and who decides? "
            "<bookmark mark='b'/> When is a conceptual replication worth more than a direct one? <bookmark mark='c'/> "
            "Can theory say in advance which differences between two studies matter? <bookmark mark='d'/> Will "
            "registered reports change which questions get asked, or only how they're answered? <bookmark mark='e'/> "
            "And what would make a field's findings trustworthy without replicating each one?"
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.pair(B.pic("two_docs"), B.pic("repeat"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"open: direct, or conceptual?"),
                B.Panel(B.pair(B.pic("light_bulb"), B.pic("crystal"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"can theory say which differences matter?"),
                B.Panel(B.pair(B.pic("lock"), B.pic("quill"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"will it change which questions get asked?"),
                B.Panel(B.pair(B.pic("shield_check"), B.pic("world"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"trust, without replicating everything?"),
            ])
        self.clear_scene()
