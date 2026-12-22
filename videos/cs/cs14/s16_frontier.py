from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.inference()
        self.refinement()
        self.hott()
        self.effects()

    def card(self):
        self.chapter(15, r"Frontier: \ the edges of type theory", r"What can types not yet do?", lit=(2013,), extra=((2013, r"Homotopy Type Theory"),), part=PART, said="Chapter fifteen. Frontier: the edges of type theory.")

    def inference(self):
        f = load("frontier")
        head = label("Inference: a synthetic scaling experiment", font_size=34).to_edge(UP, buff=0.3)
        sc = f["scale"]
        import math
        ymax = max(10, 10 * math.ceil(1.15 * max(1000*r["seconds"] for r in sc) / 10))
        ystep = ymax / 4
        ax = Axes(x_range=[0, 360, 60], y_range=[0, ymax, ystep], x_length=4.6, y_length=3.4,
                  axis_config={"color": GREY_D, "include_numbers": False}).move_to(LEFT * 4.1 + DOWN * 0.3)
        pts = [ax.c2p(r["defs"], 1000 * r["seconds"]) for r in sc]
        line = VMobject(color=YES, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, radius=0.06, color=YES) for p in pts])
        xl = label(r"definitions in the program", font_size=17, color=GREY_B).next_to(ax, DOWN, buff=0.3)
        yl = label(r"inference time, \ ms", font_size=17, color=GREY_B).next_to(ax, UP, buff=0.15).align_to(ax, LEFT)
        ticks = VGroup(*[label(str(v), font_size=14, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.08)
                         for v in (0, 120, 240, 360)],
                       *[label(f"{v:g}", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08)
                         for v in (0, ymax / 2, ymax)])
        def two(a, b, color):
            return VGroup(label(a, font_size=22, color=color), label(b, font_size=22, color=color)).arrange(
                DOWN, aligned_edge=LEFT, buff=0.1)

        side = VGroup(
            two(rf"{sc[-1]['copies']} copies: \ {sc[-1]['defs']} definitions total", "single-host samples; no universal complexity conclusion",
                YES),
            two(r"the nested-let worst case: \ $2^{2^n}$ leaves,", r"yet cheap when types are shared", GREY_A),
            two("worst-case ML typability is DEXPTIME-complete",
                "fast-inference bounds also constrain type-scheme size", GREY_A),
            two(r"open: \ a precise account", r"of when inference is fast", HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        if side.width > 6.4:
            side.scale_to_fit_width(6.4)
        side.to_edge(RIGHT, buff=0.4).shift(DOWN * 0.2)
        with self.voiceover(
            (
            "Worst-case inference complexity and a measured workload answer different questions. <bookmark "
            "mark='a'/> We repeat the Job's eleven definitions in up to thirty-two copies, giving three hundred "
            "and fifty-two definitions. The graph shows recorded host times for this synthetic family. "
            "Unification-call counts grow exactly with the copy count; elapsed times also include implementation "
            "and scheduling effects and need not form a straight line. <bookmark mark='b'/> Shared type graphs "
            "avoid expanding repeated subtypes in the nested-let example. Complexity analyses parameterize more "
            "than source size, including type-scheme size and let structure; bounded nesting alone is not a "
            "complete universal linear-time guarantee. McAllester's 2003 work is one source for that analysis. "
            "<bookmark mark='c'/> To investigate an implementation, state the family and representation, measure "
            "work as well as wall time, and vary the parameters. A small favorable graph cannot establish how "
            "every real program behaves."
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(ticks), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(Create(line), FadeIn(dots), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1:3]))
            vo.wait_until("c")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def refinement(self):
        self.ask(r"Refinement types: \\ can a checker prove $0 \le i < \textsf{len}(a)$ before indexing?",
                 [r"no", r"yes, with an SMT solver"], 1,
                 say="Can a type checker prove an index is in bounds before the program runs?",
                 reveal="Yes, for many programs: refinement types hand the obligation to an SMT solver.")
        head = label(r"Types checked by a solver", font_size=34).to_edge(UP, buff=0.3)
        t = MathTex(r"\mathit{get} : (a : \mathsf{array}) \to \{\, i : \mathsf{int} \mid 0 \le i < \mathit{len}(a)\,\} "
                    r"\to \mathsf{int}", font_size=34, color=YES).next_to(head, DOWN, buff=0.6)
        pts = VGroup(
            label(r"\textbf{refinement types}: \ a base type plus a logical predicate \ (liquid types, \ 2008)",
                  font_size=22, color=GREY_A),
            label("conditions go to a solver: proved, refuted, unknown, or timed out",
                  font_size=22, color=GREY_A),
            label(r"LiquidHaskell, \ F*, \ Dafny: \ array bounds, \ protocol invariants, \ cryptography proved",
                  font_size=22, color=GREY_A),
            label(r"where dependent types meet automation: \ how much can a solver decide for us?", font_size=22,
                  color=HEAD),
        ).arrange(DOWN, buff=0.25).next_to(t, DOWN, buff=0.6)
        with self.voiceover(
            (
            "Refinement types attach logical predicates to values. <bookmark mark='a'/> In the displayed "
            "interface, get receives an array and an index satisfying zero less than or equal to i, and i less "
            "than the array length. The caller must establish that condition. <bookmark mark='b'/> Type checking "
            "generates verification conditions for a selected logic. An SMT solver may prove them, find a "
            "countermodel, or return unknown or a timeout. Solver failure to prove a condition does not by itself "
            "prove the program wrong. <bookmark mark='c'/> LiquidHaskell, F star and Dafny combine types, "
            "specifications and automated proof in different ways. Their verified properties depend on the stated "
            "specifications, supported theories and trust boundaries. <bookmark mark='d'/> The engineering "
            "challenge is to choose useful predicates and automation while keeping proof obligations "
            "understandable. Refinements can automate some proofs; they do not remove the need to define or "
            "justify the property."
        )
        ) as vo:
            self.play(FadeIn(head), Write(t))
            for mk, p in zip("abcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()

    def hott(self):
        def paths():
            a, b = np.array([-3.0, 0, 0]), np.array([3.0, 0, 0])
            g = VGroup(ArcBetweenPoints(a, b, angle=-1.3, stroke_width=8, color=YES), ArcBetweenPoints(a, b, angle=1.3, stroke_width=8, color=DATA),
                       Arrow([0, 0.75, 0], [0, -0.75, 0], buff=0, stroke_width=8, color=LAM))
            return VGroup(g, *[Dot(p, radius=0.16) for p in (a, b)], MathTex("a", font_size=90).next_to(a, LEFT, buff=0.3), MathTex("b", font_size=90).next_to(b, RIGHT, buff=0.3))
        
        
        def cube(s=1.7, d=0.75):
            f = [np.array(p, float) for p in ((0, 0, 0), (s, 0, 0), (s, s, 0), (0, s, 0))]
            o = np.array([d, d * 0.8, 0])
            es = [Line(f[k], f[(k + 1) % 4], stroke_width=7, color=HEAD) for k in range(4)] + [Line(f[k] + o, f[(k + 1) % 4] + o, stroke_width=5, color=DATA) for k in range(4)]
            return VGroup(*es, *[Line(p, p + o, stroke_width=5, color=LAM) for p in f])
        with self.voiceover(
            (
            "Identity types give equality mathematical structure. <bookmark mark='a'/> A proof that a equals b is "
            "itself a term of an identity type, and proofs can have further equalities between them. <bookmark "
            "mark='b'/> Homotopy type theory interprets these witnesses as paths and higher paths. Voevodsky's "
            "univalent foundations helped develop this connection. <bookmark mark='c'/> Univalence relates "
            "equality of types to equivalence of types: the canonical map from type equalities to equivalences is "
            "itself an equivalence. This makes precise a way of transporting mathematical structure across "
            "equivalences. <bookmark mark='d'/> Adding an axiom without computation rules can leave closed data "
            "expressions without a canonical numeral normal form. That is a question about computation and "
            "canonicity in the extended theory, not a counterexample to the earlier theorem about our original "
            "simply typed calculus. <bookmark mark='e'/> Cubical type theories provide computational treatments "
            "of univalence. Their exact normalization and canonicity results depend on the chosen calculus. "
            "Implementations such as Cubical Agda turn these ideas into proof-assistant tools."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(pix.math(r"a = b", HEAD, 260), r"what is a proof of equality?", HEAD),
                B.Panel(B.row(pix.math(r"p", YES, 200), pix.math(r":\; a = b", DATA, 150), buff=0.5), r"equality is a type; its proofs are values", DATA),
                B.Panel(paths(), r"read the proofs as paths in a space", LAM),
                B.Panel(pix.math(r"(A = B) \;\simeq\; (A \simeq B)", YES, 120), r"univalence: equality is equivalence", YES),
                B.Panel(B.row(pix.math(r"\mathsf{axiom}(\cdots) : \mathsf{Nat}", GREY_A, 90), B.arrow(), label("?", font_size=170, color=NO), buff=0.7), r"an axiom may not compute to a number", NO),
                B.Panel(B.row(cube(), pix.tick(1.4), buff=1.0), r"cubical type theories: univalence that runs", HEAD),
            ])
        self.clear_scene()

    def effects(self):
        with self.voiceover(
            (
            "In a language with unrestricted effects, an ordinary int-to-int type does not list every action a "
            "function may perform. <bookmark mark='a'/> It might read a file, raise an exception or diverge. An "
            "effect system adds information about such behavior; its guarantees depend on which effects it "
            "tracks. <bookmark mark='b'/> An algebraic effect operation sends a request to a handler. The handler "
            "receives the operation's data and a captured delimited continuation, which it may resume according "
            "to the language's rules. The handler is not itself just the continuation. <bookmark mark='c'/> OCaml "
            "5 introduced effect handlers in 2022, while languages such as Koka track effects in types. These "
            "systems differ in typing and continuation discipline. <bookmark mark='d'/> Usable interfaces, "
            "compositional reasoning and efficient implementations remain active design problems. Stating the "
            "operation and resumption rules lets us reason about a specific mechanism instead of treating all "
            "effects as interchangeable."
        )
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.math(r"\mathsf{int} \to \mathsf{int}", DATA, 150), label("?", font_size=170, color=HEAD), buff=0.7), r"what else might this function do?", HEAD),
                B.Panel(B.row(B.named(D.folder(1.7, HEAD), r"read a file", HEAD, 46), B.named(B.pic("explosion", 1.8), r"raise", NO, 46), B.named(B.pic("repeat", 1.7), r"loop forever", CTRL, 46), buff=1.4), r"an ordinary type does not say", GREY_A),
                B.Panel(B.row(pix.box(r"program", DATA, 56), VGroup(a := B.arrow(1.6, HEAD), label(r"request", font_size=42, color=HEAD).next_to(a, UP, buff=0.12), b := B.arrow(1.6, YES).rotate(PI).next_to(a, DOWN, buff=0.4), label(r"resume", font_size=42, color=YES).next_to(b, DOWN, buff=0.12)), pix.box(r"handler", LAM, 56), buff=0.4), r"an effect asks a handler, which may resume", LAM),
                B.Panel(B.row(B.named(pix.box(r"OCaml 5", YES, 64), r"handlers, 2022", GREY_A, 46), B.named(pix.box(r"Koka", DATA, 64), r"effects in types", GREY_A, 46), buff=1.2), r"already in real languages", YES),
                B.Panel(B.row(B.named(B.pic("clipboard", 1.9), r"usable", HEAD, 46), B.named(B.pic("blocks_tower", 1.9), r"composable", HEAD, 46), B.named(B.pic("gauge_face", 1.7), r"fast", HEAD, 46), buff=1.3), r"still open: all three at once", HEAD),
            ])
        self.clear_scene()

