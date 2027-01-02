from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, grid_table, load,
                                   mono, value_bars, words)


class Insertion(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.invariant()
        self.inversions()
        self.binary()

    def way_in(self):
        with self.voiceover(
            "You're dealt a hand of cards, one at a time. <bookmark mark='a'/> You hold the cards in order, pick "
            "up the next one, and slide it in where it belongs. <bookmark mark='b'/> With seven cards it's no "
            "trouble. <bookmark mark='c'/> With a thousand, every new card would mean shuffling along hundreds of "
            "others. So how much work is it, exactly?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("four_cards"), r"one card at a time"),
                B.Panel(B.row(pix.cells(('3', '5', '9'), side=1.2, size=60), B.say_(r'$\leftarrow$', '#FFFFFF', 130), pix.cells(('7',), side=1.2, size=60, lit=(0,)), buff=0.5), r"slide it in where it belongs"),
                B.Panel(B.row(B.say_(r'7', '#4CD98A', 170), B.pic('seal', 2.2), buff=0.8), r"seven is no trouble"),
                B.Panel(B.row(B.say_(r'1000', '#FF7A7A', 150), B.say_(r'?', '#FFFFFF', 150), buff=0.6), r"and a thousand?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Insertion sort and its invariant", r"How do we know a loop is right?", lit=(1969,), extra=((1969, r"Hoare's logic"),), part=PART, said="Chapter three. Insertion sort and its invariant.")

    def invariant(self):
        d = load("insertion")
        head = label(r"The sorted part grows by one", font_size=34).to_edge(UP, buff=0.3)
        src = code(["for i in 1 .. n-1:", "    x = a[i]", "    j = i - 1", "    while j >= 0 and a[j] > x:",
                    "        a[j+1] = a[j];  j = j - 1", "    a[j+1] = x"], size=17, color=CODE).to_edge(
            LEFT, buff=0.5).shift(UP * 1.2)
        frames = [d["example"]] + d["steps"]
        bars = value_bars(frames[0], width=0.55, gap=0.12, scale=0.42).move_to(RIGHT * 3.2 + UP * 0.6)
        inv = label(r"\textbf{invariant}: \ before step $i$, \ $a[0..i)$ holds the first $i$ elements, \ in order",
                    font_size=21, color=YES).to_edge(DOWN, buff=1.4)
        proof = VGroup(
            label(r"true at the start \ ($i = 1$); \ each step keeps it; \ at the end \ ($i = n$) \ it says: \ sorted",
                  font_size=20, color=GREY_A),
            label(r"induction on the loop: \ Floyd \ (1967) \ and Hoare \ (1969); \ Part 54 makes machines check it",
                  font_size=19, color=GREY_B),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.4)

        def color_prefix(i):
            return [b.animate.set_fill(YES if k < i else DATA, 0.85) for k, b in enumerate(bars.bars)]
        with self.voiceover(
            (
            "Insertion sort grows a sorted prefix. <bookmark mark='a'/> Save the next key, shift larger keys "
            "right, then put the saved key in the gap. <bookmark mark='b'/> Before iteration i, the first i "
            "positions contain the original first i elements in sorted order, and the rest of the array is "
            "untouched. Watch that prefix grow after each completed insertion. <bookmark mark='c'/> It starts "
            "with one element, each iteration preserves the property, and at i equals n it implies the entire "
            "output is a sorted permutation. This is induction over a loop; Part 54 will make such proof "
            "obligations explicit."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(src), FadeIn(bars))
            vo.wait_until("a")
            self.play(*color_prefix(1), FadeIn(inv))
            vo.wait_until("b")
            for i, fr in enumerate(frames[1:], start=2):
                new = value_bars(fr, width=0.55, gap=0.12, scale=0.42).move_to(bars)
                for k, b in enumerate(new.bars):
                    b.set_fill(YES if k < i else DATA, 0.85)
                self.play(Transform(bars, new), run_time=0.8)
            vo.wait_until("c")
            self.play(FadeIn(proof))
        self.wait(0.3)
        self.clear_scene()

    def binary(self):
        d = load("lower")
        r = next(x for x in d["rows"] if x["n"] == 12)
        def bars(v, colors=None, w=0.55, h=0.38, gap=0.12):
            # a row of numbers as columns, standing on one line
            return VGroup(*[Rectangle(width=w, height=h * x, stroke_width=0, fill_color=(colors or {}).get(k, DATA), fill_opacity=0.9) for k, x in enumerate(v)]).arrange(RIGHT, buff=gap, aligned_edge=DOWN)
        with self.voiceover(
            "One improvement is obvious. <bookmark mark='a'/> The prefix is sorted, so find each new element's place by binary search instead of scanning. <bookmark mark='b'/> The comparisons drop to about n log n. <bookmark mark='c'/> But the elements still have to be shifted to make room, and the shifts are still the inversions: quadratic on average. <bookmark mark='d'/> Whether that matters depends on what a step costs. When comparing is expensive, as with long strings, binary insertion can save cost; expensive movement is not removed. Counting steps always begins with deciding which steps to count. <bookmark mark='e'/> For twelve items it needs thirty-three comparisons in the worst case; chapter six will show that no method can use fewer than twenty-nine."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(bars((2, 4, 5, 7, 8)), B.arrow().rotate(PI), bars((3,), {0: HEAD}), buff=0.7), r"where does the next one go?", HEAD),
                B.Panel(B.row(bars((1, 2, 3, 5, 6, 7, 8), {3: HEAD}), label(r"$\frac12,\ \frac14,\ \frac18$", font_size=100, color=HEAD), buff=1.0), r"the prefix is sorted: halve it, don't scan it", GREY_A),
                B.Panel(pix.math(r"n \log_2 n", YES, 220), r"far fewer comparisons", YES),
                B.Panel(B.row(bars((2, 3), {1: HEAD}), bars((4, 5, 7, 8), {k: NO for k in range(4)}), B.arrow(1.6, NO), buff=0.35), r"but everything larger still has to move", NO),
                B.Panel(B.row(B.named(B.pic("weights", 2.0), r"comparing", YES, 50), B.named(D.truck(2.4), r"moving", NO, 50), buff=2.0), r"which one costs you more?", HEAD),
                B.Panel(B.row(B.named(B.say_(str(r['binary']), DATA, 160), r"binary insertion", GREY_A, 50), B.named(B.say_(str(r['bound']), YES, 160), r"the lower bound", GREY_A, 50), buff=1.6), r"comparisons for twelve items, at worst", GREY_A),
            ])
        self.clear_scene()

    def inversions(self):
        self.ask(r"Insertion sort's number of shifts equals the number of...", [r"elements", r"inversions",
                 r"elements squared"], 1,
                 say="Every shift in insertion sort fixes something. The number of shifts equals the number of what?",
                 reveal="Inversions: pairs in the wrong order. Each shift removes exactly one.")
        d = load("insertion")
        head = label(r"Counting the work: \ inversions", font_size=34).to_edge(UP, buff=0.3)
        defs = VGroup(
            label(r"an \textbf{inversion}: \ a pair $i < j$ with $a[i] > a[j]$", font_size=23, color=GREY_A),
            label(r"exactly $I$ shifts; \ at most $I+n-1$ comparisons for $n\ge1$", font_size=23, color=GREY_A),
            MathTex(r"\mathbb{E}[\text{inversions}] = \binom{n}{2} \cdot \tfrac12 = \frac{n(n-1)}{4}", font_size=34,
                    color=YES),
            label(r"each pair is out of order with probability one half", font_size=19, color=GREY_B),
        ).arrange(DOWN, buff=0.2).next_to(head, DOWN, buff=0.4)
        rows = [[str(r["n"]), f"{r['inv']:,.0f}", f"{r['formula']:,.0f}", f"{r['cmp']:,.0f}"] for r in d["rows"]
                if r["n"] in (10, 100, 1000)]
        tab = grid_table([r"$n$", r"inversions, \ measured", r"$n(n-1)/4$", r"comparisons"], rows,
                         widths=[1.4, 3.2, 2.4, 2.6], row_h=0.46, font_size=19).next_to(defs, DOWN, buff=0.35)
        pts = label(rf"sorted input: \ {words(d['sorted'])} comparisons; \ reversed: \ {words(d['reversed'])}: \ "
                    r"$\Theta(n)$ to $\Theta(n^2)$, \ and the average is quadratic", font_size=20,
                    color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "How much sliding is there? <bookmark mark='a'/> Call it an inversion when two cards are the wrong "
            "way round. Every slide mends exactly one of them. So the number of slides is the number of "
            "inversions, and there's about one comparison for each slide, and one for each card. <bookmark "
            "mark='b'/> In a shuffled pack, any two cards are the wrong way round half the time. So that's n "
            "times n minus one, over four. <bookmark mark='c'/> Our measurements come close to it. <bookmark "
            "mark='d'/> If the cards are already in order, there's almost nothing to do. If they're backwards, "
            "it's as bad as it gets. And if they're nearly in order, this simple method is hard to beat."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(defs[:2]))
            vo.wait_until("b")
            self.play(FadeIn(defs[2:]))
            vo.wait_until("c")
            self.play(FadeIn(tab))
            vo.wait_until("d")
            self.play(FadeIn(pts))
        self.wait(0.3)
        self.clear_scene()
