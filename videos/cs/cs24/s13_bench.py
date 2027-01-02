from __future__ import annotations

import random
import statistics

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono)


class Benchmarking(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.spread()
        self.traps()

    def way_in(self):
        with self.voiceover(
            "You step on the bathroom scales and don't like the number. So you step off, and on again, and it's a "
            "little lower. <bookmark mark='a'/> You'd love to believe the second one. <bookmark mark='b'/> Then "
            "you find your phone in your pocket. What was the scale measuring? <bookmark mark='c'/> Timing a "
            "program is just like that. It's easy to get a number, and much harder to know what it's a number of."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("gauge_face"), r"you don't like the number"),
                B.Panel(picture("gauge_face > gauge_face"), r"try again until you do?"),
                B.Panel(picture("phone"), r"what was it measuring?"),
                B.Panel(picture("laptop + clock"), r"timing a program is the same"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Benchmarking honestly", r"How do you know your measurement is real?", lit=(2009, 2013), extra=((2009, r"Mytkowicz et al."), (2013, r"Stabilizer")), part=PART, said="Chapter twelve. Benchmarking honestly.")

    def spread(self):
        b = load("bench")
        runs = b["runs"]
        head = label(r"The same program, \ thirty times", font_size=34).to_edge(UP, buff=0.3)
        samples=[r[0]*1000 for r in runs]+[statistics.median(r[1:])*1000 for r in runs]
        step=max(1,math.ceil((max(samples)-min(samples))/8))
        lo=math.floor(min(samples)/step)*step-step;hi=math.ceil(max(samples)/step)*step+step
        ax = NumberLine(x_range=[lo, hi, step], length=11.0, color=GREY_D, include_numbers=False).move_to(UP * 0.6)
        ticks = VGroup(*[mono(f"{v:.0f}", 15, GREY_B).next_to(ax.n2p(v), DOWN, buff=0.12) for v in range(lo,hi+1,step)])
        ml = label(r"milliseconds", font_size=18, color=GREY_A).next_to(ticks, DOWN, buff=0.1)
        rng = random.Random(2)
        first = VGroup(*[Dot(ax.n2p(r[0] * 1000) + UP * (0.9 + 0.5 * rng.random()), radius=0.05, color=NO)
                         for r in runs])
        warm = VGroup(*[Dot(ax.n2p(statistics.median(r[1:]) * 1000) + UP * (0.15 + 0.5 * rng.random()), radius=0.05,
                            color=YES) for r in runs])
        kl = VGroup(label(r"first observation", font_size=18, color=NO),
                    label(r"median of the later five", font_size=18, color=YES)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).next_to(ax, UP, buff=1.6).align_to(ax, LEFT)
        notes = VGroup(
            label('first versus later median: matched summaries; causes are not isolated', font_size=21, color=NO),
            label('all thirty processes retained; plot includes every current observation',
                  font_size=21, color=YES),
            label('predefine the sample plan; interleave variants; report sampling uncertainty',
                  font_size=21, color=WHITE),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "We ran one program thirty times, and timed it six times in each run. <bookmark mark='a'/> Red is the "
            "first time in each run. Green is the middle of the five that followed. We kept every one, including "
            "the ugly ones. <bookmark mark='b'/> The first may well differ from the rest, and there can be "
            "several reasons. The clock alone won't tell you which. <bookmark mark='c'/> To compare two programs "
            "fairly, decide beforehand how often you'll measure. Take turns between them, and report how much the "
            "numbers spread. And don't keep measuring until you like the answer. That's stepping on the scales "
            "again."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(ticks), FadeIn(ml))
            vo.wait_until("a")
            self.play(FadeIn(kl))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(dd) for dd in first], lag_ratio=0.03), FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(dd) for dd in warm], lag_ratio=0.03), FadeIn(notes[1]), FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def traps(self):
        self.ask(r"The same program, the same input. \\ Change the size of an environment variable. Can the time change?",
                 [r"no", r"yes"], 1,
                 say="Same program, same input. Change only the size of an environment variable. Can the running time change?",
                 reveal="Yes: it shifts the stack's alignment. Mytkowicz and colleagues found this measurement bias in 2009.")
        b = load("bench")
        pads = b["pads"]
        head = label(r"Two traps", font_size=34).to_edge(UP, buff=0.3)
        low=min(p['min']*1000 for p in pads);high=max(p['max']*1000 for p in pads)
        step=max(1,math.ceil((high-low)/5));ylo=math.floor(low/step)*step-step;yhi=math.ceil(high/step)*step+step
        ax = Axes(x_range=[0, 4096, 1024], y_range=[ylo, yhi, step], x_length=6.0, y_length=3.0,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=1.0).shift(UP * 0.4)
        xt = VGroup(*[mono(str(v), 14, GREY_B).next_to(ax.c2p(v, ylo), DOWN, buff=0.1) for v in range(0, 4097, 1024)])
        yt = VGroup(*[mono(str(v), 14, GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in range(ylo,yhi+1,step)])
        xl = label(r"bytes of environment variables", font_size=18, color=GREY_A).next_to(xt, DOWN, buff=0.1)
        yl = label(r"ms: \ median of 5 runs, \ and the range", font_size=18, color=GREY_A).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        pts = VGroup(*[Line(ax.c2p(p["pad"], p["min"] * 1000), ax.c2p(p["pad"], p["max"] * 1000), color=GREY_C,
                            stroke_width=1.5) for p in pads])
        med = VGroup(*[Dot(ax.c2p(p["pad"], p["median"] * 1000), radius=0.05, color=HEAD) for p in pads])
        code_ = VGroup(*[mono(t, 18, c) for t, c in (("s = 0;", WHITE), ("for (i = 1; i <= 1e8; i++)", WHITE),
                                                      ("    s += i * i % 7;", WHITE), ("// s never used", NO))]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06).to_edge(RIGHT, buff=0.9).shift(UP * 1.2)
        side = VGroup(
            label(rf"unused: \ {b['dead_s'] * 1e6:.0f} $\mu$s \ (the compiler deleted the loop)", font_size=20,
                  color=NO),
            label(rf"result kept: \ {b['live_s'] * 1000:.0f} ms", font_size=20, color=YES),
            label(r"benchmark libraries add a \texttt{DoNotOptimize} sink", font_size=19, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(code_, DOWN, buff=0.3).align_to(code_, LEFT)
        notes = VGroup(
            label('observed spread with shuffled PAD sizes; shared-host and ASLR effects remain', font_size=21, color=HEAD),
            label(r"Mytkowicz, \ Diwan, \ Hauswirth and Sweeney (2009): \ environment size and link order can flip "
                  r"a conclusion; \ Stabilizer (2013) randomizes layout", font_size=20, color=GREY_A),
            label(r"\textbf{dead code}: \ a benchmark whose result is unused may measure nothing at all", font_size=21,
                  color=NO),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Here are two traps. <bookmark mark='a'/> In the first, we changed nothing but the length of a "
            "setting that the program never reads. The dots still move around. Some of that is just a shared, "
            "busy machine, so this little test can't prove the cause. <bookmark mark='b'/> But in 2009, Mytkowicz "
            "and colleagues showed that such details, which only shift where things sit in memory, can flip a "
            "conclusion. <bookmark mark='c'/> In the second trap, the compiler notices that nobody uses the "
            "result, and deletes the loop. You time nothing at all. <bookmark mark='d'/> So use the result, and "
            "check that it's right. Now the clock is measuring the thing you meant."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(pts), FadeIn(med),
                      FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(code_), FadeIn(side[0]), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[1]), FadeIn(side[2]))
        self.wait(0.3)
        self.clear_scene()
