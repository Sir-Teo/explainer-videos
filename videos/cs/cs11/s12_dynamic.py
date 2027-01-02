from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs11.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, bar_chart, code, load, region)


class Dynamic(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.compare()
        self.plt()
        self.interpose()

    def way_in(self):
        with self.voiceover(
            "Every flat in a building could own a drill. <bookmark mark='a'/> Or there could be one good drill in "
            "the cellar, for everybody. Mend it once, and it's mended for all. <bookmark mark='b'/> The price is "
            "that you have to go and find it each time. <bookmark mark='c'/> And if somebody swaps it for another "
            "one, everybody gets the other one, and may not notice."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.office_tower(2.8), B.many(lambda k: D.wrench(1.0), 6, 3), buff=0.9), r"a tool in every flat"),
                B.Panel(B.row(D.wrench(2.6), B.arrow(), D.office_tower(2.8), buff=0.8), r"or one for everybody"),
                B.Panel(picture("door > magnifier"), r"you have to go and find it"),
                B.Panel(picture("mask"), r"and somebody could swap it"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Dynamic linking", r"Why isn't every program a copy of the C library?", lit=(1987,), extra=((1987, r"SunOS 4: \ shared libraries"),), part=PART, said="Chapter eleven. Dynamic linking.")

    def compare(self):
        self.ask(r"Hello world, linked statically, \\ against linked dynamically. The static file is...",
                 [r"about the same size", r"much bigger"], 1,
                 say="Link hello world statically, or dynamically. Which file is bigger?",
                 reveal="The static one, by far: it carries its own copy of the C library.")
        d = load("dynamic")
        dy, st = d["dynamic"], d["static"]
        head = label(r"\texttt{hello.c}, \ linked two ways on this machine", font_size=32).to_edge(UP, buff=0.3)
        ch = bar_chart([st["bytes"] / 1024, dy["bytes"] / 1024], [r"static", r"dynamic"], [NO, YES], height=3.0,
                       bar_w=1.3, gap=1.2, fmt_=lambda v: f"{v:,.0f} KiB", font_size=20).to_edge(LEFT, buff=1.2).shift(
            DOWN * 0.3)
        side = VGroup(
            label(r"static: \ the C library's code copied into the file", font_size=21, color=NO),
            flush(rf"dynamic: \ a note saying \texttt{{{dy['needed'][0]}}} is needed, \\ and one import: "
                  rf"\texttt{{{dy['plt'][0].replace('_', chr(92) + '_')}}}", font_size=21, color=YES),
            flush(rf"batch launch: \ {st['start_ms']:.2f} ms static, \ {dy['start_ms']:.2f} ms dynamic \\ (process creation and execution included; "
                  r"not isolated linker time)", font_size=21, color=GREY_A),
            flush("read-only library pages can be shared; \\\\ updates require compatibility and process lifecycle handling", font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.2)
        ldd = code(d["ldd"], size=14, color=GREY_B).to_edge(DOWN, buff=0.25)
        with self.voiceover(f"We compiled the same hello program with static and dynamic glibc linking. <bookmark mark='a'/> The static executable is {st['bytes'] / 1024:.0f} kibibytes; the dynamic executable is {dy['bytes'] / 1024:.0f}. These are file sizes for this toolchain and build. <bookmark mark='b'/> The dynamic file records a dependency on libc and versioned imports, including puts. The library's code is stored separately. <bookmark mark='c'/> Our best batch-average launch measurements include process creation and execution, not just dynamic-linker work. Their difference is not an isolated measurement of relocation overhead. <bookmark mark='d'/> Read-only library pages can be shared among processes using the same library file. Replacing a compatible shared library can benefit subsequently started dynamic programs; static binaries, private copies, incompatible interfaces and already running processes need separate consideration. ldd reports the dependencies resolved in this environment.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(ch[0]), FadeIn(ch.names), GrowFromEdge(ch.bars[0], DOWN), FadeIn(ch.vals[0]), FadeIn(side[0]), run_time=0.6)
            vo.wait_until('a')
            self.play(GrowFromEdge(ch.bars[1], DOWN), FadeIn(ch.vals[1]))
            vo.wait_until('b')
            self.play(FadeIn(side[1]))
            vo.wait_until('c')
            self.play(FadeIn(side[2]))
            vo.wait_until('d')
            self.play(FadeIn(side[3]), FadeIn(ldd))
        self.wait(0.3)
        self.clear_scene()

    def plt(self):
        head = label(r"Position-independent code, \ the GOT and the PLT", font_size=32).to_edge(UP, buff=0.3)
        call = region(3.0, 0.7, r"\texttt{call puts@plt}", DATA, font_size=20).move_to(LEFT * 4.6 + UP * 1.2)
        plt = region(3.2, 0.7, r"PLT: \ \texttt{jmp *GOT[puts]}", CTRL, font_size=20).move_to(LEFT * 0.6 + UP * 1.2)
        got = region(3.0, 0.7, r"GOT: \ \texttt{puts} $\to$ ?", FUNC, font_size=20).move_to(RIGHT * 3.6 + UP * 1.2)
        lib = region(3.0, 0.7, r"libc: \ \texttt{puts}", YES, font_size=20).move_to(RIGHT * 3.6 + DOWN * 0.5)
        ld = region(3.2, 0.7, r"the dynamic linker", HEAD, font_size=20).move_to(LEFT * 0.6 + DOWN * 0.5)
        a1 = Arrow(call.get_right(), plt.get_left(), color=GREY_B, buff=0.1)
        a2 = Arrow(plt.get_right(), got.get_left(), color=GREY_B, buff=0.1)
        a3 = Arrow(got.get_bottom(), ld.get_right(), color=HEAD, buff=0.1)
        a4 = Arrow(ld.get_right() + DOWN * 0.15, lib.get_left() + DOWN * 0.15, color=YES, buff=0.1)
        got2 = region(3.0, 0.7, r"GOT: \ \texttt{puts} $\to$ libc", FUNC, font_size=20).move_to(got)
        a5 = CurvedArrow(got.get_bottom() + RIGHT * 0.5, lib.get_top() + RIGHT * 0.5, angle=-0.6, color=YES)
        pts = VGroup(
            label("position-independent code supports different load addresses", font_size=20, color=GREY_A),
            label("local references can be PC-relative; dynamic references can use the GOT", font_size=20, color=FUNC),
            label("traditional PLT/GOT path: lazy or eager binding; compiler and linker options matter", font_size=20, color=CTRL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "A shared library can land at a different address in every program. So how do you call it? <bookmark "
            "mark='a'/> You keep a small table of addresses, called the GOT. The code always knows where the "
            "table is, and the table knows where everything else is. <bookmark mark='b'/> A call to puts goes to "
            "a tiny stub, and the stub jumps to wherever the table says. <bookmark mark='c'/> The first time, the "
            "table doesn't know yet. So it sends you to the dynamic linker, which looks the name up and writes "
            "down the answer. <bookmark mark='d'/> After that, every call goes straight through. Many systems now "
            "look up all the names at the start instead. It's a little slower to begin, and safer."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(pts[0]))
            vo.wait_until("a")
            self.play(FadeIn(got), FadeIn(pts[1]))
            vo.wait_until("b")
            self.play(FadeIn(call), FadeIn(plt), GrowArrow(a1), GrowArrow(a2), FadeIn(pts[2]))
            vo.wait_until("c")
            self.play(FadeIn(ld), GrowArrow(a3), FadeIn(lib), GrowArrow(a4))
            vo.wait_until("d")
            self.play(Transform(got, got2), Create(a5), FadeOut(a3), FadeOut(a4))
        self.wait(0.3)
        self.clear_scene()

    def interpose(self):
        h = load("heap")
        head = label(r"Interposition: \ replacing a library function", font_size=32).to_edge(UP, buff=0.3)
        cmd = code(["LD_PRELOAD=./mtrace.so  perl -ne '...'  1342.txt"], size=18).next_to(head, DOWN, buff=0.4)
        boxes = VGroup(region(2.6, 0.7, r"perl: \ \texttt{malloc(24)}", DATA, font_size=19),
                       region(3.0, 0.7, r"mtrace.so: \ log it, \ then", YES, font_size=19),
                       region(2.6, 0.7, r"libc's \texttt{malloc}", GREY_B, font_size=19)).arrange(RIGHT, buff=0.8)
        boxes.next_to(cmd, DOWN, buff=0.7)
        arr = VGroup(Arrow(boxes[0].get_right(), boxes[1].get_left(), buff=0.08, color=GREY_B),
                     Arrow(boxes[1].get_right(), boxes[2].get_left(), buff=0.08, color=GREY_B))
        pts = VGroup(
            label(r"the dynamic linker searches preloaded libraries first: \ our \texttt{malloc} wins", font_size=21,
                  color=GREY_A),
            label(r'ours finds the real one with \texttt{dlsym(RTLD\_NEXT, "malloc")}', font_size=21, color=FUNC),
            label(rf"that is how chapter 6 recorded {h['records']:,} events \ without touching Perl", font_size=21,
                  color=HEAD),
            label(r"also used for: \ profilers, \ leak checkers, \ sandboxes \ --- \ and malware", font_size=21,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Dynamic linking has a remarkable side effect: you can replace a library function without touching the "
            "program. <bookmark mark='a'/> Set LD_PRELOAD to a library of your own, and the dynamic linker searches "
            "it before the C library. <bookmark mark='b'/> So when Perl calls malloc, it reaches our malloc, which "
            "writes a record of the request and then calls the real one, found by asking for the next definition of "
            "the same name. <bookmark mark='c'/> That is how chapter six recorded almost two hundred and seventy-seven "
            "thousand events from an unmodified Perl. <bookmark mark='d'/> Profilers and memory-leak checkers use "
            "the same trick, and so, sometimes, does malware."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cmd))
            vo.wait_until("a")
            self.play(FadeIn(boxes[0]), FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(GrowArrow(arr[0]), FadeIn(boxes[1]), GrowArrow(arr[1]), FadeIn(boxes[2]), FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()
