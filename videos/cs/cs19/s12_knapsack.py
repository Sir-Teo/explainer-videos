from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class Knapsack(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.table()
        self.greedy()
        self.pseudo()

    def way_in(self):
        with self.voiceover(
            "Your bag may weigh ten kilos, and not a gram more. <bookmark mark='a'/> You pack whatever is most "
            "useful for its weight, until nothing else fits. Half a kilo is left over. <bookmark mark='b'/> Swap "
            "the boots for two smaller things, and you'd be better off. <bookmark mark='c'/> With only twenty "
            "things to choose from, there are a million ways to pack. Must you try them all?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("handbag > scales"), r"ten kilos, and no more"),
                B.Panel(picture("sneaker + umbrella + headphones"), r"the best for its weight first"),
                B.Panel(picture("!sneaker > tshirt + headphones"), r"one swap would be better"),
                B.Panel(B.row(B.say_(r'20', '#5AC8FA', 120), B.arrow(), B.say_(r'1{,}048{,}576', '#FF7A7A', 120), buff=0.7), r"ways to pack twenty things"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Knapsack, \ and pseudo-polynomial time", r"When is $O(nW)$ not polynomial?", lit=(1957,), extra=((1957, r"Dantzig"), (1975, r"Ibarra and Kim")), part=PART, said="Chapter eleven. Knapsack, and pseudo-polynomial time.")

    def table(self):
        d = load("knapsack")
        items, W = d["items"], d["W"]
        head = label(rf"Six items, \ capacity {W}", font_size=34).to_edge(UP, buff=0.3)
        n = len(items)
        V = [[0] * (W + 1) for _ in range(n + 1)]
        for i, (w, v) in enumerate(items, 1):
            for c in range(W + 1):
                V[i][c] = V[i - 1][c] if w > c else max(V[i - 1][c], V[i - 1][c - w] + v)
        cw, ch = 0.5, 0.42
        x0, y0 = -5.3, 2.2
        cells = {}
        for i in range(n + 1):
            for c in range(W + 1):
                val = V[i][c]
                sq = Rectangle(width=0.46, height=0.38, stroke_color=GREY_D, stroke_width=1, fill_color=YES,
                               fill_opacity=0.08 + 0.6 * val / V[n][W]).move_to([x0 + cw * c, y0 - ch * i, 0])
                cells[(i, c)] = VGroup(sq, mono(str(val), 13, WHITE).move_to(sq))
        colh = VGroup(*[mono(str(c), 13, GREY_B).move_to([x0 + cw * c, y0 + 0.42, 0]) for c in range(W + 1)])
        rowh = VGroup(*[label(rf"$w{{=}}{w}, \ v{{=}}{v}$", font_size=15, color=DATA).move_to(
            [x0 - 1.05, y0 - ch * (i + 1), 0]) for i, (w, v) in enumerate(items)])
        cap = label(r"capacity $c \to$", font_size=16, color=GREY_B).next_to(colh, LEFT, buff=0.3)
        rows = [VGroup(*[cells[(i, c)] for c in range(W + 1)]) for i in range(n + 1)]
        chosen = set(d["chosen"])
        trace, c = [], W
        for i in range(n, 0, -1):
            if V[i][c] != V[i - 1][c]:
                trace.append((i, c))
                c -= items[i - 1][0]
        hl = VGroup(*[SurroundingRectangle(cells[p], buff=0.02, color=HEAD, stroke_width=3) for p in trace])
        rec = MathTex(r"V(i, c) = \max\bigl(V(i-1, c),\ V(i-1, c - w_i) + v_i\bigr)", font_size=30,
                      color=LAM).to_edge(DOWN, buff=0.9)
        res = label(rf"best value {d['best']}: \ items of weight " + ", \\ ".join(str(items[k][0]) for k in
                                                                                   sorted(chosen)) +
                    rf" \ (total {sum(items[k][0] for k in chosen)})", font_size=22, color=YES).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "A thief with a knapsack that holds twelve kilograms faces six items, each with a weight and a value. "
            "<bookmark mark='a'/> The subproblem: the best value using only the first i items with capacity c. "
            "Either item i is left out, or it is taken, using up its weight. <bookmark mark='b'/> The table fills "
            "one item at a time; each row needs only the row above. <bookmark mark='c'/> The bottom-right cell is "
            "the answer, a hundred and ten, and tracing back through the cells where the value changed finds the "
            "items: weights three, two and seven, exactly filling the knapsack."
        ) as vo:
            self.play(FadeIn(head), FadeIn(colh), FadeIn(rowh), FadeIn(cap))
            vo.wait_until("a")
            self.play(FadeIn(rec))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.4), run_time=4)
            vo.wait_until("c")
            self.play(Create(hl), FadeIn(res))
        self.wait(0.3)
        self.clear_scene()

    def greedy(self):
        self.ask(r"Fill the knapsack greedily, best value per kilogram first. \\ Optimal?", [r"always", r"not always"], 1,
                 say="Fill the knapsack with the best value per kilogram first. Is that always optimal?",
                 reveal="Not always: one valuable heavy item can beat several dense light ones.")
        with self.voiceover(
            "Why not be greedy? <bookmark mark='a'/> Take items in order of value per kilogram, as long as they "
            "fit. <bookmark mark='b'/> On our six items that gives a hundred and five, not a hundred and ten. "
            "<bookmark mark='c'/> On five hundred random sets of fifteen items it was wrong two times in five, "
            "once getting only seventy-eight percent of the best value. <bookmark mark='d'/> The independent sets "
            "here are not a matroid. If items could be cut, like gold dust, the same greedy would be exactly "
            "right: the fractional knapsack is a different, easier problem."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.gold_bar(1.8), D.scales(2.4), h=2.6, w=3.6, buff=0.7), r"best value for its weight first"),
                B.Panel(B.bars([(105, r"105", r"greedy", "#FF7A7A"), (110, r"110", r"best", "#4CD98A")], width=1.5, buff=1.6, size=48), r"so close, and wrong"),
                B.Panel(B.row(B.donut(0.4, "#FF7A7A", says=r"2 in 5"), B.named(B.pair(B.say_(r"$78\%$", "#4CD98A")), r"of the best, once", size=40), buff=0.9), r"how often it fails"),
                B.Panel(B.then(B.pair(D.gold_bar(1.8)), B.pair(D.pile(2.0, "#F6C453"), B.pic("shield_check"))), r"gold dust: greedy is exactly right"),
            ])
        self.clear_scene()

    def pseudo(self):
        d = load("knapsack")
        head = label(r"$O(nW)$ is not polynomial", font_size=34).to_edge(UP, buff=0.3)
        rows = [[f"{r['W']:,}", str(r["bits"]), f"{r['cells']:,}",
                 f"{r['s'] * 1000:.1f} ms" if r["s"] < 1 else f"{r['s']:.2f} s", str(r["best"])] for r in d["scale"]]
        tab = grid_table([r"capacity $W$", r"bits of $W$", 'allocated cells', r"time", r"best value"], rows,
                         widths=[2.6, 1.8, 2.8, 2.0, 2.0], row_h=0.48, font_size=20,
                         colors=[[WHITE, HEAD, GREY_A, NO, YES]] * len(rows)).next_to(head, DOWN, buff=0.5)
        pts = VGroup(
            label(r"the same twenty items, \ weights and capacity multiplied by 10, \ 100, \ \ldots: \ the same "
                  r"answer every time", font_size=21, color=GREY_A),
            label('each scaled number gains about $\\log_2 10$ bits per step; dense work grows roughly tenfold',
                  font_size=21, color=NO),
            label(r"\textbf{pseudo-polynomial}: \ polynomial in the \textit{value} of $W$, \ not its length",
                  font_size=22, color=HEAD),
            label(r"0/1 knapsack is NP-hard \ (Karp, \ 1972; \ Part 26); \ but within $1 + \varepsilon$ of optimal "
                  r"in polynomial time \ (Ibarra and Kim, \ 1975)", font_size=20, color=LAM),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Is that table fast? It depends on the numbers in it. <bookmark mark='a'/> These cases are all the "
            "same problem, with every weight multiplied by the same factor. The best choice never changes. "
            "<bookmark mark='b'/> But the table has one column for every unit of capacity. Write one more zero at "
            "the end of the weights, and it's ten times as large. <bookmark mark='c'/> So the work follows the "
            "size of the number, and not how long it takes to write down. The name for that is pseudo-polynomial. "
            "<bookmark mark='d'/> For big numbers, nobody knows a method that's always fast: the exact problem is "
            "NP-hard. But you can get as close to the best as you like, and quickly."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, p in zip("abcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What is dynamic programming?", r"Solve each subproblem once, in dependency order"),
             (r"Why is knapsack's table only pseudo-polynomial?", r"It's polynomial in the capacity, exponential in its bits")],
            narration="Checkpoint. What is dynamic programming? And why is the knapsack table only pseudo-polynomial?",
            answers_narration="Solving each subproblem once, in an order that respects dependencies. And the table grows with "
                              "the capacity's value, which is exponential in the number of its digits.")
