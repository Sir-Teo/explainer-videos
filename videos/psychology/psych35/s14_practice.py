from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych35.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.judging()
        self.research()
        self.machines()

    def card(self):
        card = chapter_card(13, r"In practice: \ judging people, \ asking people", r"Where do these errors cost money?",
                            lit={2000: r"Ng \& Russell"}, part=PART, scale=("person",), marr=("what",))
        with self.voiceover("Chapter thirteen. In practice: judging people, and asking people."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def judging(self):
        with self.voiceover(
            "Every finding in this part has a price at work. <bookmark mark='a'/> In interviews, impressions form in "
            "a tenth of a second and judges agree on them. Structured interviews, with the same questions scored the "
            "same way, predict job performance better than a conversation does. Part 53 measures how much better. "
            "<bookmark mark='b'/> In performance reviews, a bad quarter reads as a bad employee. That's the "
            "correspondence bias. Ask what the territory, the team and the year made easy or hard. "
            "<bookmark mark='c'/> In self-assessment, almost everyone is above average. Calibrate against outcomes, "
            "not confidence. <bookmark mark='d'/> And in post-mortems, people explain their own decisions with "
            "plausible theories. Keep records written at the time the decision was made."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.briefcase(), D.price_tag(), h=2.6, w=3.6, buff=0.7), r"all of this has a price at work"),
                B.Panel(B.pair(B.pic("speech"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"interviews: ask everyone the same questions"),
                B.Panel(B.pair(B.pic("cloud"), D.person(2.2), h=2.6, w=3.6, buff=0.7), r"a bad quarter isn't a bad employee"),
                B.Panel(B.pair(B.pic("gauge_face"), B.pic("target"), h=2.6, w=3.6, buff=0.7), r"check yourself against results, not confidence"),
                B.Panel(B.pair(B.pic("quill"), B.pic("calendar"), h=2.6, w=3.6, buff=0.7), r"write the reasons down on the day"),
            ])
        self.clear_scene()

    def research(self):
        with self.voiceover(
            "User research meets chapter four every day. <bookmark mark='a'/> Asking people whether they'd use "
            "something is LaPiere's letter. Asking why they chose something is the stockings. Asking is good for "
            "what people want, feel and understand. <bookmark mark='b'/> Watching what they click, where they "
            "hesitate and what they come back to is LaPiere's road trip. It's good for what people do, and in which "
            "situation. <bookmark mark='c'/> The field's oldest rule, watch what they do, not what they say, is "
            "LaPiere's lesson. And when you do ask, ask about the specific act, in the specific situation."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(B.pic("speech"), B.say_(r"vs", "#5AC8FA"), B.pic("hand"), h=2.2, w=3.0, buff=0.6), r"what users say, and what they do"),
                B.Panel(B.pair(B.pic("speech"), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"asking tells you what people want"),
                B.Panel(B.pair(B.pic("cursor"), B.pic("eye"), h=2.6, w=3.6, buff=0.7), r"watching tells you what they do"),
                B.Panel(B.pair(B.pic("speech"), B.pic("target"), h=2.6, w=3.6, buff=0.7), r"so if you ask, ask about one exact act"),
            ])
        self.clear_scene()

    def machines(self):
        tag = historical_tag(r"Ng \& Russell (2000)")
        with self.voiceover(
            "Machines read minds too. <bookmark mark='a'/> In 2000 Andrew Ng and Stuart Russell described inverse "
            "reinforcement learning: recover the reward an agent is pursuing from its behaviour. It's chapter ten's "
            "idea as an algorithm. <bookmark mark='b'/> Recommenders, assistants and robots that learn from "
            "demonstration all infer goals from actions. <bookmark mark='c'/> And they inherit the observer's "
            "problems. A click forced by the layout, read as a preference, is the correspondence bias in software. "
            "<bookmark mark='d'/> A system that assumes people are rational will misread them exactly where Parts "
            "24 and 26 showed they aren't."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("robot_head"), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"machines read minds too"),
                B.Panel(B.then(B.pair(B.pic("hand")), B.pair(B.pic("robot_head")), B.pair(B.pic("heart"))), r"2000: from behaviour, back to the goal"),
                B.Panel(B.pair(D.phone(2.2), B.pic("robot_head"), D.robot_arm(2.4), h=2.2, w=3.0, buff=0.6), r"recommenders, assistants, robots"),
                B.Panel(B.pair(B.pic("cursor"), B.say_(r"$\neq$", "#B79CFF"), B.pic("heart"), h=2.2, w=3.0, buff=0.6), r"a click isn't always a wish"),
                B.Panel(B.then(B.pair(B.pic("robot_head")), B.pair(B.crossed(D.person(2.4)))), r"assume we're rational, and it misreads us"),
            ], tag=tag)
        self.clear_scene()
