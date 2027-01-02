from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, grid_table, load, mono


class Dependent(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.vectors()
        self.pisigma()
        self.linear()
        self.rust()

    def way_in(self):
        with self.voiceover(
            "A box in the attic has one word on it: shoes. So you have to open it and look. <bookmark mark='a'/> "
            "Another says: shoes, one left and one right, size thirty-nine. That box you can leave closed. "
            "<bookmark mark='b'/> The more a label says, the less can surprise you. <bookmark mark='c'/> If "
            "somebody checks that it's true. How much can you write on the label of a piece of data?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.named(D.shoebox(2.9), r'shoes', '#FFFFFF', 62), r"you'd have to look"),
                B.Panel(B.named(D.shoebox(2.6), r'left + right, 39', '#4CD98A', 62), r"no need to open it"),
                B.Panel(B.row(B.say_(r'label', '#FFD166', 130), B.pic('shield_check', 2.2), buff=0.8), r"more words, fewer surprises"),
                B.Panel(B.row(pix.cells(('a', 'b', 'c'), side=1.3, size=60), B.say_(r': 3', '#FFD166', 130), B.say_(r'?', '#FFFFFF', 150), buff=0.5), r"what can a label say?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Dependent and linear types", r"Can a type say more?", lit=(1984,), extra=((1984, r"Trusting Trust; \ Martin-L\"of's type theory"),), part=PART, said="Chapter thirteen. Dependent and linear types.")

    def vectors(self):
        self.ask(r"With dependent types, a vector's length is in its type. \\ Taking the head of an empty vector...",
                 [r"crashes at run time", r"doesn't type-check"], 1,
                 say="With dependent types a vector's type includes its length. What happens if you take the head of an empty "
                     "one?",
                 reveal="The program doesn't type-check: the crash moved from run time to compile time.")
        head = label(r"Types that mention values", font_size=36).to_edge(UP, buff=0.3)
        rows = VGroup(
            MathTex(r"\mathsf{Vec}\;A\;n", font_size=40, color=YES),
            MathTex(r"\mathit{append} : \mathsf{Vec}\;A\;m \to \mathsf{Vec}\;A\;n \to \mathsf{Vec}\;A\;(m + n)",
                    font_size=34),
            MathTex(r"\mathit{head} : \mathsf{Vec}\;A\;(n + 1) \to A", font_size=34),
            MathTex(r"\mathit{zip} : \mathsf{Vec}\;A\;n \to \mathsf{Vec}\;B\;n \to \mathsf{Vec}\;(A \times B)\;n",
                    font_size=34),
        ).arrange(DOWN, buff=0.35).next_to(head, DOWN, buff=0.5)
        notes = VGroup(
            label(r"lists of $A$s of length exactly $n$: \ the length is part of the type", font_size=21,
                  color=GREY_A),
            label(r"\textit{head} of an empty list is not a crash: \ it is a type error", font_size=21, color=YES),
            label(r"\textit{zip} cannot be called on lists of different lengths", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.45)
        with self.voiceover("So far, types and values have lived apart. Dependent types let a type mention a value. <bookmark mark='a'/> Vec A n is the type of lists of A of length exactly n: the length is part of the type. <bookmark mark='b'/> Appending a vector of length m to one of length n gives length m plus n, and the type checker verifies the arithmetic. <bookmark mark='c'/> Head accepts only vectors of length n plus one. Taking the head of an empty list is no longer a crash at run time; it is a type error. <bookmark mark='d'/> And zip demands two vectors of the same length.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(Write(rows[0]), FadeIn(notes[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(Write(rows[1]))
            vo.wait_until('c')
            self.play(Write(rows[2]), FadeIn(notes[1]))
            vo.wait_until('d')
            self.play(Write(rows[3]), FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def pisigma(self):
        with self.voiceover(
            "Two new types make this work. <bookmark mark='a'/> The first is called Pi. It's a function where the "
            "type of the answer depends on the value you put in. Give it three, and you get a list of length "
            "three. As a statement, it says: for every n. <bookmark mark='b'/> The second is Sigma. It's a pair, "
            "where the first part says what to expect from the second: a length, and then a list of exactly that "
            "length. As a statement, it says: there is one, and here it is. <bookmark mark='c'/> Per Martin-Löf "
            "built a whole foundation for mathematics this way, and proof assistants like Rocq, Agda and Lean "
            "grew out of work like his. <bookmark mark='d'/> There's a catch. If types contain sums, then "
            "checking a type means doing the sums. So at the core, those programs must be sure to stop.") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.math(r"\Pi", YES, 300), pix.math(r"\Sigma", DATA, 300), buff=2.0), r"for all, and there exists", HEAD),
                B.Panel(B.row(pix.box(r"$n = 3$", DATA, 64), B.arrow(), pix.cells(("a", "b", "c"), color=YES, side=1.3, size=60), buff=0.7), r"$\Pi$: the input decides the result's type", YES),
                B.Panel(VGroup(q := RoundedRectangle(corner_radius=0.2, width=8.6, height=2.6, stroke_width=5, stroke_color=DATA), B.row(pix.box("3", DATA, 80, w=1.5, h=1.5), label(",", font_size=120), pix.cells(("a", "b", "c"), color=YES, side=1.3, size=60), buff=0.5).move_to(q)), r"$\Sigma$: a length, with a vector that long", DATA),
                B.Panel(B.row(*[pix.box(t, c, 60) for t, c in ((r"Rocq", HEAD), (r"Agda", DATA), (r"Lean", YES))], D.book(1.6, LAM), buff=0.7), r"proof assistants, each its own system", GREY_A),
                B.Panel(B.row(pix.math(r"\mathsf{Vec}\,A\,(1 + 2)", DATA, 90), label("=", font_size=110), pix.math(r"\mathsf{Vec}\,A\,3", YES, 90), buff=0.5), r"checking a type may run a program: it must end", HEAD),
            ])
        self.clear_scene()

    def linear(self):
        L = load("linear")
        head = label(r"Linear types: \ use it exactly once", font_size=34).to_edge(UP, buff=0.3)
        rows, cols = [], []
        kc = {"linear": YES, "affine": DATA, "relevant": CTRL, "unrestricted": NO}
        for r in L["rows"]:
            rows.append([r["name"], r["term"].replace("\\", "λ"), ", ".join(map(str, r["uses"])), r["kind"]])
            cols.append([WHITE, WHITE, WHITE, kc[r["kind"]]])
        tab = grid_table([r"combinator", r"term", r"uses of each parameter", r"kind"], rows,
                         widths=[2.6, 3.4, 3.2, 2.2], row_h=0.5, font_size=20, colors=cols, mono_cols=(1, 2)).next_to(
            head, DOWN, buff=0.5)
        pts = VGroup(
            label(r"\textbf{linear}: \ exactly once; \ \textbf{affine}: \ at most once; \ \textbf{relevant}: \ at "
                  r"least once", font_size=21, color=GREY_A),
            label(r"Girard's linear logic \ (1987): \ assumptions as resources, \ consumed when used", font_size=21,
                  color=GREY_A),
            label(r"a file handle, \ a lock, \ a block of memory: \ things that must not be copied or forgotten",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.15).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            "A different refinement counts uses. <bookmark mark='a'/> Our checker counts how many times each "
            "classic combinator uses each parameter. The identity, composition and flip use every argument exactly "
            "once: they are linear. The constant function throws its second argument away: affine, at most once. "
            "W and S duplicate one: relevant, at least once. <bookmark mark='b'/> Jean-Yves Girard's linear logic, "
            "from 1987, treats assumptions as resources that are consumed when used. <bookmark mark='c'/> In "
            "programming the resources are real: a file handle that must be closed exactly once, a lock, a block "
            "of memory that must be freed once and never used afterwards."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def rust(self):
        r = load("rust")
        head = label(r"Rust: \ ownership is an affine type", font_size=34).to_edge(UP, buff=0.3)
        mv = code(r["move"]["source"], size=14, color=CODE)
        bw = code(r["borrow"]["source"], size=14, color=CODE)
        pair = VGroup(mv, bw).arrange(RIGHT, buff=0.6, aligned_edge=UP)
        if pair.width > 13.2:
            pair.scale_to_fit_width(13.2)
        pair.next_to(head, DOWN, buff=0.5)
        e1 = mono(r["move"]["error"], 14, NO).next_to(mv, DOWN, buff=0.25).align_to(mv, LEFT)
        e2 = mono(r["borrow"]["error"].replace("because it is also", "because\nit is also"), 14, NO).next_to(
            bw, DOWN, buff=0.25).align_to(bw, LEFT)
        for e, c in ((e1, mv), (e2, bw)):
            if e.width > c.width + 1.0:
                e.scale_to_fit_width(c.width + 1.0)
        pts = VGroup(
            label(r"a \texttt{String} may be \textit{moved} once: \ using it afterwards is a type error", font_size=21,
                  color=GREY_A),
            label(r"borrows: \ many readers \textit{or} one writer, \ never both at once", font_size=21,
                  color=GREY_A),
            label("safe interfaces require valid unsafe implementations and runtime assumptions",
                  font_size=22, color=YES),
            mono(r.get("version", "").split(" (")[0], 14, GREY_B),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "Rust uses this idea every day. <bookmark mark='a'/> This string has one owner. When it's given to "
            "kept, the old name may not be used any more, and the compiler says so, with error E zero three eight "
            "two. You may throw a thing like this away, but you can't use it twice. Simple things such as numbers "
            "are just copied. <bookmark mark='b'/> In the second program, somebody is looking at the first entry "
            "of a list, while somebody else wants to add to it. Adding may move the whole list to another place, "
            "and then the one who was looking would see rubbish. So it's refused. Many may look, or one may "
            "change. <bookmark mark='c'/> That rules out a large class of nasty bugs in memory, before the "
            "program ever runs. It doesn't rule out every bug. These two messages are from a real compiler.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(mv), run_time=0.6)
            vo.wait_until('a')
            self.play(FadeIn(e1), FadeIn(pts[0]))
            vo.wait_until('b')
            self.play(FadeIn(bw))
            self.play(FadeIn(e2), FadeIn(pts[1]))
            vo.wait_until('c')
            self.play(FadeIn(pts[2:]))
        self.wait(0.3)
        self.clear_scene()
