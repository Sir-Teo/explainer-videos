from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych16.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.solid()
        self.propositions()
        self.causes()
        self.rewrite()

    def card(self):
        card = chapter_card(15, r"Frontier: \ links, \ beliefs and hidden causes", r"Is human conditioning reasoning?",
                            lit={2009: r"Mitchell et al.", 2010: r"Gershman, \ Blei \& Niv"}, part=PART,
                            scale=("mind",), marr=("what", "how"))
        with self.voiceover("Chapter fifteen. The frontier: links, beliefs and hidden causes."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def solid(self):
        with self.voiceover(
            "Here's where things stand. <bookmark mark='a'/> Solid: acquisition, extinction, spontaneous recovery and "
            "renewal; learning that follows contingency and prediction error; the signatures of schedules, the "
            "matching law and taste aversion; and extinction as new learning tied to its context. "
            "<bookmark mark='b'/> Argued: how dependable blocking is; whether animals learn links or compute rates; "
            "whether conditioning in people is really reasoning; and whether a fear memory can be rewritten. The last "
            "three are the frontier."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.pic("two_paths"), r"where things stand"),
                B.Panel(B.row(B.named(B.pair(B.pic("shield_check")), r"solid", size=40), B.pic("repeat"), B.pic("explosion"), D.burger(1.6), buff=0.9), r"recovery, prediction error, schedules, taste"),
                B.Panel(B.row(B.named(B.pair(B.pic("two_chairs")), r"argued", size=40), B.pic("lock"), B.pic("links"), B.pic("brain"), buff=0.9), r"blocking, links or rates, reasoning, rewriting"),
            ])
        self.clear_scene()

    def propositions(self):
        tag = published_tag(archive.MITCHELL_2009.cite)
        with self.voiceover(
            "The first question is what conditioning is, in people. <bookmark mark='a'/> In 2009 Chris Mitchell, Jan "
            "De Houwer and Peter Lovibond argued that human associative learning isn't the stamping-in of links at "
            "all, but reasoning: people form beliefs, propositions, about what causes what. "
            "<bookmark mark='b'/> Their evidence: tell someone that a tone will be followed by a shock, and they fear "
            "the tone before a single pairing. <bookmark mark='c'/> Blocking in people depends on whether they believe "
            "that two causes add up, which you can change with instructions. <bookmark mark='d'/> And people who can't "
            "say what predicts what show little conditioning. <bookmark mark='e'/> Defenders of links reply that "
            "automatic learning plainly exists too, in animals and in fast human responses. The live question is "
            "which system does what."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.person(2.4), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"what is conditioning, in people?"),
                B.Panel(B.pair(B.crossed(B.pic("links")), B.pic("light_bulb"), h=2.6, w=3.6, buff=0.7), r"2009: not links, but beliefs"),
                B.Panel(B.then(B.pair(B.pic("speech")), B.pair(B.pic("explosion"))), r"told about the shock, they fear the tone at once"),
                B.Panel(B.then(B.pair(B.pic("speech")), B.pair(B.pic("lock"))), r"change the instructions, and blocking changes"),
                B.Panel(B.pair(B.crossed(B.pic("speech")), B.crossed(B.pic("brain")), h=2.6, w=3.6, buff=0.7), r"those who can't say it show little learning"),
                B.Panel(B.pair(B.pic("rat"), B.pic("clock"), B.say_("?", "#48D6C8"), h=2.2, w=3.0, buff=0.6), r"the reply: automatic learning exists too"),
            ], tag=tag)
        self.clear_scene()

    def causes(self):
        tag = published_tag(archive.GERSHMAN_2010.cite)
        with self.voiceover(
            "The second is a new account of why extinction doesn't erase. <bookmark mark='a'/> In 2010 Sam Gershman, "
            "David Blei and Yael Niv proposed that an animal is always inferring which hidden cause is producing what "
            "it experiences, like the latent states of Part 14's perceptual inference. <bookmark mark='b'/> When "
            "shocks stop abruptly, the likeliest explanation is that the world has changed, a new cause, so a new "
            "memory is started and the old one is left intact. <bookmark mark='c'/> Bring back the old context, and "
            "the old cause becomes likely again: renewal and recovery. <bookmark mark='d'/> The theory makes an "
            "unusual prediction. Make the change gradual, thinning the shocks out slowly rather than stopping them, "
            "and the animal should conclude it's the same world, slowly changing, and revise the old memory instead "
            "of filing a new one. <bookmark mark='e'/> In rats, gradual extinction did reduce the return of fear. "
            "Whether it helps patients is being tested."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.crossed(B.pic("snip")), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"why doesn't extinction erase?"),
                B.Panel(B.then(B.pair(B.pic("hollow_mask")), B.pair(B.pic("shock"), B.say_("?", "#FF7A7A"))), r"which hidden cause is behind this?"),
                B.Panel(B.then(B.pair(B.pic("outage")), B.pair(B.pic("two_docs"))), r"it stops abruptly: a new world, a new memory"),
                B.Panel(B.then(B.pair(D.house(1.6)), B.pair(B.pic("repeat"))), r"the old place brings the old one back"),
                B.Panel(B.then(B.pair(B.pic("decay")), B.pair(B.pic("quill"))), r"stop slowly: the same world, and a revised memory"),
                B.Panel(B.pair(B.pic("rat"), B.pic("shield_check"), D.person(2.4), B.say_("?", "#48D6C8"), h=1.9, w=2.4), r"it worked in rats; patients are being tested"),
            ], tag=tag)
        self.clear_scene()

    def rewrite(self):
        tag = published_tag(archive.SCHILLER_2010.cite)
        with self.voiceover(
            "The last question is the most hopeful. <bookmark mark='a'/> When a memory is retrieved, it may become "
            "briefly changeable before it's stored again, a process called reconsolidation. "
            "<bookmark mark='b'/> In 2010 Daniela Schiller and colleagues reminded people of a conditioned fear, then "
            "ran extinction within the next few hours, and reported that the fear didn't return, even a year later. "
            "<bookmark mark='c'/> Attempts to repeat it have been mixed: some laboratories find the effect, others "
            "don't, and nobody yet knows exactly when it works. <bookmark mark='d'/> If it holds up, extinction could "
            "rewrite a fear rather than compete with it. How memories are rewritten each time they're used is "
            "Part 21."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("heart"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"the most hopeful question"),
                B.Panel(B.then(B.pair(B.pic("lock")), B.pair(B.pic("quill"))), r"recalled, a memory may briefly open"),
                B.Panel(B.pair(B.pic("speech"), B.pic("clock"), B.crossed(B.pic("explosion")), h=2.2, w=3.0, buff=0.6), r"2010: remind, extinguish, and no fear returned"),
                B.Panel(B.pair(B.pic("two_paths"), D.flask(), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"some laboratories find it, others don't"),
                B.Panel(B.pair(B.pic("quill"), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"a fear rewritten, not outcompeted?"),
            ], tag=tag)
        self.clear_scene()
