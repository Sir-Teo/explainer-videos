from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import (CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load, mono)


def sched_row(rows, job, code_, pred):
    return next(r for r in rows if r["job"] == job and r["code"] == code_ and r["predictor"] == pred)


class Schedule(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.dag()
        self.listsched()
        self.measure()

    def way_in(self):
        with self.voiceover(
            "You want tea and toast. You make the toast, then put the kettle on, and wait. <bookmark mark='a'/> "
            "Tomorrow you put the kettle on first, and make the toast while it boils. <bookmark mark='b'/> It's "
            "the same work, and breakfast is ready sooner. <bookmark mark='c'/> But you can't pour the tea before "
            "the water boils. So which orders are allowed, and which is quickest?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("loaf > teacup > hourglass"), r"toast, kettle, wait"),
                B.Panel(picture("teacup + loaf"), r"both at once"),
                B.Panel(B.row(B.say_(r'same work', '#5AC8FA', 90), B.pic('clock', 2.2), buff=0.9), r"the same work, and sooner"),
                B.Panel(B.row(B.pic('steps', 2.4), B.say_(r'?', '#FFFFFF', 150), buff=0.6), r"which order is best?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Scheduling and the pipeline", r"In what order should the instructions run?", lit=(1981,), extra=((1981, r"Chaitin's colouring; \ Rau's modulo scheduling"),), part=PART, said="Chapter twelve. Scheduling and the pipeline.")

    def dag(self):
        lp = load("loops")
        asm = lp["asm"]["with"]
        k = asm.index("word.and33:")
        blk = asm[k + 1:k + 6]
        head = label(r"The dependence graph of a block", font_size=34).to_edge(UP, buff=0.3)
        lst = VGroup(*[mono(f"{j + 1}  {l}", 18, CODE) for j, l in enumerate(blk)]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.18).to_edge(LEFT, buff=0.8).shift(UP * 0.6)
        cap = label(r"the inner loop of \texttt{word}: \ compare one letter", font_size=19, color=GREY_B).next_to(
            lst, UP, buff=0.2).align_to(lst, LEFT)
        pos = {0: (2.0, 2.0), 1: (2.0, 0.6), 2: (4.6, 0.6), 3: (4.6, -0.8), 4: (3.3, -2.2)}
        nodes = {}
        for j, (x, y) in pos.items():
            c = Circle(radius=0.32, stroke_color=DATA, fill_color=DATA, fill_opacity=0.2).move_to([x, y, 0])
            nodes[j] = VGroup(c, mono(str(j + 1), 18, WHITE).move_to(c))
        deps = [(0, 1, r"\texttt{t3}", YES), (1, 2, r"WAR \texttt{t3}", NO), (2, 3, r"\texttt{t3}", YES),
                (3, 4, r"\texttt{t3}: \ load--use", HEAD), (1, 4, r"\texttt{a5}: \ load--use", HEAD)]
        es = VGroup()
        for a, b, t, c in deps:
            ar = Arrow(nodes[a][0].get_center(), nodes[b][0].get_center(), buff=0.34, color=c, stroke_width=2.5,
                       tip_length=0.14)
            tl = label(t, font_size=15, color=c).next_to(ar.get_center(), RIGHT if a != 1 or b != 4 else LEFT,
                                                         buff=0.1)
            if (a, b) == (1, 2):
                tl.next_to(ar, UP, buff=0.05)
            es.add(VGroup(ar, tl))
        notes = VGroup(
            label(r"edges: \ one instruction must wait for another", font_size=20, color=GREY_A),
            label(r"a load's result arrives a cycle late on Part 7's pipeline", font_size=20, color=HEAD),
            label(r"WAR: \ 3 may not overwrite \texttt{t3} before 2 has read it", font_size=20, color=NO),
            label(r"a false dependence, \ created by register allocation reusing \texttt{t3}", font_size=20,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(DOWN, buff=0.35).to_edge(LEFT, buff=0.8)
        with self.voiceover("The last job of the back end is to choose an order for the instructions within each block. <bookmark mark='a'/> Here is the inner loop of word: compare one letter. Add, load a byte, add, load a byte, branch if equal. <bookmark mark='b'/> Draw an edge from one instruction to another when the second must wait for the first. The first add produces the address the first load uses. <bookmark mark='c'/> The branch needs both loaded bytes, and on Part 7's pipeline a load's result arrives a cycle late: a branch right after the load it depends on stalls. <bookmark mark='d'/> And one edge is different. Instruction three overwrites t three, which instruction two reads. Three must wait for two, not because of any value, but because the register allocator chose to reuse t three. A false dependence, and an example of the two phases fighting: allocate first and you constrain the schedule; schedule first and you may need more registers.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(cap), FadeIn(lst), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(*[FadeIn(n) for n in nodes.values()], FadeIn(es[0]), FadeIn(es[2]), FadeIn(notes[0]))
            vo.wait_until('c')
            self.play(FadeIn(es[3]), FadeIn(es[4]), FadeIn(notes[1]))
            vo.wait_until('d')
            self.play(FadeIn(es[1]), FadeIn(notes[2:]))
        self.wait(0.3)
        self.clear_scene()

    def listsched(self):
        self.ask(r"Reorder independent instructions within a block. \\ Can that hide a load's delay?", [r"no", r"yes"], 1,
                 say="Move independent instructions between a load and its use. Can that hide the load's delay?",
                 reveal="Yes: the pipeline keeps working instead of stalling.")
        with self.voiceover("The standard method is list scheduling. <bookmark mark='a'/> Keep a list of the instructions that are ready, because everything they wait for has been placed. Each cycle, place the ready instruction with the longest path to the end of the block, so the critical path starts as early as possible and independent work fills the gaps. Finding the very best order is NP-hard in general, and this greedy rule is what nearly everyone uses. <bookmark mark='b'/> In our block it cannot help much. Even with a spare register, removing the false dependence, the second load must still come right before the branch that needs it. A block of five instructions in a single chain has nothing to hide the delay behind. To do better, a scheduler must look across blocks, and across loop iterations.") as vo:
            B.storyboard(self, vo, ["a", "Each cycle, place", "Finding the very best", "b", "To do better"], [
                B.Panel(B.then(B.pair(pix.cells(["1", "2", "3"], lit=(0,), side=1.2, size=56)), B.pair(D.chip(1.6))), r"a queue of whatever is ready"),
                B.Panel(pix.graph({"a": (0, 0), "b": (2, 0.9), "c": (4, 0.9), "d": (6, 0.9), "e": (2, -0.9)}, ["ab", "bc", "cd", "ae"], directed=True, lit=("a", "b", "c", "d")), r"the longest chain goes first"),
                B.Panel(B.pair(B.say_(r"?", "#4CD98A"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"the best is hard; this is good enough"),
                B.Panel(pix.graph({"1": (0, 0), "2": (1.8, 0), "3": (3.6, 0), "4": (5.4, 0), "5": (7.2, 0)}, ["12", "23", "34", "45"], directed=True), r"one chain: nothing to hide the wait behind"),
                B.Panel(B.then(B.pair(pix.box("block", "#5BA8FF", 48)), B.pair(pix.box("block", "#5BC98C", 48))), r"look across blocks, and loops"),
            ])
        self.clear_scene()

    def measure(self):
        s = load("sched")
        R = s["rows"]
        head = label(r"On Part 7's pipeline", font_size=34).to_edge(UP, buff=0.3)
        rows, cols = [], []
        for job, code_, name in (("hand", "hand-written", r"hand-written \ (Part 6)"),
                                 ("array", "as compiled", r"compiled, \ array"),
                                 ("array", "scheduled", r"compiled \ and scheduled"),
                                 ("list", "as compiled", r"compiled, \ list")):
            r = sched_row(R, job, code_, "not taken")
            rows.append([name, f"{r['instructions']:,}", f"{r['load_use']:,}", f"{r['flush']:,}",
                         f"{r['cycles']:,}", f"{r['cpi']:.2f}"])
            cols.append([WHITE, WHITE, WHITE, NO if job != "hand" else WHITE, WHITE, WHITE])
        tab = grid_table([r"program", r"instructions", r"load--use stalls", r"branch flushes", r"cycles", r"CPI"],
                         rows, widths=[3.4, 1.9, 2.1, 2.0, 1.7, 0.9], row_h=0.5, font_size=19, colors=cols,
                         mono_cols=()).next_to(head, DOWN, buff=0.4)
        cap = label(rf"a {s['bytes']:,}-byte passage; \ predict not taken, \ as Part 7 began", font_size=18,
                    color=GREY_B).next_to(tab, DOWN, buff=0.15)
        h = sched_row(R, "hand", "hand-written", "not taken")
        a = sched_row(R, "array", "as compiled", "not taken")
        a2 = sched_row(R, "array", "scheduled", "not taken")
        pts = VGroup(
            label(rf"scheduling removed {a['load_use'] - a2['load_use']} stalls out of {a['load_use']:,}: "
                  r"\ the Job's loops are chains", font_size=20, color=GREY_A),
            label(rf"relative to hand-written: instructions {100 * (a['instructions'] / h['instructions'] - 1):+.1f}\%; cycles {100 * (a['cycles'] / h['cycles'] - 1):+.1f}\%", font_size=21,
                  color=NO),
            label(r"why: \ inverted loops branch \textit{backward} every iteration, \ and this pipeline predicts "
                  r"``not taken''", font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(cap, DOWN, buff=0.4)
        with self.voiceover(
            f"Fewer instructions is nice, but what about time? We ran the code on Part 7's pipeline, "
            f"with {s['bytes']:,} bytes of the novel. <bookmark mark='a'/> Here are the hand-written "
            f"program, the compiled one, the compiled one after reordering, and the version with "
            f"lists. <bookmark mark='b'/> Reordering saves {a['load_use'] - a2['load_use']:,} of the "
            f"{a['load_use']:,} cycles lost to waiting for a load. For the rest, there was nothing "
            f"useful to do in the meantime. <bookmark mark='c'/> Compared with the hand-written "
            f"program, the instruction count changes by "
            f"{100 * (a['instructions'] / h['instructions'] - 1):+.1f} percent, but the cycle count "
            f"by {100 * (a['cycles'] / h['cycles'] - 1):+.1f} percent. Why so much worse? "
            f"<bookmark mark='d'/> Because this pipeline always guesses that a branch won't be taken. "
            f"And we turned our loops upside down, so that their branch is taken nearly every time. "
            f"Next, let's give it a better guesser.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(tab), FadeIn(cap), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(pts[0]), Indicate(VGroup(*tab.cells[3]), color=YES))
            vo.wait_until('c')
            self.play(FadeIn(pts[1]))
            vo.wait_until('d')
            self.play(FadeIn(pts[2]), *[Indicate(tab.cells[k][3], color=NO) for k in (2, 3, 4)])
        self.wait(0.3)
        self.clear_scene()
