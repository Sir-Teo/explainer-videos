from __future__ import annotations

from explainer import storyboard as B

from explainer.chapter_art import title_art
from explainer.industry import draw as D
from videos.psychology.psych32.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.two_men()
        self.third_fact()
        self.question()
        self.part()

    def two_men(self):
        """Spearman's one factor behind every mark; Binet's staircase of tasks, and the help it was for."""
        tag = historical_tag(r"Spearman (1904); \ Binet \& Simon (1905)")
        when = label(r"1904", font_size=60, color=WHITE).to_edge(UP, buff=0.4)
        men = VGroup(D.person(1.8, color=G), D.person(1.8, color=VERB)).arrange(RIGHT, buff=5.0).move_to(UP * 0.4)
        names_ = VGroup(label(r"Charles Spearman", font_size=36, color=G).next_to(men[0], DOWN, buff=0.2),
                        label(r"Alfred Binet", font_size=36, color=VERB).next_to(men[1], DOWN, buff=0.2))
        subjects = [r"Classics", r"French", r"English", r"Mathematics", r"tones"]
        nodes = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.12, width=2.35, height=0.8, stroke_color=VERB, stroke_width=2.5,
                                                 fill_color="#121722", fill_opacity=1), label(s, font_size=32, color=WHITE))
                         for s in subjects]).arrange(RIGHT, buff=0.25).move_to(DOWN * 0.75)
        ties = VGroup(*[ArcBetweenPoints(nodes[j].get_bottom(), nodes[i].get_bottom(), angle=-0.9, stroke_color=GREY_B, stroke_width=2.5,
                                         stroke_opacity=0.8) for i in range(5) for j in range(i + 1, 5)])
        g_ = VGroup(Circle(radius=0.75, stroke_width=0, fill_color=G, fill_opacity=1), label(r"$g$", font_size=66, color="#121722"))
        g_.move_to(UP * 2.2)
        rays = VGroup(*[Arrow(g_.get_center(), n.get_top(), buff=0.8, stroke_width=5, color=G, max_tip_length_to_length_ratio=0.12)
                        for n in nodes])
        steps = VGroup(*[Rectangle(width=1.35, height=0.5 * (k + 1), stroke_width=0, fill_color=VERB, fill_opacity=0.35 + 0.08 * k)
                         for k in range(7)]).arrange(RIGHT, buff=0.06, aligned_edge=DOWN).move_to(DOWN * 0.45 + RIGHT * 0.6)
        kids = VGroup(*[D.person(0.75, color=c).next_to(steps[k], UP, buff=0.04) for k, c in ((1, G), (4, GREY_A), (5, GREY_A))])
        helper = D.person(1.15, color=GOOD).next_to(steps[0], UP, buff=0.04)
        climb = Arrow(kids[0].get_top() + UP * 0.1, steps[4].get_top() + UP * 1.35, buff=0.1, color=GOOD, stroke_width=7)
        with self.voiceover(
            "In 1904 two men, working separately, put a number on the mind. <bookmark mark='a'/> In England, "
            "Charles Spearman collected schoolchildren's marks in Classics, French, English and Mathematics, and "
            "tested how finely they could tell two tones apart. Every ability correlated with every other. He "
            "proposed that one general factor ran through them all, and invented factor analysis to measure it. "
            "<bookmark mark='b'/> In Paris, the Ministry of Public Instruction asked Alfred Binet for a way to find "
            "the children who would need special help at school. With Theodore Simon he built a scale of tasks of "
            "rising difficulty, published in 1905. And in 1909 he protested against what he called the brutal "
            "pessimism of declaring a child's intelligence fixed."
        ) as vo, self.wide():
            self.play(FadeIn(when), FadeIn(men, shift=UP * 0.2), FadeIn(names_), FadeIn(tag))
            vo.wait_until("a")
            gap = vo.mark_time("b") - vo.elapsed()
            self.play(FadeOut(men), FadeOut(names_), FadeOut(when), LaggedStart(*[FadeIn(n, shift=UP * 0.2) for n in nodes], lag_ratio=0.3,
                                                                               run_time=3.2),
                      *self.phrase(label(r"marks at school, and an ear for tones", font_size=42, color=VERB)))
            self.wait(max(0.1, 0.42 * gap - 3.2))
            self.play(LaggedStart(*[Create(t) for t in ties], lag_ratio=0.1, run_time=2.0),
                      *self.phrase(label(r"every one goes with every other", font_size=42, color=GREY_A)))
            self.wait(max(0.1, 0.12 * gap))
            self.play(FadeOut(ties), GrowFromCenter(g_), LaggedStart(*[GrowArrow(r_) for r_ in rays], lag_ratio=0.12, run_time=1.8),
                      *self.phrase(label(r"one general factor", font_size=46, color=G)))
            vo.wait_until("b")
            gap = vo.duration - vo.elapsed()
            self.play(FadeOut(VGroup(nodes, g_, rays)), FadeIn(kids[0].copy().set_opacity(0)),
                      LaggedStart(*[GrowFromEdge(s, DOWN) for s in steps], lag_ratio=0.15, run_time=2.4),
                      *self.phrase(label(r"tasks of rising difficulty", font_size=46, color=VERB)))
            self.play(LaggedStart(*[FadeIn(k) for k in kids], lag_ratio=0.3))
            self.wait(max(0.1, 0.25 * gap))
            self.play(FadeIn(helper), *self.phrase(label(r"to find who needs help", font_size=46, color=GOOD)))
            self.wait(max(0.1, 0.22 * gap))
            self.play(GrowArrow(climb), *self.phrase(label(r"fixed for life? Binet protested", font_size=46, color=GOOD)))
        self.clear_scene()

    def third_fact(self):
        tag = historical_tag(r"\emph{Buck v. Bell} (1927)")
        with self.voiceover(
            "Three facts belong together in this part. <bookmark mark='a'/> The mathematics is beautiful: a whole "
            "matrix of correlations explained by a single column of numbers. <bookmark mark='b'/> The test predicts: "
            "school results, jobs and health, better than most measures psychology has. <bookmark mark='c'/> And "
            "within twenty years, in the United States, test scores were being used to justify sterilizing people. "
            "In 1927 the Supreme Court upheld it, eight votes to one. <bookmark mark='d'/> All three facts are true, "
            "and all three are in this part."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"3", "#5AC8FA"), B.pic("two_docs"), h=2.6, w=3.6, buff=0.7), r"three facts that belong together"),
                B.Panel(B.pair(VGroup(*[Square(0.5, stroke_width=0, fill_opacity=1, color="#5AC8FA") for _ in range(16)]).arrange_in_grid(4, 4, buff=0.06), B.say_(r"$=$", "#FF7A7A"), VGroup(*[Square(0.5, stroke_width=0, fill_opacity=1, color="#FF9F43") for _ in range(4)]).arrange(DOWN, buff=0.06), h=2.2, w=3.0, buff=0.6), r"one: the mathematics is beautiful"),
                B.Panel(B.then(B.pair(B.pic("clipboard"), h=1.7, w=2.2), B.pair(D.schoolhouse(), D.briefcase(), B.pic("heart"), h=1.7, w=2.2)), r"two: the test predicts"),
                B.Panel(B.then(B.pair(B.pic("clipboard")), B.row(D.gavel(), B.named(B.pair(B.say_(r"8", "#B79CFF")), r"votes to 1", size=40))), r"three: it was used to justify sterilization"),
                B.Panel(B.pair(D.scales(), B.pic("two_docs"), h=2.6, w=3.6, buff=0.7), r"all three are true"),
            ], tag=tag)
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks whether there is one thing that the word intelligence measures. "
            "<bookmark mark='a'/> We'll start with the positive manifold, in Spearman's own table and in a real test "
            "battery, recomputed. <bookmark mark='b'/> Then we'll derive factor analysis, ask whether there's one "
            "factor or many, and build three different worlds that produce the same correlations. "
            "<bookmark mark='c'/> Then the IQ scale itself, what it predicts, what it rests on, and how scores "
            "change. <bookmark mark='d'/> And then group differences, handled with care, the history of harm, and "
            "the other intelligences people have proposed."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("clipboard"), B.pic("brain"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"is there one thing it measures?"),
                B.Panel(B.pair(B.pic("links"), B.say_(r"$+$", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"scores that all rise together"),
                B.Panel(B.pair(B.say_(r"$g$", "#4CD98A"), B.say_(r"or", "#4CD98A"), B.pic("tiles"), B.say_("?", "#4CD98A"), h=1.9, w=2.4), r"one factor, or many, or neither?"),
                B.Panel(B.pair(B.pic("bell"), B.pic("crystal"), h=2.6, w=3.6, buff=0.7), r"the scale, and what it predicts"),
                B.Panel(B.pair(B.people(5, "#FF9F43"), D.gavel(), B.pic("light_bulb"), h=2.2, w=3.0, buff=0.6), r"groups, harm, and other intelligences"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 32", font_size=34, color=GREY_B), label(r"Intelligence", font_size=56))
        title_art("psych32", head, 0.25)
        with self.voiceover(
            "This is Part 32 of Psychology, Built: intelligence, and the first part of Act Eight, on how "
            "people differ."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
