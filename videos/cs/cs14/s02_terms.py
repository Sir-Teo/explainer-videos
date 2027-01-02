from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from explainer.cs.lam import parse
from videos.cs.cs14.common import APP, CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, lam_tree, load, mono


class Terms(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.grammar()
        self.free()
        self.capture()

    def way_in(self):
        with self.voiceover(
            "A class writes a story with a gap in it. Somebody went to the cinema with Sam. <bookmark mark='a'/> "
            "You put your own name in the gap, and everybody laughs. It works for anyone. <bookmark mark='b'/> "
            "Then it's Sam's turn. Sam went to the cinema with Sam. <bookmark mark='c'/> Now it means something "
            "else, unless you rename the other Sam first. Filling a gap is simple, until two names collide."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.cells(('?',), side=1.5, size=72, lit=(0,)), B.say_(r'+', '#FFFFFF', 110), B.say_(r'Sam', '#5AC8FA', 120), buff=0.6), r"a story with a gap"),
                B.Panel(B.row(B.say_(r'you', '#FFD166', 120), B.say_(r'+', '#FFFFFF', 110), B.say_(r'Sam', '#5AC8FA', 120), buff=0.6), r"it works for anyone"),
                B.Panel(B.row(B.say_(r'Sam', '#FF7A7A', 120), B.say_(r'+', '#FFFFFF', 110), B.say_(r'Sam', '#FF7A7A', 120), B.say_(r'?', '#FFFFFF', 130), buff=0.6), r"except for Sam"),
                B.Panel(B.row(B.say_(r'Sam', '#FFD166', 110), B.say_(r'+', '#FFFFFF', 110), B.say_(r'Sam two', '#5AC8FA', 110), buff=0.6), r"rename the other one first"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Terms, variables and substitution", r"What is a function, written down?", lit=(1936,), part=PART, said="Chapter one. Terms, variables and substitution.")

    def grammar(self):
        head = label(r"Three kinds of term", font_size=36).to_edge(UP, buff=0.3)
        g = MathTex(r"t \;::=\; x \;\mid\; \lambda x.\, t \;\mid\; t\;t", font_size=48).next_to(head, DOWN, buff=0.4)
        kinds = VGroup(
            VGroup(label(r"a variable", font_size=24, color=CODE), MathTex(r"x", font_size=36)),
            VGroup(label(r"an abstraction: \ a function of $x$", font_size=24, color=LAM),
                   MathTex(r"\lambda x.\, t", font_size=36)),
            VGroup(label(r"an application: \ $f$ applied to $a$", font_size=24, color=APP),
                   MathTex(r"f\;a", font_size=36)),
        )
        for k in kinds:
            k.arrange(DOWN, buff=0.15)
        kinds.arrange(RIGHT, buff=1.2).next_to(g, DOWN, buff=0.6)
        ex = parse(r"(\x. x x) ((\y. y) z)")
        tr = lam_tree(ex, dx=0.75, dy=0.62, font_size=20).to_edge(DOWN, buff=0.4).to_edge(RIGHT, buff=1.2)
        exl = VGroup(mono(r"(λx. x x) ((λy. y) z)", 20, CODE),
                     label(r"its syntax tree: \ @ for application", font_size=19, color=GREY_B)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.15).next_to(tr, LEFT, buff=0.8).shift(UP * 0.4)
        conv = label(r"conventions: \ $f\,a\,b$ means $(f\,a)\,b$; \ $\lambda x.$ reaches as far right as it can",
                     font_size=20, color=GREY_A).to_edge(DOWN, buff=0.4).to_edge(LEFT, buff=0.6)
        with self.voiceover(
            (
            
            "The whole language has three things in it. <bookmark mark='a'/> A name, called a variable. A "
            "function, written with a Greek lambda: lambda x, and then what to do with x. And an application: one "
            "thing handed to another. <bookmark mark='b'/> Look at this example. The function is lambda x, x x. "
            "What it's handed is everything in the second pair of brackets, not just the first bit. The tree on "
            "the right makes that plain, with an at sign for every handing over. <bookmark mark='c'/> When you "
            "see f a b, give a to f first, and then give b to the result. And a lambda reaches as far to the "
            "right as it can. When in doubt, trust the tree."
        )
        ) as vo:
            self.play(FadeIn(head), Write(g))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(k, shift=UP * 0.1) for k in kinds], lag_ratio=0.5), run_time=3)
            vo.wait_until("b")
            self.play(FadeIn(exl), FadeIn(tr))
            vo.wait_until("c")
            self.play(FadeIn(conv))
        self.wait(0.3)
        self.clear_scene()

    def free(self):
        s = load("subst")
        head = label(r"Free and bound", font_size=36).to_edge(UP, buff=0.3)
        t = MathTex(r"\lambda", r"x", r".\;", r"f", r"\;", r"x", r"\;", r"y", font_size=60).next_to(head, DOWN,
                                                                                                  buff=0.6)
        t[1].set_color(LAM)
        t[5].set_color(LAM)
        t[3].set_color(NO)
        t[7].set_color(NO)
        notes = VGroup(
            label(r"$x$ is \textbf{bound}: \ it refers to the $\lambda$ that introduces it", font_size=24,
                  color=LAM),
            label(rf"$f$ and $y$ are \textbf{{free}}: \ they come from outside \ (free variables: \ "
                  rf"$\{{{', '.join(s['free'])}\}}$)", font_size=24, color=NO),
            label(r"renaming a bound variable changes nothing: \ $\lambda x.\, x \;\equiv_\alpha\; \lambda y.\, y$",
                  font_size=24, color=GREY_A),
            label(r"$\alpha$-equivalent terms are the same function, \ like $\int f(x)\,dx$ and $\int f(t)\,dt$",
                  font_size=22, color=GREY_B),
        ).arrange(DOWN, buff=0.3).next_to(t, DOWN, buff=0.6)
        arc = CurvedArrow(t[5].get_top() + UP * 0.12, t[1].get_top() + UP * 0.12, angle=1.1, color=LAM,
                          stroke_width=2, tip_length=0.12)
        with self.voiceover(
            "Variables come in two kinds. <bookmark mark='a'/> In lambda x, f x y, the x is bound: it refers to the "
            "lambda that introduced it, like a function's parameter. <bookmark mark='b'/> f and y are free. They "
            "refer to something outside the term, and the term's meaning depends on what they turn out to be. "
            "<bookmark mark='c'/> A bound variable's name does not matter. Lambda x, x and lambda y, y are the "
            "same function, the identity, and terms that differ only in bound names are called alpha equivalent, "
            "just as the integral of f of x d x is the integral of f of t d t."
        ) as vo:
            self.play(FadeIn(head), Write(t))
            vo.wait_until("a")
            self.play(Create(arc), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]), Indicate(VGroup(t[3], t[7]), color=NO))
            vo.wait_until("c")
            self.play(FadeIn(notes[2:]))
        self.wait(0.3)
        self.clear_scene()

    def capture(self):
        self.ask(r"Substitute $y$ for $x$ in $\lambda y.\, x$. \\ Naively: $\lambda y.\, y$. Correct?",
                 [r"correct", r"wrong: the free $y$ was captured"], 1,
                 say="Substitute y for x inside lambda y dot x. Done naively you get lambda y dot y. Is that right?",
                 reveal="Wrong. The y you put in was free, and the binder captured it. Rename the bound y first.")
        s = load("subst")
        head = label(r"Substitution, \ and the capture trap", font_size=36).to_edge(UP, buff=0.3)
        q = MathTex(r"(\lambda x.\, \lambda y.\, x)\; y", font_size=44).next_to(head, DOWN, buff=0.5)
        ql = label(r"``the function that ignores its second argument'', \ applied to a free $y$", font_size=21,
                   color=GREY_A).next_to(q, DOWN, buff=0.2)
        bad = VGroup(MathTex(r"\to\; \lambda y.\, y", font_size=40, color=NO),
                     label(r"wrong: \ the free $y$ was \textit{captured}; \ now it is the identity", font_size=21,
                           color=NO)).arrange(RIGHT, buff=0.5)
        good = VGroup(MathTex(r"\to\; \lambda y'.\, y", font_size=40, color=YES),
                      label(r"right: \ rename the bound $y$ first; \ still ignores its argument", font_size=21,
                            color=YES)).arrange(RIGHT, buff=0.5)
        VGroup(bad, good).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(ql, DOWN, buff=0.5)
        rules = VGroup(
            MathTex(r"x[x := s] = s \qquad y[x := s] = y", font_size=30),
            MathTex(r"(t_1\, t_2)[x := s] = t_1[x := s]\;\, t_2[x := s]", font_size=30),
            MathTex(r"(\lambda y.\, t)[x := s] = \lambda y.\, t[x := s] \quad \text{if } y \ne x,\; y \notin "
                    r"\mathrm{FV}(s)", font_size=30),
            label(r"otherwise rename $y$ to something fresh first", font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "To run a function, put the argument wherever the parameter stands. It's trickier than it sounds. "
            "<bookmark mark='a'/> Take a function that gets two things and returns the first. Hand it y, where y "
            "is some name from outside. <bookmark mark='b'/> Do it without thinking and you get lambda y, y. That "
            "just gives back whatever comes next. Our y has been mixed up with the y inside, as Sam was with Sam. "
            "It's been captured, and the meaning has changed. <bookmark mark='c'/> So rename the inner one first. "
            "Now it's lambda y prime, y, which still ignores what comes next, as it should. <bookmark mark='d'/> "
            "These are the exact rules, and the last one carries the warning. Nearly everybody who writes a "
            "programming language gets this wrong the first time.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(q), FadeIn(ql), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(bad))
            vo.wait_until('c')
            self.play(FadeIn(good))
            vo.wait_until('d')
            self.play(LaggedStart(*[FadeIn(r) for r in rules], lag_ratio=0.4), run_time=2.5)
        self.wait(0.3)
        self.clear_scene()
