from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono


class SystemF(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.system()
        self.church()
        self.parametric()

    def way_in(self):
        with self.voiceover(
            "You hand sealed boxes to a removal firm, and they promise never to open one. <bookmark mark='a'/> "
            "They might bring them back in another order. They might lose some. <bookmark mark='b'/> But one "
            "thing is certain. They haven't painted your red mug blue. They never looked inside. <bookmark "
            "mark='c'/> How much can you know about somebody's work, just from what they weren't allowed to see?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("parcel*6"), r"sealed boxes, never opened"),
                B.Panel(B.row(pix.cells(('1', '2', '3'), side=1.2, size=60), B.arrow(), pix.cells(('3', '1'), side=1.2, size=60), buff=0.6), r"another order, or one lost"),
                B.Panel(B.row(B.pic('teacup', 2.2), B.say_(r'='), B.pic('teacup', 2.2), buff=0.6), r"but the mug is the same"),
                B.Panel(picture("eye_crossed > bulb"), r"they didn't look, so you know"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Polymorphism and free theorems", r"What can a type tell you about a program?", lit=(1972,), extra=((1972, r"Karp's 21; \ Girard's System F"),), part=PART, said="Chapter eleven. Polymorphism and free theorems.")

    def system(self):
        with self.voiceover(
            "What if for all could appear anywhere, even in the middle of a type? <bookmark mark='a'/> Then "
            "functions can take types, as well as values. Jean-Yves Girard found this system in 1972, and John "
            "Reynolds found it again in 1974, on his own. It's called System F. <bookmark mark='b'/> The identity "
            "first takes a type, and then a value of that type. <bookmark mark='c'/> And now a function can "
            "receive the identity as a parameter, and use it at int and at bool. In the last chapter that was "
            "refused. <bookmark mark='d'/> The price comes when you leave things out. If all the types are "
            "written, checking them is routine. Finding the missing ones can't always be done by any program. So "
            "real languages meet somewhere in the middle.") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.math(r"\forall \alpha.\; \alpha \to \alpha", YES, 170), r"for all, allowed anywhere", HEAD),
                B.Panel(pix.lines((r"\Lambda \alpha.\; t", HEAD), (r"t\,[T]", DATA), size=140, buff=0.6, align=ORIGIN), r"functions that take types (1972, 1974)", HEAD),
                B.Panel(pix.math((("\\mathit{id}", YES), ("\\;[\\mathsf{int}]", HEAD), ("\\;3", DATA)), 180), r"the identity takes a type, then a value", YES),
                B.Panel(B.row(pix.math(r"\mathit{id}", YES, 170), B.arrow(), pix.lines((r"\mathit{id}\,[\mathsf{int}]\;1", DATA), (r"\mathit{id}\,[\mathsf{bool}]\;\mathsf{true}", CTRL), size=84), buff=0.8), r"one argument, used at two types", HEAD),
                B.Panel(B.row(B.named(pix.tick(1.6), r"check what is written", YES, 48), B.named(pix.cross(1.4), r"guess what is left out", NO, 48), buff=2.0), r"checking is decidable; full inference is not", NO),
            ])
        self.clear_scene()

    def church(self):
        with self.voiceover(
            "Our old friends get proper types here. <bookmark mark='a'/> A boolean picks one of two things, "
            "whatever kind they are. A number repeats a function on things of any kind. A list can be folded into "
            "anything you like. <bookmark mark='b'/> Every program in System F stops. And still it can express a "
            "huge number of functions, far more than you'd expect of a language where nothing runs for ever. "
            "There's an exact answer to how many, and it comes from logic: it has to do with what can be proved "
            "about the whole numbers. Add recursion, and you gain the rest, and lose the promise.") as vo:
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
        with self.voiceover(
            "Now think of the removal firm. A function that works for every type is never allowed to look inside. "
            "<bookmark mark='a'/> Give it one thing of a type it knows nothing about, and it must give one back. "
            "All it can return is what you gave it. So the type alone tells you that it's the identity. <bookmark "
            "mark='b'/> Give it two, and it can only pick the first or the second. And that is just what a "
            "boolean is. <bookmark mark='c'/> Give it a list, and it may shuffle, drop or copy. It can't change "
            "what's in there, or choose by what's in there. <bookmark mark='d'/> So it makes no difference "
            "whether you paint everything first and then shuffle, or shuffle first and then paint. John Reynolds "
            "proved this, and Philip Wadler called such results theorems for free. They hold when every function "
            "gives an answer. A program that may crash or run for ever needs more care.") as vo:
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
