from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych28.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.incentives()
        self.weight()
        self.habits()

    def card(self):
        card = chapter_card(14, r"In practice: \ incentives, \ diets and habits", r"Where does the science of "
                            r"motivation change what people do?",
                            lit={2000: r"Gneezy \& Rustichini", 2010: r"Lally et al.", 2011: r"Hall et al."},
                            part=PART, scale=("person", "group"), marr=("what",))
        with self.voiceover("Chapter fourteen. In practice: incentives, diets and habits."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def incentives(self):
        tag = published_tag(r"Gneezy \& Rustichini (2000)")
        with self.voiceover(
            "Motivation is applied everywhere, often by people who've never read the research. "
            "<bookmark mark='a'/> In 2000 Uri Gneezy and Aldo Rustichini studied ten day-care centres in Israel. "
            "Six introduced a small fine for parents who picked their children up late. <bookmark mark='b'/> Late "
            "arrivals went up, not down, and stayed up after the fine was removed. A moral obligation to the staff "
            "had become a price, and a cheap one. <bookmark mark='c'/> Incentives that work tend to be large enough "
            "to matter, immediate, and attached to the behaviour itself. In smoking-cessation trials, money paid "
            "for verified quitting has raised quit rates. <bookmark mark='d'/> Gamification, points and badges and "
            "streaks, changes what people do while it lasts, and can teach them, as the markers did, that the "
            "activity is only worth doing for points. <bookmark mark='e'/> Incentive design at work returns in "
            "Part 53."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.coin_stack(4, 0.3), B.pic("megaphone"), h=2.6, w=3.6, buff=0.7), r"applied everywhere, often without the research"),
                B.Panel(B.then(B.pair(B.pic("clock"), B.pic("cradle")), B.pair(D.coin_stack(2, 0.3))), r"2000: a small fine for late pick-ups"),
                B.Panel(B.pair(B.pic("clock"), B.pic("clock"), B.pic("clock"), B.pic("growth_line"), h=1.9, w=2.4), r"late arrivals went up, and stayed up"),
                B.Panel(B.pair(D.coin_stack(6, 0.3), B.crossed(D.cigarette_pack()), h=2.6, w=3.6, buff=0.7), r"large, immediate, tied to the act: it can work"),
                B.Panel(B.pair(D.phone(2.2), D.trophy(1.8), h=2.6, w=3.6, buff=0.7), r"points and streaks work while they last"),
                B.Panel(B.pair(D.briefcase(), h=3.2, w=6.0), r"incentives at work: Part 53"),
            ], tag=tag)
        self.clear_scene()

    def weight(self):
        d = load("weight")
        tag = published_tag(r"Hall et al.\ (2011)")
        with self.voiceover(
            "Weight-loss programmes are motivation meeting control theory. <bookmark mark='a'/> The static rule "
            "overpromises, so planners now use dynamic models of the loop, like the one Kevin Hall and his "
            "colleagues published in 2011, which chapter two's model imitates. <bookmark mark='b'/> In the loop, a "
            "lasting change of intake moves weight to a new settling point, with a time constant near a year; "
            f"{d['settle_tau']:.0f} days in Psyche's version. <bookmark mark='c'/> Most diets lose weight for about "
            "six months, and the weight returns over the next few years. The defended set point is one reason. "
            "<bookmark mark='d'/> What lasts is what changes the loop for good: the food around a person, habits, "
            "and, for some, drugs that act on the hunger signals themselves, which is the newest chapter of this "
            "story."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("weights"), B.pic("repeat"), h=2.6, w=3.6, buff=0.7), r"weight loss as a control problem"),
                B.Panel(B.then(B.pair(B.crossed(B.pic("ruler"))), B.pair(B.pic("decay"))), r"plan with the loop, not a straight line"),
                B.Panel(B.row(B.pic("decay"), B.named(B.pair(B.say_(rf"{d['settle_tau']:.0f}", "#4CD98A")), r"days", size=40), buff=0.9), r"a lasting change settles in about a year"),
                B.Panel(B.pair(B.pic("u_curve"), B.pic("calendar"), h=2.6, w=3.6, buff=0.7), r"down for six months, then back"),
                B.Panel(B.pair(D.burger(1.8), B.pic("repeat"), D.insulin_pen(2.4), h=2.2, w=3.0, buff=0.6), r"what lasts changes the loop itself"),
            ], tag=tag)
        self.clear_scene()

    def habits(self):
        tag = published_tag(r"Lally, \ van Jaarsveld, \ Potts \& Wardle (2010)")
        with self.voiceover(
            "And the last application is a way to need motivation less. <bookmark mark='a'/> In 2010 Phillippa "
            "Lally and her colleagues asked volunteers to choose a new daily habit, such as a walk or a glass of "
            "water with lunch, and to rate each day how automatic it felt. <bookmark mark='b'/> Automaticity rose "
            "and levelled off, on average after a couple of months, with enormous variation between people and "
            "between habits. <bookmark mark='c'/> A habit is an action triggered by a cue rather than by its goal: "
            "Part 17's cached, model-free values, and the if-then plans of chapter six. <bookmark mark='d'/> Habit "
            "apps work best when they fix the cue and the moment. Streaks and rewards help, for as long as they last."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("repeat"), B.crossed(B.pic("dumbbell")), h=2.6, w=3.6, buff=0.7), r"a way to need motivation less"),
                B.Panel(B.pair(D.bottle(1.8), B.pic("calendar"), B.pic("clipboard"), h=2.2, w=3.0, buff=0.6), r"one new habit, rated every day"),
                B.Panel(B.row(B.pic("plateau"), B.named(B.pair(B.pic("calendar")), r"a couple of months", size=40), buff=0.9), r"it rose, and levelled off"),
                B.Panel(B.then(B.pair(B.pic("bell_ring")), B.pair(D.sneaker(2.2))), r"a cue, not a goal, sets it off"),
                B.Panel(B.pair(D.phone(2.2), B.pic("bell_ring"), B.pic("clock"), h=2.2, w=3.0, buff=0.6), r"fix the cue and the moment"),
            ], tag=tag)
        self.clear_scene()
