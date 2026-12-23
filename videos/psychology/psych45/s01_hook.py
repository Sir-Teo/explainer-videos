from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych45.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.two_forms()
        self.rasch()
        self.question()
        self.part()

    def two_forms(self):
        d = load("classical")
        head = heading(r"Different questions, \ one scale?")
        A = axes([0.3, 2.7], [0, 10], x_length=4.4, y_length=3.2, xticks=None, yticks=[0, 5, 10],
                 yfmt=lambda v: f"{v:.0f}", ylabel=r"expected score out of 10", center=[-3.9, 0.3, 0], font_size=14)
        b = bars(A.ax, [1, 2], [d["exp_easy"], d["exp_hard"]], [GOOD, AUTH], width=0.6)
        names = VGroup(label(r"easy form", font_size=17, color=GOOD).next_to(A.ax.c2p(1, 0), DOWN, buff=0.15),
                       label(r"hard form", font_size=17, color=AUTH).next_to(A.ax.c2p(2, 0), DOWN, buff=0.15))
        vals = VGroup(*[label(f"{v:.1f}", font_size=20, color=c).next_to(bb, UP, buff=0.08)
                        for v, c, bb in zip((d["exp_easy"], d["exp_hard"]), (GOOD, AUTH), b)])
        rows = rows_of([
            (r"two pupils of exactly the same ability; \ one takes an easy form of a reading test, \ the other a hard "
             r"one, \ with no items in common", WHITE),
            (rf"expected scores: \ {d['exp_easy']:.1f} and {d['exp_hard']:.1f} out of 10", PERSON),
            (r"a score says how a person did on these items; \ it cannot say how they would do on others", AUTH),
            (r"the question for this part: \ can people who took different questions be put on one scale?", YOU),
        ], 6.0, 21, 0.42).move_to([3.4, -0.1, 0])
        tag = psyche_tag(r"\texttt{irt.prob}, \ two simulated forms")
        with self.voiceover(
            "Two pupils of exactly the same ability take a reading test. <bookmark mark='a'/> One gets an easy form, "
            "the other a hard one, with no items in common. <bookmark mark='b'/> Their expected scores are about eight "
            "out of ten, and about three. <bookmark mark='c'/> A score says how a person did on these items. It "
            "can't say how they'd do on others. <bookmark mark='d'/> So the question for this part: can people who "
            "took different questions be put on one scale?"
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(names))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]), FadeIn(b), FadeIn(vals))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def rasch(self):
        head = heading(r"One person, \ one item")
        steps = VGroup()
        for yr, txt, c in (
                (r"1950s", r"in Copenhagen, \ the mathematician Georg Rasch is asked to compare children's reading "
                           r"across tests that share no items", PERSON),
                (r"1960", r"his book models the single encounter of one person with one item: \ the odds of success "
                          r"depend only on ability minus difficulty", MODEL),
                (r"then", r"the person and the item separate: \ abilities compared without the items, \ items "
                          r"compared without the people", GOOD),
                (r"since", r"adaptive tests, \ a statistical definition of an unfair item, \ national surveys, \ and "
                           r"tracking what a learner knows", YOU)):
            steps.add(VGroup(word_chip(yr, color=c, font_size=18, width=1.6), wrapped_label(txt, 10.0, 21, WHITE))
                      .arrange(RIGHT, buff=0.4))
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.2, 0])
        tag = historical_tag(r"Rasch (1960)")
        with self.voiceover(
            "The answer came from Denmark. <bookmark mark='a'/> In the 1950s the mathematician Georg Rasch was asked to "
            "compare children's reading across tests that shared no items. <bookmark mark='b'/> In his 1960 book he "
            "modelled the single encounter of one person with one item. The odds of success depend only on ability "
            "minus difficulty. <bookmark mark='c'/> And then the person and the item separate. Abilities can be "
            "compared without the items, and items without the people. <bookmark mark='d'/> From that idea came "
            "adaptive tests, a statistical definition of an unfair item, national surveys of what students know, and "
            "ways to track what a learner knows."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for m, r in zip("abcd", steps):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks how to measure with questions that differ from person to person. "
            "<bookmark mark='a'/> What classical scores can't do, and the Rasch model that can. <bookmark mark='b'/> "
            "Discrimination, guessing, and how much an item tells you. <bookmark mark='c'/> Estimation, adaptive "
            "tests, and rating scales. <bookmark mark='d'/> And fair items, linked forms, national surveys, and "
            "learning."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("exam"), B.say_(r"$\neq$", "#5AC8FA"), B.pic("exam"), B.say_("?", "#5AC8FA"), h=1.9, w=2.4), r"different questions, one scale?"),
                B.Panel(B.pair(B.pic("bell"), B.pic("item_curves"), h=2.6, w=3.6, buff=0.7), r"from scores to curves"),
                B.Panel(B.pair(B.pic("dice"), B.pic("exam"), h=2.6, w=3.6, buff=0.7), r"discrimination, guessing, information"),
                B.Panel(B.pair(D.laptop(2.4), B.pic("steps"), h=2.6, w=3.6, buff=0.7), r"tests that adapt to you"),
                B.Panel(B.pair(D.scales(), B.pic("links"), B.pic("world"), h=2.2, w=3.0, buff=0.6), r"fair, linked, and nationwide"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 45", font_size=34, color=GREY_B), label(r"Item Response Theory", font_size=56))
        title_art("psych45", head, 0.25)
        with self.voiceover(
            "This is Part 45 of Psychology, Built: item response theory."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
