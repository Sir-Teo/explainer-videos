from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych29.common import *  # noqa: F403
from explainer.chapter_art import title_art


def bear(scale: float = 1.0, color="#8B5A2B") -> VGroup:
    """A bear's head: face, ears, snout, eyes, nose."""
    head = Circle(radius=0.9, color=color, fill_color=color, fill_opacity=0.9, stroke_width=0)
    ears = VGroup(*[Circle(radius=0.32, color=color, fill_color=color, fill_opacity=0.9, stroke_width=0).move_to(
        [dx, 0.75, 0]) for dx in (-0.65, 0.65)])
    inner = VGroup(*[Circle(radius=0.15, color="#D2A679", fill_opacity=0.9, stroke_width=0).move_to([dx, 0.75, 0])
                     for dx in (-0.65, 0.65)])
    snout = Ellipse(width=0.8, height=0.55, color="#D2A679", fill_opacity=0.95, stroke_width=0).move_to([0, -0.35, 0])
    nose = Ellipse(width=0.26, height=0.16, color=BLACK, fill_opacity=1, stroke_width=0).move_to([0, -0.22, 0])
    eyes = VGroup(*[Dot([dx, 0.15, 0], radius=0.07, color=BLACK) for dx in (-0.32, 0.32)])
    return VGroup(ears, inner, head, snout, nose, eyes).scale(scale)


class Hook(VoiceoverScene):
    def construct(self):
        self.woods()
        self.order()
        self.question()
        self.part()

    def woods(self):
        b = bear(1.0).move_to([-3.6, 0.3, 0])
        heart = label(r"heart racing", font_size=22, color=BODY).move_to([-3.6, -1.6, 0])
        run = Arrow([-2.2, -1.6, 0], [-0.4, -1.6, 0], color=BODY, buff=0)
        rows = rows_of([
            (r"1884: \ William James asks what an emotion is", WHITE),
            (r"common sense: \ we see the bear, \ are afraid, \ and run", COG),
            (r"James: \ we see the bear, \ the body reacts, \ and the feeling \emph{is} our perception of the "
             r"body's reaction", BODY),
            (r"``we feel sorry because we cry, \ angry because we strike, \ afraid because we tremble''", FEAR),
        ], 5.8, 24, 0.38).move_to([3.3, 0.0, 0])
        tag = historical_tag(r"James (1884)")
        with self.voiceover(
            "You are walking in the woods, and a bear steps onto the path. <bookmark mark='a'/> In 1884 William "
            "James asked what happens next, and what an emotion is. <bookmark mark='b'/> Common sense says: you see "
            "the bear, you are afraid, and so you run. <bookmark mark='c'/> James said the order is wrong. You see "
            "the bear, your body reacts, the heart racing, the legs moving, and the feeling of fear is your "
            "perception of those bodily changes. <bookmark mark='d'/> In his words, we feel sorry because we cry, "
            "angry because we strike, afraid because we tremble, and not the other way round."
        ) as vo:
            self.play(FadeIn(b, scale=0.8), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), FadeIn(heart), GrowArrow(run))
            self.play(Indicate(heart, color=BODY))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def order(self):
        head = heading(r"Two orders of events")
        def chain(items, y):
            g = VGroup(*[word_chip(t, color=c, font_size=22) for t, c in items]).arrange(RIGHT, buff=0.9)
            arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.1, color=GREY_B, stroke_width=3)
                              for a, b in zip(g, g[1:])])
            return VGroup(g, arrows).move_to([0, y, 0])
        common = chain([(r"the bear", WHITE), (r"fear", FEAR), (r"the body reacts", BODY), (r"run", WHITE)], 1.4)
        james = chain([(r"the bear", WHITE), (r"the body reacts", BODY), (r"the felt fear", FEAR)], -0.6)
        cl = label(r"common sense", font_size=20, color=GREY_B).next_to(common, UP, buff=0.2)
        jl = label(r"James, \ and Lange in 1885", font_size=20, color=BODY).next_to(james, UP, buff=0.2)
        foot = wrapped_label(r"the argument about order has run ever since: \ body first, \ thought first, \ or "
                             r"a brain that builds both", 12.0, 24, COG).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            "Here are the two orders. <bookmark mark='a'/> In common sense, the bear causes fear, and fear causes "
            "the body's reaction. <bookmark mark='b'/> In James's account, and in the Danish physician Carl Lange's "
            "a year later, the bear causes the body's reaction, and the felt emotion comes last: it is the body, "
            "perceived. <bookmark mark='c'/> Psychology has argued about the order ever since. Does the body come "
            "first, or a thought about the situation, or does the brain build both at once?"
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(cl), FadeIn(common))
            vo.wait_until("b")
            self.play(FadeIn(jl), FadeIn(james))
            vo.wait_until("c")
            self.play(FadeIn(foot))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So: what is an emotion, and where does it come from? <bookmark mark='a'/> We'll start with the body "
            "and the label: James, his critic Walter Cannon, an injection of adrenaline, and a rickety bridge. "
            "<bookmark mark='b'/> Then faces: the claim of six universal emotions, and what happens when people "
            "aren't given a list to choose from. <bookmark mark='c'/> Then a map of feelings, recovered from data "
            "collected in 1962, and then from you. <bookmark mark='d'/> Then a pen held in the teeth, seventeen "
            "laboratories, and two hundred and eighty-six effect sizes. <bookmark mark='e'/> And then appraisal, "
            "fear in the brain, how badly we forecast our own feelings, what money does for happiness, and a magic "
            "number that was withdrawn."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("heart"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"what is an emotion?"),
                B.Panel(B.pair(B.pic("heart"), D.vial(2.0), B.pic("span"), h=2.2, w=3.0, buff=0.6), r"the body, the label, a rickety bridge"),
                B.Panel(B.pair(B.pic("mask"), B.pic("four_cards"), h=2.6, w=3.6, buff=0.7), r"six universal faces, or a list of six?"),
                B.Panel(B.pic("map_dots"), r"a map of feelings, from 1962 and from you"),
                B.Panel(B.row(B.pic("quill"), B.named(B.pair(B.say_(r"17", "#FF9F43")), r"laboratories", size=40), B.named(B.pair(B.say_(r"286", "#FF9F43")), r"effect sizes", size=40), buff=0.9), r"a pen held in the teeth"),
                B.Panel(B.pair(B.pic("brain"), B.pic("crystal"), D.coin_stack(5, 0.3), B.say_(r"2.9013", "#48D6C8"), h=1.9, w=2.4), r"fear, forecasts, money, a magic number"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 29", font_size=34, color=GREY_B), label(r"Emotion", font_size=56))
        title_art("psych29", head, 0.25)
        with self.voiceover(
            "This is Part 29 of Psychology, Built: emotion."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
