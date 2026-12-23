from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.exact()
        self.threesum()
        self.neighbours()
        self.open_()

    def card(self):
        self.chapter(15, r"Frontier: \ exactness, \ 3SUM \ and nearest neighbours", r"What can geometry still not do fast, \ or right?", lit=(1995, 2015), extra=((1995, r"Gajentaan--Overmars"), (2015, r"Andoni--Razenshteyn")), part=PART, said="Chapter fifteen. Frontier: exactness, three-sum, and nearest neighbours.")

    def exact(self):
        d = load("frontier")
        def tie(moved):
            e = 0.45 if moved else 0
            p = [np.array(q, float) for q in ((-1.4, -0.7, 0), (0, e, 0), (1.4, 0.7, 0))]
            return VGroup(DashedLine(p[0], p[2], color=GREY_C, stroke_width=4), *[Dot(q, radius=0.17, color=HEAD if k == 1 else LAM) for k, q in enumerate(p)])
        with self.voiceover(
            "Robustness requires more than one exact determinant. <bookmark mark='a'/> Exact predicates support correct combinatorial decisions when the algorithm's invariants, constructions and degeneracy conventions are also correct. Our underflow witness showed why a filter must certify its arithmetic conditions. <bookmark mark='b'/> The displayed rational-to-float timing ratio comes from this Python implementation on these near-collinear inputs. It is not a universal price of exactness. Raw repetitions and matching outputs are retained. <bookmark mark='c'/> Adaptive filters use a cheap certified case and fall back when necessary. Our fallback uses Python rationals; Shewchuk's expansion arithmetic is a different implementation. <bookmark mark='d'/> Symbolic perturbation consistently selects a combinatorial convention for degenerate inputs. It does not repair already-rounded constructed coordinates. <bookmark mark='e'/> Intersections can increase coordinate complexity, especially through repeated constructions. Exact constructions, interval methods and snap-rounding techniques make different precision and topology tradeoffs. We do not infer a general three-dimensional impossibility or open problem from this example."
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
            "Three-sum asks whether three distinct input positions sum to zero. We use distinct numerical values for this geometric reduction. <bookmark mark='a'/> Sorting and two pointers give a quadratic algorithm in the arithmetic model. <bookmark mark='b'/> Map each value a to a, a cubed. For distinct a, b and c, the collinearity determinant factors into pairwise differences times a plus b plus c. <bookmark mark='c'/> Our fourteen values are distinct, so the factorization applies. <bookmark mark='d'/> Exhaustively checking all triples finds the same two zero sums and two collinear triples. <bookmark mark='e'/> Gajentaan and Overmars developed reductions connecting three-sum to families of geometric decision problems. Those are conditional hardness relationships. <bookmark mark='f'/> The cited 2014 and 2018 real-RAM results improve logarithmic factors. A conjecture excluding n to the two minus epsilon algorithms requires a specified model and number domain; it is not a proved lower bound or a statement about every restricted integer instance."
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
            "Approximate near-neighbour theory needs a precise problem. <bookmark mark='a'/> Exact-search lower bounds depend on dimension, metric, storage and the cell-probe model; they do not prohibit every small fast index on structured data. <bookmark mark='b'/> For the randomized Euclidean near-neighbour task at a chosen radius, with constant success probability and approximation c greater than one, data-independent hashing has an exponent approaching one over c squared under its standard asymptotic assumptions. <bookmark mark='c'/> Andoni and Razenshteyn's 2015 data-dependent scheme attains rho equal to one over two c squared minus one, with dimension and space factors shown here. Its optimality comparison concerns a hashing model, not every possible index. <bookmark mark='d'/> Indyk and Xu's 2023 paper already gives hard instances for HNSW, NSG and fast-preprocessing DiskANN. <bookmark mark='e'/> The paper also proves low-intrinsic-dimension guarantees for slow-preprocessing DiskANN, a distinct construction. An algorithm name alone does not transfer a theorem between those variants."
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
            "Here are three research exercises with a dated starting point. <bookmark mark='a'/> For three-sum, write down the computational model before claiming a conditional barrier. <bookmark mark='b'/> For planar point-line incidences, Chan and Zheng in 2022 obtained an n to the four thirds counting algorithm, removing an extra iterated-logarithm factor from earlier bounds. Model-specific lower bounds do not prove unrestricted optimality. <bookmark mark='c'/> For graph search, published hard instances already exist. Reproduce one, specify the construction and query rules, then test what a proposed change actually guarantees. <bookmark mark='d'/> The starred exercise follows that last route. It is a reproducible research extension, not a claim that nobody has constructed a bad input."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"three research exercises", HEAD),
                B.Panel(B.row(pix.math(r"a + b + c = 0", NO, 130), pix.box(r"in which model?", GREY_A, 56), buff=0.8), r"3SUM: state the rules first", NO),
                B.Panel(B.row(pl(), pix.math(r"O(n^{4/3})", LAM, 140), buff=1.0), r"points on lines: a clean bound, 2022", LAM),
                B.Panel(B.row(B.pic("maze", 3.0), D.magnifier(0.9), buff=0.9), r"rebuild a published hard graph", HEAD),
                B.Panel(B.row(B.pic("maze", 3.0), B.pic("clipboard", 2.4), buff=1.0), r"the research problem: what does a fix guarantee?", LAM),
            ])
        self.clear_scene()
