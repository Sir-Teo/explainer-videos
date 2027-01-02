from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs15.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, grid_table,
                                   load, mono, words)


def node(name, color=DATA, r=0.32):
    c = Circle(radius=r, color=color, stroke_width=2.5).set_fill(BG, 1)
    return VGroup(c, mono(name, 18, color).move_to(c))


def edge(a, b, color=GREY_B):
    return Arrow(a[0].get_center(), b[0].get_center(), buff=0.34, color=color, stroke_width=2, tip_length=0.13)


class Counting(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.reach()
        self.counts()
        self.cycles()
        self.traffic()

    def way_in(self):
        with self.voiceover(
            "At a library, every book has a slip that says how many people have it on loan or on order. <bookmark "
            "mark='a'/> When the number drops to zero, the book can go. <bookmark mark='b'/> But two forgotten "
            "books each say: see also the other. <bookmark mark='c'/> Nobody has asked for either in years, and "
            "neither number will ever reach zero. What went wrong?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.book(2.5), B.say_(r'3', '#FFD166', 170), buff=0.7), r"how many still want it?"),
                B.Panel(B.row(B.say_(r'0', '#FF7A7A', 170), B.arrow(), B.crossed(D.book(2.3)), buff=0.7), r"at zero, it can go"),
                B.Panel(B.row(D.book(2.1), B.say_(r'$\leftrightarrow$', '#FFFFFF', 150), D.book(2.1), buff=0.5), r"each one points at the other"),
                B.Panel(B.row(B.say_(r'1', '#FFD166', 160), B.say_(r'1', '#FFD166', 160), B.say_(r'$\neq 0$', '#FF7A7A', 130), buff=0.8), r"never zero, never wanted"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Why collect, \ and counting references", r"Who frees the memory?", lit=(1960,), extra=((1960, r"McCarthy: \ garbage collection; \ Collins: \ reference counts"),), part=PART, said="Chapter six. Why collect, and counting references.")

    def reach(self):
        self.wrong_idea(r"Garbage collection makes memory management free",
                        r"Every collector trades throughput, \\ pause time and memory",
                        narration="With a garbage collector, it seems, memory management stops being anyone's problem.",
                        right_narration="It moves the problem. Every collector trades throughput against pause time and "
                                        "memory, and the choice shows up in latency.")
        self.clear_scene()
        head = label('Reachable, not necessarily used again', font_size=34).to_edge(UP, buff=0.3)
        roots = VGroup(*[VGroup(Rectangle(width=1.0, height=0.5, color=CTRL, stroke_width=2),
                                mono(n, 16, CTRL)) for n in ("stack", "globals")])
        for r in roots:
            r[1].move_to(r[0])
        roots.arrange(DOWN, buff=0.9).move_to(LEFT * 5.2 + UP * 0.2)
        pos = {"a": (-2.6, 1.3), "b": (-0.6, 1.8), "c": (-0.8, 0.0), "d": (1.4, 0.9), "e": (1.6, -1.0),
               "f": (3.6, 1.5), "g": (3.6, -0.4), "h": (-2.4, -1.4)}
        ns = {k: node(k).move_to([x, y, 0]) for k, (x, y) in pos.items()}
        es = [("a", "b"), ("a", "c"), ("c", "d"), ("b", "d"), ("f", "g"), ("g", "f"), ("h", "e")]
        ev = VGroup(*[edge(ns[a], ns[b]) for a, b in es])
        rv = VGroup(Arrow(roots[0].get_right(), ns["a"][0].get_left(), buff=0.05, color=CTRL, stroke_width=2.2,
                          tip_length=0.13),
                    Arrow(roots[1].get_right(), ns["c"][0].get_left(), buff=0.05, color=CTRL, stroke_width=2.2,
                          tip_length=0.13))
        live = ["a", "c", "b", "d"]
        pts = VGroup(
            label(r"the \textbf{roots}: \ what the program can name right now", font_size=21, color=CTRL),
            label(r"live: \ reachable from a root by following pointers", font_size=21, color=YES),
            label(r"garbage: \ everything else, \ including $f$ and $g$, \ which point at each other", font_size=21,
                  color=NO),
            label(r"freeing by hand: \ forget, \ and it leaks; \ too early, \ and it is use after free \ (Part 11)",
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            (
            
            "Who decides what may be thrown away? <bookmark mark='a'/> Begin with what the program is holding "
            "right now: what's on the stack, and the global names. Those are the roots. <bookmark mark='b'/> "
            "Follow every pointer from there, and every pointer from those. Whatever you can't reach, the program "
            "can't reach either. So it's safe to take it. <bookmark mark='c'/> That's careful, perhaps too "
            "careful. Something may be within reach and never be used again. Nobody can know that, so we keep it. "
            "<bookmark mark='d'/> Real systems have a few special cases on top of this, but it always starts "
            "here: with the roots, and a walk."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(roots), *[FadeIn(n) for n in ns.values()], Create(ev))
            vo.wait_until("a")
            self.play(Create(rv), FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(*[ns[k][0].animate.set_fill(YES, 0.35) for k in live], FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(*[ns[k].animate.set_opacity(0.35) for k in ("e", "f", "g", "h")], FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()

    def counts(self):
        head = label(r"Reference counting \ (Collins, \ 1960)", font_size=34).to_edge(UP, buff=0.3)
        ns = [node(n, r=0.36) for n in ("a", "b", "c")]
        VGroup(*ns).arrange(RIGHT, buff=2.2).move_to(UP * 0.6)
        root = VGroup(Rectangle(width=1.1, height=0.5, color=CTRL, stroke_width=2), mono("x", 18, CTRL))
        root[1].move_to(root[0])
        root.next_to(ns[0], LEFT, buff=1.4)
        e0 = Arrow(root.get_right(), ns[0][0].get_left(), buff=0.05, color=CTRL, stroke_width=2.2, tip_length=0.13)
        e1, e2 = edge(ns[0], ns[1]), edge(ns[1], ns[2])
        cnt = [Integer(1, font_size=26, color=HEAD).next_to(n, UP, buff=0.12) for n in ns]
        pts = VGroup(
            label(r"every object counts the pointers to it", font_size=22, color=GREY_A),
            label(r"each new pointer: \ $+1$; \ each pointer overwritten or dropped: \ $-1$", font_size=22,
                  color=GREY_A),
            label(r"at zero, \ free it, \ and decrement whatever it pointed at", font_size=22, color=YES),
            label('zero-count cascades can reclaim a large graph synchronously', font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            
            "The first way is the slip in the library book. <bookmark mark='a'/> Every object keeps a number: how "
            "many pointers lead to it. <bookmark mark='b'/> Make another pointer, add one. Drop a pointer, take "
            "one off. <bookmark mark='c'/> Let go of the root, and a drops to zero. But a was pointing at b, so "
            "now b drops to zero, and then c. <bookmark mark='d'/> Memory comes back the moment it isn't needed. "
            "But one small let-go can bring down a whole mountain, and you have to wait."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(root), *[FadeIn(n) for n in ns], Create(e0), Create(e1), Create(e2))
            vo.wait_until("a")
            self.play(*[FadeIn(c) for c in cnt], FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeOut(e0), FadeOut(root))
            for k, n in enumerate(ns):
                new = Integer(0, font_size=26, color=NO).move_to(cnt[k])
                anims = [Transform(cnt[k], new), n.animate.set_opacity(0.25)]
                if k < 2:
                    anims.append(FadeOut((e1, e2)[k]))
                self.play(*anims, run_time=0.8)
            self.play(FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()

    def cycles(self):
        self.ask(r"Two objects point at each other; \\ nothing else points at either. \\ Does reference counting free them?",
                 [r"yes", r"no"], 1,
                 say="Two objects point at each other, and nothing else can reach them. Does reference counting free them?",
                 reveal="No. Each still has a count of one, forever. CPython adds a cycle collector for exactly this.")
        d = load("rc")["cpython"]
        head = label(r"The weakness: \ cycles", font_size=34).to_edge(UP, buff=0.3)
        f, g = node("f", r=0.4), node("g", r=0.4)
        VGroup(f, g).arrange(RIGHT, buff=2.0).move_to(LEFT * 3.4 + UP * 1.0)
        a1 = CurvedArrow(f[0].get_top(), g[0].get_top(), angle=-1.0, color=GREY_B, stroke_width=2.2, tip_length=0.13)
        a2 = CurvedArrow(g[0].get_bottom(), f[0].get_bottom(), angle=-1.0, color=GREY_B, stroke_width=2.2,
                         tip_length=0.13)
        c1 = Integer(1, font_size=26, color=NO).next_to(f, LEFT, buff=0.2)
        c2 = Integer(1, font_size=26, color=NO).next_to(g, RIGHT, buff=0.2)
        unreach = label(r"unreachable, \ yet each count is 1: \ never freed", font_size=21, color=NO).next_to(
            VGroup(f, g), DOWN, buff=1.0)
        py = d.get("python3.12", {}).get("raw", [])
        th = next((l for l in py if l.startswith("threshold")), "")
        col = next((l for l in py if l.startswith("collected")), "")
        n_col = int(col.split()[1]) if col else 0
        t_col = float(col.split()[2]) * 1000 if col else 0
        src = code(["import gc", "gc.disable()", "for i in range(100000):", "    x = Node(); y = Node()",
                    "    x.other = y; y.other = x", "gc.collect()"], size=17, color=CODE).to_edge(RIGHT, buff=0.6).shift(
            UP * 1.0)
        res = VGroup(
            label(rf"CPython 3.12, \ on this machine: \ \texttt{{gc.collect()}} found {words(n_col)} objects \ "
                  rf"in {t_col:.0f} ms", font_size=20, color=YES),
            label(r"every pair but the last, \ which \texttt{x} and \texttt{y} still hold", font_size=19,
                  color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(src, DOWN, buff=0.4)
        if res.width > 6.4:
            res.scale_to_fit_width(6.4)
        res.to_edge(RIGHT, buff=0.4)
        pts = VGroup(
            label(r"so CPython counts references \textit{and} runs a tracing collector for cycles", font_size=21,
                  color=GREY_A),
            label(rf"a generational one: \ \texttt{{gc.get\_threshold()}} \ $=$ \ \texttt{{{th.split(' ', 1)[-1]}}} "
                  r"\ on 3.12", font_size=21, color=GREY_A),
            label(r"in our VM a recursive closure refers to itself through \texttt{SELF}, \ not a pointer: \ no "
                  r"cycle", font_size=20, color=LAM),
        ).arrange(DOWN, buff=0.13).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Counting has one famous weakness. <bookmark mark='a'/> Two objects that point at each other each have "
            "a count of one, even when nothing else can reach them. They are garbage, and their counts will never "
            "reach zero. <bookmark mark='b'/> We can watch this happen in CPython on this machine. Make a hundred "
            "thousand pairs of objects that point at each other, with automatic collection switched off, and "
            "then call the collector by hand. <bookmark mark='c'/> It finds almost two hundred thousand objects "
            "that reference counting had left behind: every pair except the last, which the variables x and y "
            "still hold. <bookmark mark='d'/> So CPython does both: it counts references, and it also runs a "
            "tracing collector to find cycles, itself generational, with thresholds you can read and tune. In our "
            "own VM, a recursive closure refers to itself through the SELF instruction rather than a pointer, so "
            "recursion makes no cycles at all."
        ) as vo:
            self.play(FadeIn(head), FadeIn(f), FadeIn(g), Create(a1), Create(a2))
            vo.wait_until("a")
            self.play(FadeIn(c1), FadeIn(c2), FadeIn(unreach))
            vo.wait_until("b")
            self.play(FadeIn(src))
            vo.wait_until("c")
            self.play(FadeIn(res))
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.4), run_time=2.5)
        self.wait(0.3)
        self.clear_scene()

    def traffic(self):
        d = load("rc")
        tr = load("tracing")
        head = label(r"What counting would cost the Job", font_size=34).to_edge(UP, buff=0.3)
        cheney = tr["rows"][0]["work"]
        tab = grid_table([r"on Part 7's chapter", r"count"], [
            [r"objects allocated", words(d["objects"])],
            [r"count updates for pointers pushed on the stack", words(d["rc_stack"])],
            [r"count updates for pointers stored in new objects", words(d["rc_heap"])],
            [r"words a copying collector moves, \ in all", words(cheney)],
        ], widths=[7.6, 2.6], row_h=0.55, font_size=21, mono_cols=(),
            colors=[[WHITE, WHITE], [WHITE, NO], [WHITE, COST], [WHITE, YES]]).next_to(head, DOWN, buff=0.6)
        per = (d["rc_stack"] + d["rc_heap"]) / d["objects"]
        pts = VGroup(
            label(rf"about {per:.0f} count updates per object: \ every \texttt{{LOCAL}} of a pointer is one",
                  font_size=22, color=NO),
            label(r"\textbf{deferred} counting ignores the stack and scans it now and then \ (Deutsch and Bobrow, "
                  r"\ 1976)", font_size=21, color=GREY_A),
            label('shared counts may need atomics; Rc and thread-local optimizations differ',
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            (
            
            "And what does all that counting cost? <bookmark mark='a'/> We counted every plus one and minus one "
            "that the Job would need. <bookmark mark='b'/> And as we saw, freeing things at once doesn't mean "
            "freeing them quickly. <bookmark mark='c'/> When two threads share something, even the counting needs "
            "special care, so that no count gets lost. Rust has two kinds: a cheap one, Rc, for one thread, and a "
            "dearer one, Arc, for sharing. The other way of cleaning doesn't count at all. Which is better "
            "depends on the program."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.rule), *[FadeIn(c) for c in tab.cells[0]])
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:4]], lag_ratio=0.4), run_time=2.5)
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[4])), FadeIn(pts[0]))
            vo.wait_until("c")
            self.play(FadeIn(pts[1:]))
        self.wait(0.3)
        self.clear_scene()
