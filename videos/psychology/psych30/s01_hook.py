from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych30.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.game()
        self.puzzle()
        self.question()
        self.part()

    def _cups(self):
        a = cup(A_COL).move_to([-2.0, -1.2, 0])
        b = cup(B_COL).move_to([2.0, -1.2, 0])
        la = label(r"A", font_size=30, color=A_COL).next_to(a, DOWN, buff=0.2)
        lb = label(r"B", font_size=30, color=B_COL).next_to(b, DOWN, buff=0.2)
        return VGroup(a, b, la, lb)

    def game(self):
        kid = baby(0.9).move_to([0, 2.2, 0])
        cups = self._cups()
        toy = Star(n=5, outer_radius=0.25, color=OBJ, fill_opacity=1).move_to([-2.0, -0.2, 0])
        tally = label(r"hidden at A: \ found at A", font_size=24, color=A_COL).to_edge(DOWN, buff=0.7)
        tag = historical_tag(r"Piaget (1937)")
        with self.voiceover(
            "A ten-month-old sits at a table with two cups in front of her. <bookmark mark='a'/> You show her a "
            "toy and hide it under the left cup, A. She reaches, lifts the cup, and finds it. "
            "<bookmark mark='b'/> You do it again, and again: hidden at A, found at A. "
            "<bookmark mark='c'/> Now, while she watches, you hide the toy under the right cup, B. She saw it go "
            "there. And she reaches for A."
        ) as vo:
            self.play(FadeIn(kid), FadeIn(cups), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(toy))
            self.play(toy.animate.move_to([-2.0, -1.0, 0]), run_time=0.8)
            vo.wait_until("b")
            self.play(FadeIn(tally))
            vo.wait_until("c")
            self.play(toy.animate.move_to([2.0, -1.0, 0]), run_time=1.0)
            arrow = Arrow(kid.get_bottom(), cups[0].get_top(), color=A_COL, buff=0.2, stroke_width=6)
            self.play(GrowArrow(arrow))
            self.play(Indicate(cups[0], color=A_COL))
        self.clear_scene()

    def puzzle(self):
        tag = historical_tag(r"Piaget (1937)")
        with self.voiceover(
            "This is the A-not-B error. <bookmark mark='a'/> Jean Piaget saw it in his own three children, and "
            "described it in 1937. <bookmark mark='b'/> Infants of about eight to twelve months search where they "
            "found the toy before, not where they saw it go. <bookmark mark='c'/> Piaget's reading was that for the "
            "infant the toy is not yet an object that exists on its own, but part of the action that found it. "
            "<bookmark mark='d'/> There's a deeper problem underneath. An infant can't tell you what she thinks. "
            "How could anyone find out what she knows?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("cradle"), D.carton(1.4, "#EF6F6C"), D.carton(1.4, "#7EC8F5"), h=2.2, w=3.0, buff=0.6), r"the A-not-B error"),
                B.Panel(B.pair(D.person(2.6), B.people(3, "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"Piaget saw it in his own three children"),
                B.Panel(B.then(B.pair(B.pic("cradle"), B.pic("hand"), h=1.7, w=2.2), B.pair(B.say_(r"$A$", "#4CD98A"), B.crossed(B.say_(r"$B$", "#4CD98A")), h=1.7, w=2.2)), r"they search where they found it before"),
                B.Panel(B.then(B.pair(B.pic("hand")), B.pair(D.sun(0.7))), r"the toy is part of the action"),
                B.Panel(B.pair(B.pic("cradle"), B.bubble(r"\dots", "#FF9F43", 60), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"she can't tell you what she thinks"),
            ], tag=tag)
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks what a baby knows, and how you can find out. <bookmark mark='a'/> We'll start with "
            "Piaget's theory, built from watching. <bookmark mark='b'/> Then the instrument that replaced it: how "
            "long a baby looks. <bookmark mark='c'/> Then that instrument tested in sixty-five laboratories at "
            "once, and recomputed here from the open data. <bookmark mark='d'/> Then objects, number and "
            "statistics in the first year, and the A-not-B error explained as dynamics. "
            "<bookmark mark='e'/> And then other minds, attachment, temperament, and how children learn from "
            "other people."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("cradle"), B.pic("brain"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"what does a baby know?"),
                B.Panel(B.pair(D.person(2.6), D.magnifier(), B.pic("cradle"), h=2.2, w=3.0, buff=0.6), r"a theory built from watching"),
                B.Panel(B.pair(B.pic("eye"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"then an instrument: how long she looks"),
                B.Panel(B.pair(B.say_(r"65", "#B79CFF"), D.flask(), B.pic("forest"), h=2.2, w=3.0, buff=0.6), r"tested in sixty-five laboratories"),
                B.Panel(B.pair(B.pic("urn_balls"), B.pic("dice"), B.say_(r"$1+1$", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"objects, number, statistics"),
                B.Panel(B.pair(B.pic("speech"), B.pic("heart"), B.pic("two_crowds"), h=2.2, w=3.0, buff=0.6), r"minds, attachment, learning from others"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 30", font_size=34, color=GREY_B), label(r"The Infant Mind", font_size=56))
        title_art("psych30", head, 0.25)
        with self.voiceover(
            "This is Part 30 of Psychology, Built: the infant mind, and the first part of Act Seven."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
