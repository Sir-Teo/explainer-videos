from __future__ import annotations

from explainer import storyboard as SB
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, big, load, mono, words)


class Splitting(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.mitm()
        self.roots()

    def way_in(self):
        with self.voiceover(
            "A bicycle lock has six wheels, so there are a million codes to try. <bookmark mark='a'/> Now suppose "
            "it clicked as soon as the first three wheels were right. <bookmark mark='b'/> A thousand tries for "
            "the first half, a thousand for the second, and it's open. Two thousand instead of a million. "
            "<bookmark mark='c'/> Most puzzles don't click. Can you still win by cutting one down the middle?"
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(SB.row(SB.pic('lock', 2.4), SB.say_(r'1{,}000{,}000', '#FF7A7A', 110), buff=0.9), r"six wheels, a million codes"),
                SB.Panel(SB.row(pix.cells(tuple('407'), color='#4CD98A', lit=(0,1,2), side=1.1, size=60), pix.cells(tuple('???'), color='#9AA4B2', side=1.1, size=60), buff=0.3), r"click! the first half is right"),
                SB.Panel(SB.row(SB.say_(r'1{,}000 + 1{,}000', '#4CD98A', 130)), r"two thousand tries"),
                SB.Panel(picture("snip > maze"), r"can you cut any puzzle in half?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Meet in the middle and square roots", r"What do you gain by cutting a problem in "
                            r"two unequal ways?", lit=(1974,), extra=((1974, r"Horowitz--Sahni"),), part=PART, said="Chapter eight. Meet in the middle, and square roots.")

    def mitm(self):
        self.ask(r"Subset sum on 40 numbers. Brute force: $2^{40}$. \\ Meet in the middle?",
                 [r"still $2^{40}$", r"about $2^{20}$, times a log", r"$40^2$"], 1,
                 say="Subset sum on forty numbers takes two to the forty by brute force. What does meeting in the middle cost?",
                 reveal="About two to the twenty for each half, plus a sorted merge.")
        d = load("split")
        head = label(r"Meet in the middle", font_size=34).to_edge(UP, buff=0.3)
        L = Rectangle(width=4.6, height=1.5, stroke_color=DATA, stroke_width=2).set_fill(DATA, 0.15)
        R = Rectangle(width=4.6, height=1.5, stroke_color=LAM, stroke_width=2).set_fill(LAM, 0.15)
        VGroup(L, R).arrange(RIGHT, buff=1.0).next_to(head, DOWN, buff=0.6)
        lt = label(r"first half: \ all $2^{n/2}$ subset sums", font_size=21, color=DATA).move_to(L)
        rt = label(r"second half: \ all $2^{n/2}$ sums, \ \textbf{sorted}", font_size=21, color=LAM).move_to(R)
        arrow = Arrow(L.get_right(), R.get_left(), buff=0.1, color=YES)
        al = label(r"for each $s$: \ binary-search $t - s$", font_size=19, color=YES).next_to(VGroup(L, R), UP, buff=0.1)
        notes = VGroup(
            label(r"\textbf{subset sum}: \ does some subset of $n$ numbers add up to $t$? \ NP-complete \ (Part 26)",
                  font_size=22, color=WHITE),
            label(r"try every subset: \ $2^n$; \ meet in the middle \ (Horowitz and Sahni, 1974): \ "
                  r"$O(2^{n/2} \cdot n)$", font_size=22, color=YES),
            label(rf"$n = {d['n']}$: \ {words(d['brute_sums'])} sums by brute force \ ({d['brute_s'] * 1000:.0f} ms), \ "
                  rf"{words(d['mitm_work'])} generated sums + search calls \ ({d['mitm_s'] * 1000:.1f} ms) \\ excludes sorting/comparison/bit-operation counts; \ both find it",
                  font_size=22, color=HEAD),
            label(rf"$n = 40$: \ {big(d['n40_brute'])} subsets, \ against {big(d['n40_mitm'])} sums: \ the square root "
                  r"of an exponential", font_size=22, color=YES),
            label(r"the same idea: \ baby-step giant-step \ (Part 30), \ double encryption \ (Part 29), \ bidirectional search",
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.24).next_to(VGroup(L, R), DOWN, buff=0.5)
        with self.voiceover(
            
            "Here is a puzzle with no click. From a pile of numbers, can you pick some that add up to exactly "
            "this total? <bookmark mark='a'/> The plain way is to try every possible handful. <bookmark "
            "mark='b'/> Instead, split the pile in two. Write down every total the first half can make, and every "
            "total the second half can make, and sort one list. Then for each total on the left, look for the one "
            "on the right that completes it. <bookmark mark='c'/> With twenty numbers, both ways agree. <bookmark "
            "mark='d'/> With forty, two million totals replace a trillion handfuls. You pay in memory, because "
            "those lists have to be stored. <bookmark mark='e'/> Searching a maze from both ends at once uses the "
            "same idea."
        ) as vo:
            self.play(FadeIn(head), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(Indicate(notes[0], color=WHITE, scale_factor=1.02))
            vo.wait_until("b")
            self.play(FadeIn(L), FadeIn(R), FadeIn(lt), FadeIn(rt), GrowArrow(arrow), FadeIn(al), FadeIn(notes[1]))
            for mk, n_ in zip("cde", notes[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def roots(self):
        d = load("split")
        head = label(r"Square-root decomposition, \ and Mo's order", font_size=32).to_edge(UP, buff=0.35)
        B = 8
        n = 64
        bw = 0.17
        cells = VGroup(*[Rectangle(width=bw, height=0.4, stroke_color=GREY_D, stroke_width=0.6) for _ in range(n)])
        cells.arrange(RIGHT, buff=0).move_to(UP * 1.7)
        blocks = VGroup(*[Rectangle(width=B * bw, height=0.62, stroke_color=HEAD, stroke_width=2).move_to(
            VGroup(*cells[b * B:(b + 1) * B])) for b in range(n // B)])
        l, r = 11, 52
        used = VGroup()
        for i in range(l, r + 1):
            if i // B == l // B or i // B == r // B:
                used.add(cells[i].copy().set_fill(DATA, 0.6))
        for b in range(l // B + 1, r // B):
            used.add(blocks[b].copy().set_fill(HEAD, 0.35))
        notes = VGroup(
            label(r"cut the array into $\sqrt n$ blocks of $\sqrt n$, \ and keep each block's total", font_size=22,
                  color=HEAD),
            label(rf"a range: \ whole blocks in the middle, \ single elements at the ends: \ $O(\sqrt n)$ \ (here "
                  rf"{d['sqrt_touched']} steps for a range of {8641 - 137 + 1:,} in {d['sqrt_B']}-blocks)", font_size=22,
                  color=DATA),
            label(r"crude, \ but it handles operations no tree handles neatly", font_size=22, color=GREY_A),
            label(r"\textbf{Mo's order}: \ answer offline queries sorted by $(\lfloor l/\sqrt n \rfloor, r)$, \ moving "
                  r"two pointers", font_size=22, color=LAM),
            label(rf"{words(d['mo_q'])} distinct-count queries on an array of {words(d['mo_n'])} elements \\ "
                  rf"{words(d['mo_moves'])} pointer moves; \ {words(d['mo_naive'])} elements scanned range by range",
                  font_size=22, color=YES),
        ).arrange(DOWN, buff=0.24).next_to(blocks, DOWN, buff=0.5)
        with self.voiceover(
            
            "There's a rougher way to cut. <bookmark mark='a'/> Divide a long row into blocks, about square root "
            "of n in each, and keep the total of every block. <bookmark mark='b'/> To add up a range, take the "
            "whole blocks in the middle and the loose ends one by one. <bookmark mark='c'/> It isn't as fast as a "
            "tree, but it's easy to write, and it can handle questions that a tree can't. <bookmark mark='d'/> If "
            "all the questions are known in advance, you can also answer them in a clever order, so that each is "
            "close to the one before. That's called Mo's algorithm. <bookmark mark='e'/> We tried it on twenty "
            "thousand questions of the form: how many different values are in this range? A separate method "
            "confirmed every answer."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cells))
            vo.wait_until("a")
            self.play(FadeIn(blocks), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(used), FadeIn(notes[1]))
            for mk, n_ in zip("cde", notes[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()
