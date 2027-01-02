from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import geometry as G
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)

SIDE = 5.6
ORG = np.array([-3.0, -0.4, 0])
DEPTH = [DATA, YES, LAM, HEAD, CTRL, GREY_B, GREY_C]


def S(p):
    return ORG + np.array([(p[0] - 0.5) * SIDE, (p[1] - 0.5) * SIDE, 0])


class KdTree(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.build()
        self.boundary()
        self.measured()
        self.others()

    def way_in(self):
        with self.voiceover(
            "You drag the map to a new part of town, and a dozen cafés pop up at once. <bookmark mark='a'/> There "
            "are millions of cafés in the world. Nobody checked them all to see whether they were on your screen. "
            "<bookmark mark='b'/> So how did the map know which ones to leave out, <bookmark mark='c'/> without "
            "even looking at them?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("phone > teacup*6"), r"a dozen cafés, at once"),
                B.Panel(picture("world + teacup*16"), r"out of millions"),
                B.Panel(picture("!teacup*8"), r"how did it skip the rest?"),
                B.Panel(picture("eye_crossed > ?"), r"without looking at them?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Range searching", r"Which points lie in this rectangle?", lit=(1975, 1978), extra=((1975, r"Bentley's kd-tree"), (1978, r"range trees")), part=PART, said="Chapter ten. Range searching.")

    def build(self):
        d = load("kd")
        P = d["P"]
        head = label(r"A kd-tree: \ split at the median, \ alternating $x$ and $y$", font_size=30).to_edge(UP, buff=0.3)
        frame = Square(side_length=SIDE, color=GREY_B, stroke_width=1.5).move_to(S((0.5, 0.5)))
        pts = VGroup(*[Dot(S(p), radius=0.055, color=WHITE) for p in P])
        levels = {}
        for x0, y0, x1, y1, dep in d["cells"]:
            levels.setdefault(dep, VGroup()).add(Line(S((x0, y0)), S((x1, y1)), color=DEPTH[min(dep, 6)],
                                                      stroke_width=max(3.2 - 0.5 * dep, 1.0)))
        (lx, ly), (hx, hy) = d["box"]
        q = Rectangle(width=(hx - lx) * SIDE, height=(hy - ly) * SIDE, color=NO, stroke_width=3).move_to(
            S(((lx + hx) / 2, (ly + hy) / 2))).set_fill(NO, 0.1)
        inside = VGroup(*[Dot(S(P[i]), radius=0.08, color=NO) for i in d["inside"]])
        side = VGroup(
            flush(r"split the points at the median $x$; \\ split each half at its median $y$; \ repeat", font_size=21,
                  color=WHITE),
            flush('median partition at each level: \\ $O(n\\log n)$ build model, $O(n)$ space', font_size=21, color=DATA),
            flush(r"a query descends only into cells \\ that meet the rectangle", font_size=21, color=NO),
            label(rf"here: \ {len(d['inside'])} points reported, \ {d['visited']} of "
                  rf"{2 * len(P) - 1} nodes visited", font_size=21, color=HEAD),
            flush(r"a vertical line crosses $O(\sqrt n)$ cells: \\ a query costs $O(\sqrt n + k)$", font_size=21,
                  color=YES),
            label(r"Bentley (1975), \ as a Stanford undergraduate", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.4)
        if side.width > 5.4:
            side.width = 5.4
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "Which cafés are on the screen? Checking each one takes too long. <bookmark mark='a'/> In 1975 Jon "
            "Bentley cut the map in a clever way. Split the cafés into a left half and a right half. Split each "
            "half into top and bottom, then left and right again, until every box holds one. <bookmark mark='b'/> "
            "That takes n log n steps, once. <bookmark mark='c'/> To answer a question, start from the whole map, "
            "and only go into boxes that touch the screen. <bookmark mark='d'/> Here we visit forty-six boxes out "
            "of a hundred and nineteen. <bookmark mark='e'/> Why so few? The extra work is only along the edge of "
            "the screen. That edge crosses about the square root of n boxes. Then add one step for every café you "
            "show. <bookmark mark='f'/> Bentley thought of it while he was still an undergraduate at Stanford."
        ) as vo:
            self.play(FadeIn(head), FadeIn(frame), FadeIn(pts))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            for dep in sorted(levels):
                self.play(LaggedStart(*[Create(x) for x in levels[dep]], lag_ratio=0.05),
                          run_time=0.6 + 0.15 * dep)
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), Create(q))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), FadeIn(inside, scale=1.5))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
            vo.wait_until("f")
            self.play(FadeIn(side[5]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        self.ask(r"A 2-D kd-tree, a rectangle query. \\ Worst case, reporting $k$ points?",
                 [r"$\log n$", r"$\sqrt{n} + k$", r"$n$"], 1,
                 say="A two-dimensional kd-tree answers a rectangle query. What's the worst case?",
                 reveal="Square root of n, plus the points it reports.")
        d = load("kd")
        head = label(r"Square queries of side 0.02 in the unit square", font_size=32).to_edge(UP, buff=0.35)
        rows = [[words(r["n"]), f"{r['k']:.1f}", f"{r['visited']:.0f}", f"{r['sqrt_n']:.0f}",
                 f"{r['visited'] / (r['sqrt_n'] + r['k']):.2f}", f"{r['build_s']:.2f} s"] for r in d["rows"]]
        tab = grid_table([r"points $n$", r"reported $k$", r"nodes visited", r"$\sqrt n$", r"visited$/(\sqrt n + k)$",
                          r"build"], rows, widths=[2.2, 2.0, 2.2, 1.4, 3.2, 1.6], row_h=0.5, font_size=21,
                         mono_cols=(), colors=[[WHITE, HEAD, NO, GREY_A, YES, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        notes = VGroup(
            label('40 queries per size, all checked; \\ node visits are counts, not query timings',
                  font_size=22, color=WHITE),
            label('for balanced kd-trees in fixed $d$: \\ reporting bound $O(n^{1-1/d}+k)$', font_size=22,
                  color=NO),
        ).arrange(DOWN, buff=0.3).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "Here it is on up to three hundred thousand random points, with forty questions for each size. Every "
            "answer was checked against a full search. <bookmark mark='a'/> The number of boxes visited stays "
            "below the square root of n plus the points found. The theory would allow a few times more. We count "
            "boxes here, and not seconds. The last column is the time to build. <bookmark mark='b'/> In more "
            "dimensions, the square root becomes a higher and higher power of n. So the more directions there "
            "are, the less it helps."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3))
            for mk, nt in zip("ab", notes):
                vo.wait_until(mk)
                self.play(FadeIn(nt))
        self.wait(0.3)
        self.clear_scene()

    def others(self):
        def stab():
            g = VGroup()
            for k, (a, b) in enumerate(((-4, -1), (-2.6, 1.2), (-0.4, 3.4), (1.6, 4.2), (-3.4, 2.4))):
                g.add(Line([a, 1.3 - 0.65 * k, 0], [b, 1.3 - 0.65 * k, 0], stroke_width=16, color=YES if a <= 0.6 <= b else GREY_C))
            return g.add(Line([0.6, 1.8, 0], [0.6, -1.8, 0], stroke_width=6, color=HEAD))
        
        
        def rects():
            small = [((-3.0, 0.7), 1.2, 0.8), ((-1.9, -0.1), 0.8, 0.9), ((-2.9, -0.8), 1.0, 0.6), ((1.2, 0.9), 0.9, 0.7), ((2.5, 0.3), 1.2, 0.9), ((1.5, -0.9), 1.3, 0.6)]
            return VGroup(*[Rectangle(width=w, height=h, stroke_width=4, color=DATA, fill_opacity=0.3).move_to([*c, 0]) for c, w, h in small],
                          *[Rectangle(width=w, height=h, stroke_width=6, color=HEAD).move_to([*c, 0]) for c, w, h in (((-2.55, 0.0), 2.4, 2.6), ((1.95, 0.05), 2.6, 2.7))])
        with self.voiceover(
            
            
            "If you can spare the memory, you can be faster still. <bookmark mark='a'/> A range tree sorts the "
            "points from left to right, and every part also keeps its own points sorted from bottom to top. "
            "<bookmark mark='b'/> It takes n log n space, and answers in about log squared n steps, plus one for "
            "each point. <bookmark mark='c'/> Chazelle and Guibas saved one of the logs. They added shortcuts "
            "from each list to the next, so you only search once. <bookmark mark='d'/> Other trees answer a "
            "different question: which of these time slots include three o'clock? <bookmark mark='e'/> And "
            "databases use R-trees, which pack things that are close together into one box. Most map servers rest "
            "on them."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.server_rack(2.6), B.arrow(), B.pic("clock", 2.2), buff=0.9), r"spend space to save time", HEAD),
                B.Panel(B.row(pix.tree(("", ("", "", ""), ("", "", "")), dx=1.1, dy=1.1, lit=(1,), r=0.36), B.arrow(), pix.cells(("1", "4", "6", "9"), color=HEAD, side=1.0), buff=0.7), r"range tree: by $x$, and each node lists its $y$'s", DATA),
                B.Panel(B.row(B.named(pix.math(r"n \log n", NO, 130), r"space", GREY_A, 52), B.named(pix.math(r"\log^2 n + k", YES, 130), r"a query", GREY_A, 52), buff=1.4), r"what that buys", WHITE),
                B.Panel(pix.over(pix.cells((1, 3, 4, 6, 8, 9), color=LAM, side=0.9, lit=(3,)), B.arrow(0.9).rotate(-PI / 2), pix.cells((3, 6, 9), color=LAM, side=0.9, lit=(1,)), buff=0.2), r"fractional cascading: search once, then follow", LAM),
                B.Panel(stab(), r"interval trees: who contains this point?", YES),
                B.Panel(rects(), r"R-trees: under most map servers", HEAD),
            ])
        self.clear_scene()


    def boundary(self):
        points = np.array([[1.,0.],[1.,1.],[1.,1.],[2.,1.]])
        tree = G.KDTree(points)
        got = sorted(tree.range((1.,0.),(1.,1.)))
        assert got == [0,1,2]
        head = label('Closed range queries include split-plane ties',font_size=32).to_edge(UP,buff=.35)
        pos = lambda x,y: np.array([-3.6+(x-1)*2.8,-1.2+y*2.5,0])
        split = DashedLine(pos(1,-.3),pos(1,1.4),color=LAM,stroke_width=3)
        query = Line(pos(1,0),pos(1,1),color=HEAD,stroke_width=12).set_opacity(.5)
        dots = VGroup(*[Dot(pos(*q),radius=.11,color=YES if i in got else GREY_B)for i,q in enumerate(points)])
        duplicate = Circle(radius=.2,color=DATA,stroke_width=3).move_to(pos(1,1))
        labels = VGroup(label('record 0',font_size=21,color=YES).next_to(pos(1,0),LEFT),
                        label('records 1 and 2',font_size=21,color=YES).next_to(pos(1,1),LEFT),
                        label('record 3',font_size=21,color=GREY_A).next_to(pos(2,1),DOWN))
        notes = VGroup(
            MathTex(r'[1,1]\times[0,1]',font_size=40,color=HEAD),
            label('two records share the same coordinates',font_size=22,color=DATA),
            label('equal split coordinates may occur in both children',font_size=22,color=LAM),
            label(r'$\ell_x=s$: \ visit the left child too',font_size=25,color=YES),
            label('returned records: 0, 1, 2',font_size=26,color=YES),
        ).arrange(DOWN,buff=.4).move_to(RIGHT*2.8)
        if notes.width>7.:notes.width=7.;notes.set_x(2.8)
        with self.voiceover(
            "A detail that catches many programmers. <bookmark mark='a'/> Ask for everything at x equal to one, "
            "with y from zero to one, ends included. There are three records there, and two of them are at the "
            "very same spot. <bookmark mark='b'/> When we split the points in half, equal values can land on "
            "either side. So if the edge of the question is right on the split, you have to look on both sides. "
            "Skip one, and you lose a record. <bookmark mark='c'/> Ours finds all three: zero, one and two.") as vo:
            self.play(FadeIn(head),Create(split),FadeIn(dots),FadeIn(labels),FadeIn(notes[0]))
            vo.wait_until('a');self.play(Create(query),Create(duplicate),FadeIn(notes[1]))
            vo.wait_until('b');self.play(FadeIn(notes[2]),FadeIn(notes[3]))
            vo.wait_until('c');self.play(FadeIn(notes[4]),Indicate(duplicate,color=YES))
        self.wait(.3);self.clear_scene()
