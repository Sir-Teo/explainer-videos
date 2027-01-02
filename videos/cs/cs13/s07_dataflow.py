from __future__ import annotations

import itertools

from explainer import storyboard as SB
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import (CODE, CTRL, DATA, DEMO_POS_SMALL, FUNC, HEAD, NO, PART, YES, cfg_view, grid_table,
                                   load, mono)


def setstr(xs):
    return "{" + ", ".join(x.replace("%", "") for x in xs) + "}"


class Dataflow(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.liveness()
        self.iterate()
        self.lattice()

    def way_in(self):
        with self.voiceover(
            "You're tidying up while somebody else cooks. There's a bowl with a little egg in it. Can you wash "
            "it? <bookmark mark='a'/> You can't tell by looking at the bowl. You have to know what comes next. "
            "<bookmark mark='b'/> If step nine needs the egg, hands off. If nobody needs it, the bowl is free. "
            "<bookmark mark='c'/> So you start at the last step of the recipe, and read it backwards."
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(SB.row(SB.pic('teacup', 2.6), SB.say_(r'?', '#FFFFFF', 150), buff=0.6), r"can I wash this?"),
                SB.Panel(picture("eye > clipboard"), r"what comes next?"),
                SB.Panel(SB.row(SB.say_(r'needed later', '#FF7A7A', 90), SB.say_(r'or', '#FFFFFF', 64), SB.say_(r'free', '#4CD98A', 110), buff=0.6), r"still wanted, or free"),
                SB.Panel(SB.row(SB.say_(r'1', '#5AC8FA', 120), SB.say_(r'$\leftarrow$', '#FFFFFF', 130), SB.say_(r'2', '#5AC8FA', 120), SB.say_(r'$\leftarrow$', '#FFFFFF', 130), SB.say_(r'3', '#5AC8FA', 120), buff=0.5), r"read it backwards"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Dataflow analysis and fixed points", r"What is true at each point, on every path?", lit=(1973,), extra=((1973, r"Kildall: \ dataflow on lattices"),), part=PART, said="Chapter six. Dataflow analysis and fixed points.")

    def liveness(self):
        self.ask(r"Liveness: is this value used later? \\ Which way does the information flow?", [r"forward",
                 r"backward"], 1,
                 say="Liveness asks whether a value will be used later. Does that information flow forward through the program, "
                     "or backward?",
                 reveal="Backward, from each use towards the definitions.")
        head = label(r"Liveness: \ will this value be needed?", font_size=34).to_edge(UP, buff=0.3)
        defn = label(r"$x$ is \textbf{live} at a point if some path from there uses $x$ before assigning it",
                     font_size=23, color=GREY_A).next_to(head, DOWN, buff=0.35)
        eqs = VGroup(
            MathTex(r"\mathrm{OUT}(b) = \bigcup_{s \,\in\, \mathrm{succ}(b)} \mathrm{IN}(s)", font_size=36),
            MathTex(r"\mathrm{IN}(b) = \mathrm{use}(b) \;\cup\; \big(\mathrm{OUT}(b) - \mathrm{def}(b)\big)",
                    font_size=36),
        ).arrange(DOWN, buff=0.35).next_to(defn, DOWN, buff=0.5)
        notes = VGroup(
            label(r"$\mathrm{use}(b)$: \ read in $b$ before any assignment in $b$; \ \ $\mathrm{def}(b)$: \ "
                  r"assigned in $b$", font_size=20, color=GREY_A),
            label(r"information flows \textbf{backward}: \ from uses to the definitions before them", font_size=21,
                  color=CTRL),
            label(r"why: \ a register holding a dead value is free for something else \ (chapter 11)",
                  font_size=21, color=FUNC),
        ).arrange(DOWN, buff=0.2).next_to(eqs, DOWN, buff=0.5)
        with self.voiceover(
            "One question comes up all the time: does anybody still need this value? <bookmark mark='a'/> If some "
            "path ahead will read it before it's overwritten, we call it live. <bookmark mark='b'/> Two equations "
            "say so for every block. A variable is live at the end of a block if it's live at the start of some "
            "block that comes next. <bookmark mark='c'/> And it's live at the start if this block reads it first, "
            "or if it's live at the end and this block doesn't overwrite it. <bookmark mark='d'/> So the news "
            "travels backwards, from each use towards the place where the value was made. <bookmark mark='e'/> "
            "And it matters. A register holding something nobody needs any more is free.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(defn), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(Write(eqs[0]))
            vo.wait_until('c')
            self.play(Write(eqs[1]), FadeIn(notes[0]))
            vo.wait_until('d')
            self.play(FadeIn(notes[1]))
            vo.wait_until('e')
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def iterate(self):
        df = load("dataflow")
        L = df["liveness"]
        head = label(r"Solving them: \ iterate until nothing changes", font_size=32).to_edge(UP, buff=0.3)
        cfg = cfg_view(load("ir")["func"], DEMO_POS_SMALL, size=14, lines=False, at=LEFT * 2.0 + DOWN * 0.35,
                       back_pad=2.0)
        B = cfg.blocks
        side = {"then5": LEFT, "entry": RIGHT, "body2": RIGHT, "else7": RIGHT, "endif6": RIGHT, "endwhile3": UP}

        def tag(b, xs, c):
            t = mono("IN " + setstr(xs), 14, c)
            box = B[b].box
            if b == "while1":      # below and to the right: clear of the back edge and of the edge to endwhile3
                return t.next_to(box, DOWN, buff=0.06).align_to(box, LEFT).shift(RIGHT * (box.width + 0.15))
            return t.next_to(box, side[b], buff=0.15)
        tags = {b: tag(b, [], CTRL) for b in B}
        cnt = label(r"updates: \ 0", font_size=22, color=GREY_A).to_corner(UR, buff=0.5).shift(DOWN * 0.6)
        start = label(r"start: \ every set empty", font_size=20, color=GREY_A).next_to(cnt, DOWN, buff=0.2)
        start.align_to(cnt, RIGHT)
        changes = len(L["trace"])
        done = VGroup(
            label(rf"{L['visits']} block visits, \ {changes} of them changed something", font_size=20, color=YES),
            label(r"a final sweep with no change: \ a fixed point", font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=RIGHT, buff=0.12).to_edge(RIGHT, buff=0.4).shift(DOWN * 2.2)
        with self.voiceover(
            "The equations refer to each other around the loop, so we solve them the way we found dominators. "
            "<bookmark mark='a'/> Start with every set empty. Visit the blocks, backward, and apply the equations; "
            "whenever a block's set grows, its predecessors must be visited again. <bookmark mark='b'/> The exit "
            "block uses s. Endif uses i. Else uses s and i. Then uses a, s and i. The body adds nothing new to "
            "that, and the loop test adds n. The entry assigns s and i, so only a and n are live on entry: they "
            "are the parameters. <bookmark mark='c'/> But the sets just grown at the loop test flow back round the "
            "loop, to endif, then and else, which all grow again. One more sweep changes nothing. <bookmark "
            "mark='d'/> Fourteen visits, twelve of which changed something, and the answer is a fixed point of the "
            "equations: apply them once more and every set stays the same."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cfg))
            vo.wait_until("a")
            self.play(*[FadeIn(t) for t in tags.values()], FadeIn(cnt), FadeIn(start))
            vo.wait_until("b")
            for k, (b, IN, OUT) in enumerate(L["trace"]):
                if k == 7:
                    vo.wait_until("c")
                new = tag(b, IN, YES)
                nc = label(rf"updates: \ {k + 1}", font_size=22, color=GREY_A).move_to(cnt, aligned_edge=RIGHT)
                self.play(B[b].box.animate.set_fill(HEAD, 0.5), Transform(tags[b], new), Transform(cnt, nc),
                          run_time=0.6)
                self.play(B[b].box.animate.set_fill(DATA, 0.15), tags[b].animate.set_color(CTRL), run_time=0.25)
            vo.wait_until("d")
            self.play(FadeIn(done))
        self.wait(0.4)
        self.clear_scene()


    def lattice(self):
        df = load("dataflow")
        head = label(r"Why it stops: \ the facts form a lattice", font_size=34).to_edge(UP, buff=0.3)
        vars_ = ["a", "i", "n", "s"]
        subsets = [frozenset(c) for k in range(5) for c in itertools.combinations(vars_, k)]
        pos = {}
        for k in range(5):
            level = [s for s in subsets if len(s) == k]
            for j, s in enumerate(level):
                pos[s] = np.array([(j - (len(level) - 1) / 2) * 1.45 - 2.7, -2.7 + 1.25 * k, 0])
        nodes = {s: mono(setstr(sorted(s)), 14, GREY_B).move_to(pos[s]) for s in subsets}
        edges = VGroup(*[Line(nodes[a].get_top(), nodes[b].get_bottom(), color=GREY_D, stroke_width=1.2, buff=0.05)
                         for a in subsets for b in subsets if len(b) == len(a) + 1 and a < b])
        # IN(endif6) over the iteration: {} -> {i} -> {a, i, n, s}
        chain = [frozenset(), frozenset({"i"}), frozenset(vars_)]
        hops = VGroup(*[Arrow(nodes[a].get_center(), nodes[b].get_center(), buff=0.25, color=YES, stroke_width=4)
                        for a, b in zip(chain, chain[1:])])
        side = VGroup(
            label(r"sets of variables, \ ordered by $\subseteq$", font_size=21, color=GREY_A),
            label("bottom initialization + monotone updates: sets only grow", font_size=21, color=GREY_A),
            label(r"\texttt{IN(endif6)}: \ $\{\} \to \{i\} \to \{a, i, n, s\}$", font_size=21, color=YES),
            label("at most four strict additions to a variable set", font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.3).shift(DOWN * 0.3)
        with self.voiceover(
            "Will this always stop? Yes, and here's why. <bookmark mark='a'/> There are four variables, so a "
            "block has sixteen possible sets, from none of them to all of them. <bookmark mark='b'/> We start "
            "with nothing. And if more is needed after a block, never less is needed before it. So our sets can "
            "only grow. <bookmark mark='c'/> Endif went from nothing, to i, to all four. <bookmark mark='d'/> And "
            "a set of four can grow four times at most. So sooner or later nothing changes, and then every "
            "equation holds. Gary Kildall turned this into a general method. Ordered sets like these are called a "
            "lattice, and many other questions about programs fit the same mould.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(Create(edges), *[FadeIn(n) for n in nodes.values()], FadeIn(side[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(side[1]))
            vo.wait_until('c')
            self.play(FadeIn(side[2]), nodes[chain[0]].animate.set_color(YES))
            for h, s in zip(hops, chain[1:]):
                self.play(GrowArrow(h), nodes[s].animate.set_color(YES))
            vo.wait_until('d')
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does SSA give the optimizer?", r"One definition per name: def-use links are pointers"),
             (r"Why does a dataflow iteration terminate?", r"Monotone updates on a lattice of finite height")],
            narration="Checkpoint. What does SSA give the optimizer? And why does a dataflow iteration always stop?",
            answers_narration="One definition per name, so following a value is following a pointer. And each update only "
                              "moves up a lattice of finite height.")
