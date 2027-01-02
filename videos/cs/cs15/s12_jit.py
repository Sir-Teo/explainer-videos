from __future__ import annotations

import re

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs15.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, grid_table,
                                   load, mono, words)


class JIT(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tiers()
        self.caches()
        self.shapes()
        self.deopt()

    def way_in(self):
        with self.voiceover(
            "A new barista reads the recipe card for every drink. By the tenth flat white, the card stays in the "
            "drawer. <bookmark mark='a'/> After a week there's a regular at eight, and the cup is ready before a "
            "word is said. <bookmark mark='b'/> One morning the regular asks for tea. <bookmark mark='c'/> Into "
            "the sink it goes, and out comes the card. But guessing was worth it. Could a machine guess like "
            "that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("clipboard > teacup"), r"first, by the card"),
                B.Panel(picture("clock > teacup"), r"then, before you ask"),
                B.Panel(B.row(B.say_(r'tea ?!', '#FF7A7A', 150)), r"one morning, a surprise"),
                B.Panel(B.row(D.chip(2.3), B.arrow(), B.pic('crystal', 2.3), buff=0.6), r"can a machine guess?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Just-in-time compilers", r"Can a program be compiled while it runs?", lit=(1991,), extra=((1991, r"Self: \ polymorphic inline caches"),), part=PART, said="Chapter eleven. Just-in-time compilers.")

    def tiers(self):
        d = load("jit")
        head = label(r"Tiers: \ interpret first, \ compile what is hot", font_size=34).to_edge(UP, buff=0.3)
        lad = d["ladder"]
        mx = max(r["seconds"] for r in lad)
        W = 7.0
        rows = VGroup()
        for k, r in enumerate(lad):
            w = W * r["seconds"] / mx
            bar = Rectangle(width=w, height=0.42, stroke_width=0, fill_color=[NO, FUNC, FUNC, YES][k],
                            fill_opacity=0.85)
            name = label(r["tier"], font_size=20, color=WHITE)
            val = label(human_time(r["seconds"]), font_size=19, color=GREY_A)
            rows.add(VGroup(name, bar, val))
        for k, r in enumerate(rows):
            y = 1.6 - 0.7 * k
            r[1].move_to([-1.0 + r[1].width / 2, y, 0])
            r[0].move_to([-1.25 - r[0].width / 2, y, 0])
            r[2].next_to(r[1], RIGHT, buff=0.15)
        cap = label(rf"V8 \ ({d['node']}), \ \texttt{{fib(32)}}, \ timed inside the program; \ later tiers enabled "
                    r"one by one", font_size=18, color=GREY_B).next_to(rows, UP, buff=0.3)
        trace = [re.sub(r" \(sfi = 0x[0-9a-f]+\)", "", re.sub(r"0x[0-9a-f]+ ", "", l)) for l in d["tiers_trace"][:2]]
        tr = VGroup(label(r"\texttt{node --trace-opt}:", font_size=18, color=GREY_B),
                    code(trace, size=13, color=CODE)).arrange(DOWN, aligned_edge=LEFT,
                                                                                buff=0.1).next_to(rows, DOWN,
                                                                                                  buff=0.5)
        if tr.width > 12.6:
            tr.scale_to_fit_width(12.6)
        pts = label(r"start fast in the interpreter; \ spend compile time only where the program spends its time",
                    font_size=21, color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "A just-in-time compiler is that barista. It starts by reading the card, and it learns. <bookmark "
            "mark='a'/> Chrome's JavaScript engine, V8, has four levels. An interpreter starts at once. The next "
            "three take longer and longer to prepare, and give faster and faster code. <bookmark mark='b'/> "
            "Here's Fibonacci of thirty-two, with more levels switched on each time. On a short test like this, "
            "an extra level doesn't always pay. <bookmark mark='c'/> And here's a real log of what V8 decided to "
            "compile. <bookmark mark='d'/> The bet is this: whatever has been called a lot will be called a lot "
            "more. If the program ends first, the work was wasted."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(cap))
            vo.wait_until("a")
            self.play(*[FadeIn(r[0]) for r in rows])
            vo.wait_until("b")
            self.play(LaggedStart(*[AnimationGroup(GrowFromEdge(r[1], LEFT), FadeIn(r[2])) for r in rows],
                                  lag_ratio=0.5), run_time=3)
            vo.wait_until("c")
            self.play(FadeIn(tr))
            vo.wait_until("d")
            self.play(FadeIn(pts))
        self.wait(0.3)
        self.clear_scene()

    def caches(self):
        d = load("jit")
        head = label(r"Inline caches", font_size=34).to_edge(UP, buff=0.3)
        src = code(["function getX(o) { return o.x; }"], size=20, color=CODE).next_to(head, DOWN, buff=0.4)
        expl = VGroup(
            label(r"where is \texttt{x} in \texttt{o}? \ in a dynamic language, \ it depends on the object",
                  font_size=21, color=GREY_A),
            label(r"the call site remembers the last \textbf{shape} it saw, \ and where \texttt{x} was \ (Deutsch and "
                  r"Schiffman, \ 1984)", font_size=21, color=GREY_A),
            label(r"a few shapes: \ a small table \ (\textbf{polymorphic}, \ Self, \ 1991); \ too many: \ a slow "
                  r"general lookup \ (\textbf{megamorphic})", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.14).next_to(src, DOWN, buff=0.35)
        ic = d["ic"]
        ax = Axes(x_range=[0, 5.5, 1], y_range=[0, max(r["seconds"] for r in ic) * 1.2 * 1000, 25],
                  x_length=6.6, y_length=2.6, axis_config={"color": GREY_D, "include_numbers": False}).next_to(
            expl, DOWN, buff=0.5).shift(LEFT * 2.4)
        pts = [ax.c2p(np.log2(r["shapes"]), 1000 * r["seconds"]) for r in ic]
        line = VMobject(color=COST, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, radius=0.06, color=COST) for p in pts])
        xt = VGroup(*[label(str(r["shapes"]), font_size=16, color=GREY_B).next_to(ax.c2p(np.log2(r["shapes"]), 0),
                                                                                  DOWN, buff=0.1) for r in ic])
        xl = label('constructed shapes (base-2 log scale)', font_size=17, color=GREY_B).next_to(xt, DOWN, buff=0.1)
        yl = label('20.48 million calls, ms', font_size=17, color=GREY_B).next_to(ax, UP, buff=0.05).align_to(
            ax, LEFT)
        slow = ic[-1]["seconds"] / ic[0]["seconds"]
        side = VGroup(
            label(rf"1 shape: \ {1000 * ic[0]['seconds']:.0f} ms", font_size=21, color=YES),
            label(rf"{ic[-1]['shapes']} shapes: \ {1000 * ic[-1]['seconds']:.0f} ms, \ {slow:.0f}$\times$ slower",
                  font_size=21, color=NO),
            label('single-host construction; object layouts also change', font_size=19, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        if side.width > 4.4:
            side.scale_to_fit_width(4.4)
        side.next_to(ax, RIGHT, buff=0.5)
        with self.voiceover(
            (
            
            "Here's one clever guess. <bookmark mark='a'/> The program says: o dot x. Where in memory is x? In "
            "JavaScript, that depends on what kind of object o is. <bookmark mark='b'/> So that very line of the "
            "program remembers: last time it was this kind, and x was here. Same kind again? Go straight there. "
            "That's an inline cache. <bookmark mark='c'/> It can remember a few kinds. Give it too many, and it "
            "gives up, and looks things up the slow way. <bookmark mark='d'/> We called the same line twenty "
            "million times, with one kind of object, and then with more and more. Look what happens to the time."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(src))
            vo.wait_until("a")
            self.play(FadeIn(expl[0]))
            vo.wait_until("b")
            self.play(FadeIn(expl[1]))
            vo.wait_until("c")
            self.play(FadeIn(expl[2]))
            vo.wait_until("d")
            self.play(Create(ax), FadeIn(xt), FadeIn(xl), FadeIn(yl))
            self.play(Create(line), FadeIn(dots), FadeIn(side), run_time=2)
        self.wait(0.3)
        self.clear_scene()

    def shapes(self):
        d = load("jit")["shapes"]
        head = label(r"Hidden classes", font_size=34).to_edge(UP, buff=0.3)
        src = code(["const a = {x: 1, y: 2}, b = {x: 3, y: 4}, c = {y: 5, x: 6};",
                    "const d = {x: 1}; d.y = 2;",
                    "%HaveSameMap(a, b)", "%HaveSameMap(a, c)", "%HaveSameMap(a, d)"], size=18,
                   color=CODE).next_to(head, DOWN, buff=0.5)
        res = VGroup(*[mono(f"→ {str(d[k]).lower()}", 18, YES if d[k] else NO) for k in ("ab", "ac", "ad")])
        for r, line in zip(res, src[2:]):
            r.next_to(line, RIGHT, buff=0.4)
        pts = VGroup(
            label(r"V8 gives objects with the same properties, \ added in the same order, \ the same hidden "
                  r"\textbf{map}", font_size=21, color=GREY_A),
            label(r"the map records each property's offset: \ an inline cache compares maps, \ not names",
                  font_size=21, color=GREY_A),
            label(r"so build objects the same way every time: \ \texttt{c} and \texttt{d} hold the same data, \ "
                  r"in different shapes", font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "What is a shape? In V8 it is a hidden class, called a map, and V8 can be asked about them directly. "
            "<bookmark mark='a'/> a and b were built with x and then y: same map, true. <bookmark mark='b'/> c "
            "has the same properties in the other order: a different map. And d got y later, by assignment: "
            "different again. <bookmark mark='c'/> A map records where each property lives, so an inline cache "
            "compares one map pointer instead of searching for a name. That is why JavaScript performance advice "
            "says: build your objects the same way every time. The engine is betting that you will."
        ) as vo:
            self.play(FadeIn(head), FadeIn(src[:2]))
            vo.wait_until("a")
            self.play(FadeIn(src[2]), FadeIn(res[0]), FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(src[3:]), FadeIn(res[1:]))
            vo.wait_until("c")
            self.play(FadeIn(pts[1:]))
        self.wait(0.3)
        self.clear_scene()

    def deopt(self):
        self.ask(r"A JIT compiled \texttt{add} for numbers. \\ Then it receives strings.", [r"it computes a wrong answer",
                 r"it deoptimizes and falls back"], 1,
                 say="A JIT compiled add assuming numbers. Then it's called with strings. What happens?",
                 reveal="A guard fails, the optimized code is thrown away, and the slower general path runs.")
        d = load("jit")
        head = label(r"Speculate, \ and take it back", font_size=34).to_edge(UP, buff=0.3)
        src = code(["function add(a, b) { return a + b; }",
                    "for (let i = 0; i < 200000; i++) s += add(i, 1);   // hot, and always small integers",
                    'add("a", "b");                                       // a string'], size=17,
                   color=CODE).next_to(head, DOWN, buff=0.5)
        line = next((l for l in d["deopt"] if "add" in l), d["deopt"][0] if d["deopt"] else "")
        excerpt=re.sub(r'0x[0-9a-f]+','<addr>',line)
        excerpt=excerpt[:excerpt.find('opt id')] if 'opt id' in excerpt else excerpt
        import textwrap
        tr=VGroup(label('actual Node deoptimization trace (addresses abbreviated)',font_size=18,color=GREY_B),
                  code(textwrap.wrap(excerpt,88),size=14,color=NO)).arrange(DOWN,aligned_edge=LEFT,buff=.12)
        if tr.width>12.7:tr.scale_to_fit_width(12.7)
        tr.next_to(src,DOWN,buff=.4)
        pts = VGroup(
            label('optimized code can specialize observed types and guard its assumptions',
                  font_size=21, color=GREY_A),
            label('deoptimization reconstructs state for less specialized code',
                  font_size=21, color=NO),
            label(r"\textbf{deoptimization} \ (H\"olzle, Chambers and Ungar, \ 1992): \ what lets a JIT guess "
                  r"aggressively", font_size=21, color=YES),
            label(r"tracing JITs compile a hot \textit{loop path} instead: \ TraceMonkey, \ LuaJIT, \ PyPy",
                  font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "And when the guess is wrong? <bookmark mark='a'/> Our add function has only ever seen numbers. So V8 "
            "made a very fast version, for numbers only, with a guard at the door. Then along come two strings. "
            "<bookmark mark='b'/> Here's what V8 really printed: the guard failed, and this is why. <bookmark "
            "mark='c'/> Now it must go back, in the middle of the work, and carry on in the slow version as if "
            "nothing had happened. The answer still has to be right, and it is: a and b, joined together. This is "
            "called deoptimization. <bookmark mark='d'/> Later it may try again, with a better guess. Being "
            "allowed to be wrong is what lets it be so fast."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(src[:2]))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(src[2]), FadeIn(tr))
            vo.wait_until("c")
            self.play(FadeIn(pts[1]))
            vo.wait_until("d")
            self.play(FadeIn(pts[2:]))
        self.wait(0.3)
        self.clear_scene()
