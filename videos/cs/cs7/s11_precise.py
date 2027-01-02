from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs7.common import (chapter, BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, STAGES, YES,
                                  PipeFigure, box, fmt, load, mono)


class Precise(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.problem()
        self.rule()
        self.stale()

    def way_in(self):
        with self.voiceover(
            "There's a power cut at the bank. Five people were in the middle of sending money. <bookmark "
            "mark='a'/> When the lights come back, which payments went through? Which never started? <bookmark "
            "mark='b'/> The worst answer is half: the money left one account and never reached the other. "
            "<bookmark mark='c'/> You want a clean line: everything before it done, everything after it never "
            "begun. Can a pipeline draw it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.bank_building(3.0), B.pic('power_cut', 2.4), buff=0.9), r"a power cut at the bank"),
                B.Panel(B.row(*[pix.box(str(k), '#5AC8FA', 80, w=1.3, h=1.3) for k in range(1, 6)], B.say_(r'?', '#FFD166', 130), buff=0.3), r"which ones went through?"),
                B.Panel(B.row(D.sack(1.8), B.arrow(), pix.cross(1.1), D.person(2.1), buff=0.6), r"the worst case: half done"),
                B.Panel(B.row(*[pix.box(str(k), '#4CD98A', 80, w=1.3, h=1.3) for k in (1, 2, 3)], Line(UP * 1.5, DOWN * 1.5, stroke_width=10, color='#FFD166'), *[pix.box(str(k), '#5B6678', 80, w=1.3, h=1.3) for k in (4, 5)], buff=0.35), r"done, and never begun"),
            ])
        self.clear_scene()

    def card(self):
        chapter(self, 10, r"Precise exceptions", r"Where exactly was the machine when it stopped?")

    # ------------------------------------------------------------------
    def problem(self):
        head = label(r"Five instructions, \ one of them fails", font_size=36).to_edge(UP, buff=0.35)
        fig = PipeFigure(width=12.0, stage_w=1.7, h=1.2).move_to(UP * 1.2)
        toks = ["addi a2, a2, 1", "sw a0, 4(s0)", "div a4, a0, a1", "lw a3, 0(s0)", "sw t0, 8(s0)"]
        order = ["WB", "MEM", "EX", "ID", "IF"]
        tk = VGroup(*[fig.token(s, t, CODE) for s, t in zip(order[::-1], toks[::-1])])
        bad = SurroundingRectangle(tk[2], buff=0.08, color=NO)
        q = VGroup(
            label('Pebble policy: division by zero faults in EX; RISC-V M defines a result', font_size=24, color=NO),
            label(r"older instructions are half done; \ younger ones have started", font_size=24, color=GREY_A),
            label('precise architectural state: older effects committed; \\\\ faulting instruction obeys its policy; no younger effects committed', font_size=26, color=HEAD),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            
            "Here are five instructions in the pipe, and one of them goes wrong. <bookmark mark='a'/> It's trying "
            "to divide by zero. On Pebble that's an error, though RISC-V simply defines an answer. The ones ahead "
            "of it aren't quite finished. The ones behind it have already started. So where is the program, "
            "exactly? <bookmark mark='b'/> We want a clean line. Everything before the divide is done, and "
            "nothing after it has left a mark that the program can see. Then we can report the address, and an "
            "operating system could fix the problem and carry on. Ours just stops."
        ) as vo:
            self.play(FadeIn(head), FadeIn(fig), FadeIn(tk))
            vo.wait_until("a")
            self.play(Create(bad), FadeIn(q[0]))
            self.play(FadeIn(q[1]))
            vo.wait_until("b")
            self.play(FadeIn(q[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def rule(self):
        head = label(r"The rule: \ commit in order, \ at the end", font_size=36).to_edge(UP, buff=0.35)
        steps = VGroup(
            label(r"a fault found in any stage is only \textit{recorded} with the instruction", font_size=24,
                  color=GREY_A),
            label(r"it is \textit{taken} when the instruction reaches WB, \ the point of no return", font_size=24,
                  color=GREY_A),
            label(r"by then every older instruction has written its result, \\ and every younger one is behind it, \ "
                  r"and is flushed", font_size=24, color=YES),
            label("no younger architectural effects commit; stores occur in MEM \\\\ only after older instructions pass this model\\'s faulting stages", font_size=22, color=GREY_B),
        ).arrange(DOWN, buff=0.3).move_to(UP * 0.4)
        demo = VGroup(mono("sw   a0, 0(s0)      # done: memory holds 11", 18, YES),
                      mono("div  a2, a0, a1     # a1 = 0: stop here, pc reported", 18, NO),
                      mono("sw   a0, 4(s0)      # never happens", 18, GREY_D)).arrange(DOWN, aligned_edge=LEFT,
                                                                                    buff=0.08)
        demo.to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            
            "The trick is to notice the trouble early, and act on it late. <bookmark mark='a'/> When an "
            "instruction goes wrong, don't stop. Just pin a note to it. <bookmark mark='b'/> The note travels "
            "down the pipe. When that instruction reaches the last stage, everything older has finished. Now stop "
            "the machine, and throw away everything younger. <bookmark mark='c'/> Here's a test. The first store "
            "goes through. The divide fails. And the second store never touches memory. The result is exactly "
            "what our simple emulator says it should be."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]), FadeIn(steps[2]))
            vo.wait_until("c")
            self.play(FadeIn(steps[3]), FadeIn(demo))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def stale(self):
        card = self.predict(r"A loop rewrites the instruction two ahead of itself. \\ The emulator prints 31. \\"
                            r" Pipelined Pebble, with prediction, prints...", [r"31", r"26", r"nothing: it crashes"],
                            narration="One more trap. A loop rewrites an instruction two ahead of itself. The emulator "
                                      "prints thirty-one. What does the pipeline print?")
        self.park(card)
        self.expect(card, 1, narration="Twenty-six. It had already fetched the old instruction.")
        head = label(r"Part 6's warning, \ come true", font_size=36).to_edge(UP, buff=0.35)
        code = VGroup(*[mono(t, 19) for t in ("load:   lw   t0, 0(s0)       # its offset: rewritten",
                                              "        add  a1, a1, t0",
                                              "        lw   t1, 0(s1)       # the load, as data",
                                              "        addi t1, t1, 4       # offset + 4",
                                              "        sw   t1, 0(s1)       # back, as code",
                                              "        addi a2, a2, -1",
                                              "        bnez a2, load")]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        code.move_to(UP * 1.0 + LEFT * 1.4)
        res = VGroup(
            label(r"emulator, \ gate-level Pebble: \ 31", font_size=26, color=YES),
            label(r"pipeline, \ branch predicted: \ 26", font_size=26, color=NO),
            label(r"pipeline, \ no prediction: \ 31 \ (by luck)", font_size=22, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 4.2 + UP * 1.0)
        why = VGroup(
            label(r"the predicted \texttt{bnez} lets fetch read \texttt{load} again \ before the \texttt{sw} two "
                  r"instructions ahead has written it", font_size=22, color=GREY_A),
            label('RISC-V \\texttt{fence.i}: same-hart fetch ordering; \\\\ other harts, migration and x86 need their specified protocols', font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            
            "Here's a place where the pipeline shows through. <bookmark mark='a'/> This loop changes one of its "
            "own instructions as it runs. <bookmark mark='b'/> On our simple machine the answer is thirty-one. On "
            "the pipeline with prediction, it's twenty-six. <bookmark mark='c'/> The pipeline is in such a hurry "
            "that it fetches the old instruction before the new one has been written. If you switch prediction "
            "off, the answer comes out right, but only by luck. Real processors have rules for this. RISC-V has a "
            "special instruction that says: everything I've written, see it before you fetch again. Pebble has "
            "none, so here is a program it gets wrong."
        ) as vo:
            self.play(FadeIn(head), FadeIn(code))
            vo.wait_until("b")
            self.play(FadeIn(res[0]))
            self.play(FadeIn(res[1]))
            vo.wait_until("c")
            self.play(FadeIn(why[0]), FadeIn(res[2]))
            self.play(FadeIn(why[1]))
        self.wait(0.3)
        self.clear_scene()
