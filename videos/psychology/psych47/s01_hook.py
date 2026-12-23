from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych47.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.clark()
        self.deeper()
        self.question()
        self.part()

    def clark(self):
        d = load("fpr")
        head = heading(r"Twenty words, \ one conclusion")
        A = axes([0.3, 3.7], [0, 0.6], x_length=4.6, y_length=3.2, xticks=None, yticks=[0, 0.05, 0.25, 0.5],
                 yfmt=lambda v: f"{100 * v:.0f}\\%", ylabel=r"false positives", center=[-3.6, 0.3, 0], font_size=13)
        b = bars(A.ax, [1, 2, 3], [d["F1"], d["F2"], d["minF"]], [AUTH, SYMP, GOOD], width=0.6)
        five = DashedLine(A.ax.c2p(0.3, 0.05), A.ax.c2p(3.7, 0.05), color=GREY_B, stroke_width=1.5)
        names = VGroup(*[wrapped_label(t, 1.4, 12, c).next_to(A.ax.c2p(i + 1, 0), DOWN, buff=0.1) for i, (t, c) in
                         enumerate(((r"by participants", AUTH), (r"by items", SYMP), (r"both random", GOOD)))])
        rows = rows_of([
            (r"1973: \ Herbert Clark notices that psycholinguists test whether an effect generalizes to new people, "
             r"\ but not to new words", WHITE),
            (rf"Psyche runs {d['reps']} priming studies with no effect at all: \ 30 people, \ 20 words, \ and words "
             rf"that differ", MODEL),
            (rf"analysed by participants only, \ {100 * d['F1']:.0f}\% come out significant; \ the promise was 5\%",
             AUTH),
            (r"treat words as a sample too, \ and the rate returns to 5\% or below: \ the fix took thirty years to "
             r"become routine", GOOD),
        ], 6.0, 19, 0.38).move_to([3.4, -0.1, 0])
        tag = psyche_tag(r"\texttt{within.false\_positive\_rates}")
        with self.voiceover(
            "In 1973 the psychologist Herbert Clark looked at a generation of studies of language. "
            "<bookmark mark='a'/> They tested whether an effect would generalize to new people. They never tested "
            "whether it would generalize to new words. <bookmark mark='b'/> Psyche runs two hundred priming studies "
            "in which nothing works at all: thirty people, twenty words, and words that differ from one another. "
            "<bookmark mark='c'/> Analysed by participants only, about half come out significant. The promise was "
            "five percent. <bookmark mark='d'/> Treat the words as a sample too, and the rate returns to five "
            "percent or below. The fix took thirty years to become routine."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(names), FadeIn(five))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), FadeIn(b[0]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]), FadeIn(b[1]), FadeIn(b[2]))
        self.clear_scene()

    def deeper(self):
        with self.voiceover(
            "Clark's point is about generalizing across stimuli. <bookmark mark='a'/> There's a deeper version, the "
            "hardest in the series. <bookmark mark='b'/> A relation that holds across people need not hold within "
            "any one of them. <bookmark mark='c'/> Most psychological theories are about the second: what happens "
            "inside a mind when something changes. <bookmark mark='d'/> And most studies measure the first: many "
            "people, each measured once. <bookmark mark='e'/> This part is about telling them apart."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("exam"), B.pic("world"), h=2.6, w=3.6, buff=0.7), r"does it hold for other stimuli?"),
                B.Panel(B.pic("light_bulb"), r"the deeper version"),
                B.Panel(B.pair(B.pic("crowd_dots"), B.say_(r"$\neq$", "#4CD98A"), D.person(2.4), h=2.2, w=3.0, buff=0.6), r"true across people, not within one"),
                B.Panel(B.pair(B.pic("brain"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"theories are about what changes in a mind"),
                B.Panel(B.row(B.people(5, "#FF9F43"), B.named(B.pair(B.pic("clock")), r"once each", size=40), buff=0.9), r"studies measure many people, once"),
                B.Panel(B.pic("two_paths"), r"this part tells them apart"),
            ])
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks when a finding about people is a finding about a person. <bookmark mark='a'/> "
            "Repeated measures and multilevel models. <bookmark mark='b'/> Participants and stimuli, both as samples. "
            "<bookmark mark='c'/> Within against between, and ergodicity. <bookmark mark='d'/> And lives in time: "
            "diaries, inertia, and tipping points."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.people(5, "#5AC8FA"), B.say_(r"$\to$", "#5AC8FA"), D.person(2.4), B.say_("?", "#5AC8FA"), h=1.9, w=2.4), r"when is it about a person?"),
                B.Panel(B.pair(B.pic("repeat"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"the same person, measured again and again"),
                B.Panel(B.pair(B.people(5, "#4CD98A"), B.pic("exam"), h=2.6, w=3.6, buff=0.7), r"people and stimuli, both sampled"),
                B.Panel(B.pair(B.pic("two_crowds"), B.say_(r"$\neq$", "#B79CFF"), B.pic("wave"), h=2.2, w=3.0, buff=0.6), r"between people, or within one"),
                B.Panel(B.pair(B.pic("calendar"), B.pic("decay"), h=2.6, w=3.6, buff=0.7), r"and lives, day by day"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 47", font_size=34, color=GREY_B), label(r"People over Time", font_size=56))
        title_art("psych47", head, 0.25)
        with self.voiceover(
            "This is Part 47 of Psychology, Built: people over time."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
