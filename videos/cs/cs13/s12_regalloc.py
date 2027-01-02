from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import (CODE, CTRL, DATA, FUNC, HEAD, NO, PALETTE, PART, YES, bar_chart, code, graph,
                                   grid_table, load, mono)


def demo_graph(colors=None, radius=2.55, at=LEFT * 3.0):
    d = load("regalloc")["demo"]
    nodes = [n for n in d["nodes"]]
    g = graph(nodes, [tuple(e) for e in d["edges"]], colors=colors, radius=radius, node_r=0.3, font_size=13)
    g.shift(at + DOWN * 0.25)
    return g


class RegAlloc(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.interference()
        self.colouring()
        self.chaitin()
        self.chordal()
        self.sweep()

    def way_in(self):
        with self.voiceover(
            "A small office has three desks and nine people. <bookmark mark='a'/> But they don't all come in at "
            "once. Two people can share a desk, as long as their hours never overlap. <bookmark mark='b'/> So you "
            "draw a line between any two who are ever in together. <bookmark mark='c'/> Now hand out the desks, "
            "so that no line joins two people at the same one. Can it be done?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.cells(('', '', ''), side=1.2, lit=(0, 1, 2)), B.say_(r'$<$', '#FFFFFF', 110), B.people(9, cols=3), buff=0.4), r"three desks, nine people"),
                B.Panel(B.row(B.people(1, color='#5AC8FA'), B.pic('clock', 1.8), B.people(1, color='#4CD98A'), buff=0.6), r"different hours, same desk"),
                B.Panel(pix.ring(6, chords=[(0, 2), (1, 4)]), r"a line: in at the same time"),
                B.Panel(B.row(pix.cells(('A', 'B', 'C'), side=1.5, size=66), B.say_(r'?', '#FFFFFF', 150), buff=0.6), r"who sits where?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Register allocation", r"Thirteen registers: \ which value goes where?", lit=(1981,), extra=((1981, r"Chaitin: \ allocation by colouring"),), part=PART, said="Chapter eleven. Register allocation.")

    def interference(self):
        d = load("regalloc")["demo"]
        head = label(r"Who may share a register?", font_size=34).to_edge(UP, buff=0.3)
        body = next(b for b in d["func"]["blocks"] if b["label"] == "body1")
        src = code([b["label"] + ":" for b in d["func"]["blocks"][:1]] +
                   ["  " + l for l in d["func"]["blocks"][0]["ins"]] +
                   [x for b in d["func"]["blocks"][1:] for x in [b["label"] + ":"] + ["  " + l for l in b["ins"]]],
                   size=12, color=CODE).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.3)
        g = demo_graph(radius=2.4, at=LEFT * 2.9 + DOWN * 0.15)
        rule = VGroup(
            label(r"two values \textbf{interfere} if both are live at the same point", font_size=21, color=GREY_A),
            label(r"interfering values need different registers", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(head, DOWN, buff=0.12).to_edge(LEFT, buff=0.5)
        stats = label(rf"\texttt{{total}}, \ optimized, \ in SSA: \ {len(d['nodes'])} values, \ "
                      rf"{len(d['edges'])} interferences", font_size=20, color=YES).to_edge(DOWN, buff=0.3).to_edge(
            LEFT, buff=0.5)
        e = ("%s.2", "%t10")
        both = VGroup(g.nodes[e[0]], g.nodes[e[1]])
        with self.voiceover("After selection, total uses seventeen virtual registers. Pebble has thirteen it may allocate, and bigger functions use hundreds. Which values may share a register? <bookmark mark='a'/> Two values interfere if both are live at the same point: both still needed. Then they need different registers. Values that never live at the same time can share one. <bookmark mark='b'/> Here is total after optimization, in SSA form. Notice the strength-reduced pointer i v two, stepping by four. <bookmark mark='c'/> Draw a node for each value and an edge for each pair that interferes, and you have the interference graph: seventeen nodes, forty-one edges. <bookmark mark='d'/> For instance, s dot two, the running sum, is still live when t ten is loaded, so they interfere.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(rule), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(src))
            vo.wait_until('c')
            self.play(Create(g.edges), *[FadeIn(n) for n in g.nodes.values()], run_time=2.5)
            self.play(FadeIn(stats))
            vo.wait_until('d')
            idx = [k for k, ed in enumerate(load('regalloc')['demo']['edges']) if tuple(ed) == e][0]
            self.play(Indicate(both, color=HEAD), g.edges[idx].animate.set_color(HEAD).set_stroke(width=4))
        self.wait(0.3)
        self.clear_scene()

    def colouring(self):
        self.ask(r"17 virtual registers, 13 real ones. \\ Must something spill to memory?", [r"yes",
                 r"not necessarily"], 1,
                 say="The function uses seventeen virtual registers, and Pebble has thirteen to give. Must something spill?",
                 reveal="Not necessarily. Only values alive at the same time conflict, and here five colours are enough.")
        d = load("regalloc")["demo"]
        head = label(r"Register allocation is graph colouring", font_size=34).to_edge(UP, buff=0.3)
        g = demo_graph()
        side = VGroup(
            label(r"registers $=$ colours", font_size=22, color=GREY_A),
            label(r"adjacent nodes get different colours", font_size=22, color=GREY_A),
            label(rf"this graph: \ {max(d['colors'].values()) + 1} colours", font_size=24, color=YES),
            label(rf"and no fewer will do: \ it contains {d['omega']} values all live at once", font_size=21,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.6)
        order = sorted(d["nodes"], key=lambda n: (d["colors"][n], n))
        with self.voiceover(
            "So the problem becomes a famous one. <bookmark mark='a'/> Give each register a colour. Assign every "
            "node a colour so that no edge joins two nodes of the same colour, and you have assigned every value a "
            "register so that no two values needed at once share one. <bookmark mark='b'/> Our allocator colours "
            "this graph with five colours. <bookmark mark='c'/> And five is the minimum, because the graph contains "
            "a clique of five: five values all live at the same moment, each adjacent to all the others."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            vo.wait_until("a")
            self.play(FadeIn(side[:2]))
            vo.wait_until("b")
            # Overlap the color fades and fit them before the actual next spoken cue.
            budget = vo.start + vo.mark_time("c") - self.renderer.time
            reveal_time = min(2.4, max(0.4, budget - 0.6))
            colors = []
            for n in order:
                c = PALETTE[d["colors"][n] % len(PALETTE)]
                colors.append(g.nodes[n][0].animate.set_fill(c, 0.6).set_stroke(c))
            self.play(LaggedStart(*colors, lag_ratio=0.12), run_time=reveal_time)
            self.play(FadeIn(side[2]), run_time=0.4)
            vo.wait_until("c")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def chaitin(self):
        with self.voiceover(
            "The first allocator of this kind was built at IBM in 1981, by Gregory Chaitin and his colleagues. "
            "<bookmark mark='a'/> Start with the easy ones. If a value has fewer neighbours than there are "
            "registers, there will always be a colour left for it. So set it aside, on a pile, and look at the "
            "smaller graph. Kempe used that trick in 1879, in a proof of the four colour theorem that turned out "
            "to be wrong. <bookmark mark='b'/> If everybody left has too many neighbours, somebody must spill: "
            "live in memory, and be fetched when it's wanted. Pick one that's rarely used and always in the way. "
            "<bookmark mark='c'/> Then take them off the pile, one by one, and give each a colour its neighbours "
            "don't have. <bookmark mark='d'/> Two refinements help a great deal. If one value is only a copy of "
            "another, try to give both the same register, and the copy disappears. Briggs and George worked out "
            "when that's safe. <bookmark mark='e'/> And if a value is just a constant, don't store it at all. "
            "Make it again when you need it.") as vo:
            B.storyboard(self, vo, ["a", "Kempe used", "b", "c", "Two refinements", "e"], [
                B.Panel(pix.ring(5, chords=[(0, 2), (1, 3)]), r"a map to colour"),
                B.Panel(B.then(B.pair(pix.graph({"a": (0, 0), "b": (2, 0.9), "c": (2, -0.9)}, ["ab", "ac"], lit=("a",))), B.pair(pix.over(*[pix.box(" ", "#5BA8FF", 20, 2.2, 0.55) for _ in range(4)], buff=0.12))), r"few neighbours: set it aside"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"1879", "#4CD98A")), r"Kempe", size=40), B.pic("map_dots"), buff=0.9), r"an old trick, from map colouring"),
                B.Panel(B.then(B.pair(pix.ring(6, chords=[(0, 2), (0, 3), (0, 4)], lit=(0,))), B.pair(D.folder(2.2))), r"too many: this one lives in memory"),
                B.Panel(B.then(B.pair(pix.over(*[pix.box(" ", "#5BA8FF", 20, 2.2, 0.55) for _ in range(4)], buff=0.12)), B.pair(pix.graph({"a": (0, 0), "b": (2, 0.9), "c": (2, -0.9)}, ["ab", "ac"], colors={"a": "#FFD166", "b": "#5AC8FA", "c": "#FF7A7A"}))), r"take them back, and colour each"),
                B.Panel(B.then(B.pair(pix.graph({"a": (0, 0), "b": (2, 0)}, ["ab"], colors={"a": "#FFD166", "b": "#FFD166"})), B.pair(pix.graph({"a": (0, 0)}, [], colors={"a": "#FFD166"}))), r"a copy vanishes: two become one"),
                B.Panel(B.pair(B.crossed(D.folder(2.2)), pix.mono("x = 42", "#5BC98C", 72), h=2.6, w=3.6, buff=0.7), r"don't store what's easy to remake"),
            ])
        self.clear_scene()


    def chordal(self):
        ra = load("regalloc")
        head = label(r"But on SSA programs: \ easy", font_size=34).to_edge(UP, buff=0.3)
        defs = VGroup(
            label(r"a graph is \textbf{chordal} if every cycle of 4 or more nodes has a shortcut, \ a chord",
                  font_size=21, color=GREY_A),
            label("\\textbf{strict SSA}: dominating definitions, phi-edge uses, interchangeable registers", font_size=21, color=HEAD),
            label(r"why: \ each SSA value is live on a subtree of the dominator tree, \ and subtrees of a tree "
                  r"intersect chordally \ (Gavril 1974)", font_size=20, color=GREY_A),
            label("perfect elimination order + reverse greedy coloring: optimal in the explicit graph model", font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(head, DOWN, buff=0.35).to_edge(LEFT, buff=0.5)
        rows = [[r["func"], str(r["ssa_nodes"]), "yes" if r["ssa_chordal"] else "no", str(r["omega"]),
                 str(r["after_nodes"]), "yes" if r["after_chordal"] else "no"] for r in ra["chordal"]]
        cols = [[WHITE, WHITE, YES if r["ssa_chordal"] else NO, WHITE, WHITE, YES if r["after_chordal"] else NO]
                for r in ra["chordal"]]
        tab = grid_table([r"function", r"SSA values", r"chordal?", r"colours", r"after SSA", r"chordal?"], rows,
                         widths=[1.8, 1.7, 1.4, 1.3, 1.7, 1.4], row_h=0.42, font_size=18, colors=cols,
                         mono_cols=(0,)).next_to(defs, DOWN, buff=0.45).set_x(0)
        cap = label(r"every function of the list Job, \ checked by our compiler", font_size=19,
                    color=GREY_B).next_to(tab, DOWN, buff=0.15)
        with self.voiceover(
            "Colouring is hard in general. But on programs in SSA form, it turns out to be easy. <bookmark "
            "mark='a'/> Call a graph chordal if every ring of four or more has a short cut across it. <bookmark "
            "mark='b'/> Sebastian Hack and his colleagues, and others at about the same time, proved that the "
            "graphs of SSA programs are always like that. <bookmark mark='c'/> The reason is that each value is "
            "alive on one connected piece of the dominator tree. And pieces of a tree can only overlap in this "
            "tidy way. <bookmark mark='d'/> On such a graph you can colour greedily, in the right order, and you "
            "never use more colours than you must. It takes very little time. This leaves out some real troubles: "
            "registers with special jobs, and what to do when there are too few. <bookmark mark='e'/> The table "
            "checks it on every function of the Job. Once the phis become copies, the nice property can be lost.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(defs[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(defs[1]))
            vo.wait_until('c')
            self.play(FadeIn(defs[2]))
            vo.wait_until('d')
            self.play(FadeIn(defs[3]))
            vo.wait_until('e')
            self.play(FadeIn(tab), FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()


    def sweep(self):
        ra = load("regalloc")
        sw = ra["sweep"]
        head = label(r"Fewer registers, \ more work", font_size=34).to_edge(UP, buff=0.3)
        ch = bar_chart([r["steps"] / 1e6 for r in sw], [rf"$k = {r['k']}$" for r in sw],
                       [YES, YES, CTRL, CTRL, NO, NO], height=3.6, bar_w=0.7, gap=0.35,
                       fmt_=lambda v: f"{v:.2f}M", font_size=18).move_to(LEFT * 3.6 + DOWN * 0.4)
        yl = label(r"instructions, \ list Job, \ chapter 1", font_size=18, color=GREY_B).next_to(ch, UP, buff=0.25)
        sp = VGroup(*[label(rf"{r['spills']} spilled", font_size=15, color=NO if r["spills"] else GREY_B).next_to(
            ch.names[k], DOWN, buff=0.12) for k, r in enumerate(sw)])
        side = VGroup(
            label(r"fewer registers: \ more copies survive, \ more values saved around calls", font_size=19,
                  color=GREY_A),
            label(r"at 5 and 4, \ values spill to memory", font_size=19, color=NO),
            label(r"heuristics are not monotone: \ the one spill at 13 vanishes at 6", font_size=19, color=GREY_A),
            label(r"\textbf{linear scan} \ (Poletto and Sarkar, \ 1999): \ live ranges as intervals, \ one pass;",
                  font_size=19, color=FUNC),
            label("compile-time and code-quality tradeoffs depend on the allocator and workload", font_size=19, color=FUNC),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        if side.width > 6.0:
            side.scale_to_fit_width(6.0)
        side.to_edge(RIGHT, buff=0.35).shift(UP * 0.2)
        with self.voiceover(
            "What if the machine had fewer registers? <bookmark mark='a'/> We compiled the list version again and "
            "again, with less and less room. The count of instructions goes up. There are more copies, more "
            "values to save around calls, and in the end values that have to live in memory. <bookmark mark='b'/> "
            "It isn't perfectly smooth. One value spills with thirteen registers, and not with six. Our method "
            "makes good guesses, and sometimes a guess turns out badly. <bookmark mark='c'/> There's another way, "
            "called linear scan, from 1999. It treats each value as a stretch of time, and goes through the "
            "program once. Compilers that work while your program is already running often like it, because it's "
            "quick. How good the code is depends on the details.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(ch), FadeIn(yl), FadeIn(sp), FadeIn(side[:2]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(side[2]))
            vo.wait_until('c')
            self.play(FadeIn(side[3:]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Register allocation is which graph problem?", r"Colouring the interference graph"),
             (r"What is a spill?", r"A value kept in memory because no register was free")],
            narration="Checkpoint. Register allocation is which classic graph problem? And what is a spill?",
            answers_narration="Colouring the interference graph, one colour per register. And a spill is a value kept in "
                              "memory because no register was free.")
