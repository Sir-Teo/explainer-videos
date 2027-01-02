from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import itertools

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


def insertion_tree():
    """Insertion sort on three symbolic keys a, b, c: the decision tree as nested (comparison, yes, no) or a leaf."""
    paths = {}
    for perm in itertools.permutations(range(3)):
        rank = dict(zip("abc", perm))
        a = ["a", "b", "c"]
        path = []
        for i in range(1, 3):
            x = a[i]
            j = i - 1
            while j >= 0:
                r = rank[x] < rank[a[j]]
                path.append((f"{x}<{a[j]}", r))
                if not r:
                    break
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = x
        paths[tuple(path)] = "".join(a)

    def build(prefix):
        nxt = {p[len(prefix)] for p in paths if p[:len(prefix)] == prefix and len(p) > len(prefix)}
        if not nxt:
            return paths[prefix]
        q = next(iter(nxt))[0]
        return (q, build(prefix + ((q, True),)), build(prefix + ((q, False),)))
    return build(())


class Lower(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tree()
        self.bound()
        self.small()
        self.adversary()

    def way_in(self):
        with self.voiceover(
            "Think of an animal. I may ask you questions, and you'll only say yes or no. <bookmark mark='a'/> "
            "With one question I can tell two animals apart. With two questions, four. With three, eight. "
            "<bookmark mark='b'/> So for a thousand animals, nine questions can't be enough, however clever I am. "
            "<bookmark mark='c'/> Could we say something like that about sorting?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('elephant', 2.2), B.pic('owl', 2.0), B.pic('crab', 2.0), B.say_(r'?', '#FFFFFF', 150), buff=0.5), r"yes or no, nothing more"),
                B.Panel(B.say_(r'2, \; 4, \; 8, \; ...', '#5AC8FA', 140), r"each question doubles it"),
                B.Panel(B.row(B.say_(r'$2^9 = 512$', '#FF7A7A', 120), B.say_(r'$<$', '#FFFFFF', 120), B.say_(r'1000', '#FFD166', 120), buff=0.5), r"nine can't be enough"),
                B.Panel(picture("heights > ?"), r"is sorting like that?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"The comparison lower bound", r"Can any sort beat $n \log n$?", lit=(1959,), extra=((1959, r"Ford and Johnson: \ merge insertion"),), part=PART, said="Chapter six. The comparison lower bound.")

    def tree(self):
        head = label(r"Every comparison sort is a tree", font_size=34).to_edge(UP, buff=0.3)
        t = insertion_tree()
        nodes, edges, leaves = VGroup(), VGroup(), VGroup()

        def place(t, x, y, dx):
            if isinstance(t, str):
                m = VGroup(RoundedRectangle(width=0.95, height=0.48, corner_radius=0.08, color=YES,
                                            stroke_width=2).set_fill(YES, 0.12), mono(t, 18, YES))
                m[1].move_to(m[0])
                m.move_to([x, y, 0])
                leaves.add(m)
                return m
            q, yes, no = t
            m = VGroup(Circle(radius=0.36, color=DATA, stroke_width=2).set_fill(BG, 1),
                       MathTex(q.replace("<", " < "), font_size=22, color=DATA))
            m[1].move_to(m[0])
            m.move_to([x, y, 0])
            nodes.add(m)
            for child, sx, lab in ((yes, -1, "yes"), (no, 1, "no")):
                cm = place(child, x + sx * dx, y - 1.25, dx / 2)
                e = Line(m.get_bottom(), cm.get_top(), color=GREY_B, stroke_width=1.6)
                edges.add(e, label(lab, font_size=15, color=GREY_B).move_to(e.get_center() + [sx * 0.28, 0.08, 0]))
            return m
        place(t, 0, 2.0, 3.0)
        tree = VGroup(edges, nodes, leaves).next_to(head, DOWN, buff=0.3)
        pts = VGroup(
            label(r"insertion sort on three keys $a, b, c$: \ each node a comparison, \ each leaf an order",
                  font_size=20, color=GREY_A),
            label(r"$3! = 6$ orders need 6 leaves; \ a binary tree of height $h$ has at most $2^h$ leaves", font_size=21,
                  color=YES),
            label(r"so the worst case needs $h \ge \lceil \lg 6 \rceil = 3$ comparisons", font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "To prove that no sort can be faster, we need a picture of every possible sort. <bookmark mark='a'/> "
            "Run insertion sort on three keys, a, b and c. Its first move is to compare b with a. Depending on the "
            "answer it compares something else, and so on, until it knows the order. Draw every possible run as a "
            "tree: each node a comparison, each branch an outcome, each leaf the order the sort outputs. <bookmark "
            "mark='b'/> Every algorithm that sorts by comparing is such a tree, for each n. Since it must be able "
            "to output any of the three factorial, six, orders, it needs at least six leaves. A binary tree of "
            "height h has at most two to the h leaves. <bookmark mark='c'/> So some input forces at least the log "
            "of six, rounded up, three comparisons. No cleverness can avoid it."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(nodes), Create(edges), run_time=2)
            self.play(LaggedStart(*[FadeIn(l) for l in leaves], lag_ratio=0.2), FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def bound(self):
        self.ask(r"Sort $n$ distinct keys by comparisons. \\ In the worst case, at least...",
                 [r"$n$ comparisons", r"$\log_2 n!$ comparisons", r"$n^2$ comparisons"], 1,
                 say="Any sort that only compares keys. In the worst case, how many comparisons must it make at least?",
                 reveal="Log base two of n factorial, about n log n. Each comparison can only halve the possibilities.")
        d = load("lower")
        head = label(r"A bound from information", font_size=34).to_edge(UP, buff=0.3)
        eq = MathTex(r"h \;\ge\; \lg n! \;=\; n \lg n - n \lg e + O(\log n) \;\approx\; n \lg n - 1.44\, n",
                     font_size=36).next_to(head, DOWN, buff=0.5)
        rows = [[words(r["n"]), words(round(r["log2fact"])), words(round(r["nlgn"]))] for r in d["big"]
                if r["n"] >= 1000]
        tab = grid_table([r"$n$", r"$\lg n!$", r"$n \lg n$"], rows, widths=[2.4, 3.0, 3.0], row_h=0.48,
                         font_size=20).next_to(eq, DOWN, buff=0.45)
        pts = VGroup(
            label(r"each comparison has two outcomes: \ it yields at most one \textbf{bit}", font_size=22,
                  color=GREY_A),
            label(r"the input is one of $n!$ orders: \ $\lg n!$ bits are needed to say which \ "
                  r"(\textit{AI, Built}, \ Part 1)", font_size=22, color=GREY_A),
            label(r"so every comparison sort makes $\Omega(n \log n)$ comparisons, \ in the worst case \textit{and} on "
                  r"average over uniform distinct-key permutations", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            "How many questions does it take to sort? It's like the game of twenty questions. "
            "<bookmark mark='a'/> There are n factorial ways the cards could be lying, and your "
            "questions have to tell every one of them apart. Each answer is yes or no, so k "
            "questions can tell apart at most two to the k. That means you need at least the "
            "logarithm of n factorial, which is about n log n, minus one point four four n. "
            "<bookmark mark='b'/> In other words, one comparison can't tell you more than one bit. "
            "<bookmark mark='c'/> Even on average, over all the ways to shuffle, you can't do "
            "better. Of course, if somebody tells you that the cards are nearly in order, it's a "
            "different game. But with no hints, merge sort and heapsort are about as good as "
            "comparing will ever get."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Write(eq), FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(pts[:2]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def adversary(self):
        with self.voiceover(
            (
            
            "Here's another way to prove a limit: play against an enemy. <bookmark mark='a'/> To find the tallest "
            "of n people, every other one must lose at least once. So you need n minus one questions, and that's "
            "enough. <bookmark mark='b'/> Tallest and shortest, one after the other, take nearly twice as many. "
            "<bookmark mark='c'/> But try this. Pair everybody up first. The tallest must be among the winners, "
            "and the shortest among the losers. If someone's left over, they join both groups. <bookmark "
            "mark='d'/> That takes about three questions for every two people, instead of four. <bookmark "
            "mark='e'/> Can you do better? The enemy answers as unhelpfully as they can. Only a question about "
            "two people who've never been asked before can teach you two things. Any other teaches you one. And "
            "there are only so many fresh pairs. <bookmark mark='f'/> Count the things you have to learn, and out "
            "comes the same number. Problem three has the details."
        )
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("mask", 2.2), label("?", font_size=170, color=HEAD), buff=0.8), r"imagine an opponent who answers unhelpfully", HEAD),
                B.Panel(B.row(pix.tree(("8", ("8", "8", "3"), ("7", "5", "7")), dx=1.4, dy=1.2, lit=(0, 1, 2), r=0.42), pix.math(r"n - 1", YES, 150), buff=1.0), r"the maximum: all the others must lose once", GREY_A),
                B.Panel(B.row(B.named(B.arrow(3.0, DATA), r"max: $n - 1$", DATA, 54), B.named(B.arrow(3.0, LAM), r"min: $n - 2$", LAM, 54), buff=1.0), r"both, one after the other: nearly $2n$", GREY_A),
                B.Panel(B.row(*[pix.over(pix.box(a, YES, 50, w=1.2), pix.box(b, NO, 50, w=1.2), buff=0.2) for a, b in (("8", "3"), ("7", "5"), ("9", "2"), ("6", "4"))], B.arrow(), pix.over(label(r"max", font_size=60, color=YES), label(r"min", font_size=60, color=NO), buff=0.7), buff=0.5), r"pair them first: winners above, losers below", YES),
                B.Panel(pix.math(r"\left\lceil \tfrac{3n}{2} \right\rceil - 2", YES, 200), r"a quarter of the questions saved", YES),
                B.Panel(B.row(pix.box(r"two untouched", YES, 54), B.arrow(), label(r"2 facts", font_size=76, color=YES), pix.box(r"any other", NO, 54), B.arrow(), label(r"1 fact", font_size=76, color=NO), buff=0.35), r"the opponent never gives away more", GREY_A),
                B.Panel(B.row(pix.math(r"\left\lceil \tfrac{3n}{2} \right\rceil - 2", HEAD, 150), label(r"and no fewer", font_size=80, color=HEAD), buff=0.9), r"counting the facts gives the same number", HEAD),
            ])
        self.clear_scene()

    def small(self):
        d = load("lower")
        head = label(r"How close can we get? \ Merge insertion", font_size=34).to_edge(UP, buff=0.3)
        rows = []
        cols = []
        for r in d["rows"]:
            if r["n"] < 3:
                continue
            rows.append([str(r["n"]), str(r["bound"]), str(r["merge"]), str(r["binary"]), str(r["fj"]),
                         str(r["optimal"])])
            cols.append([WHITE, YES, WHITE, WHITE, DATA if r["fj"] == r["bound"] else NO, HEAD])
        tab = grid_table([r"$n$", r"$\lceil \lg n! \rceil$", r"merge sort", r"binary insertion",
                          r"merge insertion", r"best possible"], rows, widths=[1.0, 1.9, 1.9, 2.4, 2.4, 2.2],
                         row_h=0.38, font_size=18, colors=cols).next_to(head, DOWN, buff=0.35)
        pts = VGroup(
            label(r"worst-case comparisons; \ merge insertion checked by trying every order for $n \le 8$",
                  font_size=19, color=GREY_B),
            label(r"Ford and Johnson \ (1959): \ meets the bound for every $n \le 11$", font_size=21, color=DATA),
            label(r"at $n = 12$ the bound says 29, \ but 30 is the best possible \ (Wells, \ 1965, \ by exhaustive "
                  r"search)", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "How close to the bound can a sort come, for small n? <bookmark mark='a'/> Here are the worst-case "
            "comparison counts for sorting three to twelve items. Merge sort and binary insertion fall behind the "
            "bound from five items on. <bookmark mark='b'/> Lester Ford and Selmer Johnson's merge insertion, from "
            "1959, pairs the items, sorts the winners, and inserts the losers in a carefully chosen order, so that "
            "each binary search runs on a chain of just under a power of two. It meets the information bound "
            "exactly for every n up to eleven. We checked our implementation's worst case by running it on every "
            "order for n up to eight. <bookmark mark='c'/> At twelve, the bound says twenty-nine, and merge "
            "insertion needs thirty. Mark Wells showed in 1965, by exhaustive search, that thirty is the best any "
            "algorithm can do. The bound is a floor, not always a door."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab), FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]), Indicate(VGroup(*tab.cells[-1]), color=NO))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does insertion sort's invariant say?", r"The prefix so far is sorted"),
             (r"Why must comparison sorts take $n \log n$?", r"$n!$ orders, and each comparison halves them at best")],
            narration="Checkpoint. What invariant makes insertion sort correct? And why must every comparison sort take n log n?",
            answers_narration="The prefix so far is sorted. And there are n factorial orders to tell apart, and each comparison "
                              "can at best halve them.")
