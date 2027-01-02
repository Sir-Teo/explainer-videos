from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, cells_row, gnode, load, mono)


def tree_pos(parent, origin, dx=0.75, dy=0.95):
    """Leaves left to right in depth-first order; internal nodes centred over their children."""
    kids = {}
    for v, p in enumerate(parent):
        if p >= 0:
            kids.setdefault(p, []).append(v)
    pos, x = {}, [0]

    def walk(v, d):
        ch = kids.get(v, [])
        for c in ch:
            walk(c, d + 1)
        if ch:
            px = np.mean([pos[c][0] for c in ch])
        else:
            px = x[0]
            x[0] += 1
        pos[v] = np.array([px, -d, 0.0])
    walk(0, 0)
    return {v: origin + np.array([p[0] * dx, p[1] * dy, 0]) for v, p in pos.items()}


class RangeMin(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.sparse()
        self.lca()
        self.cartesian()

    def way_in(self):
        with self.voiceover(
            "You want the lowest point on a long mountain trail, between two huts. <bookmark mark='a'/> One "
            "friend knows the first part of that stretch. Another knows the last part, and their parts overlap. "
            "<bookmark mark='b'/> Is that a problem? If you were adding up distances, it would be: you'd count "
            "the middle twice. <bookmark mark='c'/> But the lowest point is the lowest point, however often you "
            "hear about it. That's a small piece of luck, and the next trick lives on it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.house(1.8), VGroup(VMobject(stroke_color='#8FD3A6', stroke_width=9).set_points_smoothly([np.array([x, y, 0.0]) for x, y in ((-2, 0), (-1.2, 0.9), (-0.4, -0.7), (0.5, 1.2), (1.2, -0.2), (2, 0.3))])), D.house(1.8), buff=0.4), r"where is the lowest point?"),
                B.Panel(picture("p1 + p1"), r"two friends, overlapping parts"),
                B.Panel(picture("!ruler"), r"bad for adding up distances"),
                B.Panel(picture("pin"), r"fine for the lowest point"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"Range minimum and lowest common ancestors", r"Can a range minimum take constant time?", lit=(1984, 2000), extra=((1984, r"Harel--Tarjan"), (2000, r"Bender--Farach-Colton")), part=PART, said="Chapter four. Range minimum, and lowest common ancestors.")

    def sparse(self):
        self.ask(r"A static array, $n \log n$ preprocessing. \\ A range-minimum query then costs...", [r"$\log n$",
                 r"a constant"], 1,
                 say="The array never changes. After n log n preprocessing, what does a range minimum cost?",
                 reveal="A constant: two overlapping power-of-two windows.")
        d = load("rmq")
        a, T = d["a"], d["table"]
        l, r = d["query"]
        j = d["j"]
        head = label(r"The sparse table: \ minima of every power-of-two window", font_size=30).to_edge(UP, buff=0.3)
        w = 0.62
        x0 = -w * len(a) / 2 + w / 2
        rows = VGroup()
        for lev, row in enumerate(T):
            g = VGroup()
            for i, idx in enumerate(row):
                c = np.array([x0 + i * w, 2.0 - lev * 0.62, 0])
                sq = Rectangle(width=w, height=0.5, stroke_color=GREY_B, stroke_width=1.0).move_to(c)
                g.add(VGroup(sq, mono(str(a[idx]), 18, WHITE if lev == 0 else HEAD).move_to(c)))
            rows.add(g)
        levl = VGroup(*[label(rf"$2^{lev}$", font_size=18, color=GREY_A).next_to(rows[lev], LEFT, buff=0.2)
                        for lev in range(len(T))])
        idx = VGroup(*[mono(str(i), 14, GREY_C).next_to(rows[0][i], UP, buff=0.06) for i in range(len(a))])
        w1 = SurroundingRectangle(rows[j][l], color=YES, buff=0.03, stroke_width=3)
        w2 = SurroundingRectangle(rows[j][r - (1 << j) + 1], color=YES, buff=0.03, stroke_width=3)
        notes = VGroup(
            label(rf"row $j$ holds the minimum of each window of length $2^j$: \ {d['cells']} cells, \ "
                  r"$O(n \log n)$", font_size=21, color=HEAD),
            label(rf"query $[{l}, {r}]$: \ two windows of length $2^{j} = {1 << j}$, \ "
                  rf"$[{d['windows'][0][0]}, {d['windows'][0][1]}]$ and $[{d['windows'][1][0]}, {d['windows'][1][1]}]$, "
                  rf"\ overlap: \ min {d['min']}", font_size=21, color=YES),
            label(r"overlap is harmless because $\min(x, x) = x$: \ \textbf{idempotence} buys $O(1)$ queries",
                  font_size=21, color=WHITE),
            label(r"(a sum would count the overlap twice: \ use a Fenwick tree for sums)", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "If the array never changes, a range minimum can be answered with two table lookups. <bookmark mark='a'/> Precompute the minimum of every window whose length is a power of two. Row zero is the array itself; each row is built from the one above, the smaller of two neighbouring windows. That is n log n numbers. <bookmark mark='b'/> To answer positions two to twelve, a range of eleven, take the largest power of two that fits, eight, and look up two windows of length eight: one starting at the left end, one ending at the right end. <bookmark mark='c'/> They overlap, and for the minimum that does not matter, because the minimum of a number with itself is that number. <bookmark mark='d'/> For a sum the overlap would be counted twice, which is why sums use the trees of the last two chapters."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rows[0]), FadeIn(idx), FadeIn(levl[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(rw, lv)) for rw, lv in zip(rows[1:], levl[1:])], lag_ratio=0.4),
                      FadeIn(notes[0]), run_time=2.5)
            vo.wait_until("b")
            self.play(Create(w1), Create(w2), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def lca(self):
        d = load("rmq")
        parent = d["parent"]
        head = label(r"Lowest common ancestors, \ two ways", font_size=32).to_edge(UP, buff=0.3)
        pos = tree_pos(parent, np.array([-6.0, 2.1, 0]), dx=0.62, dy=0.9)
        edges = VGroup(*[Line(pos[p], pos[v], color=GREY_B, stroke_width=1.6, buff=0.24)
                         for v, p in enumerate(parent) if p >= 0])
        nodes = VGroup(*[gnode(str(v), pos[v], color=DATA, r=0.24, font=17) for v in range(len(parent))])
        eul, dep = d["euler"], d["depth"]
        cw = 0.36
        x0 = -0.4
        tour = VGroup()
        for i, (v, dd) in enumerate(zip(eul, dep)):
            c = np.array([x0 + (i % 12) * cw, 1.3 - (i // 12) * 1.25, 0])
            tour.add(VGroup(mono(str(v), 16, WHITE).move_to(c), mono(str(dd), 13, GREY_C).move_to(c + DOWN * 0.32)))
        tl = label(r"Euler tour: \ node, \ and its depth below", font_size=19, color=GREY_A).next_to(tour, UP,
                                                                                                   buff=0.15)
        tl.align_to(tour, LEFT)
        f7, f4 = d["first"]["7"], d["first"]["4"]
        span = VGroup(*[SurroundingRectangle(tour[i], color=YES, buff=0.02, stroke_width=2) for i in range(f7, f4 + 1)])
        notes = VGroup(
            label(rf"LCA(7, 4): \ the shallowest node between their first visits \ (positions {f7}--{f4}): \ "
                  rf"node {d['lca_7_4']}", font_size=21, color=YES),
            label(r"so LCA is range minimum on the depths: \ $O(n \log n)$ to build, \ $O(1)$ per query", font_size=21,
                  color=HEAD),
            label(rf"\textbf{{binary lifting}}: \ store each node's $2^j$-th ancestor; \ LCA(9, 11) = "
                  rf"{d['lca_9_11']} after {d['lift_steps']} jump{'' if d['lift_steps'] == 1 else 's'}", font_size=21, color=LAM),
            label('rooted-tree ancestors: taxonomies and phylogenies; \\\\ version histories are DAGs and may have several merge bases', font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "In a family tree, who is the closest shared ancestor of two cousins? In a tree of nodes, that's "
            "called the lowest common ancestor. <bookmark mark='a'/> Walk all the way round the tree, and write "
            "down each node you pass, and how deep it is. <bookmark mark='b'/> Now look between your first visit "
            "to seven and your first visit to four. The shallowest node in that stretch is the answer: node one. "
            "<bookmark mark='c'/> So the question has become a range minimum, and the two-window table answers it "
            "in constant time. <bookmark mark='d'/> Another way is to let every node remember its ancestors one, "
            "two, four and eight steps up, and jump. Both need a true tree, where each node has one parent. The "
            "history of a software project can have several."
        ) as vo:
            self.play(FadeIn(head), Create(edges), FadeIn(nodes))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(t) for t in tour], lag_ratio=0.05), FadeIn(tl), run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(span), FadeIn(notes[0]), Indicate(nodes[d["lca_7_4"]], color=YES))
            vo.wait_until("c")
            self.play(FadeIn(notes[1]))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]), FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def cartesian(self):
        d = load("rmq")
        a, par = d["a"], d["cartesian"]
        head = label(r"The other direction: \ the Cartesian tree", font_size=32).to_edge(UP, buff=0.3)
        n = len(a)
        depth = [0] * n
        for i in range(n):
            k, dd = i, 0
            while par[k] != -1:
                k = par[k]
                dd += 1
            depth[i] = dd
        w = 0.7
        pos = {i: np.array([-w * n / 2 + w * (i + 0.5), 2.0 - depth[i] * 0.72, 0]) for i in range(n)}
        edges = VGroup(*[Line(pos[par[i]], pos[i], color=GREY_B, stroke_width=1.5, buff=0.22)
                         for i in range(n) if par[i] != -1])
        nodes = VGroup(*[gnode(str(a[i]), pos[i], color=HEAD, r=0.22, font=16) for i in range(n)])
        notes = VGroup(
            label('root: leftmost minimum; equal values ordered by index; \\\\ parent values are non-strict minima',
                  font_size=21, color=HEAD),
            label(r"built in $O(n)$ with one stack \ (chapter 5's monotonic stack)", font_size=21, color=WHITE),
            label(r"RMQ$(l, r)$ on the array $=$ LCA$(l, r)$ in this tree: \ the two problems are \textbf{the same}",
                  font_size=21, color=YES),
            label('cited: linear preprocessing and constant queries; \\\\ implemented here: sparse-table $O(n\\log n)$ preprocessing', font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "It works the other way round too: a list of numbers can be turned into a tree. <bookmark mark='a'/> "
            "Put the smallest number at the top, the leftmost one if there's a tie. Then do the same with "
            "everything to its left, and everything to its right. That is called a Cartesian tree. <bookmark "
            "mark='b'/> One pass with a stack builds it in linear time. <bookmark mark='c'/> Now the smallest "
            "number between two positions is exactly their lowest common ancestor. We checked every range in the "
            "picture. So the two problems are one problem. <bookmark mark='d'/> With a cleverer construction, by "
            "Bender and Farach-Colton, even the preparation takes only linear time. Ours takes n log n."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(nd) for nd in nodes], lag_ratio=0.06), Create(edges), FadeIn(notes[0]),
                      run_time=2.5)
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
