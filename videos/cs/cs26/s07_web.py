from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono,
                                   words)


def lit_tex(l):
    return rf"x_{l}" if l > 0 else rf"\bar x_{-l}"


def clause_tex(c):
    return r"(" + r" \vee ".join(lit_tex(l) for l in c) + r")"


KARP = [
    (0, "SAT"), (1, "0--1 integer programming"), (1, "clique"), (2, "set packing"), (2, "vertex cover"),
    (3, "set covering"), (3, "feedback node set"), (3, "feedback arc set"), (3, "directed Hamiltonian cycle"),
    (4, "undirected Hamiltonian cycle"), (1, "3-SAT"), (2, "chromatic number"), (3, "clique cover"),
    (3, "exact cover"), (4, "hitting set"), (4, "Steiner tree"), (4, "3-dimensional matching"), (4, "knapsack"),
    (5, "job sequencing"), (5, "partition"), (6, "max cut"),
]


class Web(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.formula()
        self.independent()
        self.colouring()
        self.subset()
        self.karp()

    def way_in(self):
        with self.voiceover(
            "An actor plays the king in the afternoon and the baker at night. <bookmark mark='a'/> Now take three "
            "puzzles. Invite guests to a party, with no two enemies among them. <bookmark mark='b'/> Colour a map "
            "with three crayons. <bookmark mark='c'/> Pick coins from a jar that add up to the exact price. "
            "<bookmark mark='d'/> Could they be one puzzle, in three costumes?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("crown",2.0),D.person(2.6),D.loaf(2.0),buff=0.8), r"one actor, two costumes"),
                B.Panel(picture("family"), r"a party without enemies"),
                B.Panel(B.row(pix.graph({"a":(-2,0),"b":(0,1.1),"c":(0,-1.1),"d":(2,0)},["ab","ac","bc","bd","cd"],names={k:"" for k in "abcd"},r=0.5,colors={"a":"#FF7A7A","b":"#4ADE80","c":"#5AC8FA","d":"#FF7A7A"}),buff=0.5), r"three crayons, one map"),
                B.Panel(picture("coin + coin + coin = price_tag"), r"exactly the right money"),
                B.Panel(picture("mask + mask + mask"), r"the same puzzle each time?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"The web of reductions", r"How do you prove the next problem NP-complete?", lit=(1972,), extra=((1972, r"Karp's 21 problems"),), part=PART, said="Chapter six. The web of reductions.")

    def formula(self):
        w = load("web")
        head = label(r"One formula, \ four disguises", font_size=34).to_edge(UP, buff=0.35)
        f = MathTex(r" \wedge ".join(clause_tex(c) for c in w["clauses"]), font_size=34, color=HEAD)
        f.next_to(head, DOWN, buff=0.5)
        if f.width > 13:
            f.width = 13
        lines = VGroup(
            label('to prove $B$ NP-complete: show $B\\in\\mathrm{NP}$ and one reduction SAT $\\le_p B$',
                  font_size=22, color=WHITE),
            label(r"first, \ SAT $\le_p$ 3-SAT: \ split long clauses with fresh variables: \ $(a \vee b \vee c \vee d)"
                  r"\ \to\ (a \vee b \vee y)(\bar y \vee c \vee d)$", font_size=22, color=DATA),
            label(rf"our formula: \ {len(w['clauses'])} clauses, \ {w['n']} variables, \ {w['solutions']} of the 16 "
                  r"assignments satisfy it", font_size=22, color=GREY_A),
            label(r"we push it through three reductions, \ solve each disguise, \ and map the answer back",
                  font_size=22, color=YES),
        ).arrange(DOWN, buff=0.3).next_to(f, DOWN, buff=0.5)
        with self.voiceover(
            "Once one problem is NP-complete, the rest get easier. <bookmark mark='a'/> To show that a new problem B "
            "is NP-complete, it is enough to put it in NP and reduce SAT, or any known NP-complete problem, to it. "
            "<bookmark mark='b'/> The first step is three-SAT, where every clause has at most three literals: split "
            "a long clause into a chain of short ones linked by new variables. <bookmark mark='c'/> Here is a small "
            "formula: five clauses over four variables, satisfied by seven of the sixteen assignments. <bookmark "
            "mark='d'/> We will push it through three reductions, solve each disguised problem, and translate the "
            "answer back."
        ) as vo:
            self.play(FadeIn(head), FadeIn(f))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def independent(self):
        self.ask(r"An independent set of size $k$ in a graph is... \\ in its complement graph.",
                 [r"a clique of size $k$", r"a cover of size $k$"], 0,
                 say="An independent set in a graph: what is it in the complement graph?",
                 reveal="A clique of the same size. Two problems, one difficulty.")
        w = load("web")["is"]
        head = label(r"3-SAT $\le_p$ independent set", font_size=32).to_edge(UP, buff=0.3)
        verts = [tuple(v) for v in w["verts"]]
        pos = {}
        for (j, i) in verts:
            cx = -5.0 + j * 2.5
            ang = PI / 2 + i * 2 * PI / 3
            pos[(j, i)] = np.array([cx + 0.75 * np.cos(ang), 0.9 + 0.75 * np.sin(ang), 0])
        lit = dict(zip(verts, w["lits"]))
        chosen = {tuple(v) for v in w["chosen"]}
        tri, cross = VGroup(), VGroup()
        for a, b in w["edges"]:
            a, b = tuple(a), tuple(b)
            ln = Line(pos[a], pos[b], stroke_width=2 if a[0] == b[0] else 1.2,
                      color=GREY_B if a[0] == b[0] else NO, stroke_opacity=1 if a[0] == b[0] else 0.55)
            (tri if a[0] == b[0] else cross).add(ln)
        nodes = VGroup()
        for v in verts:
            c = Circle(radius=0.3, stroke_color=DATA, stroke_width=2, fill_color=BG, fill_opacity=1).move_to(pos[v])
            t = MathTex(lit_tex(lit[v]), font_size=24, color=WHITE).move_to(pos[v])
            nodes.add(VGroup(c, t))
        hl = VGroup(*[Circle(radius=0.38, color=YES, stroke_width=4).move_to(pos[v]) for v in chosen])
        lines = VGroup(
            label(r"a triangle per clause: \ pick at most one literal from each", font_size=21, color=WHITE),
            label(r"an edge between $x_i$ and $\bar x_i$: \ never pick both", font_size=21, color=NO),
            label(rf"independent set of size $k$ = {w['k']} \ $\iff$ \ one true literal in every clause", font_size=21,
                  color=YES),
            label(rf"complement: \ the same {w['k']} vertices form a \textbf{{clique}} in the complement graph \ "
                  rf"({w['clique_edges']} edges); \ the other {w['cover']} are a \textbf{{vertex cover}}",
                  font_size=20, color=DATA),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "First disguise: independent set. Choose k vertices of a graph, no two joined by an edge. <bookmark "
            "mark='a'/> Make a triangle for each clause, one vertex per literal. Since the vertices of a triangle "
            "are all joined, you can pick at most one from each clause. <bookmark mark='b'/> Then join every literal "
            "to every copy of its negation, so you can never pick both x and not x. <bookmark mark='c'/> An "
            "independent set of five vertices picks one literal from every clause, consistently: a satisfying "
            "assignment. Our solver found one, and the five green vertices are it. <bookmark mark='d'/> The same "
            "five vertices are a clique in the complement graph, and the other ten are a vertex cover. So clique and "
            "vertex cover are NP-complete too, almost for free."
        ) as vo:
            self.play(FadeIn(head), Create(tri), FadeIn(nodes))
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(Create(cross), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(Create(hl), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def colouring(self):
        w = load("web")["col"]
        head = label(r"3-SAT $\le_p$ 3-colouring", font_size=32).to_edge(UP, buff=0.3)
        P = {"T": [-5.2, 1.6], "F": [-3.8, 1.6], "B": [-4.5, 0.5]}
        cols = {"T": YES, "F": NO, "B": DATA}
        pal = VGroup()
        for k_, (x, y) in P.items():
            pal.add(VGroup(Circle(radius=0.28, color=cols[k_], stroke_width=3).set_fill(cols[k_], 0.35).move_to(
                [x, y, 0]), label(k_, font_size=20, color=WHITE).move_to([x, y, 0])))
        pal_e = VGroup(*[Line([*P[a], 0], [*P[b], 0], buff=0.28, color=GREY_B) for a, b in (("T", "F"), ("F", "B"),
                                                                                         ("B", "T"))])
        pl = label(r"the palette: \ True, \ False, \ Base", font_size=19, color=GREY_A).next_to(pal, DOWN, buff=0.2)
        # an OR gadget, drawn
        g = {"a": [-2.4, 1.2], "b": [-2.4, -0.8], "u": [-1.2, 0.8], "w": [-1.2, -0.4], "o": [-0.1, 0.2]}
        gad = VGroup()
        for a_, b_ in (("a", "u"), ("b", "w"), ("u", "w"), ("u", "o"), ("w", "o")):
            gad.add(Line([*g[a_], 0], [*g[b_], 0], buff=0.25, color=GREY_B))
        for k_, (x, y) in g.items():
            col = HEAD if k_ in "ab" else (YES if k_ == "o" else LAM)
            gad.add(VGroup(Circle(radius=0.25, color=col, stroke_width=2.5).set_fill(BG, 1).move_to([x, y, 0]),
                           label(k_, font_size=18, color=WHITE).move_to([x, y, 0])))
        gl = label(r"OR gadget: \ $o$ can be True \\ only if $a$ or $b$ is", font_size=19, color=GREY_A).next_to(
            gad, DOWN, buff=0.2)
        notes = VGroup(
            flush(r"each variable: \ $x_i$ and $\bar x_i$ joined \\ to each other and to B: \\ one is True, \ one False",
                  font_size=20, color=WHITE),
            flush(r"each clause: \ two OR gadgets in a row; \\ the output is joined to F and B, \\ so it must be "
                  r"True: \ some literal is True", font_size=20, color=LAM),
            flush(rf"our formula: \ {w['vertices']} vertices, \ {w['edges']} edges; \\ as SAT for our solver: \ "
                  rf"{w['cnf_vars']} variables, \ {w['cnf_clauses']} clauses", font_size=20, color=DATA),
            flush(r"the colouring it found, \ read back \\ ($x_i$ true iff coloured like T): \ "
                  + ", ".join("T" if b else "F" for b in w["mapped"]) + r" \\ (satisfies the formula)",
                  font_size=20, color=YES),
            flush(r"an unsatisfiable formula gives a graph \\ with \textbf{no} 3-colouring \ (checked)", font_size=20,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(gad, RIGHT, buff=0.6).align_to(pal, UP)
        notes.shift(UP * 0.3)
        fit_right(notes)
        with self.voiceover(
            "Second disguise: colouring a graph with three colours. <bookmark mark='a'/> Start with a triangle whose "
            "colours we name True, False and Base. <bookmark mark='b'/> For each variable, two vertices, x and not "
            "x, joined to each other and to Base: one must be coloured True and the other False. <bookmark "
            "mark='c'/> For each clause, a small gadget whose output vertex can be True only if one of its inputs is; "
            "chain two for three literals, and join the output to False and Base, forcing it to be True. <bookmark "
            "mark='d'/> Our formula becomes a graph of forty-one vertices. Written as a SAT problem for our solver, "
            "a hundred and twenty-three variables. <bookmark mark='e'/> The colouring it found, read back as truth "
            "values, satisfies the original formula. <bookmark mark='f'/> And an unsatisfiable formula, put through "
            "the same construction, gives a graph that cannot be three-coloured. We checked that too."
        ) as vo:
            self.play(FadeIn(head), FadeIn(pal), Create(pal_e), FadeIn(pl))
            vo.wait_until("b")
            self.play(FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(gad), FadeIn(gl), FadeIn(notes[1]))
            for mk, n_ in zip("def", notes[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def subset(self):
        w = load("web")
        ss = w["ss"]
        n, m = w["n"], len(w["clauses"])
        head = label(r"3-SAT $\le_p$ subset sum: \ the answer is in the digits", font_size=30).to_edge(UP, buff=0.3)
        names = list(ss["nums"])
        chosen = set(ss["chosen"])
        hdr = [r""] + [rf"$x_{i + 1}$" for i in range(n)] + [rf"$C_{j + 1}$" for j in range(m)]
        rows = []
        cols_ = []
        for nm in names:
            digits = list(ss["nums"][nm])
            rows.append([rf"${nm[0]}_{{{nm[1:]}}}$"] + digits)
            c = YES if nm in chosen else GREY_B
            cols_.append([c] * (1 + n + m))
        rows.append([r"target"] + list(ss["target"]))
        cols_.append([HEAD] * (1 + n + m))
        tab = grid_table(hdr, rows, widths=[1.0] + [0.55] * (n + m), row_h=0.26, font_size=16, mono_cols=(),
                         colors=cols_)
        tab.next_to(head, DOWN, buff=0.25).to_edge(LEFT, buff=0.8)
        notes = VGroup(
            flush(r"$y_i$: \ 1 in column $x_i$, \ and in each clause containing $x_i$; \\ $z_i$ the same for "
                  r"$\bar x_i$", font_size=20, color=WHITE),
            flush(r"target: \ 1 in each variable column: \\ choose exactly one of $y_i$, $z_i$ \ (a truth value)",
                  font_size=20, color=DATA),
            flush(r"3 in each clause column: \ the chosen literals give 1 to 3; \\ the slack numbers $g_j, h_j$ add "
                  r"the rest \\ only if at least one literal is true", font_size=20, color=LAM),
            label(r"at most 5 ones per column: \ no carries, \ so the columns never interfere", font_size=20,
                  color=GREY_A),
            flush(rf"green rows: \ the subset from our solver's assignment; \\ its sum is {ss['sum']} \ = the target",
                  font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, RIGHT, buff=0.6).align_to(tab, UP)
        fit_right(notes)
        with self.voiceover(
            "Third disguise, with no graphs at all: subset sum. Pick some of these numbers to hit the target "
            "exactly. <bookmark mark='a'/> Each number is written in decimal, one column per variable and one per "
            "clause. The number y i has a one in variable i's column and in every clause where x i appears; z i "
            "does the same for not x i. <bookmark mark='b'/> The target has a one in every variable column, so "
            "exactly one of y i and z i must be chosen: a truth value. <bookmark mark='c'/> It has a three in every "
            "clause column. The chosen literals contribute between one and three there, and two slack numbers per "
            "clause can top it up, but only if at least one literal is true. <bookmark mark='d'/> No column ever "
            "holds more than five ones, so there are no carries and the columns cannot interfere. <bookmark "
            "mark='e'/> The green rows come from our solver's assignment, and they add up to the target exactly. "
            "Numbers have become logic."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, n_ in zip("abcde", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def karp(self):
        with self.voiceover(
            
            
            "In 1972 Richard Karp linked twenty-one well-known problems with reductions like these. <bookmark "
            "mark='a'/> The grouped list runs through logic and graphs, packing, covering, colouring and cutting. "
            "They turned out to be one family. <bookmark mark='b'/> A few years later, Garey and Johnson filled a "
            "book with hundreds more. <bookmark mark='c'/> To add a new one, show that its answers can be "
            "checked, and reduce one of the old ones to it. A polynomial-time method for any one of them would "
            "work for them all."
        ) as vo:
            B.storyboard(self, vo, ["The grouped list", "b", "c", "A polynomial-time"], [
                B.Panel(B.row(B.named(B.pair(B.say_(r"21", "#5AC8FA")), r"problems", size=40), B.named(B.pair(B.say_(r"1972", "#5AC8FA")), r"Karp", size=40), buff=0.9), r"one paper"),
                B.Panel(B.pair(B.pic("puzzle"), pix.ring(5, chords=[(0, 2), (1, 3)]), B.pic("weights"), h=2.2, w=3.0, buff=0.6), r"logic, graphs, packing: all one family"),
                B.Panel(D.bookshelf(3.0), r"hundreds more"),
                B.Panel(B.then(B.pair(pix.box("new", "#F6C453", 60)), B.pair(B.pic("hubs"))), r"link one more to the web"),
                B.Panel(B.pic("dominoes"), r"solve one, and all of them fall"),
            ])
        self.clear_scene()
        self.checkpoint(
            [(r"What does NP-complete mean?", r"In NP, and every NP problem reduces to it"),
             (r"How do you prove a problem NP-complete?", r"Show it's in NP, and reduce a known NP-complete problem to it")],
            narration="Checkpoint. What does NP-complete mean? And how do you prove a new problem NP-complete?",
            answers_narration="In NP, and every problem in NP reduces to it. And show it's in NP, then reduce a known "
                              "NP-complete problem to it.")
