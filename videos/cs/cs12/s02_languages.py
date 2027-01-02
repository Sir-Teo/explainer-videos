from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, load, region, tree)


class Languages(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.sets()
        self.recognize()
        self.memory()

    def way_in(self):
        with self.voiceover(
            "Somebody knocks on your door, over and over. Was the number of knocks even? <bookmark mark='a'/> You "
            "can tell with a single light switch. Flip it at every knock. <bookmark mark='b'/> Now there are long "
            "knocks and short ones. Were there as many of each? <bookmark mark='c'/> One switch won't do any "
            "more. So how much do you have to remember, to answer a yes-or-no question?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("hand > door"), r"an even number of knocks?"),
                B.Panel(B.row(pix.switch(0, 1.3), B.arrow(), pix.switch(1, 1.3), B.arrow(), pix.switch(0, 1.3), buff=0.6), r"one switch is enough"),
                B.Panel(B.row(B.say_(r'long', '#5AC8FA', 110), B.say_(r'='), B.say_(r'short', '#FFD166', 80), B.say_(r'?', '#FFFFFF', 130), buff=0.5), r"as many of each?"),
                B.Panel(picture("brain > ?"), r"how much must you remember?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Languages as sets of strings", r"What does it mean to recognize a language?", lit=(1956,), extra=((1956, r"Chomsky: \ three models of language"),), part=PART, said="Chapter one. Languages as sets of strings.")

    def sets(self):
        with self.voiceover("A formal language is a set of strings. <bookmark mark='a'/> First fix a finite alphabet, such as zero and one. A string is a finite sequence of symbols; epsilon is the empty string. A language may contain finitely or infinitely many strings. <bookmark mark='b'/> Examples include binary multiples of three, balanced parentheses, equal runs of a's and b's, and palindromes. <bookmark mark='c'/> A programming language also has a syntactic language: strings admitted by its grammar. The Job is such a Pebble program; a missing parenthesis may break its syntax. Type rules and other semantic checks impose additional conditions, beyond what this parser establishes.") as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(Ellipse(width=5.4, height=3.0, stroke_width=6, color=HEAD), buff=0).add(*[pix.mono(s, YES, 56).move_to(p) for s, p in (("0", [-1.5, 0.5, 0]), ("11", [0, 0.8, 0]), ("110", [1.2, 0, 0]), ("1001", [-0.5, -0.6, 0]))]), r"a language is a set of strings", HEAD),
                B.Panel(B.row(pix.cells(("0", "1"), color=DATA, side=1.3, size=70), B.arrow(), pix.mono("0110", YES, 100), pix.math(r"\varepsilon", GREY_A, 150), buff=0.9), r"an alphabet; strings; and the empty one", GREY_A),
                B.Panel(pix.over(*[B.row(label(n, font_size=52, color=c), pix.mono(s, c, 64), pix.tick(0.55), pix.mono(b, GREY_B, 64), pix.cross(0.55), buff=0.5) for n, s, b, c in ((r"multiples of 3", "1001", "111", DATA), (r"balanced", "(())()", "(()", CTRL), (r"palindromes", "abba", "abab", FUNC))], buff=0.45), r"some strings are in, and some are not", WHITE),
                B.Panel(B.row(B.pic("code_page", 2.4), pix.tick(1.0), pix.mono("fn f( {", GREY_B, 84), pix.cross(1.0), buff=0.7), r"Pebble programs are a language too", YES),
            ])
        self.clear_scene()

    def recognize(self):
        head = label(r"Recognizing, \ and parsing", font_size=36).to_edge(UP, buff=0.35)
        inp = Text("id + id * id", font="DejaVu Sans Mono", font_size=26, color=CODE)
        rec = region(2.6, 1.0, r"recognizer", DATA, font_size=24)
        yes = label(r"yes", font_size=30, color=YES)
        row1 = VGroup(inp.copy(), Arrow(LEFT, RIGHT, color=GREY_B), rec, Arrow(LEFT, RIGHT, color=GREY_B),
                      yes).arrange(RIGHT, buff=0.3).shift(UP * 1.4)
        par = region(2.6, 1.0, r"parser", YES, font_size=24)
        t = tree(("E", [("E", [("T", [("F", ["id"])])]), "+", ("T", [("T", [("F", ["id"])]), "*", ("F", ["id"])])]),
                 dx=0.62, dy=0.55, font_size=17).scale(0.95)
        row2 = VGroup(inp.copy(), Arrow(LEFT, RIGHT, color=GREY_B), par, Arrow(LEFT, RIGHT, color=GREY_B),
                      t).arrange(RIGHT, buff=0.3).shift(DOWN * 1.4)
        n1 = label(r"a decision: \ is the string in the language?", font_size=20, color=DATA).next_to(row1, DOWN,
                                                                                                   buff=0.25)
        n2 = label(r"a structure: \ \textit{how} is it in the language? \ ($\times$ binds tighter than $+$)",
                   font_size=20, color=YES).next_to(row2, DOWN, buff=0.25)
        with self.voiceover("There are two things we might want to do with a language. <bookmark mark='a'/> A recognizer answers a yes-or-no question: is this string in the language? <bookmark mark='b'/> A parser does more: it says how the string belongs, by building its structure. For this expression, the tree says that the multiplication happens first, and the addition last. A compiler needs the tree; but recognizing comes first, and it is already deep.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(row1), FadeIn(n1), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(row2), FadeIn(n2))
        self.wait(0.3)
        self.clear_scene()

    def memory(self):
        self.ask(r"Recognize binary numbers divisible by 3, \\ one bit at a time. What must you remember?",
                 [r"the whole number so far", r"just the remainder: one of 3 states", r"the last bit"], 1,
                 say="Read a binary number one bit at a time and decide whether it's divisible by three. What must you "
                     "remember?",
                 reveal="Only the remainder so far: three states, however long the number.")
        head = label(r"How much memory does a recognizer need?", font_size=34).to_edge(UP, buff=0.35)
        rungs = [
            (r"a fixed, \ finite memory", r"a finite automaton", r"divisible by 3", DATA),
            (r"plus one stack", r"a pushdown automaton", r"balanced parentheses, \ $a^n b^n$", CTRL),
            (r"plus memory proportional to the input", r"a linear-bounded automaton", r"$a^n b^n c^n$", YES),
            (r"unlimited memory", r"a Turing machine \ (Part 1)", r"anything computable", FUNC),
        ]
        g = VGroup()
        for k, (mem, mach, ex, c) in enumerate(rungs):
            box_ = Rectangle(width=11.5, height=0.85, stroke_color=c, stroke_width=1.8, fill_color=c,
                             fill_opacity=0.08 + 0.04 * k)
            t = VGroup(label(mem, font_size=20, color=c), label(mach, font_size=20, color=GREY_A),
                       label(ex, font_size=19, color=GREY_B))
            t[0].move_to(box_.get_left() + RIGHT * 0.3, aligned_edge=LEFT)
            t[1].move_to(box_.get_center() + RIGHT * 0.3)
            t[2].move_to(box_.get_right() + LEFT * 0.3, aligned_edge=RIGHT)
            g.add(VGroup(box_, t))
        g.arrange(UP, buff=0.12).next_to(head, DOWN, buff=0.55)
        theme = label(r"the theme of this part: \ \textit{what a machine can recognize depends on what it can "
                      r"remember}", font_size=22, color=HEAD).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "So how much must each machine remember? <bookmark mark='a'/> For multiples of three, just the "
            "remainder so far. That's one of three things, however long the number gets. <bookmark mark='b'/> For "
            "brackets inside brackets, it has to keep count of how many are open, and there's no limit to that. A "
            "pile, called a stack, is enough. <bookmark mark='c'/> Some questions need scratch paper as long as "
            "the input. And a Turing machine may use as much paper as it likes. <bookmark mark='d'/> Each kind of "
            "memory goes with a kind of language. Noam Chomsky's hierarchy lines them up. More memory lets you "
            "recognize more, though with the most powerful one you may wait for ever.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            for mk, r in zip('abc', g):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
                if mk == 'a':
                    vo.wait_until(mk)
            self.play(FadeIn(g[3], shift=UP * 0.1))
            vo.wait_until('d')
            self.play(FadeIn(theme))
        self.wait(0.3)
        self.clear_scene()
