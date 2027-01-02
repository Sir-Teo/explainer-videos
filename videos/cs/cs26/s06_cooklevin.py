from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono, words)


def cell_text(c):
    if len(c) == 2 and c[0] in "qa":
        return c[0] + c[1]
    return c


class CookLevin(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tableau()
        self.formula()
        self.sizes()

    def way_in(self):
        with self.voiceover(
            "Somebody hands you an old film and asks whether any of it is faked. <bookmark mark='a'/> Just look "
            "at each picture and the one after it. If every tiny step is possible, the whole film hangs together. "
            "<bookmark mark='b'/> A computer at work is a film too, with one row of symbols for each tick of the "
            "clock. <bookmark mark='c'/> So could a list of tiny rules describe everything a computer does?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("film_roll"), r"is any of it faked?"),
                B.Panel(picture("photo > photo > photo"), r"check one step at a time"),
                B.Panel(B.row(D.laptop(2.3),B.arrow(),pix.grid([[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0]],on="#FFD166",side=0.55),buff=0.7), r"a computer is a film too"),
                B.Panel(picture("clipboard > laptop"), r"rules for everything it does?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Cook--Levin: \ SAT is NP-complete", r"How can one formula capture every NP problem?", lit=(1971, 1973), extra=((1971, r"Cook"), (1973, r"Levin")), part=PART, said="Chapter five. Cook-Levin: SAT is NP-complete.")

    def grid(self, tab, cw=0.62, ch=0.5, origin=LEFT * 5.6 + UP * 1.6):
        g = VGroup()
        cells = {}
        for r, row in enumerate(tab):
            for c, s in enumerate(row):
                sq = Rectangle(width=cw, height=ch, stroke_color=GREY_B, stroke_width=1.0)
                sq.move_to(origin + RIGHT * c * cw + DOWN * r * ch)
                head = len(s) == 2
                if head:
                    sq.set_fill(HEAD if s[0] == "q" else YES, 0.45)
                t = mono(cell_text(s), 18, WHITE).move_to(sq)
                g.add(VGroup(sq, t))
                cells[(r, c)] = sq
        return g, cells

    def tableau(self):
        self.ask(r"Can every NP problem be written \\ as a polynomial-size SAT formula?", [r"no", r"yes"], 1,
                 say="Can any problem in NP be translated into a satisfiability formula of polynomial size?",
                 reveal="Yes: encode the verifier's whole computation as a tableau. That's Cook and Levin.")
        d = load("tableau")
        head = label('Tableau: one configuration per row; $T$ rows allow $T-1$ transitions', font_size=30).to_edge(UP,
                                                                                                 buff=0.3)
        g, cells = self.grid(d["tableau"])
        rl = VGroup(*[mono(f"t={r}", 16, GREY_B).next_to(cells[(r, 0)], LEFT, buff=0.12)
                      for r in range(len(d["tableau"]))])
        mach = VGroup(
            flush(r"an NTM: \ ``does $w$ contain a 1?'' \ state $q$ moves right; \\ on a 1 it may \textbf{guess} "
                  r"to accept \ ($a$)", font_size=20, color=WHITE),
            label(rf"input $w$ = {d['w']}: \ $T$ = 6 rows, \ 10 columns \ (borders \#)", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(g, DOWN, buff=0.4).align_to(g, LEFT)
        win = SurroundingRectangle(VGroup(cells[(1, 1)], cells[(2, 3)]), color=LAM, buff=0.02, stroke_width=4)
        notes = VGroup(
            label(r"a \textbf{window}: \ 2 rows $\times$ 3 columns", font_size=21, color=LAM),
            flush(r"the machine is local: \ a cell changes only \\ next to the head", font_size=21, color=WHITE),
            flush(rf"so a list of \textbf{{legal windows}} \ ({d['legal']} here) \\ describes every step", font_size=21,
                  color=DATA),
            flush(r"if every window is legal, \\ each row follows from the last", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(g, RIGHT, buff=0.6).align_to(g, UP)
        fit_right(notes)
        with self.voiceover(
            
            "Let's write out a computer's whole run as a table. <bookmark mark='a'/> Each row is one moment: the "
            "symbols on the tape, and where the machine is. <bookmark mark='b'/> This tiny machine walks to the "
            "right. When it reads a one, it may jump to yes, and there it stays. <bookmark mark='c'/> Its input "
            "is zero, zero, one, zero, and six rows leave room for five steps. This run reaches yes after three. "
            "<bookmark mark='d'/> Now look through a small window, two rows by three columns. <bookmark "
            "mark='e'/> The machine only changes things right beside itself, so there's a fixed list of windows "
            "that are allowed. <bookmark mark='f'/> Start with one head in the first row. If every window is on "
            "the list, every row follows from the one above."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(mach[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.01), FadeIn(rl), FadeIn(mach[1]),
                      run_time=2.5)
            vo.wait_until("c")
            self.play(Create(win), FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(win.animate.move_to(VGroup(cells[(2, 2)], cells[(3, 4)])), FadeIn(notes[1]))
            vo.wait_until("e")
            self.play(win.animate.move_to(VGroup(cells[(3, 3)], cells[(4, 5)])), FadeIn(notes[2]))
            vo.wait_until("f")
            self.play(win.animate.move_to(VGroup(cells[(0, 0)], cells[(1, 2)])), FadeIn(notes[3]))
            self.play(win.animate.move_to(VGroup(cells[(4, 7)], cells[(5, 9)])), run_time=1.5)
        self.wait(0.3)
        self.clear_scene()

    def formula(self):
        with self.voiceover(
            
            
            "Now turn the table into one big formula of trues and falses. <bookmark mark='a'/> There's a variable "
            "for each possible fact, such as: this cell holds this symbol. <bookmark mark='b'/> One set of rules "
            "says that every cell holds exactly one thing. <bookmark mark='c'/> Another says that the first row "
            "is the input. <bookmark mark='d'/> Another says that every window is on the list. <bookmark "
            "mark='e'/> And the last row must say yes. <bookmark mark='f'/> So the formula can be satisfied "
            "exactly when the machine has some way to reach yes in time. <bookmark mark='g'/> A table with T rows "
            "has about T squared cells, and each needs only a few rules. <bookmark mark='h'/> And we wrote it "
            "without knowing the answer. Do the same for the checker of any problem in NP, and it becomes a "
            "question about a formula. So satisfiability, SAT for short, is NP-complete."
        ) as vo:
            B.storyboard(self, vo, "abcdefgh", [
                B.Panel(B.row(pix.grid([[0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0]], on=HEAD, side=0.6), B.arrow(), pix.math(r"\varphi", HEAD, 200), buff=0.9), r"turn the whole run into one formula", HEAD),
                B.Panel(B.row(pix.grid([[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]], on=DATA, side=0.75), pix.math(r"x_{t,j,s}", DATA, 150), buff=1.1), r"a variable: does cell $(t,j)$ hold $s$?", DATA),
                B.Panel(B.row(pix.box(r"0", GREY_C, 60, w=1.3, h=1.3), pix.box(r"1", YES, 60, w=1.3, h=1.3), pix.box(r"$q_3$", GREY_C, 60, w=1.3, h=1.3), pix.math(r"\varphi_{\text{cell}}", WHITE, 120), buff=0.45), r"every cell holds exactly one symbol", WHITE),
                B.Panel(B.row(pix.grid([[1, 1, 1, 1, 1, 1], [0] * 6, [0] * 6], on=DATA, side=0.65), pix.math(r"\varphi_{\text{start}}", DATA, 120), buff=1.0), r"the first row is the input", DATA),
                B.Panel(B.row(pix.grid([[0, 1, 1, 1, 0], [0, 1, 1, 1, 0], [0] * 5], on=LAM, side=0.7), pix.math(r"\varphi_{\text{move}}", LAM, 120), buff=1.0), r"every small window is a legal move", LAM),
                B.Panel(B.row(pix.grid([[0] * 6, [0] * 6, [0, 0, 0, 1, 0, 0]], on=YES, side=0.65), pix.math(r"\varphi_{\text{accept}}", YES, 120), buff=1.0), r"the last row accepts", YES),
                B.Panel(B.row(pix.math(r"\varphi", HEAD, 180), label(r"satisfiable", font_size=70, color=HEAD), pix.math(r"\iff", WHITE, 100), label(r"it can say yes", font_size=70, color=YES), buff=0.5), r"the same question, in logic", HEAD),
                B.Panel(B.row(pix.grid([[0] * 6] * 6, side=0.5), pix.math(r"T \times T", GREY_A, 150), buff=1.1), r"a fixed cost per cell: polynomial size", GREY_A),
                B.Panel(B.row(pix.box(r"any problem in NP", DATA, 58), B.arrow(), pix.box(r"SAT", NO, 90), buff=0.7), r"built without knowing the answer", NO),
            ])
        self.clear_scene()

    def sizes(self):
        d = load("tableau")
        head = label(r"We built the formulas and solved them", font_size=32).to_edge(UP, buff=0.35)
        rows = [[str(r["n"]), str(r["T"]), words(r["vars"]), words(r["clauses"]), f"{r['seconds']:.2f} s"]
                for r in d["rows"]]
        tab = grid_table([r"input length", r"rows $T$", r"variables", r"clauses", r"solved in"], rows,
                         widths=[2.2, 1.6, 2.2, 2.2, 2.0], row_h=0.42, font_size=20, mono_cols=(),
                         colors=[[WHITE, GREY_A, DATA, DATA, YES]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        notes = VGroup(
            label('fixed machine, growing row budget: full formulas and decoded trace certificates retained', font_size=21,
                  color=WHITE),
            label(rf"our CDCL solver finds the accepting tableau; \ for \texttt{{0000}} it proves the formula "
                  rf"unsatisfiable", font_size=21, color=YES),
            label(r"decoding the solver's assignment gives back the table of the first slide", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "We built these formulas and solved them. <bookmark mark='a'/> The inputs are some zeros and then a "
            "one, from two to eight symbols long. Here's how many variables and rules each one needs. <bookmark "
            "mark='b'/> Our solver found a run that reaches yes, and we checked it against the machine itself. "
            "For an input of only zeros, it showed that there's no such run within the rows we gave it. <bookmark "
            "mark='c'/> Seven examples don't prove a theorem, though. The argument you've just seen does that."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2), FadeIn(notes[0]),
                      run_time=2.5)
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()
