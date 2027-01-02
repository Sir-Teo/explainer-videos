from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs10.common import (BG, CODE, CORE_COLORS, CTRL, DATA, FUNC, HEAD, NO, PART, YES, load, mono)

POS = {0: (-6.0, -2.3), 1: (-5.0, -2.3), 2: (-4.0, -2.3), 3: (-3.0, -2.3), 4: (-5.5, -1.2), 5: (-3.5, -1.2),
       6: (-4.5, -0.1), 7: (-1.6, -2.3), 8: (-1.1, -1.5), 9: (-0.6, -0.7), 10: (-0.1, 0.1), 11: (0.4, 0.9),
       12: (-2.2, 1.5), 13: (-2.2, 2.4)}


def dag_mob(preds, r=0.26):
    nodes = {k: VGroup(Circle(radius=r, stroke_color=GREY_B, stroke_width=2, fill_color=BG, fill_opacity=1
                              ).set_z_index(1),
                       Text(str(k), font="DejaVu Sans Mono", font_size=16, color=WHITE).set_z_index(3)).move_to(
        [*POS[k], 0]) for k in POS}
    edges = VGroup()
    emap = {}
    for v, ps in enumerate(preds):
        for u in ps:
            a = Arrow(nodes[u][0].get_center(), nodes[v][0].get_center(), buff=r + 0.02, color=GREY_D,
                      stroke_width=2, max_tip_length_to_length_ratio=0.15, tip_length=0.14)
            edges.add(a)
            emap[(u, v)] = a
    return nodes, edges, emap


class WorkSpan(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.dag()
        self.greedy()
        self.brent()
        self.stealing()

    def way_in(self):
        with self.voiceover(
            "Ten friends come round to help you cook. The chopping is done in a tenth of the time. <bookmark "
            "mark='a'/> Then the potatoes go in the pot, and they take twenty minutes. <bookmark mark='b'/> Put a "
            "thousand cooks round that pot, and it's still twenty minutes. <bookmark mark='c'/> So before you ask "
            "for more hands, ask which parts can be shared, and which have to wait."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("p10 > snip"), r"chopping: ten times faster"),
                B.Panel(B.row(D.flame(2.2), B.pic('hourglass', 2.4), B.say_(r'20 min', '#FFD166', 100), buff=0.6), r"the potatoes take their time"),
                B.Panel(B.row(B.people(50, cols=10), B.say_(r'20 min', '#FF7A7A', 100), buff=0.8), r"more cooks don't help"),
                B.Panel(picture("puzzle > ?"), r"what can be shared?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Work, \ span and Brent's theorem", r"How fast can a computation go on $p$ processors?", lit=(1974, 1999), extra=((1974, r"Brent"), (1999, r"Blumofe and Leiserson: \ work "
                                                                              r"stealing")), part=PART, said="Chapter nine. Work, span, and Brent's theorem.")

    # ------------------------------------------------------------------
    def dag(self):
        ws = load("workspan")["small"]
        head = label(r"A computation as a graph", font_size=34).to_edge(UP, buff=0.3)
        nodes, edges, emap = dag_mob(ws["preds"])
        path = ws["path"]
        defs = VGroup(
            label(r"each node: \ one unit of work", font_size=22, color=GREY_A),
            label(r"each arrow: \ must finish before", font_size=22, color=GREY_A),
            label(rf"\textit{{work}} $T_1$: \ all the nodes \ $= {ws['work']}$", font_size=24, color=DATA),
            label(rf"\textit{{span}} $T_\infty$: \ the longest path \ $= {ws['span']}$", font_size=24, color=NO),
            label(rf"\textit{{parallelism}} $T_1 / T_\infty = {ws['work'] / ws['span']:g}$", font_size=24,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.5).shift(UP * 0.3)
        laws = VGroup(MathTex(r"T_p \ge T_1 / p", font_size=32, color=DATA),
                      MathTex(r"T_p \ge T_\infty", font_size=32, color=NO)).arrange(RIGHT, buff=0.8).next_to(
            defs, DOWN, buff=0.45)
        ll = note(r"$p$ processors do at most $p$ units a step; \\ a path's nodes run one after another",
                  font_size=17).next_to(laws, DOWN, buff=0.15)
        with self.voiceover(
            (
            
            "To think about shared work without naming a machine, draw it. <bookmark mark='a'/> Each dot is one "
            "unit of work. An arrow says this one must finish before that one can start. On the left, four "
            "numbers are added up as a tree. On the right is a chain, each step waiting for the last. <bookmark "
            "mark='b'/> Two numbers tell you most of what you need. The first is the work: count all the dots. "
            "Here, fourteen. That's the time for one processor. <bookmark mark='c'/> The second is the span: the "
            "longest path. Here, seven, along the chain. That's the time even if you had endless processors. "
            "<bookmark mark='d'/> Divide them, and you get two: on average, two things could be going on at once. "
            "<bookmark mark='e'/> So any machine is held back in two ways. With p processors it can do at most p "
            "dots a step, so it needs at least the work divided by p. And it can never beat the span."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*nodes.values())), Create(edges))
            vo.wait_until("a")
            self.play(FadeIn(defs[0]), FadeIn(defs[1]))
            vo.wait_until("b")
            self.play(FadeIn(defs[2]), LaggedStart(*[nodes[k][0].animate.set_stroke(DATA) for k in nodes],
                                                   lag_ratio=0.05))
            vo.wait_until("c")
            self.play(FadeIn(defs[3]), *[nodes[k][0].animate.set_stroke(NO, width=3.5) for k in path],
                      *[emap[(a, b)].animate.set_color(NO) for a, b in zip(path, path[1:])])
            vo.wait_until("d")
            self.play(FadeIn(defs[4]))
            vo.wait_until("e")
            self.play(FadeIn(laws), FadeIn(ll))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def greedy(self):
        ws = load("workspan")["small"]
        head = label(r"A greedy schedule on 2 processors", font_size=34).to_edge(UP, buff=0.3)
        nodes, edges, emap = dag_mob(ws["preds"])
        steps = ws["schedules"]["2"]
        rule = label(r"greedy: \ never leave a processor idle \\ while some node is ready", font_size=22,
                     color=HEAD).to_edge(RIGHT, buff=0.5).shift(UP * 2.2)
        log = VGroup()
        cols = [DATA, CTRL]
        with self.voiceover(
            "A schedule decides which nodes run at each step. The simplest good rule is greedy: at every step, if "
            "any node is ready, because everything it depends on has finished, never leave a processor idle. "
            "<bookmark mark='a'/> Here is a greedy schedule on two processors. Step by step, up to two ready nodes "
            "run. <bookmark mark='b'/> Notice the steps where only one node was ready, and a processor had to "
            f"wait: they all come from the chain. The schedule takes {len(steps)} steps, against lower bounds of seven "
            "from the work and seven from the span. The best possible schedule, which starts the chain at once, "
            "needs eight: the bounds are not always reachable, but as the next theorem shows, greedy is never far "
            "from them."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*nodes.values())), Create(edges), FadeIn(rule))
            vo.wait_until("a")
            frame = 1.0 / float(config.frame_rate)
            budget = vo.start + vo.mark_time("b") - self.renderer.time
            step_time = min(0.7, max(frame, budget / len(steps) - frame))
            for t, run in enumerate(steps):
                anims = [nodes[v][0].animate.set_fill(cols[i], 0.6).set_stroke(cols[i]) for i, v in enumerate(run)]
                e = label(rf"step {t + 1}: \ " + r", \ ".join(str(v) for v in run) + (
                    r" \ (one idle)" if len(run) < 2 else ""), font_size=19, color=NO if len(run) < 2 else GREY_A)
                e.move_to([3.6, 1.3 - 0.36 * t, 0], aligned_edge=LEFT).set_x(2.0, LEFT)
                e.align_to([2.0, 0, 0], LEFT)
                log.add(e)
                self.play(*anims, FadeIn(e), run_time=step_time)
            vo.wait_until("b")
            self.play(*[Indicate(e, color=NO) for e, run in zip(log, steps) if len(run) < 2])
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def brent(self):
        self.ask(r"Work 1000, span 10, four processors. \\ A greedy schedule finishes within...",
                 [r"250 steps", r"260 steps", r"1000 steps"], 1,
                 say="A thousand units of work, a span of ten, four processors. A greedy schedule finishes within how many steps?",
                 reveal="Two hundred and sixty: the work over p, plus the span. That's Brent's theorem.")
        head = label(r"Brent's theorem", font_size=36).to_edge(UP, buff=0.3)
        thm = MathTex(r"T_p \;\le\; \frac{T_1}{p} \;+\; T_\infty", font_size=54, color=HEAD).next_to(head, DOWN,
                                                                                                    buff=0.3)
        sub = label(r"for every greedy schedule \ (Brent 1974; \ Graham 1966 for the scheduling form)", font_size=20,
                    color=GREY_B).next_to(thm, DOWN, buff=0.15)
        proof = VGroup(
            label(r"call a step \textit{complete} if all $p$ processors work, \ \textit{incomplete} otherwise",
                  font_size=22, color=GREY_A),
            label(r"complete steps: \ each does $p$ units of the $T_1$, \ so at most $T_1 / p$ of them", font_size=22,
                  color=DATA),
            label(r"incomplete steps: \ fewer than $p$ nodes were ready, \ so \textit{every} ready node ran", font_size=22,
                  color=NO),
            label(r"every longest remaining path starts at a ready node: \ each incomplete step shortens it by one",
                  font_size=22, color=NO),
            label(r"so at most $T_\infty$ incomplete steps. \quad $\blacksquare$", font_size=22, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24).next_to(sub, DOWN, buff=0.4)
        cor = label(r"and since $\max(T_1/p, \ T_\infty)$ is a lower bound, \ greedy is never worse than twice the "
                    r"best schedule", font_size=22, color=YES).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "How much worse than the lower bounds can a greedy schedule be? Not much, and the proof fits on a slide. "
            "<bookmark mark='a'/> The theorem, from Richard Brent in 1974 and in scheduling form from Ronald Graham in "
            "1966: any greedy schedule on p processors finishes within T one over p, plus T infinity. <bookmark "
            "mark='b'/> Call a step complete if all p processors are busy, and incomplete otherwise. <bookmark "
            "mark='c'/> Each complete step does p units of the total work, so there are at most T one over p of them. "
            "<bookmark mark='d'/> In an incomplete step, fewer than p nodes were ready, so greedy ran every one of "
            "them. <bookmark mark='e'/> Now look at the longest path through the work that remains. Its first node "
            "is ready, because everything before it is done, so it runs in that step, and the longest remaining path "
            "gets one shorter. <bookmark mark='f'/> That can happen at most T infinity times. Add the two kinds of "
            "step, and the theorem is proved. <bookmark mark='g'/> Since the larger of T one over p and T infinity is "
            "a lower bound for every schedule, greedy is always within a factor of two of the best possible."
        ) as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(Write(thm), FadeIn(sub), run_time=0.6)
            vo.wait_until('a')
            for mk, p in zip("bcdef", proof):
                vo.wait_until(mk)
                self.play(FadeIn(p, shift=RIGHT * 0.1))
            vo.wait_until("g")
            self.play(FadeIn(cor))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def stealing(self):
        st = load("stealing")
        head = label(r"Work stealing", font_size=36).to_edge(UP, buff=0.3)
        deqs = VGroup()
        for k in range(4):
            d = VGroup(*[Rectangle(width=0.55, height=0.32, stroke_color=CORE_COLORS[k], stroke_width=1.5,
                                   fill_color=CORE_COLORS[k], fill_opacity=0.35 if j < (3, 1, 0, 2)[k] else 0)
                         for j in range(4)]).arrange(DOWN, buff=0.02)
            deqs.add(VGroup(d, label(rf"core {k}", font_size=17, color=CORE_COLORS[k]).next_to(d, DOWN, buff=0.1)))
        deqs.arrange(RIGHT, buff=0.7).to_edge(LEFT, buff=0.8).shift(UP * 0.6)
        steal = CurvedArrow(deqs[0][0][0].get_top() + UP * 0.05, deqs[2][0][0].get_top() + UP * 0.05, angle=-0.8,
                            color=HEAD, stroke_width=3)
        sl = label(r"an idle core steals the oldest task \\ of a random victim", font_size=18, color=HEAD).next_to(
            steal, UP, buff=0.05)
        rules = VGroup(
            label(r"each core: \ a deque of tasks, \ works on its newest", font_size=20, color=GREY_A),
            label(r"a spawned task goes on the spawner's own deque", font_size=20, color=GREY_A),
            label(r"Blumofe and Leiserson \ (1999): \ $E[T_p] \le T_1/p + O(T_\infty)$, \ $O(p\,T_\infty)$ steals",
                  font_size=20, color=HEAD),
            label(r"Cilk, \ Intel TBB, \ Java's fork/join, \ Rust's Rayon, \ Go's scheduler", font_size=20,
                  color=DATA),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(deqs, DOWN, buff=0.55).align_to(deqs, LEFT)
        rows = st["rows"]
        tab = VGroup(label(rf"simulated: \ a fork-join tree, \ $T_1 = {st['t1']:,}$, \ $T_\infty = {st['tinf']}$",
                           font_size=18, color=GREY_B))
        for r in rows[1:]:
            c = (r["makespan"] - st["t1"] / r["p"]) / st["tinf"]
            tab.add(label(rf"$p = {r['p']}$: \ {r['makespan']:.0f} steps \ $= T_1/p + {c:.1f}\,T_\infty$, \ "
                          rf"{r['steals']:.0f} steal{'' if round(r['steals']) == 1 else 's'}", font_size=18,
                          color=GREY_A))
        tab.arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(RIGHT, buff=0.4).shift(UP * 0.2)
        worst = max((r["makespan"] - st["t1"] / r["p"]) / st["tinf"] for r in rows[1:])
        with self.voiceover(
            f"Greedy assumes someone hands out the ready nodes. Real runtimes cannot afford a central list that every core fights over, so they use work stealing. <bookmark mark='a'/> Each core keeps its own double-ended queue of tasks and works on the newest. When a task spawns another, the new one goes on the same core's queue. <bookmark mark='b'/> A core with nothing to do picks another core at random and steals the oldest task from its queue, which tends to be a big one. <bookmark mark='c'/> In 1999 Robert Blumofe and Charles Leiserson proved, for fully strict computations under their scheduler and cost assumptions, an expected bound of T one over p plus a constant times T infinity, in expectation, with expected steal attempts bounded by order p times the span. This is an upper bound under a specific model, not a universal claim about communication. <bookmark mark='d'/> Our simplified deque simulation illustrates the scaling on one fork-join tree; it is not the full theorem model: the extra time stays under {worst + 0.05:.1f} spans, and steals are rare. <bookmark mark='e'/> Work stealing appears in Cilk, oneTBB, Java fork-join, Rayon and Go, with different task, queue and scheduling policies."
        ) as vo:
            self.play(FadeIn(head), FadeIn(deqs))
            vo.wait_until("a")
            self.play(FadeIn(rules[0]), FadeIn(rules[1]))
            vo.wait_until("b")
            self.play(Create(steal), FadeIn(sl))
            vo.wait_until("c")
            self.play(FadeIn(rules[2]))
            vo.wait_until("d")
            self.play(FadeIn(tab))
            vo.wait_until("e")
            self.play(FadeIn(rules[3]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What do work and span bound?", r"Time on $p$ processors: at least $\max(T_1/p, T_\infty)$"),
             (r"What does a store buffer allow?", r"A later load to pass an earlier store")],
            narration="Checkpoint. What do work and span tell you about running time? And what does a store buffer allow?",
            answers_narration="No schedule beats the larger of the work over p and the span, and greedy comes within the "
                              "sum. And a store buffer lets a later load pass an earlier store.")
