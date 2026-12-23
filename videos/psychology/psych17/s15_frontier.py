from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych17.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.solid()
        self.meta()
        self.open_()

    def card(self):
        card = chapter_card(14, r"Frontier: \ learning to learn", r"Does the brain contain a learner that learns "
                            r"how to learn?", lit={2018: r"Wang et al."}, part=PART, scale=("circuit", "mind"),
                            marr=("what", "how"))
        with self.voiceover("Chapter fourteen. The frontier: learning to learn."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def solid(self):
        with self.voiceover(
            "Here's where things stand. <bookmark mark='a'/> Solid: dopamine neurons carry reward prediction errors; "
            "an error at the time of reward teaches, causally; rats and people learn maps without reward; and place and "
            "grid cells exist. <bookmark mark='b'/> Argued: what dopamine ramps and movement signals mean; whether "
            "people are ever purely model-free; what the two-step task's weight really measures; and where the brain "
            "keeps its model of the world, and how it plans with it. One more question is at the frontier."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.pic("two_paths"), r"where things stand"),
                B.Panel(B.row(B.named(B.pair(B.pic("shield_check")), r"solid", size=40), B.pic("neuron"), B.pic("rat"), B.pic("map_dots"), buff=0.9), r"dopamine errors, maps, place cells"),
                B.Panel(B.row(B.named(B.pair(B.pic("two_chairs")), r"argued", size=40), B.pic("growth_line"), B.pic("repeat"), B.pic("brain"), buff=0.9), r"ramps, habits, and where the model lives"),
            ])
        self.clear_scene()

    def meta(self):
        tag = published_tag(archive.WANG_2018.cite)
        with self.voiceover(
            "The question is whether the brain contains a learner that learns how to learn. "
            "<bookmark mark='a'/> In 1949 Harry Harlow gave monkeys hundreds of small problems: two objects, one with "
            "a raisin under it. Each problem used new objects. The monkeys got faster and faster. "
            "<bookmark mark='b'/> By the end they solved a new problem in a single trial: if the first object paid, "
            "stay with it; if not, switch. They had learned a strategy, a learning set, not any particular answer. "
            "<bookmark mark='c'/> In 2018 Jane Wang, Matthew Botvinick and colleagues proposed how. Slow, "
            "dopamine-driven learning, of the kind this part describes, gradually tunes the dynamics of the "
            "prefrontal cortex. <bookmark mark='d'/> The tuned circuit then learns each new task quickly, in its "
            "pattern of activity, without needing to change its connections at all. <bookmark mark='e'/> A "
            "recurrent network trained this way behaves like Harlow's monkeys. Learning to learn is one theme of "
            "Part 58."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("brain"), B.pic("brain"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"a learner inside the learner?"),
                B.Panel(B.pair(B.say_(r"1949", "#FF7A7A"), B.pic("two_docs"), B.pic("growth_line"), h=2.2, w=3.0, buff=0.6), r"monkeys, hundreds of small problems"),
                B.Panel(B.row(B.pic("light_bulb"), B.named(B.pair(B.say_(r"1", "#4CD98A")), r"trial", size=40), buff=0.9), r"in the end, one try was enough"),
                B.Panel(B.then(B.pair(D.drop(1.6), B.pic("hourglass")), B.pair(B.pic("brain"))), r"slow dopamine tunes the front of the brain"),
                B.Panel(B.pair(B.pic("brain"), B.pic("wave"), B.crossed(B.pic("synapse")), h=2.2, w=3.0, buff=0.6), r"the tuned circuit learns with no new wiring"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("light_bulb"), h=2.6, w=3.6, buff=0.7), r"a network trained so does the same"),
            ], tag=tag)
        self.clear_scene()

    def open_(self):
        with self.voiceover(
            "And some questions nobody has answered. <bookmark mark='a'/> The TD story assumes the animal knows what "
            "state it's in. Often it doesn't, and building states, deciding which situations count as the same, may "
            "be the hardest part of learning. <bookmark mark='b'/> How does the brain represent time within a trial? "
            "The delay line was a stand-in. <bookmark mark='c'/> What decides when to plan and when to trust a "
            "habit? Proposals weigh the cost of thinking against what's at stake. <bookmark mark='d'/> And can any "
            "learning rule of this kind explain how people learn in a world of language, where one sentence can "
            "change what we expect? Part 16's frontier asked the same question from the other side."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"4", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"what nobody has answered"),
                B.Panel(B.pair(B.pic("map_dots"), B.say_("?", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"how do we know what state we're in?"),
                B.Panel(B.pair(B.pic("brain"), B.pic("clock"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"how does it keep time?"),
                B.Panel(B.pair(B.pic("maze"), B.say_(r"or", "#B79CFF"), B.pic("repeat"), B.say_("?", "#B79CFF"), h=1.9, w=2.4), r"when to plan, when to trust a habit?"),
                B.Panel(B.then(B.pair(B.pic("speech")), B.pair(B.pic("crystal"))), r"one sentence can change what we expect"),
            ])
        self.clear_scene()
