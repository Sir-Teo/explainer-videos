from __future__ import annotations

from explainer import storyboard as B
from explainer.industry import draw as D

from videos.psychology.psych30.common import *  # noqa: F403


class Statistician(VoiceoverScene):
    def construct(self):
        self.card()
        self.balls()
        self.debate()

    def card(self):
        card = chapter_card(7, r"Born knowing, \ or built?", r"Is the infant a statistician?",
                            lit={1990: r"Spelke", 2008: r"Xu \& Garcia", 2012: r"Xu \& Kushnir"},
                            part=PART, scale=("person",), marr=("what", "how"))
        with self.voiceover("Chapter seven. Born knowing, or built?"):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def balls(self):
        d = load("statistics")
        head = heading(r"Eight months, \ and a box of balls")
        rng = np.random.default_rng(3)
        box = Rectangle(width=3.2, height=2.4, color=GREY_B, stroke_width=3).move_to([-3.8, 1.0, 0])
        pts = rng.uniform([-5.2, 0.0], [-2.4, 2.0], size=(60, 2))
        balls = VGroup(*[Dot([x, y, 0], radius=0.09, color=(LOST if i < 6 else WHITE)) for i, (x, y) in
                         enumerate(pts)])
        def sample(nr, y):
            g = VGroup(*[Dot([0, 0, 0], radius=0.12, color=(LOST if j < nr else WHITE)) for j in range(5)])
            return g.arrange(RIGHT, buff=0.15).move_to([-3.8, y, 0])
        s1 = sample(4, -1.0)
        s2 = sample(1, -2.0)
        l1 = label(rf"$p = {d['mostly_red_p']:.4f}$", font_size=18, color=LOST).next_to(s1, RIGHT, buff=0.3)
        l2 = label(rf"$p = {d['mostly_white_p']:.2f}$", font_size=18, color=WHITE).next_to(s2, RIGHT, buff=0.3)
        rows = rows_of([
            (r"Fei Xu and Vashti Garcia, \ 2008: \ a box is shown to be mostly white balls; \ an experimenter, "
             r"\ eyes closed, \ draws five", WHITE),
            (r"8-month-olds looked longer when the sample was four red and one white than four white and one red",
             LOST),
            (rf"with nine in ten white \ (illustrative), \ the first sample is {d['ratio']:.0f} times less "
             rf"probable: \ {d['mostly_red_bits']:.1f} bits of surprise against {d['mostly_white_bits']:.1f}", MODEL),
            (r"infants seem to reason from a population to a sample, \ and back: \ intuitive statistics", GOOD),
        ], 5.6, 21, 0.32).move_to([3.4, -0.1, 0])
        tag = published_tag(r"Xu \& Garcia (2008)")
        with self.voiceover(
            "A third view says infants are neither born with the answers nor blank. They are learners with good "
            "statistical tools. <bookmark mark='a'/> In 2008 Fei Xu and Vashti Garcia showed eight-month-olds a box "
            "of mostly white balls. An experimenter, eyes closed, drew five. <bookmark mark='b'/> Infants looked "
            "longer when the sample was four red and one white than when it was four white and one red. "
            "<bookmark mark='c'/> With nine white balls in ten, which is an illustrative share, the first sample is "
            f"about {d['ratio']:.0f} times less probable than the second: {d['mostly_red_bits']:.1f} bits of surprise "
            f"against {d['mostly_white_bits']:.1f}. <bookmark mark='d'/> Infants seem to reason from a population to "
            "a sample, and, in other experiments in the same paper, from a sample back to the population: intuitive "
            "statistics."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), Create(box), FadeIn(balls))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(s1), FadeIn(s2), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(l1), FadeIn(l2), FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def debate(self):
        tag = published_tag(r"Spelke \& Kinzler (2007); \ Xu \& Kushnir (2012)")
        with self.voiceover(
            "So there are three views. <bookmark mark='a'/> Core knowledge: a few innate systems, for objects, "
            "number, agents and places, shown early, across cultures, and in other animals. "
            "<bookmark mark='b'/> Constructivism, Piaget's view and its modern forms: knowledge is built from action "
            "and experience, and looking studies read too much into a long look. <bookmark mark='c'/> And rational "
            "constructivism, from Fei Xu, Alison Gopnik and others: infants come with powerful learning mechanisms, "
            "Bayesian in spirit, and a few starting concepts, and they behave like small scientists. "
            "<bookmark mark='d'/> Each view predicts something the others don't, and that's where the tests are."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("two_chairs"), B.pic("cradle")), r"three views"),
                B.Panel(B.pair(B.pic("key"), B.pic("cradle")), r"born with a few systems"),
                B.Panel(B.pair(B.pic("hand"), B.pic("blocks_tower")), r"built by acting on the world"),
                B.Panel(B.pair(D.flask(), B.pic("cradle")), r"small scientists from the start"),
                B.Panel(B.pair(B.pic("two_paths"), D.magnifier()), r"each predicts something the others do not"),
            ], tag=tag)
        self.clear_scene()
