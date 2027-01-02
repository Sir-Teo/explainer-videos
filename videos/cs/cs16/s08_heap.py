from __future__ import annotations

from explainer import storyboard as B
from explainer.cs import pics as pix
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


def heap_tree(vals, dy=0.85, dx0=3.2, font_size=18, color=DATA):
    nodes = []
    edges = VGroup()
    for i, v in enumerate(vals):
        depth = (i + 1).bit_length() - 1
        pos_in = i - (2 ** depth - 1)
        width = 2 ** depth
        x = (pos_in - (width - 1) / 2) * (dx0 * 2 / width)
        y = -depth * dy
        c = VGroup(Circle(radius=0.28, color=color, stroke_width=2).set_fill(BG, 1), mono(str(v), font_size, WHITE))
        c[1].move_to(c[0])
        c.move_to([x, y, 0])
        nodes.append(c)
        if i > 0:
            p = nodes[(i - 1) // 2]
            edges.add(Line(p.get_center(), c.get_center(), buff=0.28, color=GREY_B, stroke_width=1.6))
    return VGroup(edges, VGroup(*nodes))


class Heap(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.shape()
        self.heapify()
        self.sort()

    def way_in(self):
        with self.voiceover(
            "In a hospital waiting room, the most urgent goes first. <bookmark mark='a'/> New people keep "
            "arriving, and some can't wait. <bookmark mark='b'/> The staff don't need a perfect list, from the "
            "worst case to the mildest. They only need to know who's next. <bookmark mark='c'/> Can you keep that "
            "one answer ready, for less than the price of a full list?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("hospital"), r"the most urgent goes first"),
                B.Panel(picture("ambulance"), r"and more keep coming"),
                B.Panel(B.row(B.people(5, cols=5, lit=(2,)), B.arrow(), D.stethoscope(2.0), buff=0.6), r"only one question: who's next?"),
                B.Panel(picture("scales > ?"), r"cheaper than a full list?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Heapsort", r"Can a tree live in an array?", lit=(1964,), extra=((1964, r"Williams: \ heapsort; \ Floyd: \ heapify"),), part=PART, said="Chapter seven. Heapsort.")

    def shape(self):
        head = label(r"A heap: \ a tree stored in an array", font_size=34).to_edge(UP, buff=0.3)
        vals = [9, 7, 8, 4, 5, 6, 2, 1, 3, 0]
        assert all(vals[(k-1)//2] >= vals[k] for k in range(1,len(vals)))
        t = heap_tree(vals).move_to(LEFT * 2.6 + UP * 0.4)
        arr = VGroup(*[VGroup(Rectangle(width=0.55, height=0.45, color=GREY_B, stroke_width=1.5),
                              mono(str(v), 16, WHITE)) for v in vals])
        for a in arr:
            a[1].move_to(a[0])
        arr.arrange(RIGHT, buff=0).to_edge(DOWN, buff=1.4)
        idx = VGroup(*[mono(str(k), 12, GREY_B).next_to(a, DOWN, buff=0.06) for k, a in enumerate(arr)])
        pts = VGroup(
            label(r"children of position $i$: \ $2i+1$ and $2i+2$; \ parent: \ $\lfloor (i-1)/2 \rfloor$",
                  font_size=21, color=GREY_A),
            label(r"\textbf{heap order}: \ every parent is at least as large as its children", font_size=21,
                  color=YES),
            label(r"so the maximum is at the root; \ the height is $\lfloor \lg n \rfloor$", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(RIGHT, buff=0.5).shift(UP * 0.8)
        if pts.width > 5.8:
            pts.scale_to_fit_width(5.8)
        with self.voiceover(
            (
            
            "A heap is a family tree with one rule: no child may be bigger than its parent. <bookmark mark='a'/> "
            "You don't need any pointers. Put it in an array, row by row. The children of place i are at two i "
            "plus one, and two i plus two. <bookmark mark='b'/> Check the rule along every line of this tree. "
            "Brothers and sisters can be in any order. That's what makes it cheap. <bookmark mark='c'/> So the "
            "biggest is always at the top, ready to be called. And since each row holds twice as many as the one "
            "above, a million items need only twenty rows."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(t), FadeIn(arr), FadeIn(idx))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]), Indicate(t[1][0], color=HEAD))
        self.wait(0.3)
        self.clear_scene()

    def heapify(self):
        self.ask(r"Floyd builds a heap from $n$ elements bottom-up. \\ The time?", [r"$n$", r"$n \log n$"], 0,
                 say="Floyd builds a heap from the bottom up. How long does it take?",
                 reveal="Linear time: most nodes sit near the bottom, where sifting is cheap.")
        d = load("heap")
        head = label(r"Building a heap in linear time \ (Floyd, \ 1964)", font_size=32).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(r"sift each node down, \ from the last parent back to the root", font_size=22, color=GREY_A),
            label(r"a node at height $h$ costs at most $2h$ comparisons; \ there are about $n / 2^{h+1}$ of them",
                  font_size=22, color=GREY_A),
            MathTex(r"C_{\rm build}\le2\sum_{h\ge1}\left\lfloor n/2^h\right\rfloor<2n",
                    font_size=36, color=YES),
            label(r"most nodes are near the bottom, \ where sifting is cheap", font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.22).next_to(head, DOWN, buff=0.45)
        rows = [[words(r["n"]), words(r["build"]), f"{r['build'] / r['n']:.2f}"] for r in d["rows"]]
        tab = grid_table([r"$n$", r"comparisons to build", r"per element"], rows, widths=[2.2, 3.6, 2.4],
                         row_h=0.4, font_size=19).next_to(steps, DOWN, buff=0.35)
        with self.voiceover(
            "Inserting n elements one by one would build a heap in n log n. Robert Floyd found a better way. "
            "<bookmark mark='a'/> Treat the array as a heap that is wrong everywhere, and fix it from the bottom "
            "up: sift each parent down until it is larger than its children. <bookmark mark='b'/> A node at height "
            "h costs at most two h comparisons, and only about n over two to the h plus one nodes have that height. "
            "<bookmark mark='c'/> The sum of h over two to the h converges to two, so the whole build costs at most "
            "two n comparisons: linear. Most nodes are near the bottom, where sifting is cheap. <bookmark "
            "mark='d'/> Measured, it costs under two comparisons per element at every size."
        ) as vo:
            self.play(FadeIn(head), FadeIn(steps[0]))
            vo.wait_until("a")
            self.play(Indicate(steps[0], color=YES))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(Write(steps[2]), FadeIn(steps[3]))
            vo.wait_until("d")
            self.play(FadeIn(tab))
        self.wait(0.3)
        self.clear_scene()

    def sort(self):
        d = load("heap")
        r = d["rows"][-1]
        with self.voiceover(
            (
            
            "Now it's easy to sort. <bookmark mark='a'/> The biggest is at the top. Swap it to the end, where it "
            "belongs. What's now on top is probably wrong, so let it sink to its place. <bookmark mark='b'/> Do "
            "that n times. Each sinking takes at most about two log n comparisons, so it's n log n at worst. "
            "<bookmark mark='c'/> The table shows what we measured on shuffled input. <bookmark mark='d'/> It "
            "needs no extra room. But it jumps about in memory, and caches don't like that. And equal items may "
            "change places. <bookmark mark='e'/> So many libraries keep it in reserve: they begin with quicksort, "
            "and turn to this one if things go badly."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(pix.tree((9, (7, 3, 5), (8, 2, 6))), r"Heapsort: \ the largest is at the root", HEAD),
                B.Panel(pix.cells([6, 7, 8, 3, 5, 2, 9], lit=(6,)), r"swap it to the end, \ and sift the new root down", GREY_A),
                B.Panel(MathTex(r"(n - 1) \times 2 \lg n", font_size=110), r"$O(n \log n)$, \ even in the \textit{worst} case", YES),
                B.Panel(MathTex(rf"{r['total'] / r['nlgn']:.2f} \ n \lg n", font_size=120),
                        rf"comparisons measured, \ $n = {words(r['n'])}$", GREY_A),
                B.Panel(B.pic("shuffle"), r"$O(1)$ extra storage, \ but not stable", GREY_A),
                B.Panel(B.pic("lifebuoy"), r"introsort's safety net, \ if quicksort goes badly", HEAD),
            ])
        self.clear_scene()
