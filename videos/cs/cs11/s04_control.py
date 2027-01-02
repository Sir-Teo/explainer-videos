from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs11.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, load)


class Control(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.branches()
        self.switch()

    def way_in(self):
        with self.voiceover(
            "There are children's books where you choose what happens. If you open the door, turn to page forty. "
            "If you run away, turn to page twelve. <bookmark mark='a'/> Look inside, and there are only numbered "
            "pages, and orders to go to one of them. <bookmark mark='b'/> Machine code is that kind of book. "
            "Every if and every loop becomes a page to turn to."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.row(B.door(), B.arrow(), B.say_(r'page 40', '#FFD166', 110), buff=0.7), r"open the door?"),
                B.Panel(B.row(B.say_(r'1', '#5AC8FA', 90), B.say_(r'2', '#5AC8FA', 90), B.say_(r'3', '#5AC8FA', 90), B.arrow(), B.say_(r'40', '#FFD166', 130), buff=0.7), r"only pages, and jumps"),
                B.Panel(B.row(pix.code('if (c == 0)', 'while (n)', size=46), B.arrow(), pix.code('branch', 'jump', size=46), buff=0.6), r"every if, every loop"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Control flow in machine code", r"What do if, while and switch become?", part=PART, said="Chapter three. Control flow in machine code.")

    def branches(self):
        head = label(r"Ifs and loops are branches", font_size=34).to_edge(UP, buff=0.3)
        src = code(["if (c >= 'A' && c <= 'Z')", "    c = c + 32;",
                    "while (node != 0) {", "    ...", "    node = node->next;", "}"], size=19, color=YES)
        asm = code(["        addi t0, a0, -65     # c - 'A'", "        sltiu t1, t0, 26     # 0 <= c-'A' < 26 ?",
                    "        beqz t1, lower       # no: skip", "        addi a0, a0, 32", "lower:  ...",
                    "scan:   beqz t0, new         # node == 0: leave", "        ...",
                    "        lw   t0, 0(t0)       # node = node->next", "        j    scan"], size=17)
        VGroup(src, asm).arrange(RIGHT, buff=0.9, aligned_edge=UP).next_to(head, DOWN, buff=0.5)
        pts = VGroup(
            label(r"an \texttt{if}: \ a conditional branch around the body", font_size=21, color=GREY_A),
            label(r"a loop: \ a test at the top, \ a jump back at the bottom", font_size=21, color=GREY_A),
            label(r"a range test in two instructions: \ subtract, \ then compare unsigned", font_size=21,
                  color=DATA),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover("Structured control flow disappears in machine code: everything becomes a branch. <bookmark mark='a'/> Here are two pieces of the Job, in C-like source on the left and Pebble on the right. <bookmark mark='b'/> An if becomes a conditional branch around its body. And notice the trick for the range test: subtract A, and then one unsigned comparison against 26 asks both questions at once, because anything below A wraps round to a huge unsigned number. Compilers do this routinely. <bookmark mark='c'/> A loop becomes a test at the top that leaves, and a jump back at the bottom.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(src), FadeIn(asm), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(pts[0]), FadeIn(pts[2]), *[Indicate(asm[k], color=DATA) for k in range(4)])
            vo.wait_until('c')
            self.play(FadeIn(pts[1]), *[Indicate(asm[k], color=CTRL) for k in (5, 7, 8)])
        self.wait(0.3)
        self.clear_scene()

    def switch(self):
        self.ask(r"A \texttt{switch} with eight dense cases. \\ The compiler emits...", [r"eight comparisons in a row",
                 r"one jump through a table"], 1,
                 say="A switch with eight consecutive cases. What does the compiler turn it into?",
                 reveal="One bounds check, and one jump through a table of addresses.")
        sw = load("switch")
        head = label(r"A switch becomes a table of jumps \ (gcc -O2, \ this machine)", font_size=32).to_edge(
            UP, buff=0.3)
        import re
        lines = []
        for l in sw["source"].splitlines()[1:]:
            parts = [p.strip() for p in re.split(r"(?=case \d)", l) if p.strip()]
            ind = re.match(r"\s*", l).group(0)
            lines += [ind + p for p in parts] if len(parts) > 1 else [l]
        src = code(lines, size=16, color=YES)
        keep = [l for l in sw["asm"] if not l.strip().startswith((".section", ".align"))][:24]
        asm = code([l.replace("\t", "  ") for l in keep], size=15)
        if asm.height > 6.2:
            asm.scale_to_fit_height(6.2)
        asm.to_edge(RIGHT, buff=0.6).next_to(head, DOWN, buff=0.3).to_edge(RIGHT, buff=0.6)
        src.to_edge(LEFT, buff=0.7).next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.7)
        notes = VGroup(
            label(r"1. \ is \texttt{c} between 0 and 7? \ if not, \ return", font_size=19, color=GREY_A),
            label(r"2. \ load entry \texttt{c} of the table \texttt{.L4}", font_size=19, color=DATA),
            flush("3. \\ in-range case: add base and offset, then one indirect jump", font_size=19,
                  color=CTRL),
            label(r"each case ends in \texttt{jmp}, \ not \texttt{call}: \ a tail call \ (chapter 5)", font_size=19,
                  color=FUNC),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(src, DOWN, buff=0.5).align_to(src, LEFT)
        with self.voiceover(
            "When a choice has many neat cases, the compiler builds a table of jumps. <bookmark mark='a'/> This "
            "is what gcc really wrote for eight cases on this machine. <bookmark mark='b'/> One comparison throws "
            "out anything that isn't from zero to seven. <bookmark mark='c'/> Then it looks up the case in a "
            "table. Each entry says how far away the code for that case is. Add that to the table's own address. "
            "<bookmark mark='d'/> Jump there. Eight cases or eighty, it's the same few instructions. <bookmark "
            "mark='e'/> One more thing. Each case ends by jumping to its function, and not calling it. The "
            "function can then return straight to whoever called us. That's a tail call, and we'll come back to "
            "it.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(src), FadeIn(asm), run_time=0.6)
            vo.wait_until('a')
            for mk, n in zip('bcde', notes):
                vo.wait_until(mk)
                self.play(FadeIn(n))
        self.wait(0.3)
        self.clear_scene()
