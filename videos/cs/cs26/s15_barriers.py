from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right)


class Barriers(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.relativize()
        self.natural()
        self.algebrize()

    def way_in(self):
        with self.voiceover(
            "You have a heavy ring of keys and one locked door, and hours have gone by. <bookmark mark='a'/> A "
            "locksmith takes a look and says: no key of this shape will ever open that door, and I can prove it. "
            "<bookmark mark='b'/> That hurts, but it's useful. You can stop trying those keys. <bookmark "
            "mark='c'/> People working on P and NP have had that visit three times. Which keys are left?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("key + key + key > lock"), r"hours of trying"),
                B.Panel(picture("person > !key"), r"this shape never works"),
                B.Panel(picture("!key > !key"), r"stop trying those"),
                B.Panel(picture("key > ?"), r"which keys are left?"),
            ])
        self.clear_scene()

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
            
            "Here's the first visit from the locksmith. <bookmark mark='a'/> Give every machine the same magic "
            "helper, an oracle. In 1975 Baker, Gill and Solovay found one that makes P equal to NP. <bookmark "
            "mark='b'/> Then they found another that makes them different. <bookmark mark='c'/> So suppose your "
            "proof would work just as well whatever helper the machines had. It would give the same answer in "
            "both worlds, and the answers are different. So it can't work. <bookmark mark='d'/> Many of the usual "
            "arguments, such as running one machine inside another, are of exactly that kind. <bookmark "
            "mark='e'/> That includes the proof that more time gives more power. On its own it can't reach P and "
            "NP."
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
            
            
            "The second visit was about circuits. <bookmark mark='a'/> The plan was good. Show that SAT needs "
            "enormous circuits, and P and NP must be different. <bookmark mark='b'/> It had worked for weaker "
            "kinds of circuit. <bookmark mark='c'/> But those proofs shared a shape. They found a property that's "
            "quick to test on a function's full table, that plenty of functions have, and that no small circuit "
            "has. Call that a natural proof. <bookmark mark='d'/> Such a test could tell truly random functions "
            "from good imitations. <bookmark mark='e'/> And strong codes are built on imitations that no quick "
            "test can tell apart. So Razborov and Rudich showed: if such strong codes exist, no natural proof can "
            "do the job. <bookmark mark='f'/> That's an if, and it blocks only one kind of proof."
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
            
            "By the third visit, people had new keys. <bookmark mark='a'/> One is to turn logic into ordinary "
            "sums with polynomials. That got past the first barrier, and it gives the strange conversations of "
            "the next film. <bookmark mark='b'/> But in 2008 Scott Aaronson and Avi Wigderson showed that this "
            "kind of algebra isn't enough for P and NP either. <bookmark mark='c'/> So a new idea gets tested "
            "against each barrier in turn. <bookmark mark='d'/> And one key did turn. Ryan Williams started from "
            "an algorithm, and used it to prove that a very large class of problems has no small circuits of a "
            "certain shallow kind. <bookmark mark='e'/> It isn't P versus NP, but there are still ways forward."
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
