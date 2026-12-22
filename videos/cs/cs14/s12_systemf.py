from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono


class SystemF(WatchScene):
    def construct(self):
        self.card()
        self.system()
        self.church()
        self.parametric()

    def card(self):
        self.chapter(11, r"Polymorphism and free theorems", r"What can a type tell you about a program?", lit=(1972,), extra=((1972, r"Karp's 21; \ Girard's System F"),), part=PART, said="Chapter eleven. Polymorphism and free theorems.")

    def system(self):
        with self.voiceover("System F makes polymorphism explicit and allows quantifiers inside function types. <bookmark mark='a'/> Types gain for all alpha. Terms gain type abstraction, capital lambda alpha, and explicit type application. Girard introduced the system in 1972 and Reynolds independently in 1974. <bookmark mark='b'/> The identity first receives a type and then a value of that type. <bookmark mark='c'/> A function can now receive a polymorphic identity and instantiate it at both int and bool. The displayed pair uses the corresponding product extension. Ordinary Hindley Milner does not allow this higher-rank parameter without an extension. <bookmark mark='d'/> Distinguish two tasks. Checking fully annotated Church-style System F is decidable. Finding omitted type abstractions and applications in the unrestricted Curry-style typability problem is undecidable. Annotations or restricted inference systems make useful intermediate choices.") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.math(r"\forall \alpha.\; \alpha \to \alpha", YES, 170), r"for all, allowed anywhere", HEAD),
                B.Panel(pix.lines((r"\Lambda \alpha.\; t", HEAD), (r"t\,[T]", DATA), size=140, buff=0.6, align=ORIGIN), r"functions that take types (1972, 1974)", HEAD),
                B.Panel(pix.math((("\\mathit{id}", YES), ("\\;[\\mathsf{int}]", HEAD), ("\\;3", DATA)), 180), r"the identity takes a type, then a value", YES),
                B.Panel(B.row(pix.math(r"\mathit{id}", YES, 170), B.arrow(), pix.lines((r"\mathit{id}\,[\mathsf{int}]\;1", DATA), (r"\mathit{id}\,[\mathsf{bool}]\;\mathsf{true}", CTRL), size=84), buff=0.8), r"one argument, used at two types", HEAD),
                B.Panel(B.row(B.named(pix.tick(1.6), r"check what is written", YES, 48), B.named(pix.cross(1.4), r"guess what is left out", NO, 48), buff=2.0), r"checking is decidable; full inference is not", NO),
            ])
        self.clear_scene()

    def church(self):
        with self.voiceover("Church encodings receive explicit polymorphic types here. <bookmark mark='a'/> A boolean chooses between two arguments of one arbitrary type. A numeral iterates a function, and a list provides a fold over its element type. The quantifiers let callers choose the result type. <bookmark mark='b'/> For closed terms in the pure total system, normalization and parametricity give these encodings their expected behavior. System F is strongly normalizing, yet represents a large class of total numerical functions related to second-order arithmetic's provably total functions. That is a precise proof-theoretic connection, not a claim that every mathematical function is computable or expressible. General recursion, effects and additional primitives require a fresh analysis of these properties.") as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.row(pix.math(r"\lambda", LAM, 260), B.arrow(), pix.math(r"\forall \alpha.\,\cdots", HEAD, 160), buff=0.8), r"Church's encodings, now with types", HEAD),
                B.Panel(pix.lines((r"\mathsf{Bool} = \forall \alpha.\; \alpha \to \alpha \to \alpha", CTRL), (r"\mathsf{Nat} = \forall \alpha.\; (\alpha \to \alpha) \to \alpha \to \alpha", DATA), (r"\mathsf{List}\,\tau = \forall \alpha.\; (\tau \to \alpha \to \alpha) \to \alpha \to \alpha", YES), size=66, buff=0.5), r"choose one, repeat, or fold", DATA),
                B.Panel(B.row(B.named(pix.tick(1.6), r"pure: always ends", YES, 48), B.named(B.pic("repeat", 1.7), r"recursion, effects: think again", HEAD, 48), buff=1.4), r"the guarantees belong to the pure system", YES),
            ])
        self.clear_scene()

    def parametric(self):
        self.ask(r"A function of type $\forall \alpha.\ \textsf{List}\,\alpha \to \textsf{List}\,\alpha$. \\ Could it add 1 to "
                 r"every element?", [r"yes", r"no"], 1,
                 say="A function that works on lists of every type alpha. Could it add one to each element?",
                 reveal="No. It knows nothing about alpha, so it can only rearrange, drop or copy elements.")
        head = label(r"Parametricity: \ the type limits the program", font_size=34).to_edge(UP, buff=0.3)
        rows = VGroup(
            VGroup(MathTex(r"\forall \alpha.\; \alpha \to \alpha", font_size=34),
                   label("in pure total System F: identity", font_size=22, color=GREY_A)),
            VGroup(MathTex(r"\forall \alpha.\; \alpha \to \alpha \to \alpha", font_size=34),
                   label("in that model: choose first or second", font_size=22, color=GREY_A)),
            VGroup(MathTex(r"g : \forall \alpha.\; \alpha\;\mathsf{list} \to \alpha\;\mathsf{list}", font_size=34),
                   label("parametric implementations act uniformly on element types", font_size=22,
                         color=GREY_A)),
        )
        for r in rows:
            r.arrange(RIGHT, buff=0.6)
        rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(head, DOWN, buff=0.6)
        free = MathTex(r"\mathit{map}\;f\;(g\;l) \;=\; g\;(\mathit{map}\;f\;l)", font_size=42, color=YES).next_to(
            rows, DOWN, buff=0.6)
        fl = label("for total maps in the pure parametric model (Reynolds; Wadler)",
                   font_size=22, color=HEAD).next_to(free, DOWN, buff=0.25)
        with self.voiceover("A type can imply an equation when the language supplies parametricity. Work first in a pure, total setting. <bookmark mark='a'/> A closed function of type for all alpha, alpha to alpha must return its argument: it has no other alpha to manufacture. <bookmark mark='b'/> At for all alpha, alpha to alpha to alpha, it must consistently choose one of its two arguments, giving a Church boolean. <bookmark mark='c'/> For a function from lists of alpha to lists of alpha, behavior can depend on list shape while elements can only be rearranged, dropped or copied. It cannot inspect an arbitrary alpha. <bookmark mark='d'/> The square commutes: map f after g equals g after map f, for total f and finite lists. Reynolds's parametricity supports the proof; Wadler popularized such free theorems. With divergence, effects, runtime type inspection or primitives such as Haskell's seq, the assumptions and resulting theorem need adjustment.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            for mk, r in zip('abc', rows):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(r, shift=RIGHT * 0.1))
                if mk == 'a':
                    vo.wait_until(mk)
            vo.wait_until('d')
            self.play(Write(free), FadeIn(fl))
        self.wait(0.3)
        self.clear_scene()

