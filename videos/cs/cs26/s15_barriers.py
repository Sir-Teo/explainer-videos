from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right)


class Barriers(WatchScene):
    def construct(self):
        self.card()
        self.relativize()
        self.natural()
        self.algebrize()

    def card(self):
        self.chapter(14, r"Why it is hard", r"Why haven't fifty years of attacks worked?", lit=(1975, 2008), extra=((1975, r"Baker--Gill--Solovay"), (1994, r"natural proofs"), (2008, r"algebrization")), part=PART, said="Chapter fourteen. Why it is hard.")

    def relativize(self):
        self.ask(r"A proof technique that works relative to every oracle. \\ Can it settle P versus NP?", [r"yes", r"no"],
                 1,
                 say="Suppose a proof works the same whatever oracle the machines can consult. Could it settle P versus NP?",
                 reveal="No: some oracles make P equal NP, others separate them. That's the relativization barrier.")
        head = label(r"Barrier 1: \ relativization", font_size=34).to_edge(UP, buff=0.35)
        two = VGroup()
        for nm, eq, col, why in ((r"oracle $A$", r"$\mathrm{P}^A = \mathrm{NP}^A$", YES,
                                  r"$A$ = a PSPACE-complete problem: \\ both sides become PSPACE"),
                                 (r"oracle $B$", r"$\mathrm{P}^B \ne \mathrm{NP}^B$", NO,
                                  r"$B$ built by diagonalization, \\ hiding strings no fast machine can find")):
            box_ = RoundedRectangle(width=5.4, height=2.4, corner_radius=0.15, stroke_color=col, fill_color=BG,
                                    fill_opacity=1)
            t = VGroup(label(nm, font_size=22, color=GREY_A), label(eq, font_size=30, color=col),
                       label(why, font_size=19, color=WHITE)).arrange(DOWN, buff=0.2).move_to(box_)
            two.add(VGroup(box_, t))
        two.arrange(RIGHT, buff=0.6).next_to(head, DOWN, buff=0.5)
        lines = VGroup(
            label(r"Baker, \ Gill and Solovay \ (1975): \ both oracles exist", font_size=22, color=WHITE),
            label('many standard diagonal / simulation arguments relativize; no claim about every use of these tools',
                  font_size=22, color=DATA),
            label(r"so no such proof can settle P vs NP: \ it would have to give the same answer for $A$ and $B$",
                  font_size=22, color=NO),
            label(r"the hierarchy theorems of chapter 2 relativize: \ that is why they cannot reach NP", font_size=22,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.25).next_to(two, DOWN, buff=0.5)
        with self.voiceover(
            "Some theorems constrain possible proof techniques. <bookmark mark='a'/> Baker, Gill and Solovay constructed an oracle relative to which P equals NP. A PSPACE-complete oracle makes both sides equal PSPACE. <bookmark mark='b'/> They also constructed an oracle relative to which P differs from NP. <bookmark mark='c'/> An argument that remains valid with every oracle cannot decide the unrelativized question, because it would give the same answer in these incompatible worlds. <bookmark mark='d'/> Many standard simulation and diagonal arguments relativize in this sense; this is not a claim about every possible use of those tools. <bookmark mark='e'/> Time hierarchy results survive relativization and separate appropriate time classes. They do not by themselves separate P from NP."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(two[0]), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(two[1]))
            for mk, ln in zip("cde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def natural(self):
        def circuit():
            # a small circuit: gates on wires
            t = pix.tree(("$\\vee$", ("$\\wedge$", "$x$", "$y$"), ("$\\wedge$", "$y$", "$z$")), dx=1.15, dy=1.15, color=LAM, r=0.42, size=48)
            return t
        with self.voiceover(
            "Circuit lower bounds face another barrier. <bookmark mark='a'/> A superpolynomial circuit lower bound for SAT would imply P differs from NP, and in fact the stronger statement that NP is not contained in P over poly. <bookmark mark='b'/> Strong results exist for restricted models, including parity against constant-depth AND-OR circuits and clique against monotone circuits. <bookmark mark='c'/> A natural property is constructive in polynomial time in the FULL truth-table length, holds for a sufficiently large fraction of truth tables, and is useful against the specified small circuits. All three conditions matter. <bookmark mark='d'/> Such a test can distinguish genuinely random functions from suitably secure pseudorandom functions. <bookmark mark='e'/> Under a sufficiently strong quantitative pseudorandomness assumption, Razborov and Rudich rule out natural properties proving the targeted general circuit bounds. Ordinary one-way-function existence alone is not the stated quantitative hypothesis. <bookmark mark='f'/> This is a conditional barrier to a class of circuit arguments, not a theorem excluding every proof of P differs from NP."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("maze", 2.8), pix.math(r"2", NO, 200), buff=1.0), r"the second barrier", HEAD),
                B.Panel(B.row(pix.box(r"SAT", NO, 76), B.arrow(), circuit(), buff=0.7), r"the plan: show SAT needs huge circuits", WHITE),
                B.Panel(B.row(pix.box(r"parity", YES, 60), pix.box(r"clique", YES, 60), pix.tick(1.1), buff=0.6), r"it worked, for weak kinds of circuit", YES),
                B.Panel(pix.over(*[label(w, font_size=68, color=DATA) for w in (r"easy to test on a truth table", r"true of many functions", r"false of every small circuit")], buff=0.45, align=LEFT), r"what makes a proof ``natural''", DATA),
                B.Panel(B.row(B.named(B.pic("dice", 1.8), r"random", GREY_A, 48), pix.math(r"\neq", HEAD, 150), B.named(D.gear(0.9, color=HEAD), r"pseudorandom", GREY_A, 48), buff=1.0), r"such a test could tell these apart", HEAD),
                B.Panel(B.row(B.pic("lock", 2.2), B.arrow(), B.crossed(pix.box(r"natural proof", GREY_B, 60)), buff=0.7), r"if strong ciphers exist, no such proof does", NO),
                B.Panel(B.row(pix.box(r"natural", NO, 60), pix.cross(0.9), pix.box(r"something else", YES, 60), pix.math(r"?", HEAD, 130), buff=0.5), r"a barrier to one kind of proof, not to all", LAM),
            ])
        self.clear_scene()

    def algebrize(self):
        with self.voiceover(
            "Arithmetization escapes some relativization limits. <bookmark mark='a'/> The interactive-proof results in Part 27 turn Boolean computations into low-degree polynomial questions. <bookmark mark='b'/> Aaronson and Wigderson formalized a stronger limitation called algebrization, showing that important algebraic techniques still do not settle P versus NP. <bookmark mark='c'/> A proposed argument must be assessed against the precise barrier it encounters. Calling a proof simultaneously nonrelativizing, nonnatural and nonalgebrizing is only shorthand, with the natural-proof claim conditional and circuit-specific. <bookmark mark='d'/> Williams's algorithm-to-lower-bound method proves that NEXP has no polynomial-size, nonuniform, constant-depth ACC-zero circuit family. The permitted gates and depth are part of the statement. <bookmark mark='e'/> These results supply new methods, without resolving the central P versus NP question."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("maze", 2.8), pix.math(r"3", NO, 200), buff=1.0), r"the third barrier", HEAD),
                B.Panel(B.row(pix.math(r"x \wedge \neg y", DATA, 120), B.arrow(), pix.math(r"x(1-y)", YES, 140), buff=0.7), r"turn logic into polynomials", YES),
                B.Panel(B.row(pix.math(r"x(1-y)", GREY_B, 120), B.arrow(), B.crossed(pix.math(r"\mathsf{P}\text{ vs }\mathsf{NP}", GREY_B, 100)), buff=0.8), r"2008: that is not enough either", NO),
                B.Panel(B.row(*[pix.box(str(k), NO, 80, w=1.4, h=1.8) for k in (1, 2, 3)], B.arrow(), B.pic("clipboard", 2.2), buff=0.5), r"test a proof against each barrier, exactly", HEAD),
                B.Panel(pix.math(r"\mathsf{NEXP} \not\subseteq \mathsf{ACC}^0", DATA, 160), r"Williams, 2011: a bound from an algorithm", DATA),
                B.Panel(B.row(D.wrench(2.2), pix.math(r"\mathsf{P} \overset{?}{=} \mathsf{NP}", GREY_A, 140), buff=1.1), r"new tools; the question still stands", GREY_A),
            ])
        self.clear_scene()
