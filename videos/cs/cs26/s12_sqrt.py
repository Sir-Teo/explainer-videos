from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, sci)


class Sqrt(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.blocks()
        self.tree()
        self.numbers()

    def way_in(self):
        with self.voiceover(
            "Try a very long sum on a tiny notepad. There isn't room for all of it, so you rub some lines out. "
            "<bookmark mark='a'/> Later you need one of those lines again, so you work it out again. <bookmark "
            "mark='b'/> It costs you time, but it saves you paper. <bookmark mark='c'/> How tiny could the "
            "notepad be, if you never ran out of patience? The answer stood still for half a century, and then it "
            "moved."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("person > calculator"), r"a long sum, little paper"),
                B.Panel(picture("repeat"), r"work it out again"),
                B.Panel(picture("hourglass or clipboard"), r"spend time, save paper"),
                B.Panel(B.row(D.book(2.6),B.arrow(),D.book(0.9),B.say_(r"?","#FFD166",150),buff=0.7), r"how small can it be?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Time in square-root space", r"How little memory does a long computation need?", lit=(1977, 2025), extra=((1977, r"Hopcroft--Paul--Valiant"), (2025, r"Williams")), part=PART, said="Chapter eleven. Time in square-root space.")

    def blocks(self):
        self.ask(r"A computation running time $t$. \\ How little space can simulate it?", [r"about $t$",
                 r"about $t/\log t$", r"about $\sqrt{t \log t}$"], 2,
                 say="Any computation that runs for time t. How little space is enough to simulate it?",
                 reveal="About the square root of t log t: Ryan Williams, 2025.")
        head = label(r"A computation of $t$ steps, \ cut into blocks", font_size=32).to_edge(UP, buff=0.3)
        nb, nt = 8, 6
        cw, ch = 0.62, 0.5
        grid = VGroup()
        for i in range(nb):
            for j in range(nt):
                r = Rectangle(width=cw, height=ch, stroke_color=GREY_B, stroke_width=1.0)
                r.move_to(LEFT * 5.4 + RIGHT * j * cw + UP * 1.8 + DOWN * i * ch)
                grid.add(r)
        gl = VGroup(label(r"time $\downarrow$ \ ($t/b$ blocks of $b$ steps)", font_size=18, color=GREY_A),
                    label(r"tape $\rightarrow$ \ (blocks of $b$ cells)", font_size=18, color=GREY_A)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).next_to(grid, DOWN, buff=0.2).align_to(grid, LEFT)
        hl = VGroup(*[grid[i * nt + j].copy().set_fill(HEAD, 0.5) for i, j in ((3, 2), (2, 1), (2, 2), (2, 3))])
        lines = VGroup(
            flush(r"the contents of one block depend only on \\ the blocks just above it and beside it",
                  font_size=21, color=WHITE),
            flush(r"Hopcroft, \ Paul and Valiant \ (1977): \\ $\mathrm{TIME}(t) \subseteq \mathrm{SPACE}(t / \log t)$, "
                  r"\ by pebbling this graph", font_size=21, color=DATA),
            label('the general deterministic multitape simulation resisted improvement for decades', font_size=21, color=GREY_A),
            flush('Williams (2025), deterministic multitape, $t\\ge n$:\\\\ TIME$(t)\\subseteq$ SPACE$(\\sqrt{t\\log t})$',
                  font_size=24, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(grid, RIGHT, buff=0.8).align_to(grid, UP)
        fit_right(lines)
        with self.voiceover(
            
            
            "How little memory can stand in for a long computation? <bookmark mark='a'/> Cut the run into blocks: "
            "so many steps, on so many cells. The grid shows what depends on what. Each block needs only its "
            "neighbours from just before. <bookmark mark='b'/> In 1977 Hopcroft, Paul and Valiant used this to "
            "save a little. The memory was the time divided by its logarithm. <bookmark mark='c'/> For decades "
            "nobody could do better. <bookmark mark='d'/> Then in 2025 Ryan Williams got it down to about the "
            "square root of t log t. It's proved for Turing machines with several tapes, not for every kind of "
            "computer. <bookmark mark='e'/> He turns the whole run into an enormous tree, and never writes it "
            "down. You work out each piece when you need it."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(grid), FadeIn(gl))
            vo.wait_until("b")
            self.play(FadeIn(hl), FadeIn(lines[0]))
            for mk, ln in zip("cde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def tree(self):
        head = label(r"The key: \ evaluating a tree in very little space", font_size=32).to_edge(UP, buff=0.3)
        pts = {}
        for d in range(4):
            for i in range(2 ** d):
                pts[(d, i)] = np.array([-5.6 + (i + 0.5) * 5.6 / 2 ** d, 1.6 - d * 1.05, 0])
        edges = VGroup(*[Line(pts[(d, i)], pts[(d + 1, c)], stroke_width=1.6, color=GREY_B)
                         for (d, i) in pts if d < 3 for c in (2 * i, 2 * i + 1)])
        nodes = VGroup(*[Circle(radius=0.2, color=(YES if d == 3 else LAM), stroke_width=2).set_fill(BG, 1)
                         .move_to(p) for (d, i), p in pts.items()])
        tl = label(r"leaves: \ values; \ each node: \ a function of its two children", font_size=18,
                   color=GREY_A).next_to(edges, DOWN, buff=0.3)
        lines = VGroup(
            flush(r"\textbf{tree evaluation}: \ compute the root \\ (Cook, \ McKenzie, \ Wehr, \ Braverman, \ Santhanam, "
                  r"\ 2012)", font_size=20, color=WHITE),
            flush(r"the obvious way keeps a value per level: \\ space $\approx$ height $\times$ value size", font_size=20,
                  color=GREY_A),
            flush('pebbling intuition suggests lower bounds; \\\\ tree evaluation in L or outside NL remains unresolved', font_size=20,
                  color=NO),
            flush(r"Cook and Mertz \ (2024): \ $O(\log n \cdot \log\log n)$ space, \\ by \textbf{reusing} memory "
                  r"that already holds data, \\ and restoring it afterwards", font_size=20, color=YES),
            flush('Williams: implicit tree-evaluation instances \\\\ unfold dependencies and are accessed on demand', font_size=20,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(edges, RIGHT, buff=0.6).shift(UP * 0.3)
        fit_right(lines)
        with self.voiceover(
            
            "So the question becomes: what's the value at the top of a tree? <bookmark mark='a'/> The leaves hold "
            "values, and every node has a table that turns its children's values into its own. <bookmark "
            "mark='b'/> The obvious way keeps one value for every level as you climb. For a long time that looked "
            "like the best possible. <bookmark mark='c'/> If somebody had proved it, that would have separated P "
            "from the classes with very little memory. <bookmark mark='d'/> Then James Cook and Ian Mertz found a "
            "way to use memory that already has something else in it, and to put it back afterwards. Still, "
            "nobody knows if tree evaluation is in L. <bookmark mark='e'/> That method is the engine inside "
            "Williams's theorem."
        ) as vo:
            self.play(FadeIn(head), Create(edges), FadeIn(nodes), FadeIn(tl))
            for mk, ln in zip("abcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def numbers(self):
        head = label('Comparing asymptotic functions, with constants omitted', font_size=32).to_edge(UP, buff=0.35)
        rows = []
        for t in (1e6, 1e9, 1e12, 1e15):
            lg = math.log2(t)
            rows.append([rf"$10^{{{int(round(math.log10(t)))}}}$", rf"${sci(t / lg, 2)}$", rf"${sci(math.sqrt(t * lg), 2)}$"])
        tab = grid_table([r"steps $t$", r"$t / \log t$ \ (1977)", r"$\sqrt{t \log t}$ \ (2025)"], rows,
                         widths=[2.0, 3.4, 3.4], row_h=0.48, font_size=21, mono_cols=(),
                         colors=[[WHITE, DATA, YES]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label('illustrative function values, not measured or guaranteed cell counts; deterministic multitape model', font_size=20, color=GREY_A),
            label('constructible $s\\ge n$: SPACE$(s)\\not\\subseteq$ TIME$(s^{2-\\varepsilon})$ for fixed $\\varepsilon>0$', font_size=22, color=HEAD),
            label('time-space separation under stated assumptions; P vs PSPACE and L vs P remain open',
                  font_size=22, color=NO),
        ).arrange(DOWN, buff=0.25).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "What does that look like in numbers? <bookmark mark='a'/> For a trillion steps, compare t divided by "
            "log t with the square root of t log t. The gap is huge. These are only the formulas, with the "
            "constants left out. <bookmark mark='b'/> Turn the theorem round, and it says something about time. "
            "Some problems that fit in s cells of memory can't be solved in much less than s squared steps. "
            "<bookmark mark='c'/> That's for this kind of machine. It doesn't settle P against polynomial memory, "
            "but it's the first step that way in a long while."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), FadeIn(notes[0]))
            for mk, n_ in zip("bc", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why is $nW$ not polynomial?", r"$W$ is exponential in its number of digits"),
             (r"Which class do games of polynomial length capture?", r"PSPACE")],
            narration="Checkpoint. Why isn't n times W polynomial? And which class captures games of polynomial length?",
            answers_narration="Because W is exponential in its number of digits. And PSPACE.")
