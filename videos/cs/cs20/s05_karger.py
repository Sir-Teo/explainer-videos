from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono)


def positions():
    pos = {}
    for k in range(8):
        a = math.pi / 2 + 2 * math.pi * k / 8
        pos[k] = np.array([-3.0 + 1.45 * math.cos(a), -0.55 + 1.45 * math.sin(a), 0])
        pos[8 + k] = np.array([3.0 - 1.45 * math.cos(a), -0.55 + 1.45 * math.sin(a), 0])
    return pos


class Karger(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.contract("trace", "groups", True)
        self.contract("fail_trace", "fail_groups", False)
        self.proof()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "Storms are coming, and somebody asks where the power grid is weakest. How few lines would have to "
            "fall to split the country in two? <bookmark mark='a'/> There are far too many ways to split it to "
            "check them all. <bookmark mark='b'/> So here's a strange idea. Shut your eyes, pick a line, and glue "
            "its two ends together. <bookmark mark='c'/> Keep going. How could that possibly find the weak spot?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("storm > pylon"), r"where is the grid weakest?"),
                B.Panel(picture("links > ?"), r"too many ways to split it"),
                B.Panel(B.row(pix.graph({'a': (-1.5, 0), 'b': (1.5, 0)}, ['ab'], hot=('ab',), names={'a': '', 'b': ''}), B.arrow(), pix.graph({'a': (0, 0)}, [], lit=('a',), names={'a': ''}), buff=0.8), r"pick a line, glue its ends"),
                B.Panel(picture("mask > magnifier"), r"blindfold, and it still finds it?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"A minimum cut by contraction", r"Can random choices find the weakest link?", lit=(1993,), extra=((1993, r"Karger's contraction"),), part=PART, said='Chapter four. A minimum cut by contraction.')

    def contract(self, key, gkey, good):
        d = load("karger")
        pos = positions()
        edges = [tuple(e) for e in d["edges"]]
        dots = {v: Dot(pos[v], radius=0.13, color=DATA if v < 8 else LAM) for v in range(16)}
        lines = {}
        for i, (u, v) in enumerate(edges):
            ln = Line(pos[u], pos[v], stroke_width=2, color=GREY_B)
            lines[i] = ln
        owner = {v: v for v in range(16)}
        if good:
            head = label(r"Contract random edges until two vertices are left", font_size=32).to_edge(UP, buff=0.3)
        else:
            head = label(r"The same algorithm, \ other coins", font_size=32).to_edge(UP, buff=0.3)
        count = label(rf"16 vertices, \ {d['m']} edges", font_size=22, color=GREY_A).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(head), *[Create(ln) for ln in lines.values()], *[FadeIn(x) for x in dots.values()],
                  FadeIn(count))
        merges = d[key]
        with self.voiceover(
            (
            'A cut of a graph splits its vertices into two sides; its size is the number of edges between them. This'
            ' graph has two dense clusters joined by three edges, so its minimum cut has size three. Finding a '
            "minimum cut is a classic problem, usually solved with maximum flows. <bookmark mark='a'/> David "
            "Karger's algorithm, from 1993, is almost embarrassingly simple. Pick an edge at random and contract it:"
            ' merge its two ends into one vertex, keep all the other edges, and throw away the loops. Repeat until '
            "two vertices are left. The edges between them are a cut. <bookmark mark='b'/> This run kept all three "
            'bridges to the end and found the minimum cut.'
        )
            if good else
            (
            f"Run it again with other coins. <bookmark mark='a'/> This time a bridge was contracted along the way, "
            f"and the two clusters were merged. <bookmark mark='b'/> What is left cuts a single vertex off from the "
            f'rest, a cut of size '
            f"{d['fail_cut']}"
            f'. Each run can fail, so how often does it succeed?'
        )
        ) as vo:
            vo.wait_until("a")
            rt = 0.35
            for a, b in merges:
                ga = [v for v in owner if owner[v] == a]
                target = dots[b].get_center()
                for v in ga:
                    owner[v] = b
                gone = [i for i, (u, v) in enumerate(edges) if i in lines and owner[u] == owner[v]]
                anims = [dots[v].animate.move_to(target).set_opacity(0) for v in ga]
                anims += [FadeOut(lines.pop(i)) for i in gone]
                # the surviving edges of the merged vertices follow it
                for i, (u, v) in enumerate(edges):
                    if i in lines and (owner[u] == b or owner[v] == b) and (u in ga or v in ga):
                        p = target if u in ga else lines[i].get_start()
                        q = target if v in ga else lines[i].get_end()
                        anims.append(lines[i].animate.put_start_and_end_on(p, q))
                self.play(*anims, run_time=rt)
                dots[b].scale(1.12)
            vo.wait_until("b")
            col = YES if good else NO
            a_, b_ = [dots[v] for v in set(owner.values())]
            pa, pb = a_.get_center(), b_.get_center()
            k = len(lines)
            arcs = VGroup(*[ArcBetweenPoints(pa, pb, angle=(i - (k - 1) / 2) * 0.22, color=col, stroke_width=4)
                            for i in range(k)])
            self.play(*[FadeOut(ln) for ln in lines.values()], *[Create(a) for a in arcs])
            res = label(rf"{len(lines)} edges cross: \ " + (r"the minimum cut" if good else r"not the minimum"),
                        font_size=24, color=col).to_edge(DOWN, buff=0.35)
            self.play(FadeOut(count), FadeIn(res))
        self.wait(0.5)
        self.clear_scene()

    def proof(self):
        def kg(hot=False):
            at = {"a": (0, 1), "b": (0, -1), "c": (1.7, 0.7), "e": (1.7, -0.7), "d": (4.3, 0.7), "g": (4.3, -0.7), "h": (6, 0)}
            return pix.graph(at, ["ab", "ac", "be", "ae", "bc", "ce", "cd", "eg", "dg", "dh", "gh"], names={k: "" for k in at}, hot=["cd", "eg"] if hot else (), hue=NO, colors={k: YES for k in "dgh"}, r=0.32)
        
        
        def star():
            at = {"o": (0, 0), **{k: (1.9 * np.cos(t), 1.7 * np.sin(t)) for k, t in enumerate((0.3, 1.5, 2.7, 3.9, 5.2))}}
            return VGroup(pix.graph(at, [("o", k) for k in range(5)], names={"o": "v", **{k: "" for k in range(5)}}, lit=("o",), r=0.32), label(r"$\ge k$", font_size=110, color=HEAD).move_to([4.2, 0, 0]))
        with self.voiceover(
            (
            (
            
            "The proof is as short as the method. Suppose the smallest cut has k edges, and pick one such cut. "
            "<bookmark mark='a'/> Every point has at least k edges. Otherwise, cutting off that one point would "
            "be cheaper. <bookmark mark='b'/> So there are at least n k over two edges in all, and the chance "
            "that the first random edge is one of our k is at most two over n. <bookmark mark='c'/> Gluing never "
            "makes a smaller cut appear. So the same argument works at every step, with one point fewer each "
            "time. <bookmark mark='d'/> Our cut has to survive every step. Multiply the chances, and almost "
            "everything cancels. <bookmark mark='e'/> What's left is two over n times n minus one. <bookmark "
            "mark='f'/> And here's a bonus. Every smallest cut comes out with at least that chance, and the "
            "chances can't add up to more than one. So no connected network has more than n choose two of them."
        )
        )
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(kg(True), r"one minimum cut, of size $k$: will it survive?", HEAD),
                B.Panel(star(), r"every vertex has at least $k$ edges", WHITE),
                B.Panel(B.row(pix.math(r"m \ge \frac{nk}{2}", LAM, 120), B.arrow(), pix.math(r"\frac{k}{m} \le \frac{2}{n}", YES, 140), buff=0.7), r"so a random edge rarely hits the cut", LAM),
                B.Panel(B.row(*[x for n in ("n", "n-1", "n-2") for x in (pix.box(f"${n}$", DATA, 66, w=2.2), B.arrow())], pix.box("2", YES, 66, w=1.4), buff=0.3), r"and the same at every step", WHITE),
                B.Panel(pix.math(r"\frac{n-2}{n}\cdot\frac{n-3}{n-1}\cdot\frac{n-4}{n-2}\cdots\frac{1}{3}", YES, 130), r"survive every step: nearly all of it cancels", YES),
                B.Panel(pix.math(r"\frac{2}{n(n-1)}", HEAD, 220), r"what is left", HEAD),
                B.Panel(B.row(pix.ring(6, 1.5, names={k: "" for k in range(6)}, edge=CTRL), pix.math(r"\le \tbinom{n}{2}", CTRL, 170), buff=1.2), r"so no graph has more minimum cuts than this", CTRL),
            ])
        self.clear_scene()

    def measured(self):
        self.ask(r"Karger's random contraction finds a minimum cut \\ with probability at least...",
                 [r"$\tfrac12$", r"$2 / \bigl(n(n-1)\bigr)$"], 1,
                 say="Contract random edges until two vertices remain. How likely is it that the cut left is a minimum cut?",
                 reveal="At least two over n times n minus one. Small, but repeat it enough and it's almost certain.")
        d = load("karger")
        head = label(rf"Measured: \ {d['trials']:,} runs".replace(",", "{,}"), font_size=34).to_edge(UP, buff=0.35)
        cuts = {int(k): v for k, v in d["cuts"].items()}
        ks = sorted(cuts)[:12]
        top = max(cuts.values())
        bars = VGroup()
        for i, k in enumerate(ks):
            h = 2.6 * cuts[k] / top
            b = Rectangle(width=0.36, height=max(h, 0.02), stroke_width=0, fill_color=YES if k == 3 else GREY_B,
                          fill_opacity=0.85).move_to([-6.0 + i * 0.46, -1.6 + h / 2, 0])
            bars.add(b)
        names = VGroup(*[mono(str(k), 14, GREY_A).next_to(b, DOWN, buff=0.08) for k, b in zip(ks, bars)])
        cap = label(r"the size of the cut found", font_size=18, color=GREY_A).next_to(names, DOWN, buff=0.2)
        res = VGroup(
            label(rf"the minimum cut, \ size 3: \ {d['success']:.1%} of runs".replace("%", r"\%"), font_size=24,
                  color=YES),
            label(rf"the success lower bound $2/(n(n-1))$: \ {d['bound']:.2%}".replace("%", r"\%"), font_size=24, color=HEAD),
            label(r"repeat $\binom{n}{2} \ln n$ times and keep the smallest: \ wrong with probability $\le 1/n$",
                  font_size=20, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        if res.width > 6.6:
            res.width = 6.6
        res.to_edge(RIGHT, buff=0.4).set_y(1.5)
        cx, cy, rr = 5.6, -1.6, 0.85
        cyc = VGroup(*[Dot([cx + rr * math.cos(2 * math.pi * i / 10), cy + rr * math.sin(2 * math.pi * i / 10),
                            0], radius=0.07, color=LAM) for i in range(10)])
        ring = Circle(radius=rr, color=GREY_B, stroke_width=2).move_to([cx, cy, 0])
        cyc_t = VGroup(
            label(rf"a 10-cycle: \ ${d['cycle_expected']} = \binom{{10}}{{2}}$ minimum cuts", font_size=20,
                  color=LAM),
            label(rf"all {d['cycle_mincuts']} found, \ each in {d['cycle_min_share']:.1%}--"
                  rf"{d['cycle_max_share']:.1%} of runs".replace("%", r"\%"), font_size=20, color=WHITE),
            label(rf"$1/45 = {1 / 45:.1%}$: \ the success lower bound is tight here".replace("%", r"\%"), font_size=20,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        if cyc_t.width > 4.3:
            cyc_t.width = 4.3
        cyc_t.next_to(ring, LEFT, buff=0.35)
        with self.voiceover(
            (
            f'We ran the contraction twenty thousand times on the two-cluster graph. Each bar counts the runs that '
            f"ended with a cut of that size. <bookmark mark='a'/> The minimum cut came out in "
            f"{d['success']:.0%}"
            f' of runs. The lower bound promised at least one in a hundred and twenty, under one percent, so the '
            f"observed rate on this graph is about fifteen times the lower bound. <bookmark mark='b'/> The bound is a"
            f' worst case, and repetition does the rest: run it n choose two times log n times and keep the smallest '
            f"cut, and it is wrong with probability at most one over n. <bookmark mark='c'/> The worst case is real. "
            f'In a ring of ten vertices, any two of the ten edges form a minimum cut, which makes forty-five of them,'
            f' exactly n choose two. The runs found all forty-five, each about once in forty-five tries, so here the '
            f'bound is exact.'
        )
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.08),
                      FadeIn(names), FadeIn(cap))
            vo.wait_until("a")
            self.play(FadeIn(res[0]), FadeIn(res[1]), Indicate(bars[0], color=YES))
            vo.wait_until("b")
            self.play(FadeIn(res[2]))
            vo.wait_until("c")
            self.play(Create(ring), FadeIn(cyc), FadeIn(cyc_t))
        self.wait(0.3)
        self.clear_scene()
