from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs15.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, load, mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.memory()
        self.realtime()
        self.futamura()
        self.warmup()
        self.open()

    def way_in(self):
        with self.voiceover(
            "Two kitchens do the same cooking. One washes up every ten minutes. The other has so many plates that "
            "nobody washes up until midnight. <bookmark mark='a'/> The second cook is faster, and needs a much "
            "bigger cupboard. <bookmark mark='b'/> How many plates buy how much time? <bookmark mark='c'/> And "
            "could you ever promise a guest that the cook will not be at the sink when they ask for something?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.tap(2.2), B.pic('clock', 2.1), B.say_(r'vs', '#FFFFFF', 80), B.pic('disc', 2.1), buff=0.5), r"wash often, or own more plates"),
                B.Panel(picture("shelf > clock"), r"more room, less washing"),
                B.Panel(picture("scales"), r"how much room for how much time?"),
                B.Panel(picture("seal + ?"), r"can you promise no delay?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ the limits of runtimes", r"What can a runtime not yet promise?", lit=(2005,), extra=((2005, r"Hertz and Berger: \ the price of collection"),), part=PART, said="Chapter fifteen. Frontier: the limits of runtimes.")

    def memory(self):
        d = load("cost")
        head = label(r"How much memory does collection need?", font_size=34).to_edge(UP, buff=0.3)
        rows = [r for r in d["rows"] if not r.get("oom") and r["collections"]]
        L = d["peak_live"]
        ax = Axes(x_range=[0, max(20, 1.1*max(2*r["semispace"]/L for r in rows)), 5],
                  y_range=[0, max(2.2, 1.15*max(r["per_word"] for r in rows)), .5], x_length=6.4, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).move_to(LEFT * 3.3 + DOWN * 0.3)
        pts_ = [ax.c2p(2 * r["semispace"] / L, r["per_word"]) for r in rows]
        line = VMobject(color=YES, stroke_width=3).set_points_as_corners(pts_)
        dots = VGroup(*[Dot(p, radius=0.06, color=YES) for p in pts_])
        xt = VGroup(*[label(f"{v}" + r"$\times$", font_size=15, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1)
                      for v in (5, 10, 15, 20)])
        yt = VGroup(*[label(str(v), font_size=15, color=GREY_B).next_to(ax.c2p(0,v), LEFT, buff=.12)
                      for v in (0,1,2)])
        xl = label('reserved memory / collection-sampled live peak', font_size=17, color=GREY_B).next_to(xt, DOWN,
                                                                                                 buff=0.12)
        yl = label(r"words copied per word allocated", font_size=17, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(
            ax, LEFT)
        side = VGroup(
            label(r"ours: \ the Job under Cheney's collector", font_size=20, color=YES),
            label('Hertz and Berger (2005): selected workloads, reachability oracle', font_size=20, color=GREY_A),
            label(r"with 5$\times$ the memory: \ as fast", font_size=20, color=GREY_A),
            label(r"with 3$\times$: \ 17\% slower", font_size=20, color=GREY_A),
            label(r"with 2$\times$: \ nearly 70\% slower", font_size=20, color=NO),
            label('state machine, root, object and movement assumptions before a bound',
                  font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(RIGHT, buff=0.4)
        if side.width > 5.8:
            side.scale_to_fit_width(5.8)
        with self.voiceover(
            (
            
            "More plates, less washing up. How much less? <bookmark mark='a'/> Here's our own curve. Along the "
            "bottom is how much memory we give the Job, compared with what it really needs. Up the side is how "
            "much has to be copied. <bookmark mark='b'/> In 2005 Matthew Hertz and Emery Berger tried this on "
            "Java programs. They compared with an ideal cleaner that frees each thing the moment it's out of "
            "reach. With five times the memory, the collector was just as fast. With three times, it was "
            "seventeen per cent slower. With twice, about seventy per cent. <bookmark mark='c'/> Today's "
            "collectors and programs are different, but the trade is still there."
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(Create(line), FadeIn(dots), FadeIn(side[0]), run_time=2)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(s) for s in side[1:5]], lag_ratio=0.4), run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(side[5]))
        self.wait(0.3)
        self.clear_scene()

    def realtime(self):
        def track(pauses, w=9.0, window=None):
            # time runs right: the program in green, the collector in red
            g = VGroup(Rectangle(width=w, height=0.8, stroke_width=0, fill_color=YES, fill_opacity=0.85))
            for a, b in pauses:
                g.add(Rectangle(width=w * (b - a), height=0.8, stroke_width=0, fill_color=NO, fill_opacity=1).move_to([w * ((a + b) / 2 - 0.5), 0, 0]))
            if window:
                a, b = window
                g.add(Rectangle(width=w * (b - a), height=1.4, stroke_width=7, stroke_color=HEAD).move_to([w * ((a + b) / 2 - 0.5), 0, 0]))
            return g
        with self.voiceover(
            (
            
            "Can you promise that the program will never be kept waiting? <bookmark mark='a'/> Short stops aren't "
            "enough. Ten short stops in a row are as bad as one long one. <bookmark mark='b'/> So ask a better "
            "question. Pick any stretch of time, a hundredth of a second, say. How much of it does the program "
            "get, at the very worst? <bookmark mark='c'/> A collector called Metronome plans its stops like a "
            "clock, and can promise you a figure, if you tell it how much memory the program will ask for. "
            "<bookmark mark='d'/> Guy Blelloch and Perry Cheng had already proved limits of this kind. <bookmark "
            "mark='e'/> What's open is how good those promises can be."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(track([(0.4, 0.55)]), r"a longest pause, measured, is not a promise", HEAD),
                B.Panel(track([(0.35 + 0.07 * k, 0.395 + 0.07 * k) for k in range(5)]), r"many short pauses add up to a long one", NO),
                B.Panel(track([(0.15, 0.2), (0.42, 0.47), (0.52, 0.57), (0.8, 0.85)], window=(0.38, 0.62)), r"ask of \emph{every} window: how much for the program?", HEAD),
                B.Panel(track([(0.05 + 0.1 * k, 0.08 + 0.1 * k) for k in range(10)]), r"Metronome schedules its pauses, and proves it", YES),
                B.Panel(B.row(B.pic("seal", 2.2), B.pic("clipboard", 2.2), buff=1.1), r"bounds exist already", GREY_A),
                B.Panel(B.row(B.pic("seal", 2.0), B.arrow(), B.pic("seal", 2.8), buff=0.9), r"so start from one, and improve it", HEAD),
            ])
        self.clear_scene()

    def futamura(self):
        self.ask(r"Specialize an interpreter to one fixed program. \\ What do you get?", [r"the same interpreter",
                 r"a compiled version of that program"], 1,
                 say="Take an interpreter, and specialize it to one fixed program. What comes out?",
                 reveal="A compiled version of that program: Futamura's first projection.")
        head = label(r"Compilers from interpreters", font_size=34).to_edge(UP, buff=0.3)
        def block(text,width,color):
            r=RoundedRectangle(width=width,height=.9,corner_radius=.1,color=color,fill_color=color,fill_opacity=.1)
            t=label(text,font_size=21,color=color)
            if t.width>width-.25:t.scale_to_fit_width(width-.25)
            return VGroup(r,t.move_to(r))
        inputs=block('interpreter + fixed program',3.5,DATA)
        specializer=block('specialize',2.0,HEAD)
        residual=block('residual program(input)',3.6,YES)
        row=VGroup(inputs,specializer,residual).arrange(RIGHT,buff=.9)
        arrows=VGroup(*[Arrow(x.get_right(),y.get_left(),buff=.08,color=GREY_B,tip_length=.13)
                         for x,y in zip(row,row[1:])])
        eqs=VGroup(VGroup(row,arrows),
                  MathTex(r"\mathit{spec}(\mathit{spec},\ \mathit{interp})=\text{a compiler}",font_size=28)
                 ).arrange(DOWN,buff=.35).next_to(head,DOWN,buff=.5)
        pts = VGroup(
            label('Futamura (1971): specialize an interpreter with respect to a fixed program', font_size=21, color=GREY_A),
            label(r"PyPy \ (Bolz et al., \ 2009): \ write an interpreter; \ a \textbf{meta-tracing} JIT traces the "
                  r"interpreter running your loop", font_size=21, color=YES),
            label(r"Truffle and Graal \ (W\"urthinger et al., \ 2017): \ partial evaluation of interpreters, \ for "
                  r"JavaScript, \ Ruby, \ Python, \ R", font_size=21, color=YES),
            label('specialization may remove dispatch; the ledger also includes other costs', font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.18).next_to(eqs, DOWN, buff=0.5)
        with self.voiceover(
            "Could you get a compiler for free? <bookmark mark='a'/> Take an interpreter, and a program it always "
            "runs. Work out now everything that depends only on the program. What's left is just the program, "
            "with the interpreter dissolved away. It's been compiled. Yoshihiko Futamura saw this in 1971. And do "
            "the trick on the trick itself, and out comes a compiler. <bookmark mark='b'/> PyPy does something "
            "similar: it watches the interpreter at work, and compiles the paths it takes most. <bookmark "
            "mark='c'/> Truffle and Graal follow Futamura's idea quite closely, with some hints from the author. "
            "<bookmark mark='d'/> It really works. But a slow way of doing the Job is still slow.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(eqs), FadeIn(pts[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(pts[1]))
            vo.wait_until('c')
            self.play(FadeIn(pts[2]))
            vo.wait_until('d')
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()

    def warmup(self):
        def curve(f, color):
            return VGroup(Line(ORIGIN, RIGHT * 5, stroke_width=4, color=GREY_B), Line(ORIGIN, UP * 2.6, stroke_width=4, color=GREY_B), FunctionGraph(f, x_range=[0.1, 4.8], stroke_width=8, color=color))
        with self.voiceover(
            (
            
            "One more warning about timing. <bookmark mark='a'/> The usual story is that a program starts slowly, "
            "warms up, and then runs at full speed. <bookmark mark='b'/> In 2017 Edd Barrett and his colleagues "
            "checked. They took seven virtual machines, and ran each program thousands of times. <bookmark "
            "mark='c'/> Quite often, the story was false. Some never settled down. Some got slower. Our own "
            "tables show the best of three, so they can't tell you that. <bookmark mark='d'/> What about being "
            "right? There, a lot has been proved already, for WebAssembly, and for a whole compiler with its "
            "collector, called CakeML. <bookmark mark='e'/> Doing it for a full-size engine, like the one in your "
            "browser, is work for the future."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.chip(2.2, YES), B.pic("thermometer", 2.4), buff=1.0), r"do JITs even warm up?", HEAD),
                B.Panel(curve(lambda x: 0.5 + 1.9 * 2.718281828 ** (-2.2 * x), YES), r"the story: slow, then compiled, then steady", GREY_A),
                B.Panel(B.row(*[D.chip(1.0, c) for c in (DATA, YES, LAM, CTRL, HEAD, NO, FUNC)], B.pic("repeat", 1.8), buff=0.3), r"2017: seven machines, thousands of runs", GREY_A),
                B.Panel(curve(lambda x: 0.6 + 0.33 * x + 0.18 * np.sin(6 * x), NO), r"some never settled, and some got slower (schematic)", NO),
                B.Panel(B.row(B.pic("shield_check", 2.4), pix.over(*[label(t, font_size=60, color=YES) for t in (r"WebAssembly", r"CakeML")], buff=0.4, align=LEFT), buff=0.9), r"correctness: parts are proved already", YES),
                B.Panel(B.row(B.pic("shield_check", 1.9), pix.math("+", GREY_A, 120), D.chip(2.0, YES), pix.math("+", GREY_A, 120), B.pic("threads", 2.0), buff=0.5), r"now join them to a real runtime", HEAD),
            ])
        self.clear_scene()

    def open(self):
        with self.voiceover(
            "So what's left to find out? <bookmark mark='a'/> Start from a promise about waiting that has been "
            "proved, and make it better, or show that it can't be. <bookmark mark='b'/> Get a compiler out of an "
            "interpreter, and be able to say beforehand how fast it will be. <bookmark mark='c'/> Predict what a "
            "JIT will do, when all we can manage today is to measure it afterwards. <bookmark mark='d'/> And "
            "prove a whole real engine correct, with its threads, its guesses and its cleaner. <bookmark "
            "mark='e'/> The starred problem takes the first of these. Choose one proved promise, understand it, "
            "and try to improve it.") as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"research directions", HEAD),
                B.Panel(B.row(B.pic("seal", 2.2), B.arrow(), pix.math(r"\text{tighter}", YES, 100), buff=0.8), r"improve one known collector bound", GREY_A),
                B.Panel(B.row(pix.box(r"interpreter", DATA, 58), B.arrow(), pix.box(r"compiler", YES, 58), buff=0.7), r"derive one from the other, with guarantees", GREY_A),
                B.Panel(B.row(D.chip(2.0, YES), B.pic("gauge_face", 2.2), pix.math("?", HEAD, 150), buff=0.8), r"predict a JIT's speed, not just measure it", GREY_A),
                B.Panel(B.row(B.pic("shield_check", 2.6), D.chip(2.2), buff=1.0), r"a whole production runtime, proved correct", GREY_A),
                B.Panel(B.row(B.pic("clipboard", 2.4), B.pic("seal", 2.2), buff=1.1), r"the research problem: the first of these", HEAD),
            ])
        self.clear_scene()
