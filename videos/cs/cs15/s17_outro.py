from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs15.common import (BG, BLACK_OBJ, CODE, COST, CTRL, DATA, FUNC, GRAY_OBJ, HEAD, LAM, NO, PART,
                                   WHITE_OBJ, YES, cell_obj, code, load, mono)


def tile(content, caption, color, TW=3.6, TH=2.3):
    frame = RoundedRectangle(width=TW + 0.3, height=TH + 0.75, corner_radius=0.15, stroke_color=GREY_D,
                             stroke_width=1.5, fill_color=BG, fill_opacity=1)
    if content.width > TW:
        content.scale_to_fit_width(TW)
    if content.height > TH:
        content.scale_to_fit_height(TH)
    content.move_to(frame.get_center() + UP * 0.25)
    cap = label(caption, font_size=22, color=color).move_to(frame.get_bottom() + UP * 0.3)
    return Group(frame, content, cap)


def _evalapply():
    a = VGroup(Circle(radius=0.55, color=DATA, stroke_width=2.5), label(r"eval", font_size=22, color=DATA))
    b = VGroup(Circle(radius=0.55, color=LAM, stroke_width=2.5), label(r"apply", font_size=22, color=LAM))
    for x in (a, b):
        x[1].move_to(x[0])
    VGroup(a, b).arrange(RIGHT, buff=1.0)
    ar = VGroup(CurvedArrow(a[0].get_top(), b[0].get_top(), angle=-1.0, color=GREY_B, tip_length=0.12),
                CurvedArrow(b[0].get_bottom(), a[0].get_bottom(), angle=-1.0, color=GREY_B, tip_length=0.12))
    return VGroup(a, b, ar)


def _tricolor():
    g = VGroup()
    for c in (WHITE_OBJ, GRAY_OBJ, BLACK_OBJ):
        g.add(Circle(radius=0.4, stroke_color=GREY_A, stroke_width=2.5).set_fill(c, 1))
    g.arrange(RIGHT, buff=0.5)
    return g


def _cheney():
    top = VGroup(*[Rectangle(width=0.5, height=0.4, stroke_color=GREY_B, stroke_width=1.5).set_fill(
        YES if k in (0, 2, 3) else NO, 0.3) for k in range(6)]).arrange(RIGHT, buff=0.06)
    bot = VGroup(*[Rectangle(width=0.5, height=0.4, stroke_color=YES, stroke_width=1.5).set_fill(YES, 0.3)
                   for _ in range(3)]).arrange(RIGHT, buff=0.06)
    VGroup(top, bot).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
    ars = VGroup(*[Arrow(top[k].get_bottom(), bot[j].get_top(), buff=0.03, color=GREY_B, stroke_width=1.5,
                         tip_length=0.1) for j, k in enumerate((0, 2, 3))])
    return VGroup(top, bot, ars)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        tiles = Group(
            tile(_evalapply(), r"interpreters", DATA),
            tile(cell_obj("closure", ["code", 5], w=0.9, font_size=18), r"closures", LAM),
            tile(code(["fact_cps n k =", "  ... (fun r -> k (n * r))"], size=18, color=CODE), r"continuations",
                 CTRL),
            tile(code(["LOCAL 3", "FST", "LOCAL 0", "EQ", "JF 184"], size=18, color=CODE), r"bytecode, \ on Pebble",
                 FUNC),
            tile(_cheney(), r"copying and generations", YES),
            tile(_tricolor(), r"three colours, \ two barriers", HEAD),
        ).arrange_in_grid(rows=2, cols=3, buff=(0.35, 0.35)).move_to(DOWN * 0.2)
        head = label(rf"Part {PART}: \ Runtimes", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            (
            "We built an environment-based interpreter, closures and closure conversion. Continuations make "
            "pending work explicit; proper tail calls reuse frames in a tail-call chain, while other recursion "
            "may still grow the stack. We implemented bytecode on Pebble and cross-checked tested in-range "
            "executions. We ran tracing collectors on the Job and instrumented reference-count traffic. We "
            "distinguished collection-sampled ages from object death, then examined generations, tri-color "
            "invariants and barriers. Finally, measurements from this host illustrated JIT tiers, inline caches, "
            "deoptimization, dispatch, exceptions and WebAssembly. Each model explains a mechanism; each "
            "measurement keeps its own scope."
        )
        ):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.25), run_time=4.0)
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Why does a JIT need deoptimization?", r"Its assumptions can stop holding"),
             (r"Copying collection costs grow with...?", r"The live data, not the heap")],
            narration="Last checkpoint. Why does a JIT need to deoptimize? And what does copying collection's cost grow with?",
            answers_narration="Because the assumptions it optimized for can stop holding. And with the live data, not the "
                              "size of the heap.")

    def payoffs(self):
        card = payoff_card([
            (r"sort, \ then count: \ ledger row 7", [16]),
            (r"processes, \ threads and their stacks", [31]),
            (r"virtual memory under the heap", [32]),
            (r"atomics, \ memory barriers, \ lock-free structures", [33]),
            (r"the browser: \ V8 and WebAssembly at work", [42]),
            (r"supervisors and crash recovery", [50]),
            (r"verified compilers and runtimes", [54, 55]),
            (r"semantics: \ what programs mean", [58]),
        ], font_size=24)
        with self.voiceover(
            "Where this comes back. Part 16 opens Act Four by changing the Job's algorithm, for ledger row seven. "
            "Part 31's kernel gives every thread its own stack, and Part 32's virtual memory sits under every heap. "
            "Part 33 returns to atomic operations and memory barriers, the hardware relatives of the write "
            "barriers here. Part 42 opens the browser, where V8 and WebAssembly live. Part 50 brings Erlang's "
            "supervisors to whole services. Parts 54 and 55 prove compilers and runtimes correct, and Part 58 asks "
            "what a program means."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"runtimes", r"the JVM, \ V8, \ CPython, \ .NET, \ the Go runtime: \ which one, \ and why it is fast"),
            (r"tuning", r"heap size, \ pause targets \ (\texttt{-XX:MaxGCPauseMillis}, \ \texttt{GOGC}), \ "
                        r"choosing a collector"),
            (r"profiling", r"allocation profilers; \ fewer, \ shorter-lived objects; \ shapes that stay the same"),
            (r"embedding", r"Lua, \ JavaScript and WebAssembly inside games, \ databases and editors"),
            (r"sandboxing", r"WebAssembly runtimes \ (Wasmtime, \ browsers) \ for plug-ins and edge functions"),
        ])
        with self.voiceover(
            (
            "In practice, profile the runtime and workload you actually use. Heap size, collector policy and "
            "pause targets express different tradeoffs. Allocation profiles reveal unnecessary objects; stable "
            "object layouts can help some JavaScript hot paths, but measure rather than assume. Lua and "
            "JavaScript are embedded in larger applications, while WebAssembly supports isolated plug-ins and "
            "services when the runtime checks and host capabilities are configured appropriately. The models in "
            "this part give you questions to ask and measurements to interpret."
        )
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Closure-convert \texttt{let twice f = let g = fun x -> f (f x) in g} by hand: \ find the free "
            r"variables, \ and write the \texttt{CLOSURE} and \texttt{FREE} code our compiler would emit.",
            r"Rewrite $\mathit{sum}$ over a list in CPS and with an accumulator; \ give each version's stack depth "
            r"and heap use for a list of $n$ elements.",
            r"Run Cheney's algorithm by hand on the heap in the notes: \ give the to-space order and every "
            r"forwarding address.",
            r"Derive the work per allocated word of a copying collector and of mark--sweep, \ with live data $L$ in "
            r"the same total memory $M$; \ compare them at $M = 2L$, \ $4L$ and $8L$.",
            r"\textit{Build.} \ Give the Pebble VM a nursery, \ in the Pebble language, \ and measure the Job. \ Why "
            r"does the $\lambda$-core need no write barrier?",
            '$\\bigstar$ Research: start from a known real-time collector bound; define a model and one precise extension.',
        ], font_size=22)
        with self.voiceover(
            (
            "The notes contain six exercises with worked solutions or starting points. Convert a closure, compare "
            "direct, CPS and accumulator sums, trace Cheney by hand, and derive two explicit collection cost "
            "models. The build exercise adds a nursery and measures its benefit under a stated instruction model. "
            "The research exercise starts from a known real-time collector bound: define the assumptions and "
            "propose one precise extension, rather than treating an underspecified three-way goal as an unsolved "
            "theorem."
        )
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time, Act Four begins. Seven rows of the ledger have made the machine faster, and the runtime "
            "more comfortable. <bookmark mark='a'/> The Job is still quadratic. <bookmark mark='b'/> Part 16 counts steps: merge sort and the master "
            "theorem, <bookmark mark='c'/> a lower bound on sorting that comes from information, <bookmark mark='d'/> and quicksort's average case, which "
            "is a small piece of calculus. Part 16, Counting Steps."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[pix.box(str(k), COST, 56, w=1.1, h=1.1) for k in range(1, 8)], D.chip(1.6), buff=0.2), r"seven rows: a faster and faster machine", COST),
                B.Panel(B.row(D.bookshelf(2.8), pix.math(r"n^2", NO, 200), buff=1.0), r"and the Job is still quadratic", NO),
                B.Panel(pix.tree(("", ("", "", ""), ("", "", "")), dx=1.4, dy=1.3, color=DATA, r=0.36), r"next: count the steps", DATA),
                B.Panel(pix.math(r"n \log_2 n", YES, 220), r"the least any comparison sort can do", YES),
                B.Panel(pix.math(r"2n \ln n", LAM, 220), r"and quicksort, by a little calculus", LAM),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Abelson and Sussman, \textit{Structure and Interpretation of Computer Programs}, \ chapters 4--5",
             r"Friedman and Wand, \textit{Essentials of Programming Languages}",
             r"Appel, \textit{Compiling with Continuations}",
             r"Jones, Hosking and Moss, \textit{The Garbage Collection Handbook}",
             r"Smith and Nair, \textit{Virtual Machines}; \ Nystrom, \textit{Crafting Interpreters}"],
            [r"McCarthy (1960); \ Collins (1960); \ Cheney, ``A nonrecursive list compacting algorithm'' (1970)",
             r"Dijkstra, Lamport, Martin, Scholten and Steffens, ``On-the-fly garbage collection'' (1978)",
             r"Lieberman and Hewitt (1983); \ Ungar, ``Generation scavenging'' (1984); \ Yuasa (1990)",
             r"Deutsch and Schiffman (1984); \ H\"olzle, Chambers and Ungar (1991, 1992); \ Steele (1977)",
             r"Felleisen and Friedman (1986); \ Ierusalimschy, de Figueiredo and Celes (2005); \ Shi et al. (2008)",
             r"Haas et al., ``Bringing the web up to speed with WebAssembly'' (2017); \ Watt (2018)",
             r"Hertz and Berger (2005); \ Bacon, Cheng and Rajan (2003); \ Bendersky and Petrank (2011)",
             r"Futamura (1971); \ Bolz et al. (2009); \ W\"urthinger et al. (2017); \ Barrett et al. (2017)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
