from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, bar_chart, fmt,
                                  load)


class Pebbles(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.game()
        self.play_game()
        self.proof()
        self.against()

    def way_in(self):
        with self.voiceover(
            "A farmer has to get a wolf, a goat and a cabbage across a river, one at a time. Left alone, wolf "
            "eats goat, and goat eats cabbage. <bookmark mark='a'/> However long you think, you'll never do it in "
            "fewer than seven crossings. <bookmark mark='b'/> That's a strange kind of fact, because it covers "
            "every plan there could ever be. <bookmark mark='c'/> How few trips to memory can a calculation make?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("sailboat > river"), r"one at a time"),
                B.Panel(B.row(B.say_(r'7 crossings', '#FFD166', 170)), r"never fewer crossings"),
                B.Panel(picture("!light_bulb"), r"no plan can beat it"),
                B.Panel(B.row(D.chip(2.0), B.pic('swap', 1.8), B.pic('slots', 2.2), buff=0.6), r"how few trips to memory?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"The red-blue pebble game", "How much data must this computation move?", lit=(1981,), extra=((1981, r"Hong and Kung"),), part=PART, said="Chapter ten. The red-blue pebble game.")

    def game(self):
        def dag(red="", blue=""):
            # (a + b) x c as a graph; red and blue pebbles sit on its nodes
            at = {"a": (-2.2, -1.4), "b": (0, -1.4), "s": (-1.1, 0), "c": (2.2, -1.4), "p": (0.5, 1.4)}
            name = {"a": "a", "b": "b", "c": "c", "s": "+", "p": r"\times"}
            g = VGroup(*[Line([*at[u], 0], [*at[v], 0], stroke_width=5, color=GREY_B) for u, v in ("as", "bs", "sp", "cp")])
            for k, (x, y) in at.items():
                g.add(Circle(radius=0.45, stroke_width=4, color=GREY_B, fill_color=BLACK, fill_opacity=1).move_to([x, y, 0]), MathTex(name[k], font_size=54).move_to([x, y, 0]))
                if k in red:
                    g.add(Dot([x - 0.45, y + 0.35, 0], radius=0.24, color=NO))
                if k in blue:
                    g.add(Dot([x + 0.45, y + 0.35, 0], radius=0.24, color=DATA))
            return g
        with self.voiceover(
            "The pebble game asks about a specified computation graph. Hong and Kung introduced this framework in "
            "1981. <bookmark mark='a'/> Nodes hold inputs or computed values; arrows identify required operands. "
            "<bookmark mark='b'/> Red pebbles represent values in fast memory, with a limit of M. <bookmark "
            "mark='c'/> Blue pebbles represent stored slow-memory values. A value may have both colors at once. "
            "<bookmark mark='d'/> Loading adds a red copy, storing adds a blue copy, and computing places a new red "
            "pebble when all predecessor values are red. Removing a red pebble is free; our illustration does not "
            "overwrite an input pebble during a compute move. <bookmark mark='e'/> Count loads and stores. The "
            "graph, initial/output conditions and recomputation rules are part of the problem, so changing them can "
            "change its optimum."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(dag(), r"Hong and Kung, 1981: a game with pebbles", HEAD),
                B.Panel(B.row(pix.math(r"(a+b)\times c", GREY_A, 120), B.arrow(), dag(), buff=0.8), r"a computation is a graph", GREY_A),
                B.Panel(dag(red="ab"), r"red: in fast memory, at most $M$ of them", NO),
                B.Panel(dag(red="a", blue="abc"), r"blue: in slow memory, as many as you like", DATA),
                B.Panel(dag(red="abs", blue="abc"), r"compute only when every input is red", GREY_A),
                B.Panel(B.row(B.named(VGroup(Dot(radius=0.45, color=DATA), B.arrow(), Dot(radius=0.45, color=NO)).arrange(RIGHT, buff=0.3), r"load $+1$", GREY_A, 54), B.named(VGroup(Dot(radius=0.45, color=NO), B.arrow(), Dot(radius=0.45, color=DATA)).arrange(RIGHT, buff=0.3), r"store $+1$", GREY_A, 54), buff=1.5), r"the score: how much you move", HEAD),
            ])
        self.clear_scene()

    def play_game(self):
        head = label(r"A tiny game: \ $y = (a + b)(a + c)$, \ with $M = 4$ red pebbles", font_size=32).to_edge(UP, buff=0.3)
        pos = {"a": LEFT * 3 + DOWN * 1.2, "b": LEFT * 1 + DOWN * 1.2, "c": RIGHT * 1 + DOWN * 1.2,
               "s": LEFT * 2 + UP * 0.2, "t": UP * 0.2, "y": LEFT * 1 + UP * 1.5}
        names = {"a": "a", "b": "b", "c": "c", "s": "a+b", "t": "a+c", "y": "y"}
        nodes = {k: VGroup(Circle(radius=0.38, color=GREY_C, stroke_width=2).move_to(v),
                           Text(names[k], font="DejaVu Sans Mono", font_size=18, color=WHITE).move_to(v))
                 for k, v in pos.items()}
        edges = VGroup(*[Arrow(nodes[a][0].get_center(), nodes[b][0].get_center(), buff=0.42, color=GREY_D,
                               stroke_width=2) for a, b in (("a", "s"), ("b", "s"), ("a", "t"), ("c", "t"),
                                                            ("s", "y"), ("t", "y"))])
        moves = [("load", "a"), ("load", "b"), ("compute", "s"), ("drop", "b"), ("load", "c"), ("compute", "t"),
                 ("drop", "a"), ("drop", "c"), ("compute", "y"), ("store", "y")]
        log = VGroup()
        cost = 0
        counter = label(r"loads + stores: \ 0", font_size=24, color=HEAD).to_corner(UR, buff=0.4).shift(DOWN * 0.6)
        occupancy = label("red pebbles: \\ 0 / 4", font_size=22, color=NO).next_to(counter, DOWN, buff=0.2)
        red = {}
        blue = {k: Dot(nodes[k][0].get_right() + RIGHT * 0.12, radius=0.08, color=DATA) for k in "abc"}
        with self.voiceover(
            "Compute y equals a plus b, times a plus c, under the place-new-pebble rules with four red slots. Inputs "
            "begin in slow memory and y must finish there. <bookmark mark='a'/> Load a and b, compute their sum, "
            "drop b, then load c. Computing the second sum temporarily needs four red pebbles: a, c and both sums. "
            "The occupancy counter makes that peak explicit. Drop a and c, compute y and store it. <bookmark "
            "mark='b'/> Three input loads and one output store give four transfers, the minimum possible. "
            "Independent shortest-path search confirms it. With three red slots the same graph needs six transfers, "
            "spilling and reloading a partial result. Two slots cannot execute a binary compute move under these "
            "non-overwrite rules."
        ) as vo:
            self.play(FadeIn(head), Create(edges), *[FadeIn(n) for n in nodes.values()], *[FadeIn(b) for b in blue.values()],
                      FadeIn(counter), FadeIn(occupancy))
            vo.wait_until("a")
            for kind, k in moves:
                anims = []
                if kind in ("load", "compute"):
                    if kind == "compute":
                        inputs = {"s": {"a", "b"}, "t": {"a", "c"}, "y": {"s", "t"}}[k]
                        assert inputs <= red.keys()
                    red[k] = Dot(nodes[k][0].get_left() + LEFT * 0.12, radius=0.1, color=NO)
                    assert len(red) <= 4
                    anims.append(FadeIn(red[k], scale=1.5))
                    anims.append(nodes[k][0].animate.set_stroke(NO))
                elif kind == "drop":
                    anims.append(FadeOut(red.pop(k)))
                    anims.append(nodes[k][0].animate.set_stroke(GREY_C))
                else:
                    blue[k] = Dot(nodes[k][0].get_right() + RIGHT * 0.12, radius=0.08, color=DATA)
                    anims.append(FadeIn(blue[k], scale=1.5))
                if kind in ("load", "store"):
                    cost += 1
                    anims.append(Transform(counter, label(rf"loads + stores: \ {cost}", font_size=24,
                                                          color=HEAD).move_to(counter)))
                anims.append(Transform(occupancy, label(rf"red pebbles: \ {len(red)} / 4", font_size=22,
                                                        color=NO).move_to(occupancy)))
                self.play(*anims, run_time=0.6)
            vo.wait_until("b")
            self.play(Indicate(counter, color=YES))
        self.wait(0.3)
        self.clear_scene()

    def proof(self):
        self.ask(r"Multiply $n \times n$ matrices with $M$ words of fast memory. \\ Data moved grows like...",
                 [r"$n^2$", r"$n^3/\sqrt{M}$", r"$n^3$"], 1,
                 say="Multiply two n by n matrices, the classical way, with M words of fast memory. How much data must move?",
                 reveal="Order n cubed over the square root of M, and Hong and Kung proved no schedule does better.")
        head = label("Classical multiplication: \\ two-level movement proof sketch", font_size=36).to_edge(UP, buff=0.35)
        steps = VGroup(
            label(r"1. \ cut any schedule into segments of $M$ loads and stores", font_size=24, color=GREY_A),
            flush("2. \\ boundary values and transfers constrain supported index projections", font_size=24,
                  color=GREY_A),
            label(r"3. \ the Loomis--Whitney inequality: \ with $a$, \ $b$, \ $c$ elements of the three, \ at most "
                  r"$\sqrt{abc}$ multiplications", font_size=24, color=DATA),
            label(r"4. \ so each segment does $O(M^{3/2})$ of the $n^3$ multiplications", font_size=24, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(UP * 0.4)
        bound = MathTex(r"Q \;\ge\; \frac{n^3}{O(M^{3/2})} \times M \;=\; \Omega\!\left(\frac{n^3}{\sqrt{M}}\right)",
                        font_size=44, color=HEAD).next_to(steps, DOWN, buff=0.4)
        tight = note("sharp total-I/O bound: \\ classical, no recomputation, all outputs in slow memory",
                     font_size=20).next_to(bound, DOWN, buff=0.2)
        with self.voiceover(
            "Take the ordinary way of multiplying matrices, with its n cubed multiplications. Here's why no "
            "schedule can beat the bound. <bookmark mark='a'/> Cut the run into stretches, each with the same "
            "small number of trips to memory. <bookmark mark='b'/> In one stretch, you can only use the numbers "
            "you already held and the ones you fetched. <bookmark mark='c'/> How many multiplications can so few "
            "numbers feed? A theorem about shapes, by Loomis and Whitney, puts a limit on it, just as the shadows "
            "of a solid limit its volume. <bookmark mark='d'/> So each stretch does only so much, and you need "
            "many of them. In all, the data moved grows at least like n cubed over the square root of M."
        ) as vo:
            self.play(FadeIn(head))
            for mk, s in zip("abcd", steps):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(s, shift=RIGHT * 0.1))
                if mk == 'a':
                    vo.wait_until(mk)
            self.play(Write(bound), FadeIn(tight))
        self.wait(0.3)
        self.clear_scene()

    def against(self):
        d = load("pebbles")
        head = label(rf"Classical multiply: \ $n={d['n']}$, \ $M={d['M']}$ words total \ ({d['cache_words']} cache + {d['scalar_words']} scalar)",
                     font_size=32).to_edge(UP, buff=0.3)
        rows = d["rows"]
        names = [r"i-j-k", r"i-k-j", r"tiled, \ $T = 4$", r"tiled, \ $T = 8$", r"tiled, \ $T = 16$"]
        vals = [r["words"] / 1000 for r in rows]
        ch = bar_chart(vals, names, [NO, NO, DATA, DATA, YES], height=3.4, bar_w=1.0, gap=0.9, font_size=20,
                       fmt_=lambda v: f"{v:.0f}K").move_to(DOWN * 0.3)
        y0 = ch.bars[0].get_bottom()[1]
        h = 3.4 * d["bound"] / 1000 / max(vals)
        bl = DashedLine([ch.get_left()[0], y0 + h, 0], [ch.get_right()[0], y0 + h, 0], color=HEAD, stroke_width=3)
        blab = label(rf"the bound: \\ {d['bound'] / 1000:.1f}K words", font_size=22, color=HEAD).next_to(bl, RIGHT,
                                                                                                     buff=0.15)
        yl = note("read-fill words + dirty-write words; \\ final output drain included", font_size=18).next_to(ch, UP, buff=0.3).align_to(
            ch, LEFT)
        punch = label(rf"best shown tile: \ {min(r['words'] for r in rows[2:]) / d['bound']:.1f} times bound; \ "
                      rf"untiled: \ {rows[0]['words'] / d['bound']:.1f} times", font_size=24, color=YES).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "Now test the bound on real loops: two matrices, sixty-four by sixty-four, with room for one thousand "
            "and twenty-four numbers. <bookmark mark='a'/> The dashed line is the bound. No schedule of the "
            "classical method can move less. <bookmark mark='b'/> The two plain loops are far above it. We count "
            "what they read and what they write back. <bookmark mark='c'/> Cut the work into tiles, and the bars "
            "drop. <bookmark mark='d'/> The best tile is within sight of the bound. That doesn't make it the "
            "fastest program on a real chip, where other things count too, but it tells us how little is left to "
            "save on movement."
        ) as vo:
            self.play(FadeIn(head), FadeIn(yl), FadeIn(ch[0]))
            self.play(Create(bl), FadeIn(blab))
            vo.wait_until("a")
            for mk, ks in (("b", [0, 1]), ("c", [2, 3, 4])):
                vo.wait_until(mk)
                self.play(*[GrowFromEdge(ch.bars[k], DOWN) for k in ks], *[FadeIn(ch.vals[k]) for k in ks],
                          *[FadeIn(ch.names[k]) for k in ks])
            vo.wait_until("d")
            self.play(FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Average access: hit 1, miss rate 2\%, penalty 200?", r"5 cycles"),
             (r"Why does tiling speed up matrix multiply?", r"Each tile is reused many times while it fits in cache")],
            narration="Checkpoint. Hits take one cycle, two percent miss, and a miss costs two hundred. What's the average? "
                      "And why does tiling help matrix multiply?",
            answers_narration="Five cycles. And each small tile is reused many times while it sits in the cache.")
