from __future__ import annotations

from explainer import storyboard as B
from explainer.cs import pics as pix
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs56.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load


class Hook(WatchScene):
    def construct(self):
        self.rumour()
        self.drawings()
        self.title(PART)

    def rumour(self):
        with self.voiceover(
            "Start a rumour in two towns of the same size. <bookmark mark='a'/> In the first, people only talk to "
            "the neighbours next door. The rumour creeps from house to house, and takes weeks to get across. "
            "<bookmark mark='b'/> In the second, everyone also has one friend somewhere else in town. In a few "
            "steps, everybody knows. <bookmark mark='c'/> On a map you could hardly tell the two towns apart. "
            "<bookmark mark='d'/> But there is one number that tells you which is which, and you can work it out "
            "without starting any rumour at all."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("megaphone > p10"), r"start a rumour in two towns"),
                B.Panel(picture("house > house > house"), r"only neighbours talk: weeks"),
                B.Panel(B.row(pix.ring(14, r=1.7, chords=((0, 5), (2, 9), (4, 12), (7, 1), (10, 3), (6, 13))), buff=0.5), r"one far friend each: a few steps"),
                B.Panel(picture("house*6 = house*6"), r"on a map, they look the same"),
                B.Panel(B.row(B.say_(r'$\lambda_2$', '#FFD166', 200)), r"one number tells them apart"),
            ])
        self.clear_scene()

    def drawings(self):
        head = label(r"Two graphs, \ one number apart", font_size=36).to_edge(UP, buff=0.3)
        import math
        import random
        rng = random.Random(4)
        n = 16

        def ring_graph(center, chords):
            pts = [center + 1.9 * np.array([math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n), 0])
                   for k in range(n)]
            edges = [(k, (k + 1) % n) for k in range(n)] + chords
            lines = VGroup(*[Line(pts[a], pts[b], color=GREY_C, stroke_width=1.6) for a, b in edges])
            dots = VGroup(*[Dot(p, radius=0.07, color=WHITE) for p in pts])
            return VGroup(lines, dots)

        left = ring_graph(LEFT * 3.4 + DOWN * 0.3, [(k, k + 2) for k in range(n) if k % 4 in (0, 1)])
        perm = list(range(n))
        rng.shuffle(perm)
        right = ring_graph(RIGHT * 3.4 + DOWN * 0.3, [(perm[2 * k], perm[2 * k + 1]) for k in range(n // 2)])
        l1 = label(r"each vertex: \ 3 neighbours, \ local chords", font_size=19, color=GREY_A).next_to(left, DOWN,
                                                                                                buff=0.3)
        l2 = label(r"each vertex: \ 3 neighbours, \ random chords", font_size=19, color=GREY_A).next_to(right, DOWN,
                                                                                                 buff=0.3)
        A1 = np.zeros((n, n))
        A2 = np.zeros((n, n))
        for (A, extra) in ((A1, [(k, k + 2) for k in range(n) if k % 4 in (0, 1)]),
                           (A2, [(perm[2 * k], perm[2 * k + 1]) for k in range(n // 2)])):
            for a, b in [(k, (k + 1) % n) for k in range(n)] + extra:
                A[a, b] = A[b, a] = 1
        def gap(A):
            d = A.sum(axis=1)
            N = np.eye(n) - A / np.sqrt(np.outer(d, d))
            return float(np.sort(np.linalg.eigvalsh(N))[1])
        g1 = label(rf"$\lambda_2 = {gap(A1):.3f}$", font_size=28, color=NO).next_to(l1, DOWN, buff=0.2)
        g2 = label(rf"$\lambda_2 = {gap(A2):.3f}$", font_size=28, color=YES).next_to(l2, DOWN, buff=0.2)
        with self.voiceover(
            "Here are two graphs. <bookmark mark='a'/> Each has sixteen vertices arranged in a ring, and some extra "
            "edges. On the left the extra edges are short chords between near neighbours; on the right they are "
            "random. <bookmark mark='b'/> In a drawing they look much alike. But one number tells them apart: the "
            "second smallest eigenvalue of a matrix built from the graph. <bookmark mark='c'/> On the left it is "
            "small: the graph is easy to cut in two, and a random walk on it takes a long time to forget where it "
            "started. On the right it is almost three times larger: no cut is cheap, and walks mix fast. This part is about "
            "what the eigenvalues of a graph know."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Create(left[0]), FadeIn(left[1]), Create(right[0]), FadeIn(right[1]), run_time=2)
            self.play(FadeIn(l1), FadeIn(l2))
            vo.wait_until("b")
            self.play(Indicate(left), Indicate(right))
            vo.wait_until("c")
            self.play(FadeIn(g1), FadeIn(g2))
        self.wait(0.4)
        self.clear_scene()

_ = (BG, DATA, KERN, LAM, NO, YES)
