from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.inference()
        self.refinement()
        self.hott()
        self.effects()

    def way_in(self):
        with self.voiceover(
            "A spelling checker finds words that don't exist. Then came checkers for grammar. <bookmark "
            "mark='a'/> A letter with no mistakes in it can still promise somebody the wrong day. <bookmark "
            "mark='b'/> Could a checker find that? Only if you told it what you meant to promise. <bookmark "
            "mark='c'/> So how far can it go, before anybody has read the letter?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.crossed(B.say_(r'helo', '#FF7A7A', 130)), B.arrow(), B.say_(r'hello', '#4CD98A', 130), buff=0.6), r"spelling is the easy part"),
                B.Panel(B.row(B.pic('envelope', 2.4), B.pic('calendar', 2.3), B.say_(r'?', '#FF7A7A', 150), buff=0.5), r"no mistakes, and the wrong day"),
                B.Panel(picture("speech > robot_head"), r"tell it what you meant"),
                B.Panel(picture("compass"), r"how far can it go?"),
            ])
        self.clear_scene()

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
            
            "How long does all this guessing take? <bookmark mark='a'/> We copied the Job's eleven definitions "
            "again and again, up to three hundred and fifty-two of them, and timed it. Twice the program takes "
            "about twice the equations. <bookmark mark='b'/> There are nasty programs, though. In this one, each "
            "line doubles the type of the line before. Written out, the types get enormous. If equal pieces are "
            "shared, they stay small. David McAllester worked out in 2003 when things go well: it depends on how "
            "large the types are, and how deeply the lets are nested. <bookmark mark='c'/> One friendly graph "
            "can't speak for every program. So if you ever test a compiler of your own, count the work as well as "
            "the seconds, and try the nasty ones too."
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
            
            "What if the label could say more: a number, and smaller than the length of this list? <bookmark "
            "mark='a'/> That's a refinement type. Here get wants a position that really exists, from zero up to "
            "the length, and whoever calls it has to show that it does. <bookmark mark='b'/> The compiler turns "
            "that into a question of logic, and hands it to a solver. The solver may prove it. It may find a case "
            "where it fails. Or it may give up. If it gives up, that doesn't mean your program is wrong. "
            "<bookmark mark='c'/> LiquidHaskell, F star and Dafny all work like this, each in its own way. They "
            "check what you wrote down. They can't know what you meant. <bookmark mark='d'/> So the art is to say "
            "just enough: enough to catch the mistakes, and little enough for a machine to check."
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
            
            "What does it mean to say that two things are equal? <bookmark mark='a'/> In these systems, a equals "
            "b is a type, and a proof of it is a value. And there can be more than one proof. <bookmark "
            "mark='b'/> So people began to picture a proof as a path, leading from a to b. Two paths can "
            "themselves be joined by a path. That's homotopy type theory, and the mathematician Vladimir "
            "Voevodsky helped to start it. <bookmark mark='c'/> Its great idea is called univalence. If two types "
            "match perfectly, you may treat them as equal, and carry everything you know about one over to the "
            "other. Mathematicians do that all the time. Here it becomes a rule. <bookmark mark='d'/> At first it "
            "was only assumed. So a program that used it could get stuck, and never come out as a plain number. "
            "<bookmark mark='e'/> Newer systems, called cubical, made it really compute. You can try it today, in "
            "Cubical Agda."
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
            
            "One more thing a type doesn't tell you. <bookmark mark='a'/> A function from int to int might also "
            "read a file, or fail, or run for ever. The type says nothing about it. An effect system writes that "
            "down too. <bookmark mark='b'/> The newest idea is to let a function ask. It says: I need this. Then "
            "it stops and waits. Somebody outside, called the handler, answers, and the function carries on from "
            "where it was. <bookmark mark='c'/> OCaml has had handlers since 2022. Koka goes further, and writes "
            "the effects into the types. <bookmark mark='d'/> Can it be easy to use, easy to combine, and fast, "
            "all at the same time? People are working on that right now."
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
