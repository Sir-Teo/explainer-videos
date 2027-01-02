from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import (CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, deriv_tree, grid_table, load,
                                   mono, term_tex)


class Types(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.why()
        self.syntax()
        self.rules()
        self.derivation()
        self.evaluation()

    def way_in(self):
        with self.voiceover(
            "Nobody has ever pushed a garden hose into the electric socket. It simply doesn't fit. <bookmark "
            "mark='a'/> The holes are the wrong shape, so the accident can't even begin. <bookmark mark='b'/> In "
            "a program, everything is noughts and ones. A name and a price look alike, and anything can be "
            "plugged into anything. <bookmark mark='c'/> Could we give them shapes?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.tap(2.2), B.arrow(), B.pic('plug', 2.2), B.say_(r'?', '#FFFFFF', 150), buff=0.5), r"a hose in the socket?"),
                B.Panel(B.row(B.say_(r'$\bigcirc$', '#5AC8FA', 170), B.say_(r'$\neq$', '#FF7A7A', 130), B.say_(r'$\square$', '#FFD166', 170), buff=0.7), r"it simply doesn't fit"),
                B.Panel(B.row(pix.bits('01001010'), pix.bits('01001010'), buff=0.9), r"a name? a price? a picture?"),
                B.Panel(picture("puzzle"), r"what if they had shapes?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Simple types", r"Which programs make sense?", lit=(1940,), extra=((1940, r"Church: \ the simple theory of types"),), part=PART, said="Chapter seven. Simple types.")

    def why(self):
        self.ask(r"\texttt{if 0 then true else false}. \\ Run it, or reject it?", [r"run it: the answer is false",
                 r"reject it before it runs"], 1,
                 say="If zero then true else false. Should the language run that, or reject it?",
                 reveal="Reject it. Zero isn't a boolean, and a type checker catches that before the program runs.")
        st = load("stlc")["stuck"]
        head = label(r"Programs that get stuck", font_size=36).to_edge(UP, buff=0.3)
        rows = [[s["term"].replace("\\", "λ"), s["stops_at"]] for s in st]
        tab = grid_table([r"program", r"where evaluation stops"], rows, widths=[5.0, 4.4], row_h=0.5, font_size=22,
                         mono_cols=(0, 1)).next_to(head, DOWN, buff=0.5)
        pts = VGroup(
            label(r"not a value, \ and no rule applies: \ \textbf{stuck}", font_size=23, color=NO),
            label(r"in a real machine: \ a crash, \ or worse, \ a silent wrong answer", font_size=22, color=GREY_A),
            label(r"``Well-typed programs cannot go wrong'' \ --- \ Robin Milner, \ 1978", font_size=24, color=HEAD),
        ).arrange(DOWN, buff=0.25).next_to(tab, DOWN, buff=0.5)
        with self.voiceover("Add booleans and numbers to the calculus, and some programs make no sense. <bookmark mark='a'/> If zero then true else false. The successor of true. The predecessor of a boolean. True applied to zero. Is zero of a function. <bookmark mark='b'/> Each one stops somewhere that is not an answer, with no rule to apply. It is stuck. On a real machine, the same mistake is a crash, or worse, a silent wrong answer computed from bits that meant something else. <bookmark mark='c'/> Types rule such programs out before they run. Robin Milner put it in a slogan in 1978: well-typed programs cannot go wrong. The next two chapters prove it.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(tab.rule), *[FadeIn(c) for c in tab.cells[0]], LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(pts[:2]))
            vo.wait_until('c')
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def syntax(self):
        with self.voiceover("The simply typed lambda calculus adds types to the language. <bookmark mark='a'/> A type is bool, or nat, or a function type A arrow B. <bookmark mark='b'/> Terms are as before, with booleans, numbers and their operations, except that every lambda states the type of its parameter. <bookmark mark='c'/> A arrow B is the type of functions from A to B. Arrows group to the right, so nat to nat to nat is a function of two numbers. <bookmark mark='d'/> Church introduced this system in 1940, not for programming, but to keep logic consistent: the untyped calculus could express paradoxes.") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.math(r"\lambda x.\,t", LAM, 150), label("+", font_size=110), pix.box(r"types", HEAD, 80), buff=0.7), r"add types to the calculus", HEAD),
                B.Panel(B.row(*[pix.box(rf"$\mathsf{{{t}}}$", c, 72, w=2.6, h=1.4) for t, c in (("Bool", CTRL), ("Nat", DATA))], pix.box(r"$A \to B$", FUNC, 72, w=3.2, h=1.4), buff=0.6), r"three kinds of type", DATA),
                B.Panel(pix.math((("\\lambda x", LAM), ("{:}\\mathsf{Nat}", HEAD), (".\\;\\mathsf{succ}\\;x", LAM)), 150), r"every parameter states its type", LAM),
                B.Panel(pix.over(pix.math(r"\mathsf{Nat} \to (\mathsf{Nat} \to \mathsf{Nat})", FUNC, 110), B.row(pix.box("2", DATA, 60), pix.box("3", DATA, 60), B.arrow(), pix.box("5", YES, 60), buff=0.5), buff=0.7), r"a function of two numbers", FUNC),
                B.Panel(B.row(D.book(1.8, HEAD), pix.math(r"P \Rightarrow \neg P", NO, 110), pix.cross(1.2), buff=1.0), r"Church, 1940: types to keep logic consistent", HEAD),
            ])
        self.clear_scene()

    def rules(self):
        with self.voiceover("The type checker applies a handful of rules, written as in Part 13: what must be known above the line, what follows below. <bookmark mark='a'/> A variable has the type the context gives it. <bookmark mark='b'/> To type a function, assume its parameter has the declared type, and type the body; the function's type is the arrow from one to the other. <bookmark mark='c'/> A function from A to B, applied to an A, gives a B, and only an A will do. <bookmark mark='d'/> The successor of a number is a number, and an if needs a boolean condition and two branches of the same type. That is the whole checker.") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.over(label(r"what must be known", font_size=64, color=DATA), Line(LEFT * 3.6, RIGHT * 3.6, stroke_width=6), label(r"what follows", font_size=64, color=YES), buff=0.35), r"how to read a rule", HEAD),
                B.Panel(pix.rule(r"x{:}T \in \Gamma", r"\Gamma \vdash x : T", size=100), r"a variable: ask the context", DATA),
                B.Panel(pix.rule(r"\Gamma,\, x{:}A \vdash t : B", r"\Gamma \vdash \lambda x{:}A.\,t \,:\, A \to B", size=96), r"a function: assume the input, type the body", LAM),
                B.Panel(pix.rule(r"\Gamma \vdash f : A \to B \qquad \Gamma \vdash a : A", r"\Gamma \vdash f\;a : B", size=92), r"a call: only an $A$ will do", FUNC),
                B.Panel(pix.rule(r"\Gamma \vdash c : \mathsf{Bool} \quad \Gamma \vdash a : T \quad \Gamma \vdash b : T", r"\Gamma \vdash \mathsf{if}\;c\;a\;b : T", size=84), r"an if: two branches, one type", CTRL),
            ])
        self.clear_scene()

    def derivation(self):
        d = load("stlc")
        head = label(r"A derivation: \ why the term has its type", font_size=34).to_edge(UP, buff=0.3)
        tree = deriv_tree(d["small_deriv"], font_size=24)
        if tree.width > 13:
            tree.scale_to_fit_width(13)
        tree.next_to(head, DOWN, buff=0.7)
        cap = VGroup(
            label(r"read upward: \ the conclusion at the bottom, \ the rules it rests on above", font_size=21,
                  color=GREY_A),
            label(rf"generated by our checker; \ for \ \texttt{{twice succ 3}} \ the tree has {d['size']} rules",
                  font_size=21, color=GREY_B),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.5)
        with self.voiceover("Typing a whole term builds a tree of rules, called a derivation. <bookmark mark='a'/> Here our checker types lambda x of type nat, successor of x, applied to two. At the bottom is the conclusion: the term has type nat, by the application rule. Above it, its two premises: the function has type nat to nat, by the abstraction rule, which in turn rests on typing successor of x with x assumed to be a nat. And the argument two is a nat, as the successor of the successor of zero. <bookmark mark='b'/> Every well-typed term has such a tree, and the checker's work is exactly to build it. For a term that applies twice to successor and three, the tree has sixteen rules.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(tree.concl), Create(tree.line), FadeIn(tree.rule), run_time=0.6)
            vo.wait_until('a')
            self.play(FadeIn(tree.prem), run_time=2)
            vo.wait_until('b')
            self.play(FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()

    def evaluation(self):
        d = load("stlc")
        head = label(r"And it runs: \ small steps", font_size=34).to_edge(UP, buff=0.3)
        rows = VGroup()
        for k, s in enumerate(d["trace"]):
            t = MathTex(term_tex(s["term"]), font_size=28, color=YES if k == len(d["trace"]) - 1 else WHITE)
            r = VGroup(t, label(s["rule"] or "", font_size=18, color=HEAD) if s["rule"] else VGroup())
            rows.add(r)
        rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(head, DOWN, buff=0.6)
        for r in rows:
            if len(r[1]):
                r[1].next_to(r[0], LEFT, buff=0.4)
        rows.set_x(0.6)
        note = label(r"call-by-value: \ \textsc{E-App1} reduces the function, \ \textsc{E-App2} the argument, \ "
                     r"\textsc{E-AppAbs} substitutes a value", font_size=20, color=GREY_A).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "Typed terms run the same way as before, one small step at a time, by call-by-value. <bookmark "
            "mark='a'/> Twice, applied to successor and three. First the function position is reduced, substituting "
            "successor for f. Then the argument three goes in. The inner application must finish before the outer "
            "one can fire, and the answer is five. <bookmark mark='b'/> Each step is justified by a rule, named on "
            "the left, and the next chapter proves something about every such step."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(rows[0], shift=DOWN * 0.05), run_time=0.8)
            for prev, r in zip(rows, rows[1:]):  # each term is rewritten from the one above, under its rule's name
                self.play(FadeIn(r[1], shift=RIGHT * 0.15), TransformMatchingShapes(prev[0].copy(), r[0]),
                          run_time=0.9)
            vo.wait_until("b")
            self.play(FadeIn(note))
        self.wait(0.3)
        self.clear_scene()
