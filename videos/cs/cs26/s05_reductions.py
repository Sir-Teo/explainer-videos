from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono)


class Reductions(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.poly()
        self.complete()
        self.search()

    def way_in(self):
        with self.voiceover(
            "Your gran can finish any Sudoku, however big, before her tea gets cold. <bookmark mark='a'/> You're "
            "planning a wedding, and some of the hundred guests mustn't share a table. <bookmark mark='b'/> Now "
            "suppose you could rewrite the seating plan as one huge Sudoku. Gran would solve the wedding too. "
            "<bookmark mark='c'/> So if seating guests is truly hard, giant Sudokus can't be easy. How many "
            "problems could be rewritten like that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.6),pix.cells(tuple("5 3 7"),color="#5AC8FA",side=1.0,size=54),B.pic("teacup",1.9),buff=0.7), r"gran does any Sudoku"),
                B.Panel(picture("round_table + round_table"), r"who sits with whom?"),
                B.Panel(B.row(B.pic("round_table",2.6),B.arrow(),pix.cells(tuple("5 3 7"),color="#5AC8FA",side=1.0,size=54),B.arrow(),D.person(2.4),buff=0.5), r"rewrite it for gran"),
                B.Panel(B.row(B.pic("round_table",2.4),B.say_(r"hard","#FF7A7A",80),B.arrow(),pix.cells(tuple("5 3 7"),color="#5AC8FA",side=0.9,size=50),B.say_(r"hard","#FF7A7A",80),buff=0.45), r"then this is hard too"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"Reductions and completeness", r"How can one problem be as hard as all of them?", lit=(1971, 1972), extra=((1971, r"Cook"), (1972, r"Karp")), part=PART, said="Chapter four. Reductions and completeness.")

    def poly(self):
        head = label(r"$A \le_p B$: \ a \textbf{polynomial-time} $f$ with $\ x \in A \iff f(x) \in B$", font_size=30).to_edge(
            UP, buff=0.35)
        a = RoundedRectangle(width=2.4, height=1.0, corner_radius=0.1, color=DATA).set_fill(DATA, 0.12)
        f = RoundedRectangle(width=2.4, height=1.0, corner_radius=0.1, color=LAM).set_fill(LAM, 0.12)
        b = RoundedRectangle(width=2.4, height=1.0, corner_radius=0.1, color=HEAD).set_fill(HEAD, 0.12)
        row = VGroup(a, f, b).arrange(RIGHT, buff=1.2).next_to(head, DOWN, buff=0.8)
        tl = VGroup(label(r"instance $x$ of $A$", font_size=20, color=DATA).move_to(a),
                    label(r"compute $f(x)$", font_size=20, color=LAM).move_to(f),
                    label(r"solver for $B$", font_size=20, color=HEAD).move_to(b))
        ar = VGroup(Arrow(a.get_right(), f.get_left(), buff=0.1, color=GREY_B),
                    Arrow(f.get_right(), b.get_left(), buff=0.1, color=GREY_B))
        frame = DashedVMobject(SurroundingRectangle(VGroup(f, b), buff=0.25, color=YES), num_dashes=50)
        fl = label(r"a solver for $A$", font_size=20, color=YES).next_to(frame, UP, buff=0.1)
        lines = VGroup(
            label(r"same idea as Part 25, \ with a budget: \ $f$ must run in polynomial time", font_size=22,
                  color=WHITE),
            label(r"if $B \in$ P then $A \in$ P: \ polynomial of a polynomial", font_size=22, color=YES),
            label(r"read backwards: \ if $A$ is hard, \ $B$ is at least as hard", font_size=22, color=NO),
            label(r"reductions compose: \ $A \le_p B$ and $B \le_p C$ give $A \le_p C$", font_size=22, color=DATA),
        ).arrange(DOWN, buff=0.28).next_to(row, DOWN, buff=0.8)
        with self.voiceover(
            
            "Rewriting one problem as another is called a reduction. <bookmark mark='a'/> Here it has to be "
            "quick. A fast program turns every question of kind A into a question of kind B with the same answer. "
            "<bookmark mark='b'/> So if you can solve B fast, you can solve A fast too: translate, then ask. A "
            "polynomial inside a polynomial is still a polynomial. <bookmark mark='c'/> Now read it backwards. If "
            "A is hard, B is at least as hard. <bookmark mark='d'/> And reductions chain. From A to B, and from B "
            "to C, gives you A to C."
        ) as vo:
            self.play(FadeIn(head), FadeIn(row), FadeIn(tl))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowArrow(x) for x in ar], lag_ratio=0.4), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(Create(frame), FadeIn(fl), FadeIn(lines[1]))
            for mk, ln in zip("cd", lines[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def complete(self):
        head = label(r"Hardness and completeness", font_size=34).to_edge(UP, buff=0.35)
        np_ = Ellipse(width=5.2, height=4.0, color=HEAD).set_fill(HEAD, 0.06).shift(LEFT * 4.0 + DOWN * 0.5)
        p_ = Ellipse(width=2.0, height=1.4, color=DATA).set_fill(DATA, 0.15).move_to(np_.get_center() + LEFT * 1.2
                                                                                   + DOWN * 0.6)
        npc = Ellipse(width=2.0, height=1.3, color=NO).set_fill(NO, 0.2).move_to(np_.get_center() + RIGHT * 1.2
                                                                               + UP * 0.6)
        lab = VGroup(label(r"NP", font_size=24, color=HEAD).next_to(np_.get_top(), DOWN, buff=0.15),
                     label(r"P", font_size=24, color=DATA).move_to(p_),
                     label(r"NP-complete", font_size=20, color=NO).move_to(npc))
        dots_ = VGroup(*[Dot(np_.get_center() + np.array([x, y, 0]), radius=0.05, color=GREY_B)
                         for x, y in ((-1.9, 0.4), (-0.3, 1.1), (0.2, -1.2), (-0.9, 0.6), (0.9, -0.6), (1.8, -0.4))])
        arrows = VGroup(*[Arrow(d.get_center(), npc.get_center(), buff=0.12, stroke_width=1.5, color=GREY_C,
                                max_tip_length_to_length_ratio=0.12) for d in dots_])
        lines = VGroup(
            label('$B$ is NP-hard if every NP language many-one reduces to it; diagram assumes P $\\ne$ NP', font_size=22, color=WHITE),
            label(r"\textbf{NP-complete}: \ NP-hard and in NP", font_size=22, color=NO),
            flush(r"one NP-complete problem in P \ $\Rightarrow$ \\ every NP problem in P: \ P = NP", font_size=22,
                  color=YES),
            label(r"one NP-complete problem \textbf{not} in P \ $\Rightarrow$ \ none of them is", font_size=22,
                  color=NO),
            flush(r"but does any NP-complete problem exist? \\ That needs a reduction \textbf{from every} NP "
                  r"problem at once", font_size=22, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(np_, RIGHT, buff=0.4).shift(UP * 0.2)
        if lines.get_right()[0] > 6.9:
            left = lines.get_left()[0]
            lines.width = 6.9 - left
            lines.shift(RIGHT * (left - lines.get_left()[0]))
        with self.voiceover(
            
            "Now imagine one problem that everything else can be rewritten as. <bookmark mark='a'/> If every "
            "problem in NP reduces to B, then B is called NP-hard. <bookmark mark='b'/> If B is in NP as well, "
            "it's NP-complete: the hardest kind there is in NP. The picture assumes that P and NP are different. "
            "<bookmark mark='c'/> Solve one NP-complete problem fast, and you've solved everything in NP fast. "
            "<bookmark mark='d'/> Show that one of them can't be solved fast, and none of them can. Nobody has "
            "managed either. <bookmark mark='e'/> But does such a problem even exist? Stephen Cook and Leonid "
            "Levin found the first one."
        ) as vo:
            self.play(FadeIn(head), FadeIn(np_), FadeIn(p_), FadeIn(lab[0]), FadeIn(lab[1]), FadeIn(dots_))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowArrow(x) for x in arrows], lag_ratio=0.1), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(npc), FadeIn(lab[2]), FadeIn(lines[1]))
            for mk, ln in zip("cde", lines[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def search(self):
        self.ask(r"An oracle answers only yes or no: \\ is this formula satisfiable? \\ Can you get an actual solution?",
                 [r"no", r"yes, with $n$ more questions"], 1,
                 say="An oracle only answers yes or no: is this formula satisfiable? Can you use it to find an actual solution?",
                 reveal="Yes: fix one variable at a time and ask again. Search reduces to decision.")
        d = load("selfreduce")
        head = label(r"Deciding is enough: \ search reduces to decision", font_size=32).to_edge(UP, buff=0.35)
        rows = VGroup()
        for st in d["steps"]:
            t = rf"set $x_{st['var']}$ = {'1' if st['value'] else '0'}: \ still satisfiable? \ " + (
                r"\textbf{yes}, keep it" if st["kept"] else r"no, \ so $x_" + str(st["var"]) + r"$ = "
                + ("0" if st["value"] else "1"))
            rows.add(label(t, font_size=21, color=YES if st["kept"] else NO))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(head, DOWN, buff=0.5).to_edge(LEFT, buff=1.0)
        res = label(r"result: \ " + ", \\ ".join(rf"$x_{i + 1}$ = {int(b)}" for i, b in enumerate(d["model"]))
                    + rf"; \ {d['calls']} calls to the decision procedure", font_size=21,
                    color=HEAD).next_to(rows, DOWN, buff=0.3).align_to(rows, LEFT)
        notes = VGroup(
            flush(r"fix one variable at a time; \\ ask the yes/no oracle \\ whether the rest is still satisfiable",
                  font_size=21, color=WHITE),
            flush('$n$ additional questions after an initial SAT test; \\\\ the prefix always extends to a solution', font_size=21, color=YES),
            flush(r"so P = NP would give fast \\ \textbf{finding}, \ not just fast \\ \textbf{deciding}",
                  font_size=21, color=DATA),
            flush('generalizes to polynomially bounded, verifiable witnesses; \\\\ compositeness decision differs from factoring search', font_size=21, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.2)
        with self.voiceover(
            
            "The oracle only says yes or no. Here's how to squeeze a full answer out of it. <bookmark mark='a'/> "
            "First ask whether the formula can be satisfied at all. Then set the first variable to true and ask "
            "again. If the answer is still yes, keep it. If not, make it false. Then go on to the next one. "
            "<bookmark mark='b'/> With four variables, that takes five questions. <bookmark mark='c'/> At every "
            "moment, what you've fixed so far can still be completed. <bookmark mark='d'/> So if P equals NP, we "
            "could find answers quickly, and not only learn that they exist. Be careful which question you ask, "
            "though. We can already tell fast whether a number is composite, and still we can't find its factors."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.4), run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(res), FadeIn(notes[1]))
            for mk, n_ in zip("cd", notes[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()
