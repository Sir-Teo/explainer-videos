from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono,
                                   words)


class Select(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.quickselect()
        self.mom()
        self.five()

    def way_in(self):
        with self.voiceover(
            "A thousand and one people are standing in a field. Who is the middle one in height? <bookmark "
            "mark='a'/> You could line them all up, and walk to the centre. <bookmark mark='b'/> But you don't "
            "care who is third, or who is nine-hundredth. <bookmark mark='c'/> You want one person. Is there a "
            "way to find them without putting everyone else in order?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.people(21, cols=7), r"who is in the middle?"),
                B.Panel(picture("heights"), r"line them all up?"),
                B.Panel(B.row(B.crossed(B.say_(r'3rd', '#5AC8FA', 120)), B.crossed(B.say_(r'900th', '#5AC8FA', 120)), buff=1.0), r"answers nobody asked for"),
                B.Panel(B.people(9, cols=9, lit=(4,)), r"just this one"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Selection and the median of medians", r"Can we find the median without sorting?", lit=(1973,), extra=((1973, r"Blum, Floyd, Pratt, Rivest and Tarjan"),), part=PART, said="Chapter eleven. Selection and the median of medians.")

    def quickselect(self):
        self.ask(r"Find the median of $n$ numbers. \\ Must you sort them?", [r"yes", r"no: linear time is enough"], 1,
                 say="Do you have to sort n numbers to find their median?",
                 reveal="No. Selection runs in linear time, even in the worst case.")
        d = load("select")
        head = label(r"Quickselect: \ recurse on one side only", font_size=34).to_edge(UP, buff=0.3)
        pts = VGroup(
            label(r"to find the $k$-th smallest: \ partition, \ then continue only where $k$ lies", font_size=22,
                  color=GREY_A),
            MathTex(r"\mathbb{E}[C] \le n + \tfrac34 n + (\tfrac34)^2 n + \cdots = 4n \quad\text{(a crude bound)}",
                    font_size=30),
            label(r"median, distinct keys: \ $\mathbb E[C_n]=(2+2\ln2)n+o(n)$ \ (leading term)", font_size=22,
                  color=YES),
        ).arrange(DOWN, buff=0.22).next_to(head, DOWN, buff=0.5)
        rows = [[words(r["n"]), words(round(r["quick"])), f"{r['quick'] / r['n']:.2f}", words(round(r["sort"]))]
                for r in d["rows"]]
        tab = grid_table([r"$n$", r"quickselect, \ mean", r"per element", r"sorting: \ $n \lg n$"], rows,
                         widths=[2.0, 3.2, 2.2, 3.0], row_h=0.44, font_size=19,
                         colors=[[WHITE, YES, YES, GREY_B]] * len(rows)).next_to(pts, DOWN, buff=0.4)
        with self.voiceover(
            (
            
            "You want one person, so throw the others away. <bookmark mark='a'/> Pick somebody, and split the "
            "crowd into shorter and taller, as in quicksort. But now look only at the side where your person must "
            "be. <bookmark mark='b'/> On average, even the larger side is at most three quarters of the crowd. So "
            "the work shrinks each time, and it all adds up to no more than about four times n. That's an "
            "average. One pick can always be unlucky. <bookmark mark='c'/> A careful count gives two plus two log "
            "two, which is about three point four, times n. Our runs come close to it."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(Write(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]), FadeIn(tab))
        self.wait(0.3)
        self.clear_scene()

    def five(self):
        def split(p, q, w=6.6):
            # two shares of one bar
            a, b = p[0] / p[1], q[0] / q[1]
            base = Rectangle(width=w, height=1.0, stroke_width=4, stroke_color=GREY_B)
            x = Rectangle(width=w * a, height=1.0, stroke_width=0, fill_color=DATA, fill_opacity=0.9).align_to(base, LEFT)
            y = Rectangle(width=w * b, height=1.0, stroke_width=0, fill_color=LAM, fill_opacity=0.9).next_to(x, RIGHT, buff=0)
            return VGroup(x, y, base, *[MathTex(rf"\frac{{{n}}}{{{d}}}", font_size=76, color=c).next_to(m, DOWN, buff=0.25) for (n, d), m, c in ((p, x, DATA), (q, y, LAM))])
        with self.voiceover(
            (
            
            
            "Why five? <bookmark mark='a'/> With groups of three, the two fractions are a third and two thirds. "
            "They add up to one. Nothing shrinks, and the proof gives only n log n. <bookmark mark='b'/> With "
            "five, they add up to nine tenths, and it works. <bookmark mark='c'/> Seven works too, but sorting "
            "the little groups costs more. <bookmark mark='d'/> So the whole secret is that the pieces must add "
            "up to less than the whole. That's a test for recurrences like this one, and not for every one you'll "
            "meet."
        )
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[pix.over(*[pix.cells([""], colors=[HEAD if j == 2 else DATA], side=0.55) for j in range(5)], buff=0.06) for _ in range(6)], buff=0.35), r"why groups of five?", HEAD),
                B.Panel(B.row(split((1, 3), (2, 3)), pix.math(r"= 1", NO, 130), buff=0.7), r"threes: the pieces add up to everything", NO),
                B.Panel(B.row(split((1, 5), (7, 10)), pix.math(r"< 1", YES, 130), buff=0.7), r"fives: the work shrinks, so it stays linear", YES),
                B.Panel(B.row(split((1, 7), (5, 7)), pix.math(r"< 1", DATA, 130), buff=0.7), r"sevens work too, with bigger groups to sort", DATA),
                B.Panel(B.row(*[Rectangle(width=6 * 0.75 ** k * 0.6, height=0.6, stroke_width=0, fill_color=HEAD, fill_opacity=0.9) for k in range(5)], buff=0.15), r"shrinking pieces: a linear total", HEAD),
            ])
        self.clear_scene()

    def mom(self):
        d=load("select")
        head=label(r"Median of medians: a pivot with protected ranks",font_size=32).to_edge(UP,buff=0.3)
        groups=[[1,2,5,17,22],[3,6,8,18,23],[4,9,13,19,24],[7,10,15,20,25],[11,12,16,21,26]]
        grid=VGroup();cells={}
        for col,values in enumerate(groups):
            for row,value in enumerate(values):
                box=RoundedRectangle(width=0.72,height=0.43,corner_radius=0.05,stroke_color=GREY_D,stroke_width=1.5,fill_color=BG,fill_opacity=1)
                text=mono(str(value),20,WHITE).move_to(box)
                cell=VGroup(box,text).move_to([-5.3+col*1.12,1.5-row*0.62,0]);grid.add(cell);cells[col,row]=cell
        title=label(r"five sorted groups of five distinct keys",font_size=20,color=GREY_A).next_to(grid,UP,buff=0.3)
        medians=VGroup(*[cells[c,2] for c in range(5)])
        pivot=SurroundingRectangle(cells[2,2],color=HEAD,buff=0.07,stroke_width=3)
        pl=label(r"pivot 13",font_size=20,color=HEAD).next_to(grid,DOWN,buff=0.25)
        counts=VGroup(label(r"9 protected keys $\le$ pivot",font_size=20,color=YES),
                      label(r"9 protected keys $\ge$ pivot",font_size=20,color=CTRL),
                      label(r"the pivot belongs to both counts",font_size=17,color=GREY_B)).arrange(DOWN,buff=0.12).next_to(pl,DOWN,buff=0.2)
        steps=VGroup(
            label(r"1. sort small groups; count actual comparisons",font_size=20,color=GREY_A),
            label(r"2. recursively select the median of group medians",font_size=20,color=DATA),
            VGroup(label(r"3. three keys per protected full group",font_size=20,color=YES),
                   label(r"exclude pivot/incomplete groups: $3n/10-O(1)$ per side",font_size=19,color=GREY_A)).arrange(DOWN,buff=0.1),
            MathTex(r"\begin{aligned}T(n)\le{}&T(\lceil n/5\rceil)\\&+T(7n/10+O(1))+cn\end{aligned}",font_size=29,color=HEAD),
            label(r"$1/5+7/10=9/10<1$: a linear upper bound closes",font_size=20,color=HEAD),
        ).arrange(DOWN,buff=0.3).move_to(RIGHT*3.0+UP*0.15)
        if steps.width>6.2:steps.scale_to_fit_width(6.2)
        r=d['rows'][-1]
        measured=label(rf"this implementation, $n={words(r['n'])}$: {r['mom']/r['n']:.2f} comparisons/key; quickselect sample mean {r['quick']/r['n']:.2f}",font_size=19,color=GREY_A).to_edge(DOWN,buff=0.3)
        with self.voiceover(
            "Could we do it with no luck at all? <bookmark mark='a'/> Yes. Put everybody in groups of five, and "
            "sort each little group. Now you know the middle one of each. <bookmark mark='b'/> Find the middle "
            "one of those middle ones, by the very same method. That's the pivot. Half of the groups have a "
            "smaller middle, and half have a larger one. <bookmark mark='c'/> And each of those groups has three "
            "people who are surely on the right side. So about three tenths of the crowd are surely below, and "
            "three tenths surely above. <bookmark mark='d'/> At worst, then, seven tenths are left to search, "
            "plus the fifth we used for finding the pivot. <bookmark mark='e'/> A fifth and seven tenths make "
            "nine tenths. That's less than one, so the work keeps shrinking, and the total is linear. Always.") as vo:
            self.play(FadeIn(head),FadeIn(title))
            vo.wait_until("a")
            self.play(FadeIn(grid),FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(*[m[0].animate.set_stroke(DATA,3) for m in medians],Create(pivot),FadeIn(pl),FadeIn(steps[1]))
            vo.wait_until("c")
            protected=[]
            for col in range(5):
                for row in range(5):
                    if col<=2 and row<=2:protected.append(cells[col,row][0].animate.set_fill(YES,0.3))
                    elif col>=2 and row>=2:protected.append(cells[col,row][0].animate.set_fill(CTRL,0.3))
            self.play(*protected,FadeIn(counts),FadeIn(steps[2]))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
            vo.wait_until("e")
            self.play(FadeIn(steps[4]),FadeIn(measured))
        self.wait(0.3);self.clear_scene()
        self.checkpoint(
            [(r"Why is quicksort's average cost $2n\ln n$?", r"Keys $i$, $j$ meet with probability $2/(j-i+1)$"),
             (r"How does radix sort dodge the lower bound?", r"It reads digits instead of comparing")],
            narration="Checkpoint. Where does quicksort's two n log n come from? And how does radix sort dodge the lower bound?",
            answers_narration="Two keys are compared only if one is the first pivot chosen between them. And radix sort reads "
                              "digits instead of comparing keys.")
