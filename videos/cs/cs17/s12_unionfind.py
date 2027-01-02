from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs17.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


def forest_node(k, col=DATA):
    return VGroup(Circle(radius=0.26, stroke_color=col, stroke_width=2, fill_color=BG, fill_opacity=1),
                  mono(str(k), 18, WHITE))


class UnionFind(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.forest()
        self.compression()
        self.measured()
        self.ackermann()

    def way_in(self):
        with self.voiceover(
            "In a small village, you want to know whether two people are related. <bookmark mark='a'/> Ask each "
            "of them: who is the head of your family? If they give the same name, the answer is yes. <bookmark "
            "mark='b'/> Then a wedding joins two families, and one head now answers to the other. <bookmark "
            "mark='c'/> After a thousand weddings, how many people must you ask to reach the top?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("p1 + p1 > ?"), r"are these two one family?"),
                B.Panel(picture("p2 > crown"), r"ask who heads the family"),
                B.Panel(B.row(D.house(1.8), B.pic('heart', 1.5), D.house(1.8), buff=0.5), r"a wedding joins two families"),
                B.Panel(picture("p1 > p1 > p1 > crown"), r"how long is the chain now?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Union--find", r"How slowly can a function grow?", lit=(1975,), extra=((1964, r"Galler and Fischer"), (1975, r"Tarjan: \ inverse Ackermann")), part=PART, said="Chapter eleven. Union–find.")

    def forest(self):
        head = label(r"Disjoint sets as a forest", font_size=34).to_edge(UP, buff=0.3)
        pos = {1: [-4.0, 1.2], 2: [-4.8, 0.0], 3: [-3.2, 0.0], 4: [-3.2, -1.2],
               5: [1.0, 1.2], 6: [0.2, 0.0], 7: [1.8, 0.0]}
        nodes = {k: forest_node(k).move_to([x, y, 0]) for k, (x, y) in pos.items()}
        par = {2: 1, 3: 1, 4: 3, 6: 5, 7: 5}
        edges = VGroup(*[Arrow(nodes[c].get_center(), nodes[p].get_center(), buff=0.28, stroke_width=2, color=GREY_B,
                               max_tip_length_to_length_ratio=0.2) for c, p in par.items()])
        pts = VGroup(
            label(r"each set is a tree; \ each node points to its parent; \ the root names the set", font_size=22,
                  color=GREY_A),
            label(r"\textbf{find}$(x)$: \ follow parents to the root", font_size=22, color=DATA),
            label(r"\textbf{union}$(x, y)$: \ make one root point to the other", font_size=22, color=LAM),
            label(r"\textbf{union by rank}: \ link smaller rank under larger; \ rank bounds height after compression",
                  font_size=22, color=YES),
            label(r"uses: \ Kruskal's spanning trees \ (Part 18), \ type inference \ (Part 14), \ connected "
                  r"pixels, \ equivalent variables", font_size=20, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.4)
        newe = Arrow(nodes[5].get_center(), nodes[1].get_center(), buff=0.28, stroke_width=2.4, color=LAM,
                     max_tip_length_to_length_ratio=0.08)
        with self.voiceover(
            
            "Union-find keeps track of which things belong together. <bookmark mark='a'/> Each group is a tree, "
            "and everyone points to their parent. The root speaks for the group. <bookmark mark='b'/> To find "
            "your group, follow the pointers up. <bookmark mark='c'/> To join two groups, point one root at the "
            "other. <bookmark mark='d'/> Which one? Give each root a rank, and put the lower under the higher. "
            "Only when they're equal does the rank go up by one. A root of rank r then has at least two to the r "
            "members, so ranks stay small. <bookmark mark='e'/> It's used for spanning trees, for connected "
            "pixels, and for working out types."
        ) as vo:
            self.play(FadeIn(head), *[FadeIn(n) for n in nodes.values()], Create(edges))
            for mk, p in zip("abcde", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
                if mk == "c":
                    self.play(GrowArrow(newe))
        self.wait(0.3)
        self.clear_scene()

    def compression(self):
        self.ask(r"Union by rank, plus path compression. \\ Cost per operation, for any realistic $n$?",
                 [r"about $\log n$", r"at most about 4"], 1,
                 say="Union-find with union by rank and path compression. What does each operation cost, for any n you'll "
                     "ever meet?",
                 reveal="At most about four: the inverse Ackermann function.")
        head = label(r"Path compression", font_size=34).to_edge(UP, buff=0.3)
        chain = [1, 2, 3, 4, 5]
        before = VGroup(*[forest_node(k, DATA if k != 5 else HEAD) for k in chain]).arrange(UP, buff=0.45).move_to(
            LEFT * 3.2 + DOWN * 0.2)
        eb = VGroup(*[Arrow(before[i].get_center(), before[i + 1].get_center(), buff=0.27, stroke_width=2,
                            color=GREY_B, max_tip_length_to_length_ratio=0.2) for i in range(4)])
        root = forest_node(5, HEAD).move_to(RIGHT * 3.0 + UP * 1.2)
        kids = VGroup(*[forest_node(k) for k in (1, 2, 3, 4)]).arrange(RIGHT, buff=0.45).move_to(RIGHT * 3.0 +
                                                                                                    DOWN * 0.4)
        ea = VGroup(*[Arrow(k.get_center(), root.get_center(), buff=0.27, stroke_width=2, color=YES,
                            max_tip_length_to_length_ratio=0.15) for k in kids])
        arrow = Arrow(LEFT * 1.4, RIGHT * 0.9, color=HEAD).move_to(DOWN * 0.2)
        al = label(r"find(1)", font_size=20, color=HEAD).next_to(arrow, UP, buff=0.1)
        pts = VGroup(
            label(r"after finding the root, \ point every node on the path straight at it", font_size=22,
                  color=GREY_A),
            label(r"one upward edge from these nonroots, \ until a union moves the root", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "And there's one more trick. <bookmark mark='a'/> Once you've climbed to the root, go back and point "
            "everyone you passed straight at it. <bookmark mark='b'/> The next time, each of them is one step "
            "away, until their root joins another group. It's a little extra work now that saves a lot later."
        ) as vo:
            self.play(FadeIn(head), FadeIn(before), Create(eb))
            vo.wait_until("a")
            self.play(GrowArrow(arrow), FadeIn(al), FadeIn(pts[0]))
            self.play(FadeIn(root), FadeIn(kids), Create(ea), run_time=1.5)
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("unionfind")
        head = label(rf"{words(d['n'])} elements, \ {words(2 * d['n'])} random unions, \ then finds",
                     font_size=32).to_edge(UP, buff=0.3)
        names = {"neither": r"neither", "rank": r"union by rank", "compression": r"path compression",
                 "both": r"both"}
        rows = [[names[r["name"]], f"{r['per_find']:,.2f}", words(r["max_depth"])] for r in d["rows"]]
        tab = grid_table([r"", r"upward edges per find", r"deepest node"], rows, widths=[4.0, 3.6, 2.6], row_h=0.55,
                         font_size=22, mono_cols=(),
                         colors=[[NO, NO, NO], [GREY_A, YES, YES], [GREY_A, YES, YES], [HEAD, HEAD, HEAD]]).next_to(
            head, DOWN, buff=0.6)
        pts = VGroup(
            label(r"counts upward discovery edges only; \ excludes compression pass and writes", font_size=22, color=GREY_A),
            label(r"together: \ amortized inverse-Ackermann bound with setup/model conventions "
                  r"\ (Fredman and Saks, \ 1989)", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.5)
        with self.voiceover(
            
            "Here are forty thousand random unions on twenty thousand things, and then forty thousand finds. "
            "<bookmark mark='a'/> The table counts the steps up to the root. Each trick helps, and both together "
            "help the most. <bookmark mark='b'/> With both, the average cost is almost constant. In theory it "
            "does grow, as slowly as the strange function we'll meet next, and no method in this style can avoid "
            "that."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab), FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
        self.wait(0.3)
        self.clear_scene()

    def ackermann(self):
        head = label(r"How slowly does $\alpha(n)$ grow?", font_size=34).to_edge(UP, buff=0.3)
        defs = VGroup(
            MathTex(r"A(0, n) = n + 1, \quad A(m, 0) = A(m-1, 1), \quad A(m, n) = A\bigl(m-1, A(m, n-1)\bigr)",
                    font_size=30),
            MathTex(r"A(1,1) = 3,\ \ A(2,1) = 5,\ \ A(3,1) = 13,\ \ A(4,1) = 2^{16} - 3 = 65{,}533", font_size=30,
                    color=GREY_A),
            MathTex(r"A(4,2) = 2^{65536} - 3", font_size=30, color=NO),
            MathTex(r"\alpha_{\rm demo}(n) = \min\{m : A(m, m) \ge n\},\quad \alpha_{\rm demo}(n)\le4\text{ for practical }n"
                    r"", font_size=30, color=YES),
        ).arrange(DOWN, buff=0.35).next_to(head, DOWN, buff=0.5)
        ls = load("unionfind")["logstar"]
        tab = grid_table([r"$n$"] + [r["n"].replace("2^65536", r"$2^{65536}$") for r in ls],
                         [[r"$\log^* n$"] + [str(r["log*"]) for r in ls]], widths=[1.6, 1.0, 1.0, 1.0, 1.6, 1.8],
                         row_h=0.5, font_size=20, mono_cols=()).next_to(defs, DOWN, buff=0.45)
        note_ = label(r"$\log^*$ counts how often you take $\lg$ to reach 1: \ the simpler $O(m \log^* n)$ bound "
                      r"\ (Hopcroft and Ullman, \ 1973)", font_size=19, color=GREY_B).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "The cost of union-find depends on a number that hardly grows at all. It comes from a function that "
            "grows absurdly fast. <bookmark mark='a'/> This is Ackermann's function. Each row repeats the row "
            "before it. <bookmark mark='b'/> Read off a few values: three, five, thirteen, and then sixty-five "
            "thousand five hundred and thirty-three. <bookmark mark='c'/> The next one is two to the power of "
            "sixty-five thousand five hundred and thirty-six, minus three. It wouldn't fit on a page. <bookmark "
            "mark='d'/> Now ask the question backwards: how far along do you have to go to reach n? For any n you "
            "could ever meet, at most four. In practice that's a constant, though in theory it isn't quite. "
            "<bookmark mark='e'/> The table shows a simpler cousin, the iterated logarithm. It counts how many "
            "times you can take the log before you're down to one, and it's nearly as slow."
        ) as vo:
            self.play(FadeIn(head))
            for mk, s in zip("abcd", defs):
                vo.wait_until(mk)
                self.play(FadeIn(s))
            vo.wait_until("e")
            self.play(FadeIn(tab), FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()
