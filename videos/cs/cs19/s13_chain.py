from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class Chain(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.chain()
        self.bst()

    def way_in(self):
        with self.voiceover(
            "Work out twenty-five times thirty-seven times four, in your head. <bookmark mark='a'/> From left to "
            "right, that's hard. <bookmark mark='b'/> Start with the twenty-five and the four, and it's a "
            "hundred. The rest is easy. <bookmark mark='c'/> The answer doesn't depend on the order. The work "
            "does. When there are dozens of things to multiply, who finds the easy way?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'25', '#5AC8FA', 130), B.say_(r'$\times$', '#FFFFFF', 130), B.say_(r'37', '#FFD166', 130), B.say_(r'$\times$', '#FFFFFF', 130), B.say_(r'4', '#5AC8FA', 130), buff=0.4), r"in your head"),
                B.Panel(B.row(B.say_(r'25', '#5AC8FA', 120), B.say_(r'$\times$', '#FFFFFF', 120), B.say_(r'37', '#FFD166', 120), B.say_(r'=', '#FFFFFF', 120), B.say_(r'925', '#FF7A7A', 120), buff=0.4), r"left to right: hard"),
                B.Panel(B.row(B.say_(r'25', '#5AC8FA', 130), B.say_(r'$\times$', '#FFFFFF', 130), B.say_(r'4', '#5AC8FA', 130), B.say_(r'=', '#FFFFFF', 130), B.say_(r'100', '#4CD98A', 130), buff=0.4), r"these two first: easy"),
                B.Panel(picture("maze > ?"), r"who finds the easy order?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Matrix chains and optimal search trees", r"Where do the brackets go?", lit=(1971,), extra=((1971, r"Knuth's speedup"),), part=PART, said="Chapter twelve. Matrix chains and optimal search trees.")

    def chain(self):
        self.ask(r"$A$ is $10{\times}100$, $B$ is $100{\times}5$, $C$ is $5{\times}50$. \\ $(AB)C$ against "
                 r"$A(BC)$?", [r"the same work", r"ten times different"], 1,
                 say="Multiply three matrices, ten by a hundred, a hundred by five, five by fifty. Does the bracketing matter?",
                 reveal="Ten times: seven thousand five hundred scalar products one way, seventy-five thousand the other.")
        d = load("chain")
        dims = d["dims"]
        head = label(r"The order of multiplication", font_size=34).to_edge(UP, buff=0.3)
        mats = VGroup()
        for k in range(len(dims) - 1):
            r, c = dims[k], dims[k + 1]
            box = Rectangle(width=c / 22, height=r / 22, stroke_color=DATA, stroke_width=2, fill_color=DATA,
                            fill_opacity=0.25)
            mats.add(VGroup(box, MathTex(rf"A_{k + 1}", font_size=24).move_to(box),
                            label(rf"${r} \times {c}$", font_size=15, color=GREY_B).next_to(box, DOWN, buff=0.1)))
        mats.arrange(RIGHT, buff=0.35, aligned_edge=UP).next_to(head, DOWN, buff=0.5)
        pts = VGroup(
            label('classical $p\\times q$ by $q\\times r$: $pqr$ scalar products; associativity is exact-arithmetic', font_size=21, color=GREY_A),
            label(rf"left to right: \ {d['left_to_right']:,}; \ worst of the {d['catalan']} orders: \ "
                  rf"{d['worst']:,}", font_size=22, color=NO),
            label(r"subproblem: \ the best cost for $A_i \cdots A_j$, \ choosing the last split $k$:", font_size=21,
                  color=GREY_A),
            MathTex(r"C(i, j) = \min_{i \le k < j} C(i, k) + C(k+1, j) + d_{i-1} d_k d_j", font_size=30, color=LAM),
            label(rf"best: \ {d['best']:,}, \ as $\texttt{{{d['brackets']}}}$", font_size=23, color=YES),
            label(r"$O(n^2)$ subproblems, \ $O(n)$ splits each: \ $O(n^3)$; \ the number of orders grows like "
                  r"$4^n$", font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Matrices are like that too. The brackets don't change the answer, only the work. <bookmark "
            "mark='a'/> Multiply a p-by-q matrix by a q-by-r one, and it takes p times q times r small products. "
            "<bookmark mark='b'/> For these six matrices, going left to right costs forty thousand five hundred. "
            "There are forty-two ways to place the brackets, and the worst costs fifty-eight thousand. <bookmark "
            "mark='c'/> So ask: which multiplication comes last? It splits the chain in two. Add the best cost of "
            "each side, plus that last step. <bookmark mark='d'/> Try every place for the split, and keep the "
            "cheapest. <bookmark mark='e'/> The best is fifteen thousand one hundred and twenty-five, with these "
            "brackets. <bookmark mark='f'/> There are about n squared stretches to solve, and at most n splits to "
            "try for each."
        ) as vo:
            self.play(FadeIn(head), FadeIn(mats))
            for mk, p in zip("abcdef", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()

    def bst(self):
        d = load("chain")
        head = label(r"Optimal search trees, \ and Knuth's speedup", font_size=34).to_edge(UP, buff=0.3)
        rows = [[str(r["n"]), f"{r['plain_iters']:,}", f"{r['knuth_iters']:,}",
                 f"{r['plain_s'] * 1000:.1f} ms", f"{r['knuth_s'] * 1000:.1f} ms"] for r in d["bst"]]
        tab = grid_table([r"keys", r"steps, \ plain", r"steps, \ Knuth", r"time, \ plain", r"time, \ Knuth"], rows,
                         widths=[1.4, 2.6, 2.6, 2.2, 2.2], row_h=0.46, font_size=20,
                         colors=[[WHITE, NO, YES, NO, YES]] * len(rows))
        pts = VGroup(
            label(r"keys searched with known frequencies: \ which binary search tree minimizes the expected cost?",
                  font_size=21, color=GREY_A),
            label(r"the same shape of recurrence: \ choose the root $r$ of each range $i..j$", font_size=21,
                  color=GREY_A),
            label(r"Knuth \ (1971): \ the best root moves monotonically: \ $R(i, j-1) \le R(i, j) \le R(i+1, j)$",
                  font_size=21, color=HEAD),
            label('nonnegative probabilities + root monotonicity: quadratic total root trials', font_size=22, color=YES),
        ).arrange(DOWN, buff=0.22).next_to(head, DOWN, buff=0.45)
        tab.next_to(pts, DOWN, buff=0.4)
        last = d["bst"][-1]
        note_ = label(rf"at {last['n']} keys: \ {last['plain_iters'] / last['knuth_iters']:.0f}$\times$ fewer steps; "
                      r"\ the quadrangle inequality behind it speeds up many other DPs", font_size=20,
                      color=LAM).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Here's a cousin of that problem. Some words in a dictionary are looked up far more often than "
            "others. <bookmark mark='a'/> Build a search tree that makes the average search as short as possible. "
            "The words have to stay in order. <bookmark mark='b'/> For every stretch of words, try each one as "
            "the top, and keep the best. <bookmark mark='c'/> Donald Knuth noticed that you don't have to try "
            "them all. When you add a word at one end, the best top never moves the other way. <bookmark "
            "mark='d'/> So each search is squeezed between two you've already done. In total that brings the work "
            "down to n squared, and both methods give the same costs. <bookmark mark='e'/> The table shows how "
            "many tops were really tried. The shortcut rests on a proof for this problem. Don't expect it "
            "everywhere."
        ) as vo:
            self.play(FadeIn(head))
            for mk, p in zip("abcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
            vo.wait_until("e")
            self.play(FadeIn(tab), FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()
