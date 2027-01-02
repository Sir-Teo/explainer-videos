from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, box, fmt, load,
                                  mono)


class Ilp(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.wall()
        self.curves()
        self.verdict()

    def way_in(self):
        with self.voiceover(
            "You're lost in a maze, and a hundred friends have come to help. <bookmark mark='a'/> If they had the "
            "map, each could clear one stretch of the path, and you'd be out in a minute. <bookmark mark='b'/> "
            "They don't have the map. Nobody knows which way to go until they reach the next fork. <bookmark "
            "mark='c'/> So a hundred people stand behind you and wait. Would it help to bring a thousand?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('maze', 2.7), B.people(40, '#5AC8FA', h=0.5, cols=8), buff=0.9), r"a maze, and a hundred friends"),
                B.Panel(B.row(B.pic('maze', 2.6), B.pic('eye', 2.0), pix.tick(1.1), buff=0.8), r"with the map: a minute"),
                B.Panel(B.row(B.pic('two_paths', 2.6), B.say_(r'?', '#FFD166', 150), buff=0.9), r"without it: fork by fork"),
                B.Panel(B.row(D.person(2.2, '#FFD166'), B.people(40, '#8E9AAD', h=0.5, cols=10), B.pic('hourglass', 1.9), buff=0.7), r"so everybody waits"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Wider, \ and the ILP wall", r"How much parallelism is in a real program?", lit=(1972, 1991), extra=((1972, r"Riseman and Foster"), (1991, r"Wall's limits of ILP")), part=PART, said="Chapter six. Wider, and the wall.")

    # ------------------------------------------------------------------
    def wall(self):
        self.ask(r"Perfect prediction, unlimited hardware. \\ How much parallelism is there in a real program?",
                 [r"about 2 instructions at a time", r"dozens", r"thousands"], 2,
                 say="Give a machine perfect prediction and unlimited hardware. How many instructions at a time could a real "
                     "program keep busy?",
                 reveal="Thousands, for an oracle. Take its knowledge of the future away, and most of it vanishes.")
        d = load("limits")
        head = label("Oracle sensitivity: \\ one baseline assumption changed per bar", font_size=32).to_edge(UP, buff=0.3)
        names = [r"the oracle", r"no renaming", r"memory: \\ wait for \\ every store", "branches: \\\\ predictor \\\\ barriers", r"branches: \\ no \\ speculation"]
        vals = [e["ipc"] for e in d["each"]]
        cols = [YES, CTRL, INF, NO, NO]
        lo, hi = -0.5, 3.5
        H = 4.2
        bars = VGroup()
        for k, (v, nm, c) in enumerate(zip(vals, names, cols)):
            h = H * (np.log10(v) - lo) / (hi - lo)
            b = Rectangle(width=1.3, height=h, stroke_width=0, fill_color=c, fill_opacity=0.85)
            b.move_to([k * 2.3, h / 2, 0], aligned_edge=ORIGIN)
            b.move_to([k * 2.3, h / 2, 0])
            t = label(f"{v:,.0f}" if v >= 10 else f"{v:.2f}", font_size=24, color=c).next_to(b, UP, buff=0.08)
            n = label(nm, font_size=18, color=GREY_A).next_to([k * 2.3, 0, 0], DOWN, buff=0.15)
            bars.add(VGroup(b, t, n))
        axis = VGroup()
        for e in (0, 1, 2, 3):
            y = H * (e - lo) / (hi - lo)
            axis.add(DashedLine([-1.0, y, 0], [4 * 2.3 + 0.8, y, 0], color=GREY_D, stroke_width=1, dash_length=0.08))
            axis.add(label(f"{10 ** e:,}", font_size=16, color=GREY_B).move_to([-1.4, y, 0]))
        fig = VGroup(axis, bars).move_to(DOWN * 0.35)
        yl = note(r"instructions per cycle \ (log scale), \ the Job's first chapter", font_size=20).next_to(
            fig, UP, buff=0.15).align_to(fig, LEFT)
        with self.voiceover(
            
            "In 1991 David Wall asked: how many instructions could run at once, if the machine were perfect? We "
            "tried it on one chapter of the Job. <bookmark mark='a'/> This machine knows the future. It has no "
            "limits on width, and it even ignores the order of input and output. About twenty-four hundred "
            "instructions per cycle. <bookmark mark='b'/> Now take away one power at a time, and give it back "
            "before the next. Without renaming: about three point seven. <bookmark mark='c'/> If loads must wait "
            "until they know where earlier stores will write: sixty-two. <bookmark mark='d'/> If branches have to "
            "be guessed, by a good predictor: three point four. <bookmark mark='e'/> And without guessing at all: "
            "less than one half. These numbers belong to this program and this model. But look at which bar is "
            "the short one."
        ) as vo:
            self.play(FadeIn(head), FadeIn(axis), FadeIn(yl))
            for mk, b in zip("abcde", bars):
                if mk != "a":
                    vo.wait_until(mk)
                self.play(GrowFromEdge(b[0], DOWN), FadeIn(b[1]), FadeIn(b[2]))
                if mk == "a":
                    vo.wait_until(mk)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def curves(self):
        d = load("limits")
        head = label("Trace scheduler: \\ start width and start-distance parameter", font_size=34).to_edge(UP, buff=0.3)
        ws = d["widths"]
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 32, 8], x_length=8.0, y_length=4.6, tips=False,
                  axis_config={"color": GREY_C, "font_size": 18}).move_to(LEFT * 1.3 + DOWN * 0.3)
        ax.y_axis.add_numbers([0, 8, 16, 24, 32], font_size=18, num_decimal_places=0)
        xt = VGroup(*[label(str(w), font_size=18, color=GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.15)
                      for k, w in enumerate(ws)])
        xl = note(r"width: \ instructions started per cycle", font_size=20).next_to(xt, DOWN, buff=0.1)
        yl = note(r"instructions per cycle", font_size=20).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)

        def curve(vals, color, width=4):
            return VMobject(color=color, stroke_width=width).set_points_as_corners(
                [ax.c2p(k, v) for k, v in enumerate(vals)])

        real = VGroup(*[curve(d["curves"][k], NO, 3) for k in ("32", "128", "512", "2048", "inf")])
        pb128 = curve(d["perfect_branches"]["128"], DATA)
        pb2048 = curve(d["perfect_branches"]["2048"], YES)
        lr = label(r"modeled control barriers: \ start distance 32 to $\infty$", font_size=20, color=NO).next_to(
            ax.c2p(6, d["curves"]["inf"][-1]), UP, buff=0.15).shift(LEFT * 1.2)
        l128 = label(r"known path, \ start distance 128", font_size=20, color=DATA).next_to(
            ax.c2p(6, d["perfect_branches"]["128"][-1]), UP, buff=0.1).shift(LEFT * 1.0)
        l2048 = label(r"known path, \ start distance 2048", font_size=20, color=YES).next_to(
            ax.c2p(6, d["perfect_branches"]["2048"][-1]), LEFT, buff=0.15).shift(DOWN * 0.3)
        side = VGroup(
            flush(r"start distance: index-separated starts; \\ not an active ROB capacity", font_size=22, color=GREY_A),
            flush(r"with modeled control barriers \\ these curves nearly coincide", font_size=22, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4).shift(UP * 0.5)
        with self.voiceover(
            
            "Does it help to look further ahead? Each curve is a machine that can look a certain distance down "
            "the program. <bookmark mark='a'/> When branches have to be guessed, the curves lie on top of each "
            "other. They all go flat near three point four. Looking further doesn't help. <bookmark mark='b'/> "
            "Now pretend that we know every branch. Looking a hundred and twenty-eight ahead is suddenly worth a "
            "lot. <bookmark mark='c'/> Two thousand and forty-eight is worth even more. So on this program, it's "
            "the branches that stand in the way."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(xl), FadeIn(yl), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(c) for c in real], lag_ratio=0.2), run_time=2.0)
            self.play(FadeIn(lr), FadeIn(side[1]))
            vo.wait_until("b")
            self.play(Create(pb128), FadeIn(l128), run_time=1.5)
            vo.wait_until("c")
            self.play(Create(pb2048), FadeIn(l2048), run_time=1.5)
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def verdict(self):
        def lanes(rows, w=0.62, h=0.42):
            # instructions as bars in time: each row is (start, length, colour)
            n = max(a + b for a, b, _ in rows)
            return VGroup(*[Rectangle(width=w * b, height=h, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([w * (a + b / 2 - n / 2), -0.58 * k, 0]) for k, (a, b, c) in enumerate(rows)])
        with self.voiceover(
            
            "So what do we learn from a machine that can't exist? <bookmark mark='a'/> Twenty-four hundred is "
            "what you get if you know the future. No chip can buy that. <bookmark mark='b'/> A real core has to "
            "guess its branches, wait for memory, and make do with what it can fetch. Bigger windows still help "
            "some programs, especially those that wait for memory a lot. <bookmark mark='c'/> And width is "
            "expensive. Every extra lane needs more wires, more choosing and more energy. <bookmark mark='d'/> So "
            "designers spread their money: a somewhat wider core, bigger caches, more cores. There's no single "
            "right width."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(lanes([(k % 2, 2, DATA) for k in range(6)]), buff=0), r"how much can really happen at once?", HEAD),
                B.Panel(B.row(B.pic("eye", 2.4), B.arrow(), B.named(B.say_("2400", YES, 170), r"per cycle", GREY_A, 50), buff=0.9), r"an oracle who knows the future", YES),
                B.Panel(B.row(*[B.named(B.pic(n, 1.7), t, NO, 44) for n, t in (("dice", r"prediction"), ("dominoes", r"dependence"), ("hourglass", r"memory"), ("gate", r"resources"))], buff=0.9), r"what a real core lacks", NO),
                B.Panel(B.row(*[B.named(pix.grid([[1] * n] * n, on=COST, side=0.34), rf"width {n}", GREY_A, 48) for n in (2, 4, 8)], buff=1.3), r"every wider step costs wires and energy", COST),
                B.Panel(B.row(*[B.named(D.chip(1.6, c), t, c, 46) for t, c in ((r"wider", DATA), (r"more cache", YES), (r"more cores", COST))], buff=1.5), r"so designers spread the budget", HEAD),
            ])
        self.clear_scene()
