from __future__ import annotations

from explainer import storyboard as SB
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import (CODE, CTRL, DATA, DEMO_POS_SMALL, FUNC, HEAD, NO, PART, YES, cfg_view, grid_table,
                                   load, mono)

ORDER = ["entry", "while1", "body2", "then5", "else7", "endif6", "endwhile3"]


def dom_sets(idom):
    out = {}
    for b in idom:
        s, x = [b], b
        while idom[x] != x:
            x = idom[x]
            s.append(x)
        out[b] = s
    return out


def small_cfg(at=LEFT * 4.2, colors=None):
    return cfg_view(load("ir")["func"], DEMO_POS_SMALL, size=14, lines=False, colors=colors, at=at + DOWN * 0.2)


class Dominators(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.define()
        self.tree()
        self.frontier()

    def way_in(self):
        with self.voiceover(
            "A friend is driving to your house on an island. They might take the coast road, or the hills, or get "
            "lost. <bookmark mark='a'/> You'd like to meet them on the way. But where can you be sure of not "
            "missing them? <bookmark mark='b'/> On the bridge. Every road to your door goes over it. <bookmark "
            "mark='c'/> In a tangle of paths, which places can nobody avoid?"
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(picture("car > maze > house"), r"many ways to get there"),
                SB.Panel(picture("compass > ?"), r"where can't you miss them?"),
                SB.Panel(picture("bridge"), r"every road crosses it"),
                SB.Panel(SB.row(SB.pic('two_paths', 2.6), SB.say_(r'?', '#FFFFFF', 150), buff=0.6), r"what can nobody avoid?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"Dominators", r"Which blocks must run before this one?", lit=(1979,), extra=((1979, r"Lengauer--Tarjan dominators"),), part=PART, said="Chapter four. Dominators.")

    def define(self):
        self.ask(r"Does a loop's header dominate every block in its body?", [r"yes", r"no"], 0,
                 say="Every path from the entry to the loop's body passes through its header. Does the header dominate the body?",
                 reveal="Yes. That's what makes it a loop header.")
        head = label(r"$d$ dominates $n$: \ every path from entry to $n$ passes through $d$", font_size=30).to_edge(
            UP, buff=0.3)
        cfg = small_cfg(at=LEFT * 4.7)
        B = cfg.blocks
        paths = [["entry", "while1", "body2", "then5", "endif6"], ["entry", "while1", "body2", "else7", "endif6"],
                 ["entry", "while1", "body2", "then5", "endif6", "while1", "body2", "else7", "endif6"]]
        right = VGroup(
            label(r"paths from entry to \texttt{endif6}:", font_size=22, color=GREY_A),
            *[mono(" → ".join(p), 13, CODE) for p in paths],
            label(r"every one passes \texttt{entry}, \ \texttt{while1}, \ \texttt{body2}", font_size=22,
                  color=YES),
            label(r"\texttt{then5} \ does not dominate \texttt{endif6}: \ go round by \texttt{else7}", font_size=22,
                  color=NO),
            label(r"a test: \ delete $d$; \ is $n$ still reachable? \ If not, \ $d$ dominates $n$", font_size=22,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        right[1:4].shift(RIGHT * 0.3)
        if right.width > 8.6:
            right.scale_to_fit_width(8.6)
        right.move_to([-1.6, -0.2, 0], aligned_edge=LEFT)
        with self.voiceover(
            "The first thing the middle end computes about the graph is who dominates whom. A block d dominates a "
            "block n if every path from the entry to n passes through d. Whenever n runs, d has already run. "
            "<bookmark mark='a'/> Take endif. <bookmark mark='b'/> Control can reach it through then, or through "
            "else, or around the loop any number of times first. <bookmark mark='c'/> Every one of these paths "
            "passes through entry, the loop test while one, and body two. Those three dominate endif, and so does "
            "endif itself. <bookmark mark='d'/> Then five does not: there is a path round it, by else. <bookmark "
            "mark='e'/> An equivalent test: delete d from the graph. If n can no longer be reached from the entry, "
            "d dominates n. Our test suite checks the compiler's answer against exactly this definition, for every "
            "pair of blocks in the Job."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cfg))
            vo.wait_until("a")
            self.play(B["endif6"].box.animate.set_fill(HEAD, 0.5))
            vo.wait_until("b")
            self.play(FadeIn(right[0]))
            for k, p in enumerate(paths):
                edges = [cfg.edges[(p[j], p[j + 1])] for j in range(len(p) - 1)]
                self.play(FadeIn(right[1 + k]), *[e.animate.set_color(YES) for e in edges], run_time=0.8)
                self.play(*[e.animate.set_color(GREY_B) for e in edges], run_time=0.4)
            vo.wait_until("c")
            self.play(FadeIn(right[4]), *[B[k].box.animate.set_fill(YES, 0.45) for k in ("entry", "while1",
                                                                                         "body2")])
            vo.wait_until("d")
            self.play(FadeIn(right[5]), B["then5"].box.animate.set_stroke(NO, 3))
            vo.wait_until("e")
            self.play(FadeIn(right[6]))
            self.play(B["body2"].animate.set_opacity(0.15))
            self.play(B["body2"].animate.set_opacity(1))
        self.wait(0.3)
        self.clear_scene()


    def tree(self):
        d = load("dom")
        head = label(r"The dominator tree", font_size=34).to_edge(UP, buff=0.3)
        cfg = small_cfg(at=LEFT * 4.4)
        kids = d["tree"]
        pos = {"entry": (2.6, 2.3), "while1": (2.6, 1.1), "endwhile3": (4.4, 0.0), "body2": (1.2, 0.0),
               "then5": (-0.2, -1.2), "else7": (1.2, -1.2), "endif6": (2.6, -1.2)}
        nodes = {}
        for b, (x, y) in pos.items():
            t = mono(b, 15, WHITE)
            r = RoundedRectangle(width=t.width + 0.35, height=t.height + 0.3, corner_radius=0.08, stroke_color=YES,
                                 stroke_width=1.8, fill_color=YES, fill_opacity=0.15).move_to([x, y, 0])
            nodes[b] = VGroup(r, t.move_to(r))
        lines = VGroup(*[Line(nodes[a][0].get_bottom(), nodes[c][0].get_top(), color=YES, stroke_width=2)
                         for a, cs in kids.items() for c in cs])
        cap = VGroup(
            label("reachable non-entry block: parent is its nearest strict dominator", font_size=21,
                  color=GREY_A),
            label(r"\texttt{endif6} hangs from \texttt{body2}: \ neither branch dominates it", font_size=21,
                  color=GREY_A),
            label(r"$d$ dominates $n$ \ $\iff$ \ $d$ is an ancestor of $n$ in the tree", font_size=22,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).to_edge(DOWN, buff=0.35).shift(RIGHT * 1.3)
        with self.voiceover(
            (
            "For a block reachable from entry, its dominators form a chain under domination. <bookmark mark='a'/> "
            "Every reachable block except entry therefore has a closest strict dominator, its immediate "
            "dominator. Drawing an edge from that parent to the block gives the dominator tree, rooted at entry. "
            "<bookmark mark='b'/> Notice where endif hangs: from body two, rather than then or else, because "
            "neither branch dominates the join. <bookmark mark='c'/> Now d dominates n exactly when d is n or an "
            "ancestor of n in this tree. A table of dominator sets has become one parent pointer per non-root "
            "block. The compiler uses this structure to place phis and to track which definitions are available "
            "along every incoming path."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(cfg))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(nodes[b]) for b in ORDER], lag_ratio=0.2), Create(lines), run_time=2.5)
            self.play(FadeIn(cap[0]))
            vo.wait_until("b")
            self.play(Indicate(nodes["endif6"], color=HEAD), FadeIn(cap[1]))
            vo.wait_until("c")
            self.play(FadeIn(cap[2]))
        self.wait(0.3)
        self.clear_scene()

    def frontier(self):
        d = load("dom")
        head = label(r"Where dominance ends: \ the dominance frontier", font_size=34).to_edge(UP, buff=0.3)
        cfg = small_cfg(at=LEFT * 4.2)
        B = cfg.blocks
        defn = VGroup(
            label(r"$\mathrm{DF}(d)$: \ the blocks $n$ where $d$ dominates a predecessor of $n$,", font_size=22,
                  color=GREY_A),
            label(r"but does not strictly dominate $n$ itself", font_size=22, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.6, 2.0, 0])
        rows = [[b, "{" + ", ".join(d["frontiers"][b]) + "}"] for b in ORDER]
        tab = grid_table(["block d", "DF(d)"], rows, widths=[2.0, 2.4], row_h=0.4, font_size=15,
                         mono_cols=(0, 1)).move_to([2.6, -0.5, 0])
        why = label(r"the first place where another path joins: \ a value from $d$ meets a value from elsewhere",
                    font_size=20, color=HEAD).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            
            "One more idea. Where does a block's control end? <bookmark mark='a'/> Block d is in charge of "
            "everything it dominates. Its frontier is the first place just outside: a block that d can step into, "
            "but that can also be reached without d. <bookmark mark='b'/> Take then five. It leads to endif. But "
            "you can get to endif by way of else, too. So endif is its frontier. <bookmark mark='c'/> Body two's "
            "frontier is the loop test, while one, which it reaches by going round. And while one is in its own "
            "frontier, because the loop leads back to it. <bookmark mark='d'/> These are the meeting places, "
            "where values from different paths come together. That's just where the next chapter needs to do "
            "something."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(cfg))
            vo.wait_until("a")
            self.play(FadeIn(defn))
            self.play(FadeIn(tab.rule), *[FadeIn(c) for r in tab.cells for c in r])
            vo.wait_until("b")
            self.play(B["then5"].box.animate.set_fill(YES, 0.5), B["endif6"].box.animate.set_stroke(HEAD, 4),
                      Indicate(tab.cells[ORDER.index("then5") + 1][1], color=HEAD))
            vo.wait_until("c")
            self.play(B["then5"].box.animate.set_fill(DATA, 0.15), B["endif6"].box.animate.set_stroke(DATA, 1.8))
            self.play(*[B[k].box.animate.set_fill(YES, 0.5) for k in ("body2", "then5", "else7", "endif6")],
                      B["while1"].box.animate.set_stroke(HEAD, 4),
                      Indicate(tab.cells[ORDER.index("body2") + 1][1], color=HEAD))
            self.play(Indicate(tab.cells[ORDER.index("while1") + 1][1], color=HEAD))
            vo.wait_until("d")
            self.play(FadeIn(why))
        self.wait(0.3)
        self.clear_scene()
