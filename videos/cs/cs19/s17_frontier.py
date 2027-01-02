from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, concept_card, grid_table, load,
                                   mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.omega()
        self.seth()
        self.lower()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "How fast can a person run a hundred metres? <bookmark mark='a'/> To show that a time is possible, "
            "somebody only has to run it. <bookmark mark='b'/> To show that a time is impossible, you'd have to "
            "speak for every runner who will ever live. <bookmark mark='c'/> It's the same with methods. A faster "
            "one just has to be found. But how do you prove there's nothing left to find?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("sneaker > clock"), r"how fast is possible?"),
                B.Panel(picture("p1 > trophy"), r"possible: one runner will do"),
                B.Panel(picture("crowd > lock"), r"impossible: speak for everyone"),
                B.Panel(picture("light_bulb vs lock"), r"found, or proved impossible?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ how fast can we multiply?", r"Are these algorithms the last word?", lit=(2024,), extra=((2015, r"edit distance and SETH"), (2019, r"$n \log n$ multiplication"),
                                                (2026, r"selected dated arithmetic bounds")), part=PART, said="Chapter sixteen. Frontier: how fast can we multiply?")

    def omega(self):
        head=label(r"Upper bounds and method barriers",font_size=35).to_edge(UP,buff=.3)
        pts=[
            concept_card("starting construction",r"powers of Coppersmith--Winograd tensors",[-3.2,1.7,0],color=DATA),
            concept_card("2015: specified generalized laser method",r"barrier $2.3078$ inside that framework",[-3.2,-.15,0],color=NO),
            concept_card("universal-method barriers",r"still tied to specified starting tensors",[3.2,-.15,0],color=NO),
            concept_card("selected arithmetic upper bounds",r"2024: $<2.371339$; Aug 2026: $<2.371177$",[3.2,1.7,0],color=YES),
            concept_card("a barrier for a method is not a lower bound for the problem",r"field, exponent, constants and crossover are separate questions",[0,-2.35,0],width=12.2,height=1.25,color=HEAD),
        ]
        with self.voiceover(
            
            "How low can omega go? Sometimes you can prove that one particular method will run out. <bookmark "
            "mark='a'/> Most of the progress since 1990 refines the same starting point, built by Coppersmith and "
            "Winograd. <bookmark mark='b'/> In 2015, Ambainis, Filmus and Le Gall showed that a broad version of "
            "this method can't get below two point three zero seven eight. <bookmark mark='c'/> Later results put "
            "similar limits on other ways of starting. But these are limits on a method. They don't say that "
            "multiplying matrices must cost that much. <bookmark mark='d'/> So the numbers can still creep down, "
            "and a new idea could go further. <bookmark mark='e'/> And whether any of it helps on a real machine "
            "is another question."
        ) as vo:
            self.play(FadeIn(head))
            for mk, p in zip("abcde", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()

    def seth(self):
        self.ask(r"Edit distance in time $n^{2 - \varepsilon}$?", [r"known", r"it would refute SETH"], 1,
                 say="Could edit distance be computed in truly subquadratic time?",
                 reveal="Only if the strong exponential time hypothesis is false, by Backurs and Indyk.")
        head=label("Conditional hardness: follow the implication",font_size=34).to_edge(UP,buff=.3)
        hypothesis=VGroup(label("SETH: the hard clause width may depend on epsilon",font_size=22,color=DATA),
            MathTex(r"\forall\varepsilon>0\ \exists k:\quad k\text{-SAT}\notin O^*(2^{(1-\varepsilon)N})",font_size=29,color=DATA)
        ).arrange(DOWN,buff=.2).move_to([0,1.95,0])
        pts=[hypothesis,
            concept_card("Backurs--Indyk reduction (2015)",r"exact edit distance in $O(n^{2-\delta})$, fixed $\delta>0$ $\Rightarrow$ SETH fails",[0,.15,0],width=11.9,height=1.3,color=NO),
            concept_card("related results",r"LCS and DTW: their own formulations",[-3.2,-1.55,0],height=1.15,color=LAM),
            concept_card("worst-case conditional evidence",r"does not time each practical pair",[3.2,-1.55,0],height=1.15,color=HEAD),
            label("approximation changes the task and its guarantees",font_size=23,color=YES).to_edge(DOWN,buff=.4),
        ]
        implication=Arrow([0,1.25,0],[0,.86,0],buff=.05,color=GREY_B)
        pts[1].add(implication)
        with self.voiceover(
            
            "Nobody has proved that edit distance needs n squared steps. But there's strong evidence. <bookmark "
            "mark='a'/> It rests on a guess called SETH, about a famous logic puzzle named SAT. Roughly, it says "
            "you can't do much better there than trying every combination. <bookmark mark='b'/> In 2015, Arturs "
            "Backurs and Piotr Indyk showed that a much faster method for edit distance would break that guess. "
            "So if you find one, you've solved something far bigger. <bookmark mark='c'/> Related problems, such "
            "as the longest shared thread of letters, have results of the same kind. <bookmark mark='d'/> "
            "<bookmark mark='e'/> If you only need a rough distance, much faster methods do exist."
        ) as vo:
            self.play(FadeIn(head))
            for mk, p in zip("abcde", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()

    def lower(self):
        head=label("State the computational model",font_size=35).to_edge(UP,buff=.3)
        pts=[
            concept_card("DFT upper bound",r"FFT: $O(n\log n)$ arithmetic operations",[-3.2,1.55,0],color=DATA),
            concept_card("bounded-coefficient linear circuits",r"Morgenstern (1973): $\Omega(n\log n)$",[3.2,1.55,0],color=YES),
            concept_card("integer multiplication",r"bit complexity differs from NumPy arithmetic counts",[-3.2,-.3,0],color=LAM),
            concept_card("unrestricted complex linear circuits",r"the bounded-coefficient proof does not settle this model",[3.2,-.3,0],color=HEAD),
        ]
        distinction=label("method theorem / conditional reduction / general lower bound: different claims",font_size=23,color=GREY_A).move_to([0,-2.4,0])
        pts[3].add(distinction)
        with self.voiceover(
            
            "And is n log n the best for the Fourier transform? It depends on what you allow. <bookmark "
            "mark='a'/> The fast transform shows that n log n is enough. It doesn't show that you can't do "
            "better. <bookmark mark='b'/> In 1973, Jacques Morgenstern proved you can't, as long as you never "
            "multiply by a large number. Without that rule, his proof falls apart. <bookmark mark='c'/> For whole "
            "numbers, people count single bits, and that's a different game again. <bookmark mark='d'/> So keep "
            "three things apart: a limit on one method, a limit that rests on a guess, and a limit on everything. "
            "For the transform, nobody has the third."
        ) as vo:
            self.play(FadeIn(head))
            for mk, p in zip("abcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()

    def open_(self):
        head=label("Open questions: specify the objective",font_size=35).to_edge(UP,buff=.3)
        qs=VGroup(
            concept_card("matrix multiplication",r"$\omega$ over which field? At which practical size?",[-3.2,1.5,0],color=DATA),
            concept_card("exact edit distance",r"truly subquadratic worst case, or hardness without SETH?",[3.2,1.5,0],color=LAM),
            concept_card("DFT linear circuits over the complex numbers",r"must unrestricted coefficients still cost $\Omega(n\log n)$?",[-3.2,-.6,0],color=HEAD),
            concept_card("greedy rules",r"which objective, weights and independence structure?",[3.2,-.6,0],color=YES),
        )
        star=label(r"$\bigstar$ the circuit-model question is open; no supplied solution",font_size=23,color=HEAD).to_edge(DOWN,buff=.5)
        with self.voiceover(
            
            "So these are still open. <bookmark mark='a'/> How low is the exponent for multiplying matrices, and "
            "will the best methods ever pay on a real machine? <bookmark mark='b'/> Can edit distance be found "
            "much faster than n squared? If not, can anyone prove it without leaning on a guess? <bookmark "
            "mark='c'/> Does the Fourier transform really need n log n steps, if you may multiply by anything you "
            "like? <bookmark mark='d'/> And where exactly does greedy work? Matroids settle that for picking the "
            "heaviest group. Greedy is used for much more. <bookmark mark='e'/> The starred problem in the notes "
            "is the one about the transform. There's no answer at the back."
        ) as vo:
            self.play(FadeIn(head))
            for mk, q in zip("abcd", qs):
                vo.wait_until(mk)
                self.play(FadeIn(q))
            vo.wait_until("e")
            self.play(FadeIn(star))
        self.wait(0.3)
        self.clear_scene()
