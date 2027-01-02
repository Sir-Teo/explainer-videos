from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, bar_chart, fit_right, grid_table,
                                   load)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.formulas()
        self.lower()
        self.meta()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "You can fold a paper boat in ten folds. Could it be done in nine? You try all afternoon and fail, "
            "<bookmark mark='a'/> but maybe you just missed the trick. <bookmark mark='b'/> To prove it, you'd "
            "have to rule out every boat that anyone could ever fold. <bookmark mark='c'/> That's what it takes "
            "to show that a job is hard. How much have we managed to rule out?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.sailboat(2.4),B.say_(r"10","#4ADE80",130),B.arrow(),B.say_(r"9?","#FF7A7A",130),buff=0.7), r"ten folds, or nine?"),
                B.Panel(picture("person > ?"), r"or did you miss a trick?"),
                B.Panel(B.row(*[B.crossed(D.sailboat(1.5)) for _ in range(5)],buff=0.4), r"rule out every boat"),
                B.Panel(picture("barrier > ?"), r"how much is ruled out?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ complexity about complexity", r"How hard is it to tell how hard a "
                            r"function is?", lit=(1949, 2022), extra=((1949, r"Shannon"), (2020, r"Liu--Pass"),
                                                                        (2022, r"Hirahara")), part=PART, said="Chapter sixteen, the frontier. Complexity about complexity.")

    def formulas(self):
        f = load("formulas")
        head = label(r"How big a formula does each function need?", font_size=32).to_edge(UP, buff=0.3)
        hist = {int(k): v for k, v in f["hist"].items() if k != "None"}
        ks = sorted(hist)
        ch = bar_chart([hist[k] for k in ks], [str(k) for k in ks], [YES if k <= 5 else (HEAD if k < 10 else NO)
                                                                    for k in ks], height=3.0, bar_w=0.42, gap=0.22,
                       fmt_=lambda v: f"{int(v)}", font_size=18)
        ch.next_to(head, DOWN, buff=0.6).to_edge(LEFT, buff=0.7)
        cl = label(r"leaves in the smallest AND/OR formula \ (literals as leaves)", font_size=18,
                   color=GREY_A).next_to(ch, DOWN, buff=0.15)
        notes = VGroup(
            flush(rf"all {f['functions']} Boolean functions of 3 inputs, \\ exactly, \ by dynamic programming",
                  font_size=20, color=WHITE),
            flush(rf"majority: {f['majority']} leaves; \\ parity and its complement: {f['parity']}, the maximum", font_size=20,
                  color=NO),
            flush(r"Khrapchenko \ (1971): \ parity of $n$ bits \\ needs $n^2$; \ here 9 $\le$ 10", font_size=20,
                  color=HEAD),
            label('Shannon: almost all functions need circuit size $\\Omega(2^n/n)$; circuits allow fan-out', font_size=20, color=DATA),
            label('general B$_2$ circuits and literal-leaf formulas differ; dated lower-bound examples follow',
                  font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(ch, RIGHT, buff=0.7).align_to(ch, UP)
        fit_right(notes)
        with self.voiceover(
            
            
            "For tiny jobs we can rule out everything. <bookmark mark='a'/> Take three inputs, each true or "
            "false. There are two hundred and fifty-six possible tables of answers. For every one, we looked for "
            "the smallest formula made of ands and ors. <bookmark mark='b'/> Does the majority say yes? That "
            "takes five leaves. Is the number of yeses odd? That takes ten, and nothing is worse. <bookmark "
            "mark='c'/> A famous general theorem promises at least nine for that one, so here it comes close. "
            "<bookmark mark='d'/> For large inputs, counting shows that almost every table needs an enormous "
            "circuit. <bookmark mark='e'/> But try to name one. For problems we can actually describe, nobody has "
            "proved that they need more than a few times n gates."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(ch), FadeIn(cl), FadeIn(notes[0]))
            for mk, n_ in zip("bcde", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def lower(self):
        head = label(r"The state of lower bounds", font_size=34).to_edge(UP, buff=0.35)
        rows = [[r"general circuits", r"$3.1\,n - o(n)$", r"Li and Yang \ (2022)"],
                [r"formulas \ (De Morgan)", r"$n^{3 - o(1)}$", r"H\aa stad \ (1998); \ Tal \ (2014)"],
                [r"constant depth", r"exponential, \ for parity", r"H\aa stad \ (1986)"],
                [r"ACC$^0$", 'NEXP $\\not\\subseteq$ ACC$^0$', 'Williams (2011), nonuniform fixed depth'],
                ['a sufficient stronger circuit route', r"superpolynomial, \ for SAT", r"open"]]
        tab = grid_table([r"model", 'dated result examples', r"by"], rows, widths=[4.0, 3.6, 5.2], row_h=0.52,
                         font_size=20, mono_cols=(), colors=[[WHITE, DATA, GREY_A]] * 4 + [[WHITE, NO, NO]])
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label(r"\textbf{geometric complexity theory} \ (Mulmuley and Sohoni, 2001): \ attack the algebraic "
                  r"version with representation theory", font_size=20, color=LAM),
            label('2016: particular occurrence-obstruction strategies ruled out; the broader GCT programme continues', font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.15).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "Here's the state of play. <bookmark mark='a'/> In 2022 Jiatu Li and Tianqi Yang proved that one "
            "particular function needs about three point one n gates, when every two-input gate is allowed. We'd "
            "like to see exponentials. Other kinds of circuit have their own records. <bookmark mark='b'/> To "
            "separate P from NP this way, you'd have to show that SAT needs more than any polynomial. <bookmark "
            "mark='c'/> One bold plan goes through the geometry and algebra of symmetry. In 2016 one version of "
            "it was shown not to work. The rest of the plan goes on."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.5), run_time=6.0)
            for mk, n_ in zip("bc", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def meta(self):
        self.ask(r"Given a truth table and a size $s$, \\ is there a circuit that small? \\ NP-complete?",
                 [r"proved", r"open"], 1,
                 say="Given a function's truth table, is there a circuit of size s? Is that problem NP-complete?",
                 reveal="Nobody knows. It's the minimum circuit size problem, at the centre of meta-complexity.")
        head = label(r"Meta-complexity", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"\textbf{MCSP}: \ given a truth table and $s$, \ is there a circuit of size $\le s$?", font_size=22,
                  color=WHITE),
            label(r"in NP \ (the circuit is the certificate); \ studied since the 1950s in the USSR \ (\textit{perebor})",
                  font_size=21, color=GREY_A),
            label('Hirahara (2022): partial MCSP is NP-hard under RANDOMIZED polynomial-time reductions', font_size=22,
                  color=HEAD),
            label('Liu--Pass (2020): OWFs $\\iff$ mild uniform-average hardness of exact $K^t$, suitable polynomial $t\\ge(1+\\epsilon)n$', font_size=22, color=YES),
            label('precise compression / time / error model matters; this equivalence does not establish public-key encryption', font_size=22, color=DATA),
            label('meta-complexity links average-case hardness and cryptography; qualifications remain essential',
                  font_size=22, color=LAM),
        ).arrange(DOWN, buff=0.32).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            
            
            "Here's a question that looks at itself. How hard is it to tell how hard something is? <bookmark "
            "mark='a'/> You get a full table of answers and a size. Is there a circuit that small? If somebody "
            "shows you one, you can check it, so it's in NP. <bookmark mark='b'/> Is it NP-complete? That's been "
            "open for decades. <bookmark mark='c'/> In 2022 Shuichi Hirahara came close: with some entries of the "
            "table left blank, and with reductions that toss coins, it's NP-hard. <bookmark mark='d'/> And "
            "there's a link to secrets. Yanyi Liu and Rafael Pass took another question: how short is the "
            "shortest program that prints this string within a time limit? It's hard for random strings exactly "
            "when some things are easy to do and hard to undo. <bookmark mark='e'/> The time limit matters there. "
            "<bookmark mark='f'/> So recognizing simplicity and keeping secrets are close relatives."
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def open_(self):
        def nest(*items, dx=1.5, dy=0.75):
            # classes inside classes, the smallest first
            g = VGroup()
            for k, (w, c) in enumerate(items):
                e = Ellipse(width=2.0 + dx * 1.5 * k, height=1.15 + dy * k, stroke_width=5, color=c, fill_color=c, fill_opacity=0.08)
                e.align_to(ORIGIN, DOWN)
                t = label(w, font_size=48, color=c).move_to([0, e.get_top()[1] - (0.57 if k == 0 else 0.38), 0])
                g.add(e, t)
            return g
        
        def circuit():
            return pix.tree(("$\\vee$", ("$\\wedge$", "$x$", "$y$"), ("$\\wedge$", "$y$", "$z$")), dx=1.0, dy=1.05, color=LAM, r=0.4, size=46)
        with self.voiceover(
            
            "So what's left to do? Plenty. <bookmark mark='a'/> P and NP. NP and coNP. P and polynomial memory. L "
            "and P. Nobody can separate a single one of these pairs. <bookmark mark='b'/> Is finding the smallest "
            "circuit NP-complete? <bookmark mark='c'/> Is there a fast method for factoring, or for telling "
            "whether two networks are the same? <bookmark mark='d'/> Where exactly does random three-SAT fall off "
            "the cliff? <bookmark mark='e'/> Could a long computation run in even less memory? <bookmark "
            "mark='f'/> Can anyone prove that a problem in NP needs more than a fixed multiple of n gates? Going "
            "from four n to five n would be news. N log n would be a revolution. <bookmark mark='g'/> And there's "
            "one for you in the exercises, with random formulas and honest error bars."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"six directions", HEAD),
                B.Panel(nest((r"L", HEAD), (r"P", YES), (r"NP", DATA), (r"PSPACE", LAM), dy=0.72), r"which of these are really different?", WHITE),
                B.Panel(B.row(pix.bits("01101001", size=64), B.arrow(), circuit(), pix.math(r"?", HEAD, 130), buff=0.5), r"is finding the smallest circuit NP-complete?", WHITE),
                B.Panel(B.row(pix.math(r"8633 = {?}\times{?}", HEAD, 110), pix.box(r"P?", YES, 90), buff=0.9), r"factoring, and graph isomorphism", WHITE),
                B.Panel(B.plot((lambda x: 1 / (1 + 2.718281828 ** (24 * (x - 0.55))), NO), w=7, h=3.0), r"random 3-SAT: where exactly is the cliff?", WHITE),
                B.Panel(B.row(B.pic("clock", 2.0), B.arrow(), B.named(pix.cells([""] * 3, color=LAM, side=0.8), r"$t^{1/2-\varepsilon}\,?$", LAM, 70), buff=0.9), r"trade time for even less memory?", WHITE),
                B.Panel(B.row(pix.math(r"5n", GREY_B, 150), B.arrow(), pix.math(r"n \log n", YES, 150), pix.math("?", HEAD, 150), buff=0.7), r"a circuit bound beyond a multiple of $n$", WHITE),
                B.Panel(B.row(B.pic("hist", 2.4), B.pic("clipboard", 2.4), buff=1.1), r"the research problem: samples, with error bars", GREY_A),
            ])
        self.clear_scene()
