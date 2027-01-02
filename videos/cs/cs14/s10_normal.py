from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, bar_chart, load, mono, region


class Normalization(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.omega()
        self.theorem()
        self.measured()
        self.price()

    def way_in(self):
        with self.voiceover(
            "Here's a game with coins. Hand in any coin, and you get back as many smaller ones as you like. "
            "<bookmark mark='a'/> Ask for a thousand pennies, if you want. Pennies can't be changed, so those you "
            "throw away. <bookmark mark='b'/> The heap can grow enormous. <bookmark mark='c'/> And yet the game "
            "always ends. How can something keep growing, and still be sure to stop?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.coin(1.1), B.arrow(), B.many(lambda k: D.coin(0.36), 10, 5), buff=0.6), r"one coin for many smaller ones"),
                B.Panel(B.row(D.coin(1.2), B.arrow(), B.say_(r'$1000$', '#5AC8FA', 150), buff=0.5), r"as many as you like"),
                B.Panel(picture("coins_up"), r"the heap can grow huge"),
                B.Panel(B.row(B.pic('coins_up', 2.4), B.arrow(), B.pic('stop_sign', 2.2), buff=0.5), r"and it always ends"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, "Why the typed core terminates", r"What do types cost?", lit=(1967,), extra=((1967, r"Tait: \ strong normalization"),), part=PART, said="Chapter nine. Why the typed core terminates.")

    def omega(self):
        self.ask(r"Can $\lambda x.\, x\, x$ be given a simple type?", [r"yes", r"no"], 1,
                 say="Can lambda x dot x x be given a simple type?",
                 reveal="No. x would need to be a function that takes itself, and no finite type does.")
        n = load("normal")
        head = label(r"Can $\Omega$ be typed?", font_size=36).to_edge(UP, buff=0.3)
        t = MathTex(r"\lambda x.\; x\;x", font_size=48).next_to(head, DOWN, buff=0.5)
        steps = VGroup(
            label(r"$x$ is applied, \ so $x : A \to B$ for some $A, B$", font_size=24, color=GREY_A),
            label(r"$x$ is also the argument, \ so $x : A$", font_size=24, color=GREY_A),
            MathTex(r"A \;=\; A \to B \;=\; (A \to B) \to B \;=\; \cdots", font_size=36, color=NO),
            label(r"no finite type solves it", font_size=24, color=NO),
            label(rf"our inference engine: \ \texttt{{{n['omega_error']}}}", font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.25).next_to(t, DOWN, buff=0.5)
        with self.voiceover(
            (
            
            "Omega ran for ever because it was handed itself. Can we give a type to lambda x, x x? <bookmark "
            "mark='a'/> x is used as a function. So its type must be an arrow, from some A to some B. <bookmark "
            "mark='b'/> But x is also what gets handed over. So its type must be A. <bookmark mark='c'/> Then A "
            "equals A to B. And that A is again A to B, and so on, inside itself for ever. <bookmark mark='d'/> "
            "No finite type can do that. Here, every type is finite. <bookmark mark='e'/> So our type checker "
            "says no. Omega can't be written, and neither can Y, the trick for recursion. Other, richer type "
            "systems do find ways to allow them. This one doesn't."
        )
        ) as vo:
            self.play(FadeIn(head), Write(t))
            for mk, s in zip("abcde", steps):
                vo.wait_until(mk)
                self.play(FadeIn(s))
        self.wait(0.3)
        self.clear_scene()

    def theorem(self):
        with self.voiceover("In fact no typed term runs forever. <bookmark mark='a'/> William Tait proved in 1967 that every well-typed term of the simply typed calculus reaches a normal form, whichever order of reduction you choose. <bookmark mark='b'/> The obvious proof by induction on the size of the term fails, because a beta step can make a term bigger, by copying its argument. <bookmark mark='c'/> Tait's idea was to prove something stronger, defined by induction on the type. A number is good if it terminates. A function is good if it sends every good argument to a good result. <bookmark mark='d'/> Then show that every typed term is good, and every good term terminates. This method, now called logical relations, has been the workhorse of type theory ever since.") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.box(r"typed term", YES, 60), B.arrow(), pix.math(r"\infty", GREY_B, 240), pix.cross(1.3), buff=0.8), r"no typed term runs forever", HEAD),
                B.Panel(pix.graph({"a": (0, 0), "b": (2.0, 1.2), "c": (2.0, -1.2), "e": (3.7, 0), "d": (5.6, 0)}, ["ab", "ac", "be", "ce", "ed", "bd", "cd"], directed=True, names={k: "" for k in "abced"}, colors={"d": YES}, r=0.4), r"Tait, 1967: every order of reduction ends", HEAD),
                B.Panel(B.row(pix.math(r"(\lambda x.\,f\,x\,x)\,", LAM, 90), pix.box("$s$", NO, 60, w=1.2), B.arrow(), pix.math("f", LAM, 90), pix.box("$s$", NO, 60, w=1.2), pix.box("$s$", NO, 60, w=1.2), buff=0.4), r"size will not do: a step can copy, and grow", NO),
                B.Panel(B.row(pix.box(r"good input", DATA, 56), B.arrow(), pix.box(r"$f$", FUNC, 80, w=1.6, h=1.6), B.arrow(), pix.box(r"good result", YES, 56), buff=0.35), r"a good function keeps good things good", FUNC),
                B.Panel(B.row(pix.box(r"typed", DATA, 60), B.arrow(), pix.box(r"good", HEAD, 60), B.arrow(), pix.box(r"terminates", YES, 60), buff=0.4), r"logical relations", YES),
            ])
        self.clear_scene()

    def measured(self):
        n = load("normal")
        s = load("safety")
        head = label(r"Typed and untyped, \ measured", font_size=34).to_edge(UP, buff=0.3)
        un = n["untyped_terms"]
        bars = bar_chart([100 * n["untyped_no_stop"] / un, 0.0], [r"untyped", r"typed"], [NO, YES], height=3.0,
                         bar_w=1.4, gap=1.4, fmt_=lambda v: f"{v:.1f}\\%", font_size=20).move_to(LEFT * 3 + DOWN * 0.4)
        yl = label(r"random terms still running after 400 steps", font_size=18, color=GREY_B).next_to(bars, UP,
                                                                                                  buff=0.3)
        side = VGroup(
            label(rf"untyped: \ {un:,} random closed terms, \ {n['untyped_no_stop']} reached the limit", font_size=21,
                  color=NO),
            label(rf"typed: \ {s['terms']:,} terms, \ all finished, \ the longest in {s['max_steps']} steps",
                  font_size=21, color=YES),
            label(r"no finite test proves termination; \ for the typed ones, \ the theorem does", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.5).shift(UP * 0.2)
        with self.voiceover(
            "Let's watch it happen. <bookmark mark='a'/> We made two thousand random terms without types. After "
            "four hundred steps, one hundred and thirty-six of them were still going. Some of those may stop "
            "later. We simply ran out of patience. <bookmark mark='b'/> Then the five thousand terms with types. "
            "Every one of them finished. Counting could never prove that it's always so, because there are "
            "endless terms we didn't try. The theorem can.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(bars.bars[0]), FadeIn(bars.vals[0]), FadeIn(bars.names[0]), FadeIn(yl), FadeIn(side[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(bars.bars[1]), FadeIn(bars.vals[1]), FadeIn(bars.names[1]), FadeIn(side[1:]))
        self.wait(0.3)
        self.clear_scene()

    def price(self):
        head = label(r"The price: \ not every program can be written", font_size=34).to_edge(UP, buff=0.3)
        pts = VGroup(
            label("the simply typed core without general recursion is strongly normalizing", font_size=22,
                  color=GREY_A),
            label("no uniform-code self-evaluator satisfying the diagonalization assumptions", font_size=22, color=NO),
            label(r"languages add general recursion back:", font_size=22, color=GREY_A),
        ).arrange(DOWN, buff=0.25).next_to(head, DOWN, buff=0.5)
        fix = MathTex(r"\frac{\Gamma \vdash f : T \to T}{\Gamma \vdash \mathsf{fix}\;f : T}\;\textsc{Fix}", font_size=36,
                      color=YES).next_to(pts, DOWN, buff=0.4)
        two = VGroup(
            VGroup(region(4.4, 0.6, r"ML, \ Haskell, \ OCaml", DATA, font_size=20),
                   label(r"\textsf{fix}: \ any recursion; \ programs may loop", font_size=19, color=GREY_A)).arrange(
                DOWN, buff=0.12),
            VGroup(region(4.4, 0.6, r"Agda, \ Coq/Rocq, \ Lean", HEAD, font_size=20),
                   label("total logical core; partial, unsafe and noncomputable facilities have separate rules", font_size=19,
                         color=GREY_A)).arrange(DOWN, buff=0.12),
        ).arrange(RIGHT, buff=0.8).next_to(fix, DOWN, buff=0.5)
        with self.voiceover(
            "That safety has a price. <bookmark mark='a'/> If every program stops, then some programs can't be "
            "written at all. In particular, this language can't express everything a computer can do. <bookmark "
            "mark='b'/> So real languages put recursion back, as a special extra called fix. Now programs may run "
            "for ever again. But they still never get stuck: that half of the promise survives. <bookmark "
            "mark='c'/> ML, Haskell and OCaml all made that choice. Proof assistants choose the other way. At "
            "their core, every definition has to stop, because there a program that never ends could prove "
            "anything at all. Around the core they allow more, and keep it carefully apart.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(pts[:2]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(pts[2]), Write(fix))
            vo.wait_until('c')
            self.play(FadeIn(two))
        self.wait(0.3)
        self.clear_scene()
