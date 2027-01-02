from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from explainer.cs.runtime import pvm as PV
from videos.cs.cs15.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, grid_table, load,
                                   mono, words)


def _excerpt():
    src = PV.source().splitlines()
    k = next(i for i, l in enumerate(src) if l.strip().startswith("while 1 {") and "op = opv" in src[i + 1])
    body = src[k:k + 16]
    cons = next(i for i, l in enumerate(src) if l.rstrip().endswith("// CONS"))
    return [l[4:] for l in body], [l[4:] for l in src[cons:cons + 4]]


class PebbleVM(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.source()
        self.cosim()
        self.dispatch()

    def way_in(self):
        with self.voiceover(
            "There's a doll, and inside it a smaller doll, and then a smaller one still. <bookmark mark='a'/> Now "
            "with machines. We built a computer, and on it runs a program. <bookmark mark='b'/> And what that "
            "program does is behave like another computer, which runs programs of its own. <bookmark mark='c'/> "
            "Every layer does all the work of the one inside it. So what does it cost to live in the middle?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.9), D.person(2.1), D.person(1.4), buff=0.4), r"a doll in a doll in a doll"),
                B.Panel(picture("chip > code_page"), r"a machine, and a program on it"),
                B.Panel(B.row(D.chip(2.3), B.arrow(), pix.box(r'chip', '#FFD166', 62), B.arrow(), B.pic('code_page', 1.9), buff=0.4), r"a program that plays a machine"),
                B.Panel(picture("scales > ?"), r"what does a layer cost?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"The VM, \ on Pebble", r"Can our machine run our language?", lit=(1957,), extra=((1957, r"FORTRAN"),), part=PART, said="Chapter five. The VM, on Pebble.")

    def source(self):
        loop, cons = _excerpt()
        head = label(r"A virtual machine, \ in the Pebble language", font_size=34).to_edge(UP, buff=0.3)
        c1 = code(loop, size=14, color=CODE)
        c2 = code(cons, size=14, color=DATA)
        l1 = label(r"the dispatch loop: \ fetch, \ then a chain of tests", font_size=19, color=GREY_B)
        l2 = label(r"\texttt{CONS}: \ collect if the heap is full, \ then build a cell", font_size=19,
                   color=GREY_B)
        blk = VGroup(l1, c1, l2, c2).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(LEFT, buff=0.4).shift(
            DOWN * 0.15)
        if blk.height > 6.3:
            blk.scale_to_fit_height(6.3)
        pts = VGroup(
            label(r"compiled by Part 13's compiler, \ \texttt{-O2}", font_size=20, color=GREY_A),
            label(r"the loader reads the bytecode with \texttt{getc}, \ then the VM reads the text", font_size=20,
                  color=GREY_A),
            label(r"a stack, \ two semispaces of heap, \ and Cheney's collector: \ all in Pebble's 1 MiB",
                  font_size=20, color=YES),
            label(r"the Pebble language has no \texttt{switch} and no shifts: \ tags come apart with \texttt{/} and "
                  r"\texttt{\%}", font_size=19, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.4)
        if pts.width > 6.2:
            pts.scale_to_fit_width(6.2)
        with self.voiceover("A virtual machine is just a program, and we have a machine and a compiler of our own. So we wrote the virtual machine in the Pebble language of Part 13, compiled it, and ran it on Pebble. <bookmark mark='a'/> Its heart is this loop. Fetch the opcode and its argument, then test the opcode against each instruction in turn, and run the matching handler. <bookmark mark='b'/> Here is the handler for CONS: if the heap is full, collect; then write a header and two fields, and push a pointer. <bookmark mark='c'/> A loader at the start reads the compiled Job, byte by byte, and then the VM reads the text. The stack, a heap of two halves, and the collector all fit in Pebble's one megabyte of memory. <bookmark mark='d'/> The Pebble language has no switch statement and no bit shifts, so dispatch is a chain of ifs, and a tag is taken apart with division and remainder. Both turn out to matter.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(l1), FadeIn(c1), FadeIn(pts[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(l2), FadeIn(c2))
            vo.wait_until('c')
            self.play(FadeIn(pts[1:3]))
            vo.wait_until('d')
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()

    def cosim(self):
        d = load("vm")
        r = d["orders"][0]
        head = label(r"Two machines, \ one behaviour", font_size=34).to_edge(UP, buff=0.3)
        tab = grid_table([r"the Job on a passage", r"Python VM", r"Pebble VM, \ on the emulator"], [
            [r"output", r"the 20 words", r"the same 20 words"],
            [r"bytecodes executed", words(d["ops"]), words(d["ops"])],
            [r"collections", str(r["gcs"]), str(r["gcs"])],
            [r"words copied by the collector", words(r["copied"]), words(r["copied"])],
            [r"deepest stack, words", words(r["maxsp"]), words(r["maxsp"])],
            [r"Pebble instructions", r"---", words(r["steps"])],
        ], widths=[4.6, 3.0, 4.2], row_h=0.52, font_size=21, mono_cols=(),
            colors=[[WHITE, YES, YES]] * 5 + [[WHITE, GREY_B, COST]]).next_to(head, DOWN, buff=0.5)
        res = VGroup(
            label(rf"{r['per_bytecode']:.0f} Pebble instructions per bytecode", font_size=26, color=COST),
            label('finite in-range cosimulation: checked output and counters, not a universal proof',
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.15).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            (
            "We now have two machines for the same bytecode: one in Python, and one in Pebble's own "
            "code. Let's set one to check the other. <bookmark mark='a'/> Both get the same passage "
            "of the Job. Then we compare everything: what they print, how many steps they take, how "
            "often they clean up, how much they copy, and how deep the stack gets. It all agrees. "
            "<bookmark mark='b'/> Two witnesses who agree aren't a proof, because they could share a "
            "mistake. But if they ever disagreed, we'd know at once that one of them is wrong, and "
            "exactly where to look."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.rule), *[FadeIn(c) for c in tab.cells[0]])
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*row)) for row in tab.cells[1:6]], lag_ratio=0.3), run_time=3)
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[6])), FadeIn(res))
        self.wait(0.3)
        self.clear_scene()

    def dispatch(self):
        self.ask(r"Choose the next bytecode's handler \\ by a chain of tests, or a jump table?", [r"the chain of tests",
                 r"the jump table"], 1,
                 say="Our VM on Pebble finds each bytecode's handler with a chain of tests. Would a jump table be faster?",
                 reveal="Yes, much: one indexed jump instead of a walk down the chain.")
        d = load("vm")
        head = label(r"The price of dispatch", font_size=34).to_edge(UP, buff=0.3)
        rows = [[o["order"], words(o["steps"]), f"{o['per_bytecode']:.0f}"] for o in d["orders"]]
        tab = grid_table([r"the chain of \texttt{if}s, \ tested", r"Pebble instructions", r"per bytecode"], rows,
                         widths=[4.6, 3.4, 2.4], row_h=0.52, font_size=21, mono_cols=(),
                         colors=[[YES, WHITE, YES], [WHITE, WHITE, WHITE], [NO, WHITE, NO]]).next_to(
            head, DOWN, buff=0.5)
        cd = d["c_dispatch"]
        ns_s, ns_t = 1e9 * cd["switch"] / cd["bytecodes"], 1e9 * cd["threaded"] / cd["bytecodes"]
        c = VGroup(
            label(r"in C, \ on this machine: \ a tiny VM, \ 300 million bytecodes", font_size=21, color=GREY_B),
            label(rf"\texttt{{switch}}: \ {ns_s:.2f} ns per bytecode; \ \textbf{{threaded code}} \ "
                  rf"(\texttt{{goto *label[op]}}): \ {ns_t:.2f} ns", font_size=22, color=DATA),
        ).arrange(DOWN, buff=0.15).next_to(tab, DOWN, buff=0.5)
        pts = VGroup(
            label(r"threaded code gives every handler its own indirect jump, \ and the branch predictor its own "
                  r"history \ (Bell, \ 1973; \ Ertl and Gregg, \ 2003)", font_size=19, color=GREY_A),
            label(r"modern predictors have narrowed the gap \ (Rohou et al., \ 2015): \ measure, \ do not trust "
                  r"folklore", font_size=19, color=HEAD),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "How you ask makes a difference. <bookmark mark='a'/> Our machine looks at each instruction and asks: "
            "is it this one? Is it that one? If the common ones come first, it takes about forty-seven steps for "
            "each instruction. In plain order, sixty. With the rare ones first, a hundred. <bookmark mark='b'/> "
            "In C you can skip the questions, and jump straight to the right place. There are two ways to write "
            "that, and here we timed both. <bookmark mark='c'/> An old rule says that one of them is always "
            "faster. On a modern processor, that depends. So measure it, and don't trust the rule."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.rule), *[FadeIn(c_) for c_ in tab.cells[0]])
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*row)) for row in tab.cells[1:]], lag_ratio=0.4), run_time=2.5)
            vo.wait_until("b")
            self.play(FadeIn(c))
            vo.wait_until("c")
            self.play(FadeIn(pts))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What is a closure?", r"A function plus the environment it was made in"),
             (r"What does a proper tail call save?", r"A stack frame: the caller's is reused")],
            narration="Checkpoint. What is a closure? And what does a proper tail call save?",
            answers_narration="A function, together with the environment it was made in. And a stack frame: the caller's "
                              "frame is reused.")
