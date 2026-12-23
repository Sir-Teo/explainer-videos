from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs15.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, load, mono,
                                   sawtooth, words)


class Hook(WatchScene):
    def construct(self):
        self.question()
        self.heap()
        self.preview()
        self.title(PART)

    def question(self):
        h = load("hook")
        head = label(r"The Job, \ run by a machine we build", font_size=34).to_edge(UP, buff=0.3)
        src = pix.code("let rec bump w table =", "  match table with", "    [] -> [(w, 1)]", "  | p :: rest ->",
                       "    if fst p = w", "    then (w, snd p + 1) :: rest", "    else p :: bump w rest", color=CODE, size=32)
        src.next_to(head, DOWN, buff=0.45).to_edge(LEFT, buff=0.6)
        notes = VGroup(
            flush(r"every \texttt{::} \\ a new cell", font_size=40, color=HEAD),
            flush(r"nothing \\ ever frees one", font_size=40, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.7).next_to(src, RIGHT, buff=0.9)
        stats = VGroup(*[
            VGroup(label(n, font_size=84, color=c), label(w, font_size=34, color=GREY_A)).arrange(DOWN, buff=0.35)
            for n, w, c in ((words(h["bytes"]), r"bytes of text", WHITE),
                            (words(h["allocated_words"]), r"words of memory asked for", COST),
                            (words(h["peak_live"]), r"the most found in use", YES))
        ]).arrange(RIGHT, buff=0.8, aligned_edge=UP)
        stats.scale(min(1, 13 / stats.width)).move_to([0, -0.2, 0])
        with self.voiceover(
            (
            f"This short program asks for about {round(h['words_per_byte'])} words of memory for every letter it "
            f"reads, and never gives one back. It's Part 14's version of the Job, written with functions, lists "
            f"and pairs. <bookmark mark='a'/> Each double colon in bump creates a list cell; each pair creates "
            f"another object. <bookmark mark='b'/> The source never frees them. <bookmark mark='c'/> Rebuilding "
            f"the list, over and over, leaves a trail of cells that nobody will look at again. <bookmark "
            f"mark='d'/> Whenever the collector looks, only a small part of them can still be reached. So who "
            f"cleans up, and how can they be sure that nothing is still in use? This part builds the runtime that "
            f"allocates these objects, follows their references, and takes the space back safely."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(src))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeOut(VGroup(src, notes)), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in stats[:2]], lag_ratio=0.6), run_time=1.6)
            vo.wait_until("d")
            self.play(FadeIn(stats[2]))
        self.wait(0.3)
        self.clear_scene()

    def heap(self):
        h = load("hook")
        head = label(r"The heap, \ filling and emptying", font_size=34).to_edge(UP, buff=0.3)
        ax, curve, drops = sawtooth(h["log"], h["semispace"], h["allocated_words"])
        VGroup(ax,curve,drops).shift(DOWN * 0.1)
        top = DashedLine(ax.c2p(0, h["semispace"]), ax.c2p(h["allocated_words"], h["semispace"]), color=NO,
                         stroke_width=1.5, dash_length=0.08)
        lab_top = label(rf"the heap: \ {words(h['semispace'])} words", font_size=19, color=NO).next_to(
            top, UP, buff=0.08).align_to(top, RIGHT)
        xl = label(r"words allocated so far", font_size=19, color=GREY_B).next_to(ax, DOWN, buff=0.25)
        yl = label(r"words in use", font_size=19, color=GREY_B).next_to(ax, LEFT, buff=0.2).rotate(PI / 2)
        cap = VGroup(
            label(rf"{h['gcs']} collections: \ each finds what is still reachable, \ and keeps only that",
                  font_size=22, color=YES),
            label('the source never explicitly frees; the runtime performs the collection', font_size=22,
                  color=HEAD),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "This is the Job's heap as it runs, on the virtual machine this part builds. <bookmark mark='a'/> "
            "Memory fills as the program allocates. <bookmark mark='b'/> When the heap is full, the garbage "
            "collector stops the program, finds every object it can still reach, and keeps only those. The heap "
            "drops back to the live data, and the program carries on, never knowing. <bookmark mark='c'/> Eight "
            "times on this text. How the collector finds what is live, how fast it can do it, and how it can do "
            "it while the program keeps running, is half of this part."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl), Create(top), FadeIn(lab_top))
            vo.wait_until("a")
            self.play(Create(curve), run_time=min(5, max(.05, vo.mark_time('b') - vo.elapsed() - .1)), rate_func=linear)
            vo.wait_until("b")
            self.play(LaggedStart(*[Flash(d, color=YES, flash_radius=0.18) for d in drops], lag_ratio=0.15),
                      FadeIn(drops))
            vo.wait_until("c")
            self.play(FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()

    def preview(self):
        def heap(black=(), grey=(), dead=()):
            # objects and pointers, coloured as a collector sees them
            at = {"a": (-2.4, 0.9), "b": (-0.8, 0.9), "c": (-0.8, -0.9), "d": (0.8, 0.9), "e": (0.8, -0.9), "f": (2.4, 0.9), "g": (2.4, -0.9)}
            g = VGroup(*[Line([*at[u], 0], [*at[v], 0], stroke_width=5, color=GREY_B) for u, v in ("ab", "ac", "bd", "fg")])
            for k, (x, y) in at.items():
                fill = "#0b0f14" if k in black else GREY_C if k in grey else "#7A2F3A" if k in dead else WHITE
                g.add(Circle(radius=0.38, stroke_width=5, color=YES if k in black else HEAD if k in grey else GREY_B, fill_color=fill, fill_opacity=1).move_to([x, y, 0]))
            return g
        with self.voiceover(
            "Here is where we are going. <bookmark mark='a'/> Closures: how a function remembers the place where "
            "it was made, long after that place is gone. <bookmark mark='b'/> Continuations: the call stack, "
            "turned into a value you can hold. <bookmark mark='c'/> A bytecode virtual machine for the lambda "
            "core, written in the Pebble language and running on Pebble itself. <bookmark mark='d'/> Four garbage "
            "collectors, and the three-colour invariant that lets a collector run while the program is still "
            "changing the heap. <bookmark mark='e'/> And just-in-time compilers, which make dynamic languages fast, "
            "measured on real runtimes on this machine."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("code_page", 2.4), B.arrow(), D.gear(1.1), buff=0.9), r"what runs under your program", HEAD),
                B.Panel(B.row(pix.math(r"\lambda x.\, x + n", LAM, 130), VGroup(b := pix.box("", HEAD, 40, w=2.6, h=1.5), MathTex("n = 5", font_size=70, color=HEAD).move_to(b)), buff=0.8), r"closures: a function with a memory", LAM),
                B.Panel(B.row(pix.over(*[pix.box("", CTRL, 30, w=2.6, h=0.55) for _ in range(4)], buff=0.08), B.arrow(), pix.math("k", CTRL, 200), buff=0.9), r"continuations: the call stack, in your hand", CTRL),
                B.Panel(B.row(pix.cells((r"push", r"push", r"add"), color=DATA, side=1.7, size=48), B.arrow(), D.chip(2.0), buff=0.8), r"a bytecode machine, on Pebble", DATA),
                B.Panel(B.row(heap("ab", "cd", "fg"), D.wheelie_bin(2.0), buff=1.0), r"four garbage collectors", YES),
                B.Panel(B.row(B.pic("code_page", 2.0), B.arrow(), D.chip(1.8, YES), B.pic("clock", 1.9), buff=0.6), r"and JITs: slow languages, made fast", HEAD),
            ])
        self.clear_scene()

