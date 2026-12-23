from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych28.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.spent()
        self.machines()
        self.open_()

    def card(self):
        card = chapter_card(15, r"Frontier: \ what is spent, \ and machines that want", r"What is open?",
                            lit={2013: r"Kurzban et al.", 2022: r"Agrawal et al."},
                            part=PART, scale=("mind", "brain"), marr=("what", "how"))
        with self.voiceover("Chapter fifteen. Frontier: what is spent, and machines that want."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def spent(self):
        tag = published_tag(r"Kurzban et al.\ (2013); \ Agrawal et al.\ (2022)")
        with self.voiceover(
            "If self-control isn't a resource, what is spent? <bookmark mark='a'/> The leading answer is "
            "opportunity cost: the feeling of effort, and of boredom, as the brain's estimate of the value of doing "
            "something else. <bookmark mark='b'/> In 2022 Mayank Agrawal, Marcelo Mattar, Jonathan Cohen and "
            "Nathaniel Daw built a model in which both fatigue and boredom follow from tracking that value as time "
            "passes. <bookmark mark='c'/> A related idea is that effort's price is learned. People adjust how hard "
            "they try to what trying has paid before, and may even come to find effort rewarding. "
            "<bookmark mark='d'/> What nobody can yet do is measure the cost of effort in the brain, in units a "
            "model can use, and from it predict who will persist."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.crossed(D.battery(1.8, charge=0.2)), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"if not a resource, what is spent?"),
                B.Panel(B.pair(B.pic("two_paths"), D.scales(), h=2.6, w=3.6, buff=0.7), r"the value of doing something else"),
                B.Panel(B.then(B.pair(B.pic("clock")), B.pair(B.pic("cloud_head"))), r"fatigue and boredom, from one running estimate"),
                B.Panel(B.pair(D.coin_stack(3, 0.3), B.pic("dumbbell"), B.pic("repeat"), h=2.2, w=3.0, buff=0.6), r"effort's price is learned from what it paid"),
                B.Panel(B.pair(B.pic("brain"), B.pic("ruler"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"nobody can yet measure its cost in the brain"),
            ], tag=tag)
        self.clear_scene()

    def machines(self):
        tag = published_tag(r"Schmidhuber (1991); \ Pathak et al.\ (2017)")
        with self.voiceover(
            "Motivation is also an engineering problem now. <bookmark mark='a'/> A reinforcement learner wants "
            "exactly its reward, and Olds and Milner's rat is the oldest picture of what goes wrong when the reward "
            "signal can be reached directly. <bookmark mark='b'/> In artificial agents it's called reward hacking: "
            "finding a way to score without doing the task. <bookmark mark='c'/> Curiosity has been built into "
            "machines, as rewards for prediction error or for learning progress, from Jürgen Schmidhuber's work in "
            "1991 to Deepak Pathak and colleagues' in 2017, and it makes agents explore. <bookmark mark='d'/> And "
            "some researchers give agents homeostatic rewards, for keeping internal variables in range: a body for "
            "the learner. <bookmark mark='e'/> The open question is shared by psychology and engineering: what "
            "should a system want, and how do you stop it wanting the measure instead? Part 60 returns to it."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("robot_head"), D.trophy(2.0), h=2.6, w=3.6, buff=0.7), r"motivation, engineered"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("lever"), h=2.6, w=3.6, buff=0.7), r"it wants exactly its reward"),
                B.Panel(B.pair(B.pic("robot_head"), D.trophy(), B.crossed(B.pic("target")), h=2.2, w=3.0, buff=0.6), r"reward hacking: scoring without the task"),
                B.Panel(B.pair(B.pic("robot_head"), D.magnifier(), B.pic("maze"), h=2.2, w=3.0, buff=0.6), r"curiosity, built in"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("thermometer"), D.battery(), h=2.2, w=3.0, buff=0.6), r"something to keep in balance"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("heart"), B.say_("?", "#48D6C8"), h=2.2, w=3.0, buff=0.6), r"what should a system want?"),
            ], tag=tag)
        self.clear_scene()

    def open_(self):
        with self.voiceover(
            "Four open problems. <bookmark mark='a'/> Is wanting one system or many? Does dopamine's incentive "
            "salience explain motivation for food, money, people and ideas alike? <bookmark mark='b'/> What in the "
            "brain sets a defended body weight, and why does it defend against loss more than gain? "
            "<bookmark mark='c'/> Can self-control be measured reliably in one person at all? The tasks that show "
            "strong effects across people are often poor at ranking individuals, the reliability paradox of Part "
            "59. <bookmark mark='d'/> And which motivational interventions survive large, registered tests, and for "
            "whom?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"4", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"four open problems"),
                B.Panel(B.pair(D.burger(1.8), D.coin_stack(4, 0.3), B.pic("light_bulb"), B.say_("?", "#FF7A7A"), h=1.9, w=2.4), r"is wanting one system, or many?"),
                B.Panel(B.pair(B.pic("weights"), B.pic("thermometer"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"what sets a defended weight?"),
                B.Panel(B.pair(B.pic("ruler"), D.person(2.4), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"can one person's self-control be measured?"),
                B.Panel(B.pair(B.pic("key"), B.pic("shield_check"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"which interventions survive, and for whom?"),
            ])
        self.clear_scene()
