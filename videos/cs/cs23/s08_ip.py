from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import optim as O
from fractions import Fraction
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


def tree_layout(tree):
    """Nodes keyed by their tuple of (item, value) decisions; parent = drop the last decision."""
    nodes = {}
    for t in tree:
        key = tuple((int(k), v) for k, v in t["fixed"].items())
        nodes[key] = t
    keys = set(nodes)
    for k in list(keys):
        while k:
            k = k[:-1]
            keys.add(k)
    children = {k: [] for k in keys}
    for k in keys:
        if k:
            children[k[:-1]].append(k)
    for k in children:
        children[k].sort(key=lambda c: -c[-1][1])          # "take it" (1) on the left
    pos, counter = {}, [0]

    def walk(k, depth):
        ch = children[k]
        if not ch:
            pos[k] = (counter[0], depth)
            counter[0] += 1
            return
        for c in ch:
            walk(c, depth + 1)
        pos[k] = (sum(pos[c][0] for c in ch) / len(ch), depth)
    walk((), 0)
    return nodes, children, pos


class IntegerPrograms(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.bnb()
        self.near_integer()
        self.scale()
        self.fptas()

    def way_in(self):
        with self.voiceover(
            "You're moving house, and the van can only carry so much weight. A program tells you the best load: "
            "the clock, the books, and nine tenths of the television. <bookmark mark='a'/> Leave the television "
            "behind, and half the van is empty. <bookmark mark='b'/> Put it in, and the van is too heavy. "
            "<bookmark mark='c'/> Some things only come whole. And that small condition makes the problem much, "
            "much harder."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('clock',2.0), D.bookshelf(2.2), B.say_(r'$\frac{9}{10}$', '#FFD166', 110), picture('tv').scale_to_fit_height(2.2), buff=0.5), r"nine tenths of a television?"),
                B.Panel(picture("!tv > truck"), r"without it: half empty"),
                B.Panel(picture("tv > truck > stop_sign"), r"with it: too heavy"),
                B.Panel(B.row(B.say_('0', '#5AC8FA', 150), B.say_('or', '#FFFFFF', 80), B.say_('1', '#4CD98A', 150), buff=0.9), r"all of it, or nothing"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Integer programming", r"What changes when the answer must be whole?", lit=(1958, 1960), extra=((1958, r"Gomory cuts"), (1960, r"Land--Doig branch and bound")), part=PART, said="Chapter seven. Integer programming.")

    def bnb(self):
        self.ask(r"An integer program's linear relaxation gives...", [r"the exact answer", r"a bound on it"], 1,
                 say="Drop the integer requirement and solve the linear program. What does it give you?",
                 reveal="A bound: the best fraction is at least as good as any whole answer.")
        d = load("ip")
        head = label(r"Branch and bound on a knapsack", font_size=34).to_edge(UP, buff=0.3)
        items = VGroup(*[mono(f"{i}: {v}/{w}", 15, GREY_A) for i, (v, w) in enumerate(zip(d["vals"], d["wts"]))])
        items.arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        icap = label(rf"item: \ value/weight; \\ capacity {d['cap']}", font_size=17, color=GREY_B)
        ig = VGroup(icap, items).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_corner(UL, buff=0.4).shift(DOWN * 0.8)
        nodes, children, pos = tree_layout(d["tree"])
        xs = [p[0] for p in pos.values()]
        depth = max(p[1] for p in pos.values())
        W, H = 9.0, 3.9
        sx = W / max(1, max(xs) - min(xs))
        sy = H / max(1, depth)

        def P(k):
            x, y = pos[k]
            return np.array([-2.4 + (x - min(xs)) * sx - W / 2 + 2.6, 2.4 - y * sy, 0])
        fate_col = {"branch": DATA, "pruned": NO, "integral": YES}
        dots, edges, labs = VGroup(), VGroup(), VGroup()
        order = sorted(pos, key=lambda k: (len(k), pos[k][0]))
        for k in order:
            t = nodes.get(k)
            col = fate_col[t["fate"]] if t else GREY_D
            dots.add(Dot(P(k), radius=0.08, color=col))
            if t:
                txt = f"{t['bound']:.0f}" if t["bound"] is not None else "x"
                labs.add(mono(txt, 14, col).next_to(P(k), UP, buff=0.05))
            if k:
                edges.add(Line(P(k[:-1]), P(k), color=GREY_D, stroke_width=1.4))
        side = VGroup(
            label(r"relax: \ allow fractions; \ the LP bound is greedy by value per weight", font_size=20,
                  color=WHITE),
            flush(rf"root bound {d['root']:.1f}; \ branch on the fractional item: \\ take it, \ or leave it",
                  font_size=20, color=DATA),
            label(r"prune any node whose bound can't beat the best whole answer so far", font_size=20, color=NO),
            label(rf"best: \ {d['best']}, \ after {d['nodes']} nodes \ (of $2^8 = 256$ choices)", font_size=20,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(DOWN, buff=0.3).shift(RIGHT * 1.6)
        if side.width > 9.6:
            side.width = 9.6
        with self.voiceover(
            
            "So let's load the van. <bookmark mark='a'/> Here are eight things, each with a value and a weight, "
            "and room for eighty. First cheat, and allow pieces. That's easy: take whatever gives the most value "
            "per kilo. And it tells you something. No honest load can be worth more. <bookmark mark='b'/> The "
            "cheat gives a hundred and eighty-four, with one thing cut. So split on that one: in one world you "
            "take it, in the other you don't. Each world gets its own ceiling. <bookmark mark='c'/> If a world's "
            "ceiling is no higher than the best honest load so far, forget that world, and everything inside it. "
            "<bookmark mark='d'/> Here the best is a hundred and seventy-four. We proved it after looking at "
            "twenty-four worlds, out of two hundred and fifty-six possible loads. Ailsa Land and Alison Doig "
            "invented this in 1960, at the London School of Economics."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ig))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), FadeIn(dots[0]), FadeIn(labs[0]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), LaggedStart(*[Create(e) for e in edges], lag_ratio=0.05),
                      LaggedStart(*[FadeIn(x) for x in dots[1:]], lag_ratio=0.05),
                      LaggedStart(*[FadeIn(x) for x in labs[1:]], lag_ratio=0.05), run_time=4.0)
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def scale(self):
        d = load("ip")
        head = label('Bounds, \\ cuts, \\ and finite search counts', font_size=34).to_edge(UP, buff=0.35)
        rows = [[str(r["n"]), f"{r['nodes_mean']:.0f}", str(r["nodes_max"]), rf"$2^{{{r['n']}}}$",
                 f"{100 * r['gap']:.2f}\\%"] for r in d["rows"]]
        tab = grid_table([r"items", r"mean nodes", r"worst", r"choices", r"LP gap"], rows,
                         widths=[1.4, 2.0, 1.4, 1.6, 1.8], row_h=0.44, font_size=21, mono_cols=(),
                         colors=[[WHITE, YES, GREY_A, NO, LAM]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label(r"random knapsacks, \ 10 of each size: \ the LP bound is within a few percent, \ so most of the tree "
                  r"is pruned", font_size=21, color=WHITE),
            label(r"\textbf{Gomory cuts} \ (1958): \ add a valid inequality that slices off the fractional vertex, "
                  r"\ and re-solve", font_size=21, color=HEAD),
            label(r"branch and \textbf{cut}: \ both, \ plus presolve and heuristics: \ CPLEX, \ Gurobi, \ SCIP, \ "
                  r"HiGHS", font_size=21, color=LAM),
            label('solver progress depends on the benchmark family and protocol; \\ no universal speedup claimed', font_size=21, color=YES),
            label(r"airline crews, \ power grids, \ kidney exchanges, \ chip placement", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.24).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            (
            
            "Does it stay quick? <bookmark mark='a'/> On forty random loads, with up to a hundred and sixty "
            "things, the ceilings are so close that most worlds are dropped at once. A second method checked "
            "every answer. Other problems can be much nastier. <bookmark mark='b'/> You can also help it along. "
            "Ralph Gomory added new limits that slice off the corner with the fraction, and never touch a whole "
            "answer. <bookmark mark='c'/> Put the two together and you have branch and cut, the heart of modern "
            "solvers. <bookmark mark='d'/> How much faster have they become? That depends on whom you ask, and on "
            "which problems. We won't give you a number. <bookmark mark='e'/> They plan airline crews, power "
            "stations, and who gives a kidney to whom."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3))
            for mk, n_ in zip("abcde", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def fptas(self):
        d = load("ip")
        head = label(r"Knapsack, \ approximately, \ fast", font_size=34).to_edge(UP, buff=0.35)
        rows = [[f"{r['eps']:g}", f"{1 - r['eps']:.2f}", f"{r['ratio']:.4f}", words(r["table"]),
                 f"{r['seconds'] * 1000:.1f} ms"] for r in d["fptas"]]
        tab = grid_table([r"$\varepsilon$", r"guarantee $1 - \varepsilon$", r"achieved", '$nV$ work model', r"time"], rows,
                         widths=[1.2, 2.8, 1.8, 2.0, 1.6], row_h=0.42, font_size=21, mono_cols=(),
                         colors=[[WHITE, GREY_A, YES, LAM, GREY_A]] * len(rows))
        lines = VGroup(
            label(r"exact knapsack is pseudo-polynomial: \ $O(n \cdot \text{capacity})$ \ (Part 19)", font_size=22,
                  color=WHITE),
            label('teaching value scaling: \\ discard overweight items; \\ $K=\\varepsilon v_{\\max}/n$; \\ round down', font_size=22, color=LAM),
            label('loss $\\le nK\\le\\varepsilon\\,\\mathrm{OPT}$; \\ scaled sum $V=O(n^2/\\varepsilon)$; \\\\ displayed $nV$ counts work, \\ not allocated memory', font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.28).next_to(head, DOWN, buff=0.4)
        tab.next_to(lines, DOWN, buff=0.4).set_x(0)
        foot = label(rf"{d['fptas_n']} correlated items; \ minimum of 3 host trials; \ $nV$ is a work model", font_size=21, color=YES).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "Or settle for nearly the best, and get it fast. <bookmark mark='a'/> The exact method from Part 19 "
            "fills a table as wide as the weight limit. If that number is enormous, so is the table. <bookmark "
            "mark='b'/> So round the values down to a coarser step, a little like leaving off the pennies. First "
            "throw out anything too heavy to carry at all. <bookmark mark='c'/> How much can you lose? At most "
            "epsilon times the best, and you choose epsilon. Ask for one per cent, and you lose at most one per "
            "cent. The finer you want it, the longer it takes. <bookmark mark='d'/> Here are twenty tricky items. "
            "In practice we lose far less than we allowed. The times are from our own machine, and only meant as "
            "a rough guide."
        )
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abc", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
            vo.wait_until("d")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.25), FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()


    def near_integer(self):
        values, weights, capacity = [100,100], [10**12,1], 10**12-1
        bound, fractional = O.knapsack_lp_bound(values,weights,capacity,{})
        optimum, chosen, _, _ = O.branch_and_bound_knapsack(values,weights,capacity)
        assert fractional == {1:Fraction(1),0:Fraction(1)-Fraction(2,10**12)}
        assert bound == Fraction(200)-Fraction(2,10**10)
        assert optimum == 100 and sum(weights[i]*v for i,v in chosen.items())<=capacity
        head = label('Almost integral is not integral',font_size=34).to_edge(UP,buff=.35)
        items = VGroup(
            label('two items; each value 100',font_size=27,color=WHITE),
            MathTex(r'w=(10^{12},1),\quad C=10^{12}-1',font_size=35,color=DATA),
            MathTex(r'x=(1-2/10^{12},1)',font_size=37,color=LAM),
            MathTex(r'\hbox{LP bound}=200-2/10^{10}',font_size=35,color=LAM),
        ).arrange(DOWN,buff=.5).move_to(LEFT*3.5)
        if items.width>6.4:items.width=6.4;items.set_x(-3.5)
        rows=VGroup(
            label('round both items to one?',font_size=27,color=NO),
            MathTex(r'10^{12}+1=C+2>C',font_size=36,color=NO),
            label('weight exceeds capacity by 2',font_size=23,color=NO),
            MathTex(r'x_0=1:\ \hbox{infeasible};\qquad x_0=0:\ \mathrm{OPT}=100',font_size=30,color=YES),
            label('exact fractions preserve the necessary branch',font_size=23,color=YES),
        ).arrange(DOWN,buff=.4).move_to(RIGHT*3.1)
        if rows.width>6.6:rows.width=6.6;rows.set_x(3.1)
        with self.voiceover(
            "Why not just round? Here are two things, each worth a hundred. They weigh a trillion, and one. The "
            "limit is a trillion minus one. <bookmark mark='a'/> The cheat takes the light one, and nearly all of "
            "the heavy one. Only two trillionths are missing, and the value is just under two hundred. <bookmark "
            "mark='b'/> So round up and take both? That's two too heavy, so it isn't allowed at all. <bookmark "
            "mark='c'/> The exact method sees that the heavy one can never go in. The true best is one hundred, "
            "half of what the cheat promised. Almost whole isn't whole.") as vo:
            self.play(FadeIn(head),FadeIn(items[0]),FadeIn(items[1]))
            vo.wait_until('a');self.play(FadeIn(items[2]),FadeIn(items[3]))
            vo.wait_until('b');self.play(FadeIn(rows[0]),FadeIn(rows[1]),FadeIn(rows[2]))
            vo.wait_until('c');self.play(FadeIn(rows[3]),FadeIn(rows[4]))
        self.wait(.3);self.clear_scene()
