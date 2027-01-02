from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load, region)


def stack_mob(st, w=0.9, h=0.45):
    cells = VGroup()
    for ch in reversed(st):                  # bottom first
        c = YES if ch == "$" else CTRL
        r = Rectangle(width=w, height=h, stroke_color=c, stroke_width=1.6, fill_color=c, fill_opacity=0.18)
        cells.add(VGroup(r, Text(ch, font="DejaVu Sans Mono", font_size=20, color=WHITE).move_to(r)))
    return cells.arrange(UP, buff=0)


class Hierarchy(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.pda()
        self.guess()
        self.ladder()
        self.edges()

    def way_in(self):
        with self.voiceover(
            "There's a shepherd who can't count. <bookmark mark='a'/> In the morning, for every sheep that goes "
            "out, one pebble goes into a bag. <bookmark mark='b'/> In the evening, for every sheep that comes "
            "home, one pebble comes out. <bookmark mark='c'/> When the bag is empty, everyone is back, be it ten "
            "sheep or a thousand. All it takes is a pile you can add to and take from."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("p1 > ?"), r"a shepherd who can't count"),
                B.Panel(B.row(pix.cells([''] * 2, side=0.9, lit=(0, 1)), B.arrow(), pix.cells([''] * 6, side=0.9, lit=range(6)), buff=0.6), r"one out, one pebble in"),
                B.Panel(B.row(pix.cells([''] * 6, side=0.9, lit=range(6)), B.arrow(), pix.cells([''] * 2, side=0.9, lit=(0, 1)), buff=0.6), r"one home, one pebble out"),
                B.Panel(picture("sack > seal"), r"bag empty, all home"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Stacks and the Chomsky hierarchy", r"What does one stack add?", lit=(1956,), extra=((1956, r"Chomsky: \ the hierarchy"),), part=PART, said="Chapter ten. Stacks, and the Chomsky hierarchy.")

    def pda(self):
        self.ask(r"Give a finite automaton a stack. \\ Can it check balanced parentheses?", [r"no", r"yes"], 1,
                 say="Give a finite automaton a stack. Can it now check balanced parentheses?",
                 reveal="Yes: push on every opening bracket, pop on every closing one.")
        pd = load("pda")
        path = pd["anbn_path"]
        head = label(r"A pushdown automaton for $a^n b^n$", font_size=34).to_edge(UP, buff=0.3)
        sd = StateDiagram({"p": (-5.0, 1.2), "q": (-1.6, 1.2), "f": (1.8, 1.2)},
                          [("p", "p", "a / +A", UP), ("p", "q", "ε", 0), ("q", "q", "b / −A", UP),
                           ("q", "f", "ε / $", 0)], radius=0.45, accept=("f",), font_size=24, edge_font=17)
        word = "aaabbb"
        cells = VGroup(*[Text(c, font="DejaVu Sans Mono", font_size=32, color=DATA if c == "a" else CTRL)
                         for c in word]).arrange(RIGHT, buff=0.3).move_to([-1.6, -1.4, 0])
        ptr = Triangle(color=HEAD, fill_opacity=1).scale(0.1).rotate(PI)
        st = stack_mob(path[0][2]).move_to([5.0, -1.5, 0], aligned_edge=DOWN)
        stl = label(r"the stack", font_size=19, color=GREY_B).move_to([5.0, -2.2, 0])
        expl = VGroup(
            label(r"in $p$: \ push an $A$ for every $a$", font_size=20, color=DATA),
            label(r"guess the middle, \ move to $q$: \ pop an $A$ for every $b$", font_size=20, color=CTRL),
            label(r"accept if the stack is back to its bottom marker \texttt{\$} as the input ends", font_size=20,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(DOWN, buff=0.3).to_edge(LEFT, buff=0.6)
        with self.voiceover(
            "Give a finite automaton one extra thing, a stack: an unbounded pile it can push symbols onto and pop "
            "them from, but only at the top. That is a pushdown automaton. <bookmark mark='a'/> For a to the n b to "
            "the n, it needs only three states. In the first, it pushes a marker for every a. <bookmark mark='b'/> "
            "Then it moves to the second state and pops a marker for every b. <bookmark mark='c'/> If the stack is "
            "back to its bottom exactly when the input runs out, there were as many b's as a's. The stack is the "
            "unbounded counter that the pumping lemma said no finite machine could have."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sd), FadeIn(cells), FadeIn(st), FadeIn(stl))
            self.play(sd.light("p"))
            vo.wait_until("a")
            self.play(FadeIn(expl[0]))
            prev_pos = 0
            for k, (state, pos, stack) in enumerate(path[1:], start=1):
                if k == 4:
                    vo.wait_until("b")
                    self.play(FadeIn(expl[1]))
                if k == 8:
                    vo.wait_until("c")
                    self.play(FadeIn(expl[2]))
                anims = [sd.light(state)]
                if pos != prev_pos:
                    ptr.next_to(cells[pos - 1], UP, buff=0.06)
                    anims += [cells[pos - 1].animate.set_color(GREY_C)]
                new = stack_mob(stack).move_to([5.0, -1.5, 0], aligned_edge=DOWN)
                anims.append(Transform(st, new))
                self.play(*anims, run_time=0.6)
                prev_pos = pos
        self.wait(0.3)
        self.clear_scene()

    def guess(self):
        with self.voiceover(
            (
            
            "For finite machines, guessing didn't add any power. With a stack, it does. <bookmark mark='a'/> Take "
            "words that read the same backwards. Push the first half, then check it off against the second. But "
            "nobody tells you where the middle is. <bookmark mark='b'/> A machine that may guess just tries every "
            "middle, and says yes if one works. A machine that can't guess is stuck. Mark the middle with a sign, "
            "and it manages. <bookmark mark='c'/> Machines with a stack that may guess recognize exactly the "
            "context-free languages, the ones grammars describe. <bookmark mark='d'/> Those that can't guess "
            "recognize fewer. Happily, that smaller family is enough for the core of most programming languages."
        )
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.over(*[pix.box("", CTRL, 40, w=1.8, h=0.6) for _ in range(4)], buff=0.06), B.pic("dice", 2.0), buff=1.1), r"what if a stack machine may guess?", HEAD),
                B.Panel(B.row(pix.cells(tuple("abba"), colors=[DATA, FUNC, FUNC, DATA], side=1.4, size=74), pix.math("?", HEAD, 180), buff=0.8), r"a palindrome: but where is the middle?", GREY_A),
                B.Panel(B.row(pix.over(*[pix.cells(tuple("abba"), color=YES if k == 1 else GREY_B, lit=range(k + 1), hue=YES if k == 1 else GREY_B, side=0.85, size=48) for k in range(3)], buff=0.25), B.arrow(), pix.tick(1.3), buff=0.8), r"guess every middle; one guess fits", YES),
                B.Panel(B.row(pix.box(r"context-free grammar", HEAD, 60), pix.math("=", WHITE, 120), pix.box(r"stack, and guessing", HEAD, 60), buff=0.5), r"exactly the same languages", HEAD),
                B.Panel(VGroup(Ellipse(width=9.0, height=3.4, stroke_width=6, color=HEAD), Ellipse(width=4.6, height=2.0, stroke_width=6, color=YES, fill_color=YES, fill_opacity=0.15).shift(LEFT * 1.6), label(r"no guessing", font_size=56, color=YES).shift(LEFT * 1.6), label(r"palindromes", font_size=48, color=HEAD).shift(RIGHT * 2.5)), r"without the guess: strictly fewer", YES),
            ])
        self.clear_scene()

    def ladder(self):
        head = label(r"The Chomsky hierarchy", font_size=36).to_edge(UP, buff=0.3)
        rows = [
            (r"type 3: \ regular", r"$A \to aB$, \ $A \to a$", r"finite automaton", r"tokens", DATA),
            (r"type 2: \ context-free", r"$A \to \alpha$", r"pushdown automaton", r"program structure", CTRL),
            (r"type 1: \ context-sensitive", r"$\alpha A \beta \to \alpha \gamma \beta$", r"linear-bounded automaton",
             r"$a^n b^n c^n$; \ declare before use", YES),
            (r"type 0: \ recursively enumerable", r"any rewriting", r"Turing machine", r"anything a program can "
                                                                                       r"search for", FUNC),
        ]
        g = VGroup()
        for k, (name, rule, mach, ex, c) in enumerate(rows):
            box_ = Rectangle(width=12.6, height=0.8, stroke_color=c, stroke_width=1.8, fill_color=c,
                             fill_opacity=0.08 + 0.03 * k)
            t = VGroup(label(name, font_size=20, color=c), label(rule, font_size=20, color=GREY_A),
                       label(mach, font_size=19, color=GREY_A), label(ex, font_size=18, color=GREY_B))
            for x, pos in zip(t, (-6.0, -2.9, -0.3, 2.6)):
                x.move_to([pos, 0, 0], aligned_edge=LEFT)
            g.add(VGroup(box_, t))
        g.arrange(UP, buff=0.1).next_to(head, DOWN, buff=0.45)
        for r in g:
            for x, pos in zip(r[1], (-6.0, -2.9, -0.3, 2.6)):
                x.align_to([pos, 0, 0], LEFT)
        pump = label("$\\{a^n b^n c^n:n\\ge0\\}$ is not context-free, by the CFL pumping lemma", font_size=20, color=GREY_A).to_edge(DOWN, buff=0.9)
        prog = label("compiler stages: tokens, syntax, then names and types (compiler Part 13; type theory Part 14)", font_size=20, color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Here's the whole ladder. <bookmark mark='a'/> At the bottom, regular languages and finite machines. "
            "They're enough for the words of a program. <bookmark mark='b'/> Next, context-free languages, and "
            "machines with a stack. They handle brackets inside brackets, to any depth. <bookmark mark='c'/> "
            "Above them, machines with scratch paper as long as the input. They can check for equal runs of a's, "
            "b's and c's, which one stack can't. <bookmark mark='d'/> At the top, Turing machines. They recognize "
            "the most, but on some inputs they may never stop. <bookmark mark='e'/> A compiler climbs this ladder "
            "in order. First words, then structure, then questions like whether this name was ever declared.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            for mk, r in zip('abcd', g):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
                if mk == 'c':
                    self.play(FadeIn(pump))
                if mk == 'a':
                    vo.wait_until(mk)
            vo.wait_until('e')
            self.play(FadeIn(prog))
        self.wait(0.3)
        self.clear_scene()

    def edges(self):
        head = label(r"Real languages at the edges", font_size=36).to_edge(UP, buff=0.3)
        cases = [
            (r"C", code(["typedef int T;", "T * x;       // declares a pointer", "int a, b;", "a * b;       "
                                                                                      "// multiplies"], size=17),
             r"the same tokens parse two ways: \ the parser asks the symbol table \ (the ``lexer hack'')", CTRL),
            (r"C++", code(["a < b > c;   // a comparison, or a template?"], size=17),
             "unbounded template computation makes some semantic decisions undecidable; real compilers have limits", NO),
            (r"Perl", code(["whatever / 25 ; # / ;", "   die \"this dies!\";"], size=17),
             "Perl compilation can execute unrestricted code; resulting semantic decisions exceed fixed-CFG recognition", FUNC),
        ]
        g = VGroup()
        for name, src, why, c in cases:
            top = VGroup(label(name, font_size=26, color=c), src).arrange(RIGHT, buff=0.5, aligned_edge=UP)
            w = label(why, font_size=20, color=GREY_A)
            if w.width > 12.4:
                w.scale_to_fit_width(12.4)
            g.add(VGroup(top, w).arrange(DOWN, aligned_edge=LEFT, buff=0.15))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.6)
        lesson = label(r"the hierarchy is a design tool: \ the Pebble language stays inside the context-free, \ "
                       r"LALR(1) world on purpose", font_size=21, color=YES).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Real languages don't always stay neatly on one rung. <bookmark mark='a'/> In C, a star b can be a "
            "multiplication, or it can declare a pointer. It depends on whether a is the name of a type. So the "
            "parser has to ask a table of names while it reads. <bookmark mark='b'/> In C plus plus, whether a "
            "line makes sense can depend on running a computation inside the compiler, and in theory that might "
            "never end. <bookmark mark='c'/> Perl can run code while it's still reading the program, and that "
            "code can change what the rest of it means. <bookmark mark='d'/> So the ladder is a guide for "
            "designers. We keep Pebble on the simple rung on purpose, and leave names and types for later.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            for mk, r in zip('abc', g):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(r, shift=RIGHT * 0.1))
                if mk == 'a':
                    vo.wait_until(mk)
            vo.wait_until('d')
            self.play(FadeIn(lesson))
        self.wait(0.3)
        self.clear_scene()
