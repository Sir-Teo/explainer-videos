from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, load, region)


def mod3_diagram():
    return StateDiagram({"0": (-3.2, 0), "1": (0, 0), "2": (3.2, 0)},
                        [("0", "0", "0", LEFT), ("0", "1", "1", 0.5), ("1", "0", "1", 0.5), ("1", "2", "0", 0.5),
                         ("2", "1", "0", 0.5), ("2", "2", "1", RIGHT)], radius=0.5, accept=("0",), font_size=28,
                        edge_font=22)


class Regex(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.operations()
        self.dfa()
        self.plan()

    def way_in(self):
        with self.voiceover(
            "There's a phone number somewhere in this pile of old letters. You don't know the number. <bookmark "
            "mark='a'/> But you'd know it if you saw it: some digits, perhaps a dash, and more digits. <bookmark "
            "mark='b'/> You aren't looking for a word. You're looking for a shape. <bookmark mark='c'/> How do "
            "you describe a shape of text to a machine?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("envelope*6"), r"a number, somewhere in here"),
                B.Panel(B.say_(r'555 -- 0142', '#FFD166', 140), r"you'd know it if you saw it"),
                B.Panel(pix.cells(('9', '9', '9', '-', '9', '9', '9', '9'), lit=(3,), side=1.0, size=52), r"a shape, and not a word"),
                B.Panel(B.row(B.pic('speech', 2.2), B.arrow(), B.pic('robot_head', 2.4), buff=0.6), r"how do you say that?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Regular expressions and automata", r"Which patterns can a finite machine match?", lit=(1951, 1959), extra=((1951, r"Kleene: \ regular events"),
                                                     (1959, r"Rabin and Scott: \ finite automata")), part=PART, said="Chapter two. Regular expressions and automata.")

    def operations(self):
        with self.voiceover(
            "Three ways of putting patterns together are enough. Stephen Kleene found them. "
            "<bookmark mark='a'/> This one or that one. This one and then that one. And this one as "
            "many times as you like, even none at all, which is written with a star. "
            "<bookmark mark='b'/> Everything else you may have seen, the plus, the question mark, "
            "the square brackets and the dot, is shorthand for those three. Real tools also add "
            "things that go beyond them, and we'll come to that. <bookmark mark='c'/> You can "
            "describe words that end in a b b, or names in a program. You can even describe the "
            "binary numbers that divide by three. Ours lets you write zeros in front, and takes an "
            "empty page to mean zero.") as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[pix.mono(t, HEAD, 130) for t in ("r|s", "rs", "r*")], buff=1.4), r"three operations: Kleene, 1951", HEAD),
                B.Panel(B.row(B.named(pix.math(r"r \cup s", HEAD, 110), r"either", GREY_A, 56), B.named(pix.cells(("$r$", "$s$"), color=HEAD, side=1.2, size=64), r"one, then the other", GREY_A, 56), B.named(pix.cells(("$r$", "$r$", "$r$"), color=HEAD, side=1.2, size=64), r"any number", GREY_A, 56), buff=1.0), r"or, then, again and again", GREY_A),
                B.Panel(pix.over(*[B.row(pix.mono(a, CODE, 84), pix.math("=", GREY_B, 90), pix.mono(b, HEAD, 84), buff=0.7) for a, b in (("r+", "rr*"), ("[abc]", "a|b|c"))], buff=0.6), r"the rest are shorthands", CODE),
                B.Panel(pix.over(*[B.row(pix.mono(a, CODE, 76), B.arrow(), pix.mono(b, YES, 76), buff=0.7) for a, b in (("(0|1)*1", "0101"), ("a(b|c)*d", "abcbd"), ("(0|1(01*0)*1)*", "1001"))], buff=0.45), r"endings, runs, even multiples of three", YES),
            ])
        self.clear_scene()

    def dfa(self):
        head = label(r"A finite automaton \ (Part 5): \ divisible by 3?", font_size=34).to_edge(UP, buff=0.35)
        sd = mod3_diagram().shift(UP * 0.6)
        rule = label(r"state $r$ = the remainder so far; \ reading bit $b$: \ $r \to (2r + b) \bmod 3$", font_size=22,
                     color=GREY_A).next_to(sd, DOWN, buff=0.6)
        word = "1001"
        cells = VGroup(*[Text(c, font="DejaVu Sans Mono", font_size=34, color=CODE) for c in word]).arrange(
            RIGHT, buff=0.35).next_to(rule, DOWN, buff=0.45)
        ptr = Triangle(color=HEAD, fill_opacity=1).scale(0.1).rotate(PI).next_to(cells[0], UP, buff=0.08)
        states = ["0"]
        for c in word:
            states.append(str((2 * int(states[-1]) + int(c)) % 3))
        verdict = label(r"$1001_2 = 9$: \ it ends in the accepting state 0 \ $\Rightarrow$ \ divisible by 3",
                        font_size=22, color=YES).to_edge(DOWN, buff=0.4)
        with self.voiceover("And here is a machine. <bookmark mark='a'/> A finite automaton with three states, one for each possible remainder when a binary number read so far is divided by three. <bookmark mark='b'/> Reading one more bit doubles the number and adds the bit, so the remainder r becomes two r plus b, modulo three. That is the whole machine: a fixed memory of three states, however long the input. <bookmark mark='c'/> Feed it one, zero, zero, one. It moves to one, to two, to one, and back to zero, the accepting state: nine is divisible by three. Exactly the strings that the strange regular expression on the last slide describes. Is that a coincidence?") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(sd), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(rule))
            vo.wait_until('c')
            self.play(FadeIn(cells), FadeIn(ptr), sd.light('0'))
            for k, c in enumerate(word):
                self.play(ptr.animate.next_to(cells[k], UP, buff=0.08), run_time=0.3)
                self.play(sd.light(states[k + 1]), cells[k].animate.set_color(GREY_B), run_time=0.5)
            self.play(FadeIn(verdict))
        self.wait(0.3)
        self.clear_scene()

    def plan(self):
        self.ask(r"Regular expressions, or finite automata: \\ which can describe more languages?",
                 [r"automata", r"exactly the same languages", r"regular expressions"], 1,
                 say="Regular expressions, or finite automata. Which can describe more languages?",
                 reveal="Neither. They describe exactly the same languages: Kleene's theorem.")
        head = label(r"The same languages, \ three ways", font_size=36).to_edge(UP, buff=0.35)
        rx = region(3.4, 1.0, r"regular expression", HEAD, font_size=22)
        nfa = region(3.4, 1.0, r"NFA", DATA, font_size=24)
        dfa = region(3.4, 1.0, r"DFA", CTRL, font_size=24)
        rx.move_to(UP * 1.4)
        nfa.move_to(DOWN * 1.6 + LEFT * 3.6)
        dfa.move_to(DOWN * 1.6 + RIGHT * 3.6)
        a1 = Arrow(rx.get_bottom() + LEFT * 0.6, nfa.get_top(), color=GREY_B, buff=0.1)
        a2 = Arrow(nfa.get_right(), dfa.get_left(), color=GREY_B, buff=0.1)
        a3 = Arrow(dfa.get_top(), rx.get_bottom() + RIGHT * 0.6, color=GREY_B, buff=0.1)
        l1 = label(r"Thompson \ (chapter 3)", font_size=19, color=DATA).next_to(a1.get_center(), LEFT, buff=0.3)
        l2 = label(r"subsets \ (chapter 4)", font_size=19, color=CTRL).next_to(a2, DOWN, buff=0.15)
        l3 = label(r"state elimination \ (chapter 5)", font_size=19, color=HEAD).next_to(a3.get_center(), RIGHT,
                                                                                      buff=0.3)
        thm = label(r"Kleene's theorem: \ a language is regular $\iff$ some finite automaton recognizes it",
                    font_size=22, color=YES).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "It is not. Kleene's theorem says that regular expressions and finite automata describe exactly the "
            "same languages, the regular languages. The next three chapters prove it by going round this "
            "triangle. <bookmark mark='a'/> Ken Thompson's construction turns any regular expression into a "
            "nondeterministic automaton. <bookmark mark='b'/> The subset construction, from Michael Rabin and Dana "
            "Scott, turns that into an ordinary deterministic one. <bookmark mark='c'/> And eliminating states one "
            "at a time turns any automaton back into a regular expression."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rx), FadeIn(nfa), FadeIn(dfa), FadeIn(thm))
            vo.wait_until("a")
            self.play(GrowArrow(a1), FadeIn(l1))
            vo.wait_until("b")
            self.play(GrowArrow(a2), FadeIn(l2))
            vo.wait_until("c")
            self.play(GrowArrow(a3), FadeIn(l3))
        self.wait(0.3)
        self.clear_scene()
