from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


def num(v):
    from fractions import Fraction
    f = Fraction(v).limit_denominator(100)
    return str(f.numerator) if f.denominator == 1 else rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}"


class Duality(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.bounds()
        self.strong()
        self.prices()

    def way_in(self):
        with self.voiceover(
            "A stranger walks into your workshop. I'll buy it all, they say: your wood, your glue and your time. "
            "What's each of them worth to you? <bookmark mark='a'/> Ask too little, and you'd have been better "
            "off making things and selling them. <bookmark mark='b'/> Ask too much, and they walk out. <bookmark "
            "mark='c'/> Somewhere there's a price that is exactly fair, and it knows something about your best "
            "plan."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("p1 > price_tag + ?"), r"I'll buy it all"),
                B.Panel(B.bars([(1.2,'','their offer','#FF7A7A'),(3,'','your profit','#4CD98A')],2.6,1.6,1.0), r"too little: make things instead"),
                B.Panel(picture("price_tag > door"), r"too much: they leave"),
                B.Panel(picture("scales + seal"), r"one price is exactly fair"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Duality", r"How do you prove that nothing is better?", lit=(1947, 1902), extra=((1947, r"von Neumann's duality"), (1902, r"Farkas' lemma")), part=PART, said="Chapter three. Duality.")

    def bounds(self):
        d = load("duality")
        head = label(r"Bound the profit by adding up constraints", font_size=32).to_edge(UP, buff=0.3)
        cons = MathTex(r"2x_1 + 3x_2 + x_3 &\le 5 \quad \cdot\, y_1 \\ 4x_1 + x_2 + 2x_3 &\le 11 \quad \cdot\, y_2 \\ "
                       r"3x_1 + 4x_2 + 2x_3 &\le 8 \quad \cdot\, y_3", font_size=32, color=WHITE)
        cons.next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.8)
        rule = MathTex(r"\text{if } y \ge 0 \text{ and } y^{\mathsf T}A \ge c^{\mathsf T}: \quad "
                       r"5x_1 + 4x_2 + 3x_3 \;\le\; y^{\mathsf T}A\,x \;\le\; y^{\mathsf T} b", font_size=32,
                       color=LAM).next_to(cons, DOWN, buff=0.4).set_x(0)
        rows = []
        for f in d["family"]:
            y = f["y"]
            rows.append([rf"$({num(y[0])}, {num(y[1])}, {num(y[2])})$", r"yes" if f["feasible"] else r"no",
                         rf"$\le {num(f['bound'])}$" if f["feasible"] else r"---"])
        tab = grid_table([r"multipliers $y$", r"covers $c$?", r"proves profit"], rows, widths=[3.4, 2.2, 2.6],
                         row_h=0.46, font_size=22, mono_cols=(),
                         colors=[[WHITE, YES if f["feasible"] else NO, YES if f["feasible"] else NO]
                                 for f in d["family"]])
        tab.next_to(rule, DOWN, buff=0.4).set_x(0)
        foot = label(r"the best bound is itself a linear program: \ the \textbf{dual}", font_size=24,
                     color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "We say thirteen is the most you can earn. How could anyone prove that? <bookmark mark='a'/> Take the "
            "limits, multiply each by some number, and add them up. <bookmark mark='b'/> If the sum covers five, "
            "four and three, the earnings of the products, then no plan can earn more than its right-hand side. "
            "<bookmark mark='c'/> Three times the first limit gives at most fifteen. Five thirds of the third "
            "gives thirteen and a third. Five quarters of the second fails, because it doesn't cover products two "
            "and three. And the first plus the third gives exactly thirteen. So nobody can do better. <bookmark "
            "mark='d'/> Finding the best such numbers is a linear program of its own. It's called the dual."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(cons))
            vo.wait_until("b")
            self.play(FadeIn(rule))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            for r in tab.cells[1:]:
                self.play(FadeIn(VGroup(*r), shift=RIGHT * 0.1), run_time=0.8)
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()

    def strong(self):
        self.ask(r"The primal's maximum profit is 13. \\ The dual's minimum is...", [r"less than 13", r"exactly 13",
                 r"more than 13"], 1,
                 say="The best profit is thirteen. What is the smallest value of the dual?",
                 reveal="Exactly thirteen: strong duality. The dual is a certificate of optimality.")
        head = label(r"Weak and strong duality", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            MathTex(r"\text{primal: } \max\ c^{\mathsf T}x \ \ \text{s.t. } Ax \le b,\ x \ge 0 \qquad \qquad "
                    r"\text{dual: } \min\ b^{\mathsf T}y \ \ \text{s.t. } A^{\mathsf T}y \ge c,\ y \ge 0",
                    font_size=30, color=WHITE),
            label(r"\textbf{weak}: \ every feasible $x$ and $y$ have $c^{\mathsf T}x \le b^{\mathsf T}y$ \ (the "
                  r"argument we just made)", font_size=22, color=LAM),
            label(r"\textbf{strong}: \ the optima are \textbf{equal} \ (von Neumann, 1947; \ Gale, Kuhn and Tucker, "
                  r"1951)", font_size=22, color=YES),
            label(r"the proof: \ \textbf{Farkas' lemma} \ (1902): \ either $Ax = b,\ x \ge 0$ has a solution, \ or some "
                  r"$y$ has $y^{\mathsf T}A \ge 0$ and $y^{\mathsf T}b < 0$, \ never both", font_size=22, color=HEAD),
            label(r"geometry: \ a point outside a convex cone can be \textbf{separated} from it by a hyperplane", font_size=22,
                  color=DATA),
            label(r"so every optimum comes with a certificate a sceptic can check in one matrix multiplication",
                  font_size=22, color=GREY_A),
        ).arrange(DOWN, buff=0.32).next_to(head, DOWN, buff=0.5)
        # a little picture: a cone and a point outside it, with a separating line
        o = np.array([4.6, -2.6, 0])
        cone = Polygon(o, o + np.array([1.6, 0.5, 0]), o + np.array([0.6, 1.3, 0]), stroke_width=0).set_fill(DATA, 0.3)
        r1 = Line(o, o + np.array([1.9, 0.6, 0]), color=DATA)
        r2 = Line(o, o + np.array([0.75, 1.62, 0]), color=DATA)
        pt = Dot(o + np.array([-0.4, 1.2, 0]), color=NO)
        sep = DashedLine(o + np.array([-0.6, -0.25, 0]), o + np.array([0.9, 1.9, 0]), color=HEAD)
        pic = VGroup(cone, r1, r2, pt, sep)
        with self.voiceover(
            (
            
            "Every linear program has such a partner. <bookmark mark='a'/> Ours asks for the most profit. Its "
            "dual asks for the lowest prices that still cover every product. <bookmark mark='b'/> Any prices that "
            "do give a ceiling. Profit can never go above it. <bookmark mark='c'/> And here's the wonder. If "
            "there's a best profit, the lowest ceiling comes down to exactly that number. The two meet. <bookmark "
            "mark='d'/> The proof rests on a fact called Farkas' lemma. Either a system like this has a solution, "
            "or there's a short reason why it can't have one. It's always one of the two. <bookmark mark='e'/> "
            "You can see it: a point outside a cone can always be cut off by a flat sheet. <bookmark mark='f'/> "
            "So you never have to trust the computer. Check that the plan is allowed, that the prices are "
            "allowed, and that the two totals are equal. A few multiplications will do."
        )
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
                if mk == "e":
                    self.play(FadeIn(pic))
        self.wait(0.3)
        self.clear_scene()

    def prices(self):
        d = load("duality")
        head = label(r"What the dual means: \ prices", font_size=34).to_edge(UP, buff=0.35)
        rows = []
        for i, nm in enumerate((r"resource 1", r"resource 2", r"resource 3")):
            rows.append([nm, rf"${num(d['y'][i])}$", rf"${num(d['shadow'][i])}$", rf"${num(d['slack'][i])}$"])
        tab = grid_table([r"", r"dual price $y_i$", r"profit from one more unit", r"unused at the optimum"], rows,
                         widths=[2.2, 2.4, 3.8, 3.4], row_h=0.5, font_size=22, mono_cols=(),
                         colors=[[WHITE, YES, HEAD, LAM]] * 3)
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        notes = VGroup(
            label('$y_i$: \\ local marginal resource value while the basis remains valid',
                  font_size=22, color=YES),
            label(r"measured: \ adding one unit of resource 1 earns $\tfrac13$ here, \ less than $y_1 = 1$, \ because the "
                  r"basis changes", font_size=21, color=GREY_A),
            label(r"\textbf{complementary slackness}: \ a resource with slack has price 0; \ a product priced above its "
                  r"profit is not made", font_size=22, color=LAM),
            label(r"resource 2 has 1 unit to spare, \ so its price is 0; \ product 2's reduced cost is 3, \ so $x_2 = 0$",
                  font_size=21, color=GREY_A),
            label(r"in practice: \ every LP solver reports these prices; \ economists read them as market prices",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.26).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            (
            
            "What do these prices tell you? <bookmark mark='a'/> How much one more drop of a resource is worth, "
            "as long as the plan keeps its shape. <bookmark mark='b'/> A whole extra unit can be too much for "
            "that. Resource one has a price of one. But give it a full unit more, and we only earn a third. "
            "<bookmark mark='c'/> And two rules always hold. If some of a resource is left over, its price is "
            "zero. If a product costs more than it brings in, you make none of it. <bookmark mark='d'/> Resource "
            "two has one unit to spare, so its price is zero. Product two would lose three, so we make zero. "
            "<bookmark mark='e'/> They're prices inside this model. Change something large, and you have to work "
            "it out again."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3))
            for mk, n_ in zip("abcde", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()
