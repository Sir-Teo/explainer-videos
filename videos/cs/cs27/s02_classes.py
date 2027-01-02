from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, sci)


class Classes(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.kinds()
        self.amplify()
        self.adleman()

    def way_in(self):
        with self.voiceover(
            "Does the soup need salt? You don't drink the whole pot to find out. One spoonful will do, if you've "
            "stirred it. <bookmark mark='a'/> It might mislead you, so you take a few more. <bookmark mark='b'/> "
            "A computer can work like that as well: toss a coin, look in a few places, and answer. <bookmark "
            "mark='c'/> How often will it be wrong, and how sure can you make it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("teacup + salt > ?"), r"one spoonful will do"),
                B.Panel(B.say_(r"salty? \ salty? \ fine","#4ADE80",84), r"a few more, to be sure"),
                B.Panel(picture("coin > laptop"), r"a computer can gamble too"),
                B.Panel(picture("laptop > gauge_face"), r"how sure can it get?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Randomized classes", r"What can an algorithm with coins decide?", lit=(1977, 1983), extra=((1977, r"Gill"), (1978, r"Adleman"), (1983, r"Sipser--G\'acs--Lautemann")), part=PART, said="Chapter one. Randomized classes.")

    def kinds(self):
        self.wrong_idea(r"randomized algorithms are unreliable guesses",
                        r"their error can be made smaller than a hardware fault, \\ and may not add power at all",
                        narration="A common belief: an algorithm that flips coins is a guess, and can't be trusted.",
                        right_narration="In fact its error can be driven below the chance of a hardware fault. And many "
                                        "believe randomness adds no power at all: P may equal BPP.")
        self.clear_scene()
        head = label(r"Four ways to use coins \ (Gill, 1977)", font_size=34).to_edge(UP, buff=0.35)
        rows = [[r"\textbf{RP}", r"never wrong on \textbf{no}; \ says yes with probability $\ge \tfrac12$ on yes",
                 r"compositeness \ (Miller--Rabin, \ Part 20)"],
                [r"\textbf{coRP}", 'never wrong on yes; rejects no with probability $\\ge \\tfrac12$', r"primality, \ the same test read backwards"],
                [r"\textbf{ZPP}", 'zero error; expected polynomial time on every input', r"Las Vegas: \ quicksort with "
                 r"random pivots"],
                [r"\textbf{BPP}", r"wrong with probability $\le \tfrac13$ \ on every input", r"polynomial identity "
                 r"testing \ (Part 20)"]]
        tab = grid_table([r"class", r"guarantee", r"example"], rows, widths=[1.6, 6.4, 4.8], row_h=0.62, font_size=20,
                         mono_cols=(), colors=[[DATA, WHITE, GREY_A], [LAM, WHITE, GREY_A], [YES, WHITE, GREY_A],
                                               [HEAD, WHITE, GREY_A]])
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label(r"$\mathrm{P} \subseteq \mathrm{ZPP} = \mathrm{RP} \cap \mathrm{coRP} \subseteq \mathrm{BPP}"
                  r"\subseteq \mathrm{PSPACE}$", font_size=26, color=WHITE),
            label(r"``on every input'': \ the probability is over the coins, \ never over a random input", font_size=21,
                  color=NO),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "Let's sort the gamblers by the mistakes they can make. <bookmark mark='a'/> The first kind never "
            "says yes when the answer is no. But it may miss a true yes, up to half the time. That's RP. "
            "<bookmark mark='b'/> Its mirror image never misses a yes, and may be fooled by a no. <bookmark "
            "mark='c'/> The third kind never makes a mistake at all, but sometimes it needs a long time. "
            "<bookmark mark='d'/> The fourth kind can be wrong either way, as long as it's right two times in "
            "three. That's BPP, the class people mean by fast with coins. <bookmark mark='e'/> Here's how they "
            "nest. Plain P sits inside them all. <bookmark mark='f'/> And the luck is only in the coins. The "
            "question itself may be as nasty as anyone likes."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            for mk, r in zip("abcd", tab.cells[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(VGroup(*r)))
            for mk, n_ in zip("ef", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def amplify(self):
        self.ask(r"An algorithm is right with probability $2/3$. \\ Run it $k$ times, take the majority. The error...",
                 [r"stays near $1/3$", r"falls like $1/k$", r"falls exponentially in $k$"], 2,
                 say="An algorithm is right two times in three. Run it k times and take the majority vote. What happens to the error?",
                 reveal="It falls exponentially in k. A few hundred runs beat the chance of a cosmic ray flipping a bit.")
        a = load("amplify")
        head = label(r"Amplification: \ repeat and vote", font_size=34).to_edge(UP, buff=0.35)
        rows = [[str(r["k"]), f"{r['error']:#.3g}" if r["error"] > 1e-4 else rf"${sci(r['error'], 2)}$"]
                for r in a["rows"]]
        tab = grid_table([r"runs $k$", r"error of the majority"], rows, widths=[1.8, 3.6], row_h=0.4, font_size=20,
                         mono_cols=(), colors=[[WHITE, YES]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=1.2)
        notes = VGroup(
            label(r"each run errs with probability $\tfrac13$, \ independently", font_size=21, color=WHITE),
            label('the binomial tail, evaluated numerically; exact rational cross-check',
                  font_size=21, color=DATA),
            flush(r"Chernoff: \ error $\le e^{-k/18}$: \ exponentially small \\ (the tail bounds of "
                  r"\textit{AI, Built} Part 5)", font_size=21, color=HEAD),
            flush(r"so ``$\tfrac13$'' is arbitrary: \ any constant below $\tfrac12$ \\ defines the same class",
                  font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(tab, RIGHT, buff=0.8).align_to(tab, UP)
        fit_right(notes)
        with self.voiceover(
            
            "So what if it's wrong one time in three? <bookmark mark='a'/> Ask it again and again, with fresh "
            "coins each time, and go with the majority. <bookmark mark='b'/> These are the exact chances that the "
            "majority is wrong. <bookmark mark='c'/> There's a simple rule that bounds them: the error is at most "
            "e to the minus k over eighteen, for k runs. <bookmark mark='d'/> So every few dozen runs cut the "
            "error by the same factor, and you can have it as small as you like. It only works if the runs are "
            "independent, and if each one is clearly better than a guess."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab), FadeIn(notes[0]))
            for mk, n_ in zip("bcd", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def adleman(self):
        a = load("amplify")["adleman"]
        head = label(r"Adleman \ (1978): \ BPP $\subseteq$ P/poly", font_size=34).to_edge(UP, buff=0.35)
        rows = [[str(r["n"]), str(r["runs"]), rf"${sci(r['error'], 2)}$", rf"{r['union']:.2f}"] for r in a]
        tab = grid_table([r"input length $n$", r"runs", r"error per input", r"$2^n \times$ error"], rows,
                         widths=[2.6, 1.6, 2.6, 2.4], row_h=0.42, font_size=20, mono_cols=(),
                         colors=[[WHITE, DATA, YES, HEAD]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        lines = VGroup(
            label(r"amplify until the error on each input is below $2^{-(n+1)}$", font_size=22, color=WHITE),
            label(r"there are $2^n$ inputs: \ the chance that a random coin string fails \textbf{any} of them is "
                  r"below $\tfrac12$ \ (union bound)", font_size=22, color=DATA),
            label(r"so some \textbf{single} string of coins works for every input of length $n$", font_size=22,
                  color=YES),
            label(r"hard-wire it: \ a polynomial-size circuit for each $n$, \ no coins at all", font_size=22,
                  color=HEAD),
            label(r"Sipser, \ G\'acs, \ Lautemann \ (1983): \ BPP $\subseteq \Sigma_2 \cap \Pi_2$, \ inside the "
                  r"hierarchy of Part 26", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "Now a lovely argument by Leonard Adleman. It gets rid of the coins. <bookmark mark='a'/> Repeat "
            "until the chance of failing on any one input is tiny, less than one in two to the n plus one. "
            "<bookmark mark='b'/> There are two to the n inputs of length n. Add up all those tiny chances, and "
            "the total is still less than a half. <bookmark mark='c'/> So some single list of coin tosses never "
            "fails, whatever the input. It has to exist. <bookmark mark='d'/> Build that lucky list into the "
            "program, one for each length. We don't know how to find it, but it's there. <bookmark mark='e'/> So "
            "every problem you can solve fast with coins also has small circuits without any."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, ln in zip("abcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
