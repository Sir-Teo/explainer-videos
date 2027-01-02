from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import random

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import proofs as PR
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono)


def term_tex(t):
    return r" \wedge ".join((rf"x_{{{v}}}" if b else rf"\bar x_{{{v}}}") for v, b in t)


class Circuits(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.karp_lipton()
        self.restriction()
        self.measured()
        self.others()

    def way_in(self):
        with self.voiceover(
            "The light on a staircase has two switches, and flipping either one changes it. <bookmark mark='a'/> "
            "Now give it a hundred switches and keep the same rule. How much wiring does that take? <bookmark "
            "mark='b'/> Somebody found out in an odd way: tape down most of the switches at random, and see "
            "what's left. <bookmark mark='c'/> Shallow wiring falls apart, and the staircase light doesn't. Why?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.switch(True,1.3),B.arrow(),B.pic("light_bulb",2.6),B.arrow().rotate(PI),pix.switch(False,1.3),buff=0.5), r"either switch changes it"),
                B.Panel(B.row(B.VGroup(*[pix.switch(k%3>0,0.5) for k in range(20)]).arrange_in_grid(4,5,buff=0.22),B.arrow(),B.pic("light_bulb",2.4),buff=0.5), r"a hundred switches, one light"),
                B.Panel(B.row(B.VGroup(*[pix.switch(True,0.5) if k in (7,13) else B.crossed(pix.switch(False,0.5)) for k in range(20)]).arrange_in_grid(4,5,buff=0.22),B.arrow(),B.pic("light_bulb",2.4),buff=0.5), r"tape most of them down"),
                B.Panel(picture("light_bulb > ?"), r"the light still obeys"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Circuit lower bounds", r"Which functions need big circuits?", lit=(1981, 2011), extra=((1986, r"H\aa stad's switching lemma"), (2011, r"Williams")), part=PART, said="Chapter three. Circuit lower bounds.")

    def karp_lipton(self):
        def nest(*layers):
            # classes inside classes, the largest first
            g, w, h = VGroup(), 8.4, 4.0
            for k, (t, c) in enumerate(layers):
                e = Ellipse(width=w - 2.6 * k, height=h - 1.15 * k, stroke_width=6, color=c, fill_opacity=0.08).shift(DOWN * 0.42 * k)
                g.add(e, label(t, font_size=52, color=c).move_to(e.get_top() + DOWN * 0.42))
            return g
        with self.voiceover(
            
            "Why study circuits at all? <bookmark mark='a'/> Here you may use a different circuit for each input "
            "length, as long as they don't grow too fast. Call that class P over poly. <bookmark mark='b'/> "
            "Everything in P has such circuits, and so does everything you can do with coins. <bookmark "
            "mark='c'/> So if you could prove that SAT has no small circuits, P and NP would be different. "
            "<bookmark mark='d'/> And if SAT did have them, it would be very strange. Karp and Lipton showed that "
            "the whole tower of classes would fall to its second floor. <bookmark mark='e'/> So proving that "
            "circuits must be large is a good plan, though it has run into barriers. <bookmark mark='f'/> We'll "
            "start with a simple kind of circuit, where it worked."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("gate", 3.0), label("?", font_size=170, color=HEAD), buff=0.9), r"why study circuits?", HEAD),
                B.Panel(B.row(*[B.named(B.many(lambda k: pix.box("", DATA, 10, w=0.45, h=0.35), m, min(m, 4), 0.1), rf"$n = {n}$", GREY_A, 48) for n, m in ((2, 2), (3, 4), (4, 8), (5, 16))], buff=1.0), r"P/poly: one small circuit for each length", WHITE),
                B.Panel(nest((r"P/poly", DATA), (r"BPP", LAM), (r"P", YES)), r"every P and BPP problem has such circuits", DATA),
                B.Panel(B.row(pix.math(r"\mathrm{SAT} \notin \mathrm{P/poly}", HEAD, 110), B.arrow(), pix.math(r"\mathrm{P} \ne \mathrm{NP}", YES, 110), buff=0.6), r"enough to separate them, though not required", HEAD),
                B.Panel(B.row(pix.over(pix.cross(0.8), *[pix.box(t, c, 44, w=2.4) for t, c in ((r"$\Sigma_3$", GREY_D), (r"$\Sigma_2$", NO), (r"NP", DATA))], buff=0.15), label(r"if NP $\subseteq$ P/poly", font_size=70, color=NO), buff=1.2), r"Karp and Lipton: the hierarchy collapses", NO),
                B.Panel(B.row(B.pic("lock", 2.4), pix.box(r"natural proofs", NO, 60), buff=0.8), r"but Part 26's barriers still stand", GREY_A),
                B.Panel(B.row(pix.math(r"\wedge\;\vee\;\neg", YES, 180), label(r"constant depth", font_size=70, color=YES), buff=0.9), r"start with what can be proved", YES),
            ])
        self.clear_scene()

    def restriction(self):
        self.ask(r"Fix most variables of a width-3 DNF at random. \\ What's left?", [r"still a complicated formula",
                 r"a tiny function: a shallow decision tree"], 1,
                 say="Take a formula of twenty three-literal terms. Fix most of its variables at random. What is left?",
                 reveal="Almost nothing: a function a very shallow decision tree computes. That's the switching lemma.")
        s = load("switching")
        f = [tuple((v, b) for v, b in t) for t in s["dnf"]]
        n = s["n"]
        ex = None
        for seed in range(500):
            rho = PR.random_restriction(n, 0.2, random.Random(seed))
            g = PR.restrict(f, rho)
            if isinstance(g, list) and 2 <= len(g) <= 4:
                free = [v for v in range(n) if v not in rho]
                if len(free) <= 6 and PR.dt_depth(PR.truth_table(g, free), len(free)) == 2:
                    ex = (rho, g)
                    break
        head = label(r"Random restrictions", font_size=34).to_edge(UP, buff=0.3)
        terms = VGroup(*[MathTex(term_tex(t), font_size=22, color=DATA) for t in f[:10]]).arrange_in_grid(
            rows=5, cols=2, buff=(0.5, 0.12))
        tl = label(rf"a 3-DNF on {n} variables: \ {len(f)} terms \ (10 shown), \ OR-ed together", font_size=19,
                   color=GREY_A)
        top = VGroup(terms, tl).arrange(DOWN, buff=0.15).next_to(head, DOWN, buff=0.35)
        rho, g = ex
        fixed = MathTex(r"\rho:\ " + r",\ ".join(rf"x_{{{v}}}={int(b)}" for v, b in sorted(rho.items())),
                        font_size=22, color=HEAD)
        after = MathTex(r" \vee ".join(r"(" + term_tex(t) + r")" for t in g), font_size=28, color=YES)
        bottom = VGroup(
            label(r"fix each variable at random with probability $1 - p$ \ (here $p = 0.2$):", font_size=20,
                  color=WHITE),
            fixed, label(r"what is left:", font_size=20, color=WHITE), after,
            label(r"a term with a false literal vanishes; \ a term made true makes the whole DNF true", font_size=19,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.18).next_to(top, DOWN, buff=0.4)
        for m in bottom:
            if m.width > 13:
                m.width = 13
        with self.voiceover(
            
            "Taping down switches is called a random restriction. Johan Håstad made it a precise tool. <bookmark "
            "mark='a'/> Here's a formula on fourteen switches. It has twenty little groups of three, and it's on "
            "if any one group is fully right. <bookmark mark='b'/> Now fix each switch at random, and leave just "
            "a few free. <bookmark mark='c'/> One wrong switch kills a group, so most of them die. And if any "
            "group comes out fully right, the whole thing is simply on. <bookmark mark='d'/> Almost nothing "
            "survives. Here you can work out the answer by looking at two switches at most."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(top))
            vo.wait_until("b")
            self.play(FadeIn(bottom[0]), FadeIn(bottom[1]))
            vo.wait_until("c")
            self.play(FadeIn(bottom[4]))
            vo.wait_until("d")
            self.play(FadeIn(bottom[2]), FadeIn(bottom[3]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        s = load("switching")
        head = label(r"The switching lemma, \ measured", font_size=34).to_edge(UP, buff=0.3)
        rows = []
        for r in s["rows"]:
            rows.append([f"{r['p']:g}", f"{r['ge']['1']:.3f}", f"{r['ge']['2']:.4f}", f"{r['ge']['3']:.4f}",
                         f"{r['bound']['2']:.3f}" if r["bound"]["2"] < 1 else r"$\ge 1$"])
        tab = grid_table([r"$p$ free", r"depth $\ge 1$", r"depth $\ge 2$", r"depth $\ge 3$", r"bound $(5pw)^2$"], rows,
                         widths=[1.6, 2.0, 2.0, 2.0, 2.6], row_h=0.42, font_size=20, mono_cols=(),
                         colors=[[WHITE, DATA, HEAD, NO, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        tl = label(r"1,500 random restrictions per row; \ exact decision-tree depth of what is left", font_size=19,
                   color=GREY_A).next_to(tab, DOWN, buff=0.12)
        lines = VGroup(
            label(r"\textbf{H\aa stad (1986)}: \ $\Pr[\text{depth} \ge s] \le (5pw)^s$ \ for a width-$w$ DNF",
                  font_size=22, color=WHITE),
            label(r"a DNF becomes a shallow tree, \ which is a CNF of small width: \ an OR-of-ANDs \textbf{switches} "
                  r"to an AND-of-ORs", font_size=21, color=DATA),
            label(r"so a depth-$d$ circuit collapses level by level under repeated restrictions", font_size=21,
                  color=GREY_A),
            label('parity retains depth equal to the number of free variables; zero free variables gives a constant', font_size=22,
                  color=NO),
            label(r"so constant-depth circuits for parity need $2^{n^{\Omega(1/d)}}$ gates", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.2).next_to(tl, DOWN, buff=0.35)
        with self.voiceover(
            
            "We did that fifteen hundred times for each setting. <bookmark mark='a'/> Every switch stays free "
            "with probability p. <bookmark mark='b'/> How many switches do you have to look at afterwards? "
            "Håstad's switching lemma bounds the chance that it's t or more by five p times the group size, to "
            "the power t. <bookmark mark='c'/> Now the clever part. What's left is so simple that you can rewrite "
            "it the other way round, as an and of ors. <bookmark mark='d'/> So in a circuit with many layers, you "
            "can melt two layers into one, and then do it again. The staircase light never gets simpler, though. "
            "Every switch that's still free still matters. <bookmark mark='e'/> So shallow circuits for it must "
            "be enormous."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab), FadeIn(tl), FadeIn(lines[0]))
            for mk, ln in zip("bcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def others(self):
        head = label(r"Further lower bounds", font_size=34).to_edge(UP, buff=0.35)
        rows = [[r"AC$^0$ \ (constant depth)", r"parity needs exponential size", r"H\aa stad \ (1986)"],
                [r"AC$^0$ with mod-3 gates", r"parity still exponential", r"Razborov \ (1987); \ Smolensky \ (1987)"],
                [r"monotone \ (no NOT gates)", 'clique lower bounds in specified $k$ regimes', r"Razborov \ (1985)"],
                ['ACC$^0$: fixed depth and moduli', r"NEXP $\not\subseteq$ ACC$^0$", r"Williams \ (2011)"]]
        tab = grid_table([r"circuits", r"lower bound", r"by"], rows, widths=[4.0, 4.6, 4.6], row_h=0.55,
                         font_size=20, mono_cols=(), colors=[[WHITE, DATA, GREY_A]] * 4)
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        lines = VGroup(
            label(r"Razborov--Smolensky: \ approximate the circuit by a \textbf{low-degree polynomial} over a field",
                  font_size=21, color=WHITE),
            label(r"Williams: \ a SAT algorithm for ACC$^0$ circuits only slightly faster than $2^n$ \ "
                  r"$\Rightarrow$ \ a lower bound against them", font_size=21, color=YES),
            label('Williams: an algorithm-to-lower-bound method beyond earlier restricted techniques', font_size=21,
                  color=HEAD),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "Other kinds of circuit have been beaten too. <bookmark mark='a'/> Razborov and Smolensky allowed "
            "gates that count in threes, say. The staircase light still needs enormous circuits, as long as "
            "they're shallow. <bookmark mark='b'/> Circuits with no not-gates can't find large groups of friends "
            "cheaply. But ordinary circuits do have not-gates, so that tells us nothing about them. <bookmark "
            "mark='c'/> In 2011 Ryan Williams beat a stronger shallow kind, by starting from a slightly faster "
            "algorithm. His hard problem lies far above NP, though, so P versus NP stays open."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.6), FadeIn(lines[0]),
                      run_time=4.0)
            for mk, ln in zip("bc", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
