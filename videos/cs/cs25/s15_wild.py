from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (fit_right, BG, CODE, CTRL, DATA, HEAD, LAM, NO, PART, YES, mono)


def life_step(cells):
    from collections import Counter
    cnt = Counter((x + dx, y + dy) for x, y in cells for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy)
    return {p for p, k in cnt.items() if k == 3 or (k == 2 and p in cells)}


class Wild(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.accidents()
        self.physics()

    def way_in(self):
        with self.voiceover(
            "Somebody plants a little ivy to hide an ugly wall. <bookmark mark='a'/> A few years later it's in "
            "the gutter, and then in the roof. Nobody asked it to go there. <bookmark mark='b'/> Programming "
            "languages grow like that, and even games. One more handy rule, and then another. <bookmark "
            "mark='c'/> And one day somebody notices that the rules can run any program at all. The old "
            "impossible questions have moved in."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("leaf > house"), r"a little ivy for an ugly wall"),
                B.Panel(B.row(B.pic('leaf', 1.3), B.pic('leaf', 1.7), B.pic('leaf', 2.1), B.pic('leaf', 2.5), buff=0.25), r"nobody asked it to spread"),
                B.Panel(picture("puzzle + puzzle + puzzle"), r"one more handy rule"),
                B.Panel(picture("puzzle > laptop > ?"), r"and now it can run anything"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Undecidability in the wild", r"Where do working programmers meet it?", lit=(2003, 2019), extra=((2003, r"C++ templates"), (2017, r"Java generics"),
                                                    (2019, r"Magic: the Gathering")), part=PART, said="Chapter fourteen. Undecidability in the wild.")

    def accidents(self):
        self.ask(r"C++ templates, alone, at compile time: \\ Turing complete?", [r"no", r"yes"], 1,
                 say="C++ templates, evaluated entirely at compile time. Are they Turing complete?",
                 reveal="Yes, with unbounded resources: so is deciding what a template program will do.")
        head = label(r"Accidentally Turing complete", font_size=34).to_edge(UP, buff=0.3)
        items = [
            (r"C++ templates", r"Veldhuizen \ (2003): \ type-level programs; \\ compilers cap the depth \ "
                               r"(\texttt{-ftemplate-depth})", CODE),
            (r"Java generics", r"Grigore \ (2017): \ subtyping is undecidable; \\ no checker can always "
                               r"answer", DATA),
            (r"TypeScript types", r"conditional and recursive types: \\ the checker gives up at a depth limit",
             LAM),
            (r"Magic: the Gathering", r"Churchill, \ Biderman, \ Herrick \ (2019): \\ who wins a given position "
                                      r"is undecidable", HEAD),
            (r"x86 \texttt{mov}", 'Dolan (2013): move operations \\\\ with a repeating control-flow convention', CTRL),
            (r"Conway's Life", r"a Turing machine built of gliders \\ (Rendell, \ 2000)", YES),
        ]
        cards = VGroup()
        for name, desc, col in items:
            box_ = RoundedRectangle(width=4.1, height=1.55, corner_radius=0.12, stroke_color=col, stroke_width=2,
                                    fill_color=BG, fill_opacity=1)
            t = label(name, font_size=22, color=col).move_to(box_.get_top() + DOWN * 0.3)
            d = label(desc, font_size=17, color=GREY_A).next_to(t, DOWN, buff=0.12)
            if d.width > 3.9:
                d.width = 3.9
            cards.add(VGroup(box_, t, d))
        cards.arrange_in_grid(rows=2, cols=3, buff=(0.25, 0.3)).next_to(head, DOWN, buff=0.4)
        glider = {(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)}
        gens = [glider]
        for _ in range(4):
            gens.append(life_step(gens[-1]))
        frames = VGroup()
        for gi, g in enumerate(gens):
            fr = VGroup(*[Square(side_length=0.16, stroke_color=GREY_D, stroke_width=0.5,
                                 fill_color=YES if (x, y) in g else BG, fill_opacity=1)
                          .move_to([x * 0.16, -y * 0.16, 0]) for x in range(5) for y in range(5)])
            frames.add(fr)
        frames.arrange(RIGHT, buff=0.18).next_to(cards, DOWN, buff=0.3)
        fl = label(r"a glider: \ four generations later, \ the same shape, \ one cell down and right", font_size=17,
                   color=GREY_A).next_to(frames, DOWN, buff=0.1)
        note_ = label('ideal unbounded resources; finite implementation limits change the decision problem', font_size=20, color=NO).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            
            
            "Here's where it has moved in. <bookmark mark='a'/> C plus plus has templates, which work before the "
            "program even runs. They can compute anything. <bookmark mark='b'/> So can the type rules of Java, "
            "and those of TypeScript. <bookmark mark='c'/> In Magic: the Gathering, a set of cards can be laid "
            "out so that they run a machine, and who wins depends on whether it stops. <bookmark mark='d'/> On "
            "Intel's chips, one single instruction, move, is enough, if you let it loop. <bookmark mark='e'/> And "
            "in Conway's Game of Life, little gliders carry the signals. <bookmark mark='f'/> All of that assumes "
            "endless memory. Real compilers give up at some depth, with an error message."
        ) as vo:
            self.play(FadeIn(head))
            for mk, k in zip("abcde", [[0], [1, 2], [3], [4], [5]]):
                vo.wait_until(mk)
                self.play(*[FadeIn(cards[i], shift=UP * 0.1) for i in k])
                if mk == "e":
                    self.play(LaggedStart(*[FadeIn(f_) for f_ in frames], lag_ratio=0.3), FadeIn(fl))
            vo.wait_until("f")
            self.play(FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()

    def physics(self):
        head = label(r"Even physics", font_size=34).to_edge(UP, buff=0.35)
        lattice = VGroup(*[Dot([x * 0.5, y * 0.5, 0], radius=0.07, color=DATA) for x in range(-4, 5)
                           for y in range(-3, 4)]).shift(LEFT * 4.4 + DOWN * 0.3)
        bonds = VGroup(*[Line([x * 0.5, y * 0.5, 0], [(x + 1) * 0.5, y * 0.5, 0], color=GREY_D, stroke_width=1.2)
                         for x in range(-4, 4) for y in range(-3, 4)],
                       *[Line([x * 0.5, y * 0.5, 0], [x * 0.5, (y + 1) * 0.5, 0], color=GREY_D, stroke_width=1.2)
                         for x in range(-4, 5) for y in range(-3, 3)]).shift(LEFT * 4.4 + DOWN * 0.3)
        lines = VGroup(
            flush(r"a material, \ modelled as particles on a grid, \\ each interacting with its neighbours",
                  font_size=21, color=WHITE),
            flush(r"the \textbf{spectral gap}: \ the energy needed to leave \\ the ground state, \ as the grid grows",
                  font_size=21, color=DATA),
            flush('gap structure influences phases; \\\\ this is not a general finite-material conductor test',
                  font_size=21, color=GREY_A),
            flush('2-D translation-invariant nearest-neighbor families; \\\\ fixed local dimension; robust thermodynamic promise', font_size=21, color=NO),
            flush(r"the ground state tiles the plane \ (Robinson's tiles, \ chapter 6) \\ and runs a Turing machine "
                  r"in each tile", font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(bonds, RIGHT, buff=0.6)
        fit_right(lines)
        with self.voiceover(
            
            "It has even reached physics. <bookmark mark='a'/> Picture a material as a grid of particles, each "
            "feeling only its neighbours. The grid grows without end. <bookmark mark='b'/> How much energy does "
            "it take to stir it from its calmest state? Is there a gap, or does the amount shrink to nothing? "
            "<bookmark mark='c'/> That gap shapes how a material behaves. <bookmark mark='d'/> In 2015 Toby "
            "Cubitt, David Perez-Garcia and Michael Wolf proved that no method can always tell. The trouble is "
            "the endless grid: a finite piece can be worked out. <bookmark mark='e'/> And how did they do it? The "
            "calmest state lays Wang's tiles, and in them runs a computer. Whether it stops decides the gap."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bonds), FadeIn(lattice))
            for mk, ln in zip("abcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
