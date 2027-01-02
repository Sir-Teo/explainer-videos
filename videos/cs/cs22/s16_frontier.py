from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.exact()
        self.threesum()
        self.neighbours()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "Here's a list of numbers. Can you find three that add up to nothing? <bookmark mark='a'/> With a "
            "dozen, it takes you a minute or two. <bookmark mark='b'/> With a million, even a fast computer has a "
            "long job, and nobody knows a really better way. <bookmark mark='c'/> It looks like a toy. But dozens "
            "of questions about points and lines are stuck behind this very one."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'$-$7', '#FFD166', 100), B.say_(r'12', '#5AC8FA', 100), B.say_(r'3', '#FFD166', 100), B.say_(r'$-$5', '#5AC8FA', 100), B.say_(r'4', '#FFD166', 100), B.say_(r'9', '#5AC8FA', 100), buff=0.6), r"which three make zero?"),
                B.Panel(B.row(*[B.say_(t, '#4CD98A', 110) for t in (r'$-$7', '+', '3', '+', '4', '=', '0')], buff=0.35), r"found it"),
                B.Panel(picture("server_rack > hourglass"), r"a million numbers take long"),
                B.Panel(picture("lock + graph"), r"many questions behind one door"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ exactness, \ 3SUM \ and nearest neighbours", r"What can geometry still not do fast, \ or right?", lit=(1995, 2015), extra=((1995, r"Gajentaan--Overmars"), (2015, r"Andoni--Razenshteyn")), part=PART, said="Chapter fifteen. Frontier: exactness, three-sum, and nearest neighbours.")

    def exact(self):
        d = load("frontier")
        def tie(moved):
            e = 0.45 if moved else 0
            p = [np.array(q, float) for q in ((-1.4, -0.7, 0), (0, e, 0), (1.4, 0.7, 0))]
            return VGroup(DashedLine(p[0], p[2], color=GREY_C, stroke_width=4), *[Dot(q, radius=0.17, color=HEAD if k == 1 else LAM) for k, q in enumerate(p)])
        with self.voiceover(
            
            "Can geometry be right every time? <bookmark mark='a'/> Getting one sign right is only the start. The "
            "rest of the program has to be right as well, and have a rule for ties. Our tiny triangle showed how "
            "easily a test can fool itself. <bookmark mark='b'/> Exact sums are much slower. This is how much, in "
            "our program, on points that are nearly in line. <bookmark mark='c'/> So use the quick way when you "
            "can, and the slow one when you must. <bookmark mark='d'/> For ties, you can pretend that every point "
            "has moved by a hair. That settles each tie the same way every time. It doesn't repair numbers that "
            "were already rounded. <bookmark mark='e'/> And when new points are built from old ones, and more "
            "from those, the exact numbers get longer and longer. Sooner or later you have to round, and the art "
            "is to do it without tying the map in knots."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.mono("0.1 + 0.2", DATA, 76), label(r"$\neq$", font_size=130, color=NO), pix.mono("0.3", DATA, 76), buff=0.6), r"exact geometric computation", HEAD),
                B.Panel(B.row(*[B.named(pix.tick(1.1), t, YES, 46) for t in (r"exact tests", r"right invariants", r"rules for ties")], buff=1.2), r"robustness needs all three", WHITE),
                B.Panel(B.row(B.named(B.say_(f"{d['float_ns']:.0f} ns", YES, 110), r"floating point", GREY_A, 50), B.named(B.say_(f"{d['exact_ns'] / 1000:.0f} $\\mu$s", NO, 110), r"exact, in our Python", GREY_A, 50), buff=1.6), r"exactness is slow, here at least", NO),
                B.Panel(B.row(pix.box(r"fast test", YES, 58), B.arrow(), pix.box(r"certain?", HEAD, 58), B.arrow(), pix.box(r"exact test", NO, 58), buff=0.45), r"so pay only when the fast answer is in doubt", YES),
                B.Panel(B.row(tie(False), B.arrow(), tie(True), buff=1.0), r"ties: pretend the points moved a little", LAM),
                B.Panel(B.row(pix.bits("101", size=54), B.arrow(), pix.bits("1011011", size=54), B.arrow(), pix.bits("101101110010110", size=54), buff=0.4), r"but each construction needs more bits", HEAD),
            ])
        self.clear_scene()

    def threesum(self):
        self.ask(r"Three-sum in time $n^{1.9}$?", [r"known", r"conjectured impossible"], 1,
                 say="Could three-sum be solved in time n to the one point nine?",
                 reveal="It's conjectured not, and many geometry problems inherit that conjectured quadratic wall.")
        d = load("frontier")
        head = label(r"3SUM: \ the quadratic wall of the plane", font_size=34).to_edge(UP, buff=0.35)
        nums = d["nums"]
        O = np.array([-3.6, -0.5, 0])
        sx, sy = 0.052, 1.05e-5

        def P(x, y):
            return O + np.array([x * sx, y * sy, 0])
        cub = ParametricFunction(lambda t: P(t, t ** 3), t_range=[-64, 64], color=GREY_D, stroke_width=1.5)
        axes = VGroup(Line(P(-66, 0), P(66, 0), color=GREY_D, stroke_width=1),
                      Line(P(0, -2.6e5), P(0, 2.6e5), color=GREY_D, stroke_width=1))
        pts = VGroup(*[Dot(P(a_, a_ ** 3), radius=0.06, color=HEAD) for a_ in nums])
        tl = VGroup()
        for (a_, b_, c_), col in zip(d["triples"], (YES, LAM)):
            xs = sorted((a_, b_, c_))
            m = (xs[2] ** 3 - xs[0] ** 3) / (xs[2] - xs[0])
            k = xs[0] ** 3 - m * xs[0]
            lo, hi = xs[0] - 6, xs[2] + 6
            tl.add(VGroup(Line(P(lo, m * lo + k), P(hi, m * hi + k), color=col, stroke_width=2.5),
                          *[Dot(P(x, x ** 3), radius=0.09, color=col) for x in xs]))
        cap = label(r"the 14 numbers, \ lifted to $(a, a^3)$; \\ the axes are scaled differently, \ which keeps lines "
                    r"straight", font_size=18, color=GREY_A).next_to(axes, DOWN, buff=0.15)
        trip = r"; \ ".join(rf"${a_} + {b_} + {c_} = 0$".replace("+ -", "- ") for a_, b_, c_ in d["triples"])
        lines = VGroup(
            flush(r"3SUM: \ do three of $n$ numbers sum to zero? \\ $O(n^2)$ is easy", font_size=22, color=WHITE),
            MathTex('\\begin{gathered}(a-b)(b-c)(c-a)\\ne0:\\\\a+b+c=0\\iff(a,a^3),(b,b^3),(c,c^3)\\text{ collinear}\\end{gathered}', font_size=28, color=LAM),
            flush(rf"our 14 numbers: \ {trip}; \\ and exactly {len(d['collinear'])} collinear triples", font_size=21,
                  color=YES),
            flush(r"Gajentaan and Overmars (1995): \ collinearity, \\ covering by strips, \ motion planning among "
                  r"segments, \\ \dots\ are all \textbf{3SUM-hard}", font_size=21, color=HEAD),
            flush('selected real-RAM results: Gr\\o nlund--Pettie (2014), Chan (2018); \\\\ truly subquadratic 3SUM is a model-dependent conjecture', font_size=21, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.35)
        if lines.width > 6.6:
            lines.width = 6.6
            lines.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "Back to the list of numbers. <bookmark mark='a'/> Sort them, and then work inwards from both ends. "
            "That takes about n squared steps. <bookmark mark='b'/> Now the surprise. Turn each number a into the "
            "point a, a cubed. Three of these points lie on one line exactly when their numbers add up to zero. "
            "<bookmark mark='c'/> Here are our fourteen numbers. <bookmark mark='d'/> Two triples add up to zero, "
            "and the same two lie on lines. We checked them all. <bookmark mark='e'/> Gajentaan and Overmars "
            "found many problems like this. If you could solve one of them much faster, you could solve this "
            "puzzle much faster too. <bookmark mark='f'/> In 2014 and 2018 people shaved a little off the n "
            "squared. Whether you can do much better, nobody has proved either way."
        ) as vo:
            self.play(FadeIn(head), FadeIn(axes))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]), Create(cub))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(x, scale=1.5) for x in pts], lag_ratio=0.1), FadeIn(cap))
            vo.wait_until("d")
            self.play(FadeIn(lines[2]), LaggedStart(*[Create(t) for t in tl], lag_ratio=0.5), run_time=2.0)
            vo.wait_until("e")
            self.play(FadeIn(lines[3]))
            vo.wait_until("f")
            self.play(FadeIn(lines[4]))
        self.wait(0.3)
        self.clear_scene()

    def neighbours(self):
        def near(n=40):
            p = np.random.default_rng(6).uniform([-3.4, -1.7], [3.4, 1.7], (n, 2))
            q = np.array([0.4, 0.1])
            k = int(np.argmin(np.linalg.norm(p - q, axis=1)))
            return VGroup(*[Dot([*v, 0], radius=0.09, color=DATA) for v in p], Circle(radius=float(np.linalg.norm(p[k] - q)), stroke_width=5, color=YES).move_to([*q, 0]), Dot([*q, 0], radius=0.16, color=HEAD), Dot([*p[k], 0], radius=0.14, color=YES))
        
        
        def net(stuck):
            at = {"a": (0, 0), "b": (1.2, 0.8), "c": (1.2, -0.8), "d": (2.4, 0.1), "e": (4.0, 0.1)}
            return pix.graph(at, ["ab", "ac", "bd", "cd", "bc"] + ([] if stuck else ["de"]), names={k: "" for k in at}, colors={"e": YES, "a": HEAD}, r=0.28, hot=[] if stuck else ["ab", "bd", "de"])
        with self.voiceover(
            
            "And finding neighbours in many dimensions? <bookmark mark='a'/> In the worst case, getting the exact "
            "answer seems to need either a huge index or a long search. That doesn't rule out doing well on real "
            "data. <bookmark mark='b'/> If a neighbour up to c times further away will do, hashing helps. The "
            "cost is n to a power, about one over c squared. <bookmark mark='c'/> In 2015 Andoni and Razenshteyn "
            "made it smaller, by letting the hash adapt to the data. Among methods of this kind, that's as good "
            "as it gets. <bookmark mark='d'/> In 2023 Indyk and Xu built inputs on which several popular networks "
            "fail badly, HNSW among them. <bookmark mark='e'/> And for one version, a slowly built DiskANN, they "
            "proved a promise that holds when the data is simple enough. So the details matter."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(near(), r"nearest neighbours: what is possible?", HEAD),
                B.Panel(B.row(pix.math(r"d \to \infty", NO, 150), B.pic("clock", 2.2), buff=1.0), r"exact search: hard when dimensions are high", NO),
                B.Panel(pix.math(r"\rho \to \frac{1}{c^2}", LAM, 200), r"hashing: allow a factor $c$, pay $n^{\rho}$", LAM),
                B.Panel(pix.math(r"\rho = \frac{1}{2c^2 - 1}", YES, 200), r"2015: better, by hashing to suit the data", YES),
                B.Panel(B.row(net(True), pix.box(r"HNSW, NSG", HEAD, 56), pix.cross(1.0), buff=0.8), r"2023: inputs that defeat popular graphs", HEAD),
                B.Panel(B.row(net(False), pix.box(r"DiskANN, built slowly", GREY_A, 52), pix.tick(1.0), buff=0.7), r"and one variant with a guarantee", GREY_A),
            ])
        self.clear_scene()

    def open_(self):
        def pl():
            p = [(-1.4, -0.7), (0, 0), (1.4, 0.7), (-1.4, 0.7), (1.4, -0.7), (0, 1.3)]
            ls = [((-1.9, -0.95), (1.9, 0.95)), ((-1.9, 0.95), (1.9, -0.95)), ((0, -1.4), (0, 1.7)), ((-1.4, -1.4), (-1.4, 1.5))]
            return VGroup(*[Line([*a, 0], [*b, 0], stroke_width=5, color=DATA) for a, b in ls], *[Dot([*q, 0], radius=0.15, color=HEAD) for q in p])
        with self.voiceover(
            
            "Three places to start, if you'd like to do research. <bookmark mark='a'/> The three numbers. First "
            "say exactly what your computer may do in one step. The answer depends on it. <bookmark mark='b'/> "
            "Points on lines. In 2022 Chan and Zheng could count them in about n to the four thirds steps. Is "
            "that the end of it? Only for some kinds of computer do we know. <bookmark mark='c'/> And the "
            "networks that fail. Take one of the nasty inputs, and build it. Then change the network, and see "
            "what you can promise. <bookmark mark='d'/> The starred problem in the notes does that. Bad inputs "
            "are known already. What a repair can guarantee is for you to find out."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"three research exercises", HEAD),
                B.Panel(B.row(pix.math(r"a + b + c = 0", NO, 130), pix.box(r"in which model?", GREY_A, 56), buff=0.8), r"3SUM: state the rules first", NO),
                B.Panel(B.row(pl(), pix.math(r"O(n^{4/3})", LAM, 140), buff=1.0), r"points on lines: a clean bound, 2022", LAM),
                B.Panel(B.row(B.pic("maze", 3.0), D.magnifier(0.9), buff=0.9), r"rebuild a published hard graph", HEAD),
                B.Panel(B.row(B.pic("maze", 3.0), B.pic("clipboard", 2.4), buff=1.0), r"the research problem: what does a fix guarantee?", LAM),
            ])
        self.clear_scene()
