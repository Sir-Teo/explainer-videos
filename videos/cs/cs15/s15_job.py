from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs15.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class Job(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.measure()
        self.ledger()
        self.where()

    def way_in(self):
        with self.voiceover(
            "You pay somebody to move your furniture, and the day after there's a bill. Ten hours. <bookmark "
            "mark='a'/> How much was driving, and how much was carrying? <bookmark mark='b'/> Until you know, "
            "every idea for next time is a guess. A faster van is no use if they spent nine hours on the stairs. "
            "<bookmark mark='c'/> So let's open the bill, line by line."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("van > invoice"), r"ten hours on the bill"),
                B.Panel(picture("pie"), r"driving, or carrying?"),
                B.Panel(B.row(D.van(2.4), B.say_(r'vs', '#FFFFFF', 80), B.pic('steps', 2.3), buff=0.6), r"a fast van won't fix the stairs"),
                B.Panel(B.row(D.magnifier(2.3), B.arrow(), D.invoice(2.4), buff=0.6), r"line by line"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"The Job, \ collected", r"What does a runtime cost?", lit=(1995,), extra=((1995, r"Java: \ bytecode and a collector for everyone"),), part=PART, said="Chapter fourteen. The Job, collected.")

    def measure(self):
        d = load("job")
        head = label(r"The Job on the Pebble VM, \ measured", font_size=34).to_edge(UP, buff=0.3)
        rows = [[words(r["bytes"]), words(r["bytecodes"]), words(r["steps"]), str(r["gcs"]),
                 f"{100 * (1 - r['steps_nogc'] / r['steps']):.1f}\\%"] for r in d["rows"]]
        tab = grid_table([r"passage, \ bytes", r"bytecodes", r"Pebble instructions", r"collections",
                          'GC instruction share'], rows, widths=[2.4, 2.4, 3.2, 2.2, 2.6], row_h=0.46, font_size=19,
                         colors=[[WHITE, WHITE, COST, WHITE, YES]] * len(rows)).next_to(head, DOWN, buff=0.45)
        pts = VGroup(
            label(r"the same six passages as rows 3 and 5; \ every output checked against the reference",
                  font_size=20, color=GREY_B),
            label(r"the collector's share: \ rerun with a heap too big ever to fill, \ and compare", font_size=20,
                  color=GREY_A),
            label(rf"on Part 8's out-of-order core the VM runs at {d['ipc']:.2f} instructions per cycle \ "
                  rf"({words(d['ipc_sample']['instructions'])} instructions measured)", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.13).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "Now for the bill. <bookmark mark='a'/> We ran the whole thing on Pebble: the Job, on a virtual "
            "machine, on our own computer. It read six passages, and every output was checked. The instructions, "
            "and the words copied, are counted exactly. <bookmark mark='b'/> To see what the cleaning costs, we "
            "ran it again with so much memory that it never had to clean, and took the difference. <bookmark "
            "mark='c'/> For whole novels, we have to estimate. We take the counts from here, and the speed from a "
            "smaller sample. So these are projections."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.rule), *[FadeIn(c) for c in tab.cells[0]], FadeIn(pts[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r[:4])) for r in tab.cells[1:]], lag_ratio=0.2), run_time=2.5)
            vo.wait_until("b")
            self.play(*[FadeIn(r[4]) for r in tab.cells[1:]], FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def ledger(self):
        self.ask(r"The Job on Pebble's VM, garbage collected, \\ against compiled Pebble code. It runs...",
                 [r"about as fast", r"several times slower"], 1,
                 say="The Job on our virtual machine, garbage collected, against the compiled program from Part 13. How does it "
                     "compare?",
                 reveal="Several times slower: dispatch and tagged values cost instructions. The comfort has a price.")
        d = load("job")
        led = d["ledger"]
        head = label('Ledger row 6: projection', font_size=38).to_edge(UP, buff=0.35)
        rows = led + [{"part": p_, "label": t} for p_, t in ((16, r"sort, then count"), (17, r"a hash table"))]
        tab = ledger_table(rows, shown=7, highlight=(6,), font_size=21, row_h=0.42, label_width=4.8).move_to(
            DOWN * 0.3)
        r6, r5 = led[6], led[5]
        res = VGroup(
            label(rf"the $\lambda$-core on the Pebble VM: \ {human_time(r6['seconds'])} \ against "
                  rf"{human_time(r5['seconds'])} compiled", font_size=23, color=COST),
            label(rf"projected runtime ratio: {r6['ratio_to_row5']:.0f}$\times$; \ GC instruction share: \ "
                  rf"{100 * r6['gc_share']:.1f}\%", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "So here's row six. <bookmark mark='a'/> The comfortable language, with its own cleaner, is projected "
            "to take very much longer than the compiled program. <bookmark mark='b'/> Why so much? Some of it is "
            "asking, for each instruction, which one it is. Some is that every letter and every pair lives "
            "somewhere on the heap. Some is the cleaning. And some is the way the Job itself goes about its work. "
            "No single trick will win it all back."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.axis), LaggedStart(*[FadeIn(r) for r in tab.rows], lag_ratio=0.1))
            vo.wait_until("a")
            self.play(FadeIn(res[0]), Indicate(tab.rows[6], color=COST))
            vo.wait_until("b")
            self.play(FadeIn(res[1]))
        self.wait(0.3)
        self.clear_scene()

    def where(self):
        d = load("job")
        tot_b = sum(r["bytes"] for r in d["rows"])
        bc = sum(r["bytecodes"] for r in d["rows"]) / tot_b
        wd = sum(r["words"] for r in d["rows"]) / tot_b
        hand = sum(r["hand_instr"] for r in d["rows"]) / tot_b
        head = label('Where the model counts go', font_size=34).to_edge(UP, buff=0.3)
        tab = grid_table([r"for every byte of text", r"hand-written \ (row 3)", r"the $\lambda$-core VM \ (row 6)"], [
            [r"Pebble instructions", f"{hand:.0f}", words(round(bc * d["per_bytecode"]))],
            [r"bytecodes", r"---", f"{bc:.0f}"],
            [r"Pebble instructions per bytecode", r"---", f"{d['per_bytecode']:.0f}"],
            [r"heap words allocated", "0", f"{wd:.0f}"],
        ], widths=[5.0, 3.2, 3.8], row_h=0.5, font_size=20, mono_cols=(),
            colors=[[WHITE, YES, NO], [WHITE, GREY_B, WHITE], [WHITE, GREY_B, NO], [WHITE, YES, COST]]).next_to(
            head, DOWN, buff=0.5)
        pts = VGroup(
            label('dispatch: about 48 Pebble instructions per bytecode in this sample', font_size=20, color=GREY_A),
            label('representation: linked characters and association entries add heap work', font_size=20, color=GREY_A),
            label('collection: instruction-count delta, not elapsed-time share', font_size=20,
                  color=YES),
            label(r"the runtime is not the bottleneck forever: \ Part 16 changes the \textit{algorithm}",
                  font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "Line by line, then. <bookmark mark='a'/> Each little picture on the strip takes about forty-eight of "
            "Pebble's own instructions. <bookmark mark='b'/> Underneath, the Job still looks through a list of "
            "words from the start, for every word it reads. Twice the book, and it's nearer four times the work. "
            "<bookmark mark='c'/> And this is the cleaner's share. <bookmark mark='d'/> So even a perfect cleaner "
            "could save only that much. The big win lies somewhere else: in a better way to do the Job."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()
