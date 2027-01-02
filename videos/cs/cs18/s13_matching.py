from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class Matching(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.asflow()
        self.stable()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "Anna can cook or wash up. Ben can only wash up. <bookmark mark='a'/> Anna takes the washing-up, and "
            "now Ben has nothing to do. <bookmark mark='b'/> Ask her to cook instead, and everybody has a job. "
            "<bookmark mark='c'/> With hundreds of people such a swap is hard to see. And if they have "
            "favourites, they may swap behind your back."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("p2 > can + teacup"), r"two people, two jobs"),
                B.Panel(B.row(B.people(1, h=2.2), B.say_(r'?', '#FF7A7A', 170), buff=0.6), r"one wrong choice, and Ben is left over"),
                B.Panel(picture("swap > seal"), r"swap, and it works"),
                B.Panel(picture("crowd + matching > ?"), r"will they stay with it?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Matching", r"Who goes with whom, \ and will they stay?", lit=(1962,), extra=((1935, r"Hall's theorem"), (1962, r"Gale and Shapley")), part=PART, said="Chapter twelve. Matching.")

    def asflow(self):
        head = label(r"Bipartite matching is a flow", font_size=34).to_edge(UP, buff=0.3)
        L = [Dot([-4.3, 1.5 - 1.0 * i, 0], radius=0.12, color=DATA) for i in range(4)]
        R = [Dot([-2.2, 1.5 - 1.0 * i, 0], radius=0.12, color=LAM) for i in range(4)]
        s = Dot([-6.0, 0.0, 0], radius=0.12, color=WHITE)
        t = Dot([-0.5, 0.0, 0], radius=0.12, color=WHITE)
        pairs = [(0, 0), (0, 1), (1, 0), (2, 1), (2, 2), (3, 2), (3, 3)]
        mid = VGroup(*[Line(L[a].get_center(), R[b].get_center(), color=GREY_B, stroke_width=1.6) for a, b in pairs])
        src = VGroup(*[Line(s.get_center(), x.get_center(), color=GREY_D, stroke_width=1.2) for x in L])
        snk = VGroup(*[Line(x.get_center(), t.get_center(), color=GREY_D, stroke_width=1.2) for x in R])
        chosen = VGroup(*[Line(L[a].get_center(), R[b].get_center(), color=YES, stroke_width=5) for a, b in
                          ((0, 1), (1, 0), (2, 2), (3, 3))])
        sl, tl = mono("s", 20, WHITE).next_to(s, LEFT, buff=0.1), mono("t", 20, WHITE).next_to(t, RIGHT, buff=0.1)
        pts = VGroup(
            flush(r"workers on the left, \ jobs on the right, \\ an edge when a worker can do a job", font_size=21,
                  color=GREY_A),
            flush(r"capacity 1 everywhere: \\ an integer max flow \textbf{is} a maximum matching", font_size=21,
                  color=YES),
            flush(r"\textbf{Hall} \ (1935): \ everyone can be matched \ $\iff$ \\ every group of $k$ workers can do at "
                  r"least $k$ jobs", font_size=20, color=HEAD),
            flush(r"K\H{o}nig \ (1931): \ max matching $=$ min vertex cover: \\ the min cut, \ in disguise", font_size=20,
                  color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.4)
        if pts.width > 6.2:
            pts.scale_to_fit_width(6.2).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            "Flows solve matching. <bookmark mark='a'/> Put workers on the left and jobs on the right, with an edge "
            "whenever a worker can do a job, and ask for as many worker–job pairs as possible, no one used twice. "
            "<bookmark mark='b'/> Add a source feeding every worker and a sink fed by every job, give every pipe "
            "capacity one, and a maximum integer flow is exactly a maximum matching. <bookmark mark='c'/> The "
            "min-cut side says when everyone can be matched: Philip Hall's theorem, that every group of k workers "
            "must between them be able to do at least k jobs. <bookmark mark='d'/> And Dénes Kőnig's theorem, that "
            "the largest matching equals the smallest set of vertices touching every edge, is the max-flow "
            "min-cut theorem again."
        ) as vo:
            self.play(FadeIn(head), *[FadeIn(x) for x in L + R], Create(mid))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(s), FadeIn(t), FadeIn(sl), FadeIn(tl), Create(src), Create(snk), FadeIn(pts[1]))
            self.play(Create(chosen))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()

    def stable(self):
        self.ask(r"Equal sides, strict complete preferences. \\ Does a stable matching always exist?", [r"yes",
                 r"not always"], 0,
                 say="Two equal sides, everyone ranks everyone. Is there always a stable matching?",
                 reveal="Always, and Gale and Shapley's proposals find one.")
        d = load("matching")
        head = label(r"Stable matching \ (Gale and Shapley, \ 1962)", font_size=34).to_edge(UP, buff=0.3)
        n = 4
        P, R = d["P"], d["R"]
        Pl = VGroup(*[VGroup(mono(f"P{i}", 20, DATA), mono(" ".join(f"R{j}" for j in P[i]), 15, GREY_B)).arrange(
            RIGHT, buff=0.3) for i in range(n)]).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(LEFT, buff=0.6)
        Rl = VGroup(*[VGroup(mono(f"R{i}", 20, LAM), mono(" ".join(f"P{j}" for j in R[i]), 15, GREY_B)).arrange(
            RIGHT, buff=0.3) for i in range(n)]).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(Pl, RIGHT,
                                                                                                  buff=1.5)
        cap = VGroup(label(r"proposers, \ with their preferences", font_size=17, color=GREY_B).next_to(Pl, UP, buff=0.2),
                     label(r"receivers, \ with theirs", font_size=17, color=GREY_B).next_to(Rl, UP, buff=0.2))
        lines = VGroup()
        for p, r in d["match"].items():
            lines.add(Line(Pl[int(p)].get_right() + RIGHT * 0.1, Rl[r][0].get_left() + LEFT * 0.1, color=YES,
                           stroke_width=3))
        steps = VGroup(
            flush(r"each free proposer proposes \\ to the best receiver not yet tried", font_size=20, color=GREY_A),
            flush(r"each receiver keeps the best offer so far, \\ and drops the rest", font_size=20, color=GREY_A),
            flush(rf"here: \ {d['proposals']} proposals, \\ and no pair would both rather be together: \ "
                  r"\textbf{stable}", font_size=20, color=YES),
            flush(r"always stable, \\ and the best stable matching for every proposer", font_size=20, color=HEAD),
            flush(r"the US residency match \ (Roth and Peranson, \ 1999); \\ Nobel prize in economics, \ 2012",
                  font_size=19, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        if steps.width > 5.4:
            steps.scale_to_fit_width(5.4).to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "What if everybody has favourites? Say there are two sides of equal size, and each person ranks "
            "everyone on the other. <bookmark mark='a'/> Everyone on one side proposes to their favourite, then "
            "to the next. <bookmark mark='b'/> Those on the other side keep the best offer so far, and turn down "
            "the rest. <bookmark mark='c'/> In the end everybody is matched, and no two people would rather have "
            "each other. That's called stable. <bookmark mark='d'/> Why? If I'd prefer somebody else, I already "
            "asked them, and they turned me down for someone they like better. In fact, each proposer gets the "
            "best partner that any stable matching could give. <bookmark mark='e'/> New doctors in the United "
            "States are matched with hospitals by a method that grew out of this one, with extra rules for "
            "couples and for hospitals with several places."
        ) as vo:
            self.play(FadeIn(head), FadeIn(Pl), FadeIn(Rl), FadeIn(cap))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(Create(lines), FadeIn(steps[2]))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
            vo.wait_until("e")
            self.play(FadeIn(steps[4]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("matching")
        head = label(r"How many proposals?", font_size=34).to_edge(UP, buff=0.3)
        rows = [[words(r["n"]), f"{r['proposals']:,.0f}", f"{r['nHn']:,.0f}", words(r["worst"])] for r in d["rows"]]
        tab = grid_table([r"$n$ each side", r"proposals, \ random preferences", r"$n H_n \approx n \ln n$",
                          r"worst case $n^2$"], rows, widths=[2.4, 4.0, 3.0, 2.6], row_h=0.5, font_size=20,
                         colors=[[WHITE, YES, HEAD, NO]] * len(rows)).next_to(head, DOWN, buff=0.6)
        pts = VGroup(
            label("five independent seeds per size; \\ $nH_n$ is a scale reference, \\ not an exact finite expectation",
                  font_size=21, color=GREY_A),
            label(rf"the \textbf{{assignment problem}}, \ with costs: \ the Hungarian algorithm \ (Kuhn, \ 1955), \ "
                  rf"$O(n^3)$: \\ {d['hungarian_n']} $\times$ {d['hungarian_n']} in "
                  rf"{1000 * d['hungarian_s']:.0f} ms (one observed solve), \\ total {d['hungarian_total']} against greedy's "
                  rf"{d['greedy_total']}", font_size=20, color=LAM),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.5)
        with self.voiceover(
            
            "How many proposals does that take? <bookmark mark='a'/> With random preferences, we ran it five "
            "times for each size. The count grows about like n log n, far below the worst case of n squared. "
            "<bookmark mark='b'/> If the question is cost instead of favourites, that's another problem, called "
            "assignment. Here the Hungarian algorithm finds the cheapest plan for sixty workers and sixty jobs, "
            "and we compare it with simply taking the cheapest job left each time."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
        self.wait(0.3)
        self.clear_scene()
