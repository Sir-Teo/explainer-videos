from __future__ import annotations

from explainer.chapter_art import title_art
from explainer import storyboard as B
from explainer.industry import draw as D

from videos.psychology.psych27.common import *  # noqa: F403


def mask_glyph(center, size: float = 1.6) -> VGroup:
    """A pattern mask: overlapping strokes that cover a digit's shape."""
    rng = np.random.default_rng(7)
    c = np.array(center, float)
    g = VGroup()
    for _ in range(26):
        a = c + np.array([rng.uniform(-0.5, 0.5) * size, rng.uniform(-0.6, 0.6) * size, 0])
        b = a + np.array([rng.uniform(-0.45, 0.45) * size, rng.uniform(-0.45, 0.45) * size, 0])
        g.add(Line(a, b, color=WHITE, stroke_width=7))
    return g


class Hook(VoiceoverScene):
    def construct(self):
        self.on_you()
        self.story()
        self.question()
        self.part()

    def flash(self, digit: str, frames: int):
        c = np.array([0, 0.35, 0])
        d = label(digit, font_size=150, color=WHITE).move_to(c)
        m = mask_glyph(c)
        self.add(d)
        self.wait(frames / config.frame_rate)
        self.remove(d)
        self.add(m)
        self.wait(0.6)
        self.remove(m)

    def on_you(self):
        stage = demo_stage(12.4, 5.4, center=[0, 0.35, 0])
        fix = Cross(scale_factor=0.08, stroke_color=YOU, stroke_width=3).move_to([0, 0.35, 0])
        ask = label(r"A digit, \ then a mask. \ Which digit was it? \ Guess if you must.", font_size=28,
                    color=YOU).to_edge(DOWN, buff=0.75)
        with self.voiceover(
            "Let's start on you. <bookmark mark='a'/> In a moment a digit will flash in the middle of the screen, "
            "for a single frame of this video, about a thirtieth of a second, and then a jumble of lines will cover "
            "it. Watch the cross. Then say which digit it was, and whether you saw it."
        ) as vo:
            self.play(FadeIn(stage), FadeIn(fix))
            vo.wait_until("a")
            self.play(FadeIn(ask))
        self.remove(fix)
        self.flash("7", 1)
        self.add(fix)
        self.wait(2.5)
        with self.voiceover(
            "Did you see it? Many people see nothing but the lines, and when pressed to guess, say seven more often "
            "than chance. <bookmark mark='a'/> Now the same digit, for ten frames."
        ) as vo:
            vo.wait_until("a")
        self.remove(fix)
        self.flash("7", 10)
        self.add(fix)
        note = rows_of([
            (r"the second time you saw a seven; \ the first time, \ perhaps nothing at all", WHITE),
            (r"the same digit, \ the same eyes: \ what changed is whether it reached awareness", SEEN),
        ], 11.6, 25, 0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "A seven, both times. <bookmark mark='a'/> The second time you saw it. The first time, perhaps nothing, "
            "though your guess may still have been right. <bookmark mark='b'/> Same digit, same eyes, same brain. "
            "What changed is whether it reached awareness, and that difference is what this part is about."
        ) as vo:
            self.play(FadeOut(ask))
            vo.wait_until("a")
            self.play(FadeIn(note[0]))
            vo.wait_until("b")
            self.play(FadeIn(note[1]))
        self.clear_scene()

    def story(self):
        tag = historical_tag(r"Weiskrantz, \ Warrington, \ Sanders \& Marshall (1974); \ Weiskrantz (1986)")
        with self.voiceover(
            "The question became an experiment because of one man. <bookmark mark='a'/> D.B. had surgery in 1973 "
            "to remove a malformation at the back of his brain, which took part of his right visual cortex. "
            "Afterwards he was blind in the left half of his field of view. Shown something there, he said he saw "
            "nothing. <bookmark mark='b'/> Lawrence Weiskrantz, Elizabeth Warrington and their colleagues asked him "
            "to guess anyway: where was the light, was the line vertical or horizontal? He guessed far above chance, "
            "and when they showed him his results, he was astonished. <bookmark mark='c'/> Weiskrantz called it "
            "blindsight, and in 1986 wrote a book about D.B.: information the brain uses, without the experience "
            "of seeing."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(D.person(), B.pic("eye_crossed")), r"one man made it an experiment"),
                B.Panel(B.pair(B.pic("brain"), B.pic("eye_crossed")), r"1973: blind on the left after surgery"),
                B.Panel(B.pair(B.pic("hand"), B.pic("target")), r"``just guess'': far above chance"),
                B.Panel(B.pair(B.pic("eye_crossed"), B.pic("brain")), r"blindsight: used, but not seen"),
            ], tag=tag)
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So what is the difference between information the brain uses and information you experience? "
            "<bookmark mark='a'/> We'll start with the method that made the question scientific: hold the stimulus "
            "fixed, vary awareness, and look for what changes. <bookmark mark='b'/> Then masking, the measurement "
            "problem it raises, and blindsight. <bookmark mark='c'/> Then binocular rivalry, and the global "
            "workspace's ignition, computed. <bookmark mark='d'/> Then integrated information, computed for small "
            "networks, and the day the theories agreed in advance on experiments that could embarrass them. "
            "<bookmark mark='e'/> And finally free will on a clock face, and what happens when consciousness is "
            "lost."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("brain"), B.say_(r"$\neq$", "#5AC8FA"), B.pic("eye"), h=2.2, w=3.0, buff=0.6), r"information used, or information experienced?"),
                B.Panel(B.row(B.named(B.pair(B.pic("lock")), r"same picture", size=40), B.named(B.pair(B.pic("eye")), r"seen", size=40), B.named(B.pair(B.crossed(B.pic("eye"))), r"unseen", size=40), buff=0.9), r"hold the stimulus, vary awareness"),
                B.Panel(B.pair(B.pic("mask"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"masking, measuring, and blindsight"),
                B.Panel(B.pair(B.pic("eye"), B.pic("explosion"), h=2.6, w=3.6, buff=0.7), r"rivalry, and ignition"),
                B.Panel(B.pair(B.pic("map_dots"), B.pic("two_chairs"), h=2.6, w=3.6, buff=0.7), r"integration, and rivals who agree on a test"),
                B.Panel(B.pair(B.pic("clock"), D.bed(2.6), h=2.6, w=3.6, buff=0.7), r"free will on a clock, and losing consciousness"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 27", font_size=34, color=GREY_B), label(r"Consciousness", font_size=56))
        title_art("psych27", head, 0.25)
        with self.voiceover(
            "This is Part 27 of Psychology, Built, the last part of Act Five, on thinking: consciousness."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
