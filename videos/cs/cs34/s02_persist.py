from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs34.common import (DATA, FILEC, HEAD, KERN, LAM, NO, PART, YES, blk, load, mono, num)


class Persist(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ladder()
        self.volatile()
        self.blocks()

    def way_in(self):
        with self.voiceover(
            "You leave for the shop with six things to buy, all in your head. <bookmark mark='a'/> A neighbour "
            "stops you for a chat, and two of the six are gone. <bookmark mark='b'/> So next time you write a "
            "list. Writing is slower than remembering. <bookmark mark='c'/> But the paper still knows tomorrow. A "
            "computer has to make the same trade."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("brain > loaf + cheese + banana"), r"six things, in your head"),
                B.Panel(picture("speech + speech"), r"one chat, two things gone"),
                B.Panel(picture("quill > clipboard"), r"slower, but on paper"),
                B.Panel(picture("calendar + clipboard"), r"still there tomorrow"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Persistence", r"Where does data go when the power does?", lit=(1956,), extra=((1956, r"IBM 350: \ the first disk"),), part=PART, said="Chapter one. Persistence.")

    def ladder(self):
        self.ask(r"If a memory read took one second, \\ a disk read would take...", [r"a minute",
                 r"a day and a half", r"a year"], 1,
                 say="Scale a memory read up to one second. How long would a read from a spinning disk take?",
                 reveal="About a day and a half.")
        d = load("disk")
        head = label(r"The bottom of the hierarchy \ (Part 9)", font_size=36).to_edge(UP, buff=0.3)
        rungs = [(r"a register", 0.3e-9, GREY_B), (r"the L1 cache", 1e-9, DATA), (r"main memory", 100e-9, HEAD),
                 (r"flash: \ a random 4 KiB read", d["ssd_read_us"] * 1e-6, YES),
                 (r"disk: \ a random 4 KiB read", d["random_4k_ms"] * 1e-3, NO)]
        x0, x1 = -4.6, 4.6
        lo, hi = -10, -1

        def X(t):
            return x0 + (x1 - x0) * (math.log10(t) - lo) / (hi - lo)
        axis = Line([x0, -0.2, 0], [x1, -0.2, 0], color=GREY_D, stroke_width=2)
        ticks = VGroup()
        for k, txt in ((-9, r"1 ns"), (-6, r"1 $\mu$s"), (-3, r"1 ms"), (-1, r"0.1 s")):
            ticks.add(VGroup(Line([X(10 ** k), -0.28, 0], [X(10 ** k), -0.12, 0], color=GREY_D),
                             label(txt, font_size=17, color=GREY_B).move_to([X(10 ** k), -0.55, 0])))
        dots = VGroup()
        for i, (nm, t, c) in enumerate(rungs):
            y = 0.35 + 0.55 * i
            dot = Dot([X(t), -0.2, 0], radius=0.09, color=c)
            stem = DashedLine([X(t), -0.2, 0], [X(t), y, 0], color=c, stroke_width=1.5)
            lab = label(nm, font_size=19, color=c).next_to([X(t), y, 0], RIGHT if i < 3 else LEFT, buff=0.1)
            dots.add(VGroup(dot, stem, lab))
        ratio = d["random_4k_ms"] * 1e-3 / 100e-9
        days = ratio / 86400
        lines = VGroup(
            label(rf"a disk read is ${num(ratio)}\times$ a memory read: \ if memory took a second, \ the disk would "
                  rf"take {days:.1f} days", font_size=21, color=NO),
            label(r"flash is a hundred times faster than the disk, \ and still a thousand times slower than memory",
                  font_size=21, color=YES),
            label(r"\textit{model} numbers: \ a 7200 rpm disk and an NVMe drive \ (chapters 2 and 3)", font_size=18,
                  color=GREY_B),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Part 9 drew the memory hierarchy, and stopped at main memory. Below it is storage. <bookmark mark='a'/> "
            "On a scale of time, a register answers in a third of a nanosecond, the first cache in about one, main "
            "memory in about a hundred. <bookmark mark='b'/> Then a gap. A flash drive reads a random page in about "
            "eighty microseconds. <bookmark mark='c'/> A spinning disk takes about thirteen milliseconds. If a memory "
            "read took one second, a disk read would take a day and a half. <bookmark mark='d'/> Flash closed most of "
            "that gap, but storage is still a thousand times slower than memory, and everything in this part is "
            "shaped by that."
        ) as vo:
            self.play(FadeIn(head), Create(axis), FadeIn(ticks))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(dots[i]) for i in range(3)], lag_ratio=0.4))
            vo.wait_until("b")
            self.play(FadeIn(dots[3]))
            vo.wait_until("c")
            self.play(FadeIn(dots[4]), FadeIn(lines[0]))
            vo.wait_until("d")
            self.play(FadeIn(lines[1]), FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()

    def volatile(self):
        with self.voiceover(
            "Why have storage at all? <bookmark mark='a'/> Because memory forgets. A bit of main memory is a little "
            "charge on a capacitor, and it leaks away; Part 5's DRAM is refreshed every sixty-four milliseconds, and "
            "when the power goes, its contents fade within minutes. <bookmark mark='b'/> Storage keeps a bit without power: "
            "as a magnetized patch on a spinning platter, or as charge trapped behind an insulator in flash. It "
            "lasts for years. The price is that storage is read and written in whole blocks, and slowly. <bookmark "
            "mark='c'/> IBM's first disk, in 1956, held five million characters on fifty platters two feet across. "
            "A modern drive holds four million times as much in the palm of a hand, by the same principle."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.chip(2.2, HEAD), pix.math(r"\neq", WHITE, 130), B.pic("disc", 2.2), buff=0.9), r"why have storage at all?", HEAD),
                B.Panel(B.row(pix.bits("1011", size=110), B.pic("power_cut", 2.0), pix.math(r"\text{?\,?\,?\,?}", GREY_C, 110), buff=0.7), r"memory leaks, and forgets", HEAD),
                B.Panel(B.row(B.named(B.pic("disc", 2.0), r"magnetism", GREY_A, 50), B.named(D.chip(1.9, YES), r"trapped charge", GREY_A, 50), B.named(pix.cells([""] * 4, color=YES, lit=range(4), side=0.8), r"in whole blocks", GREY_A, 50), buff=1.0), r"storage keeps for years, but slowly", YES),
                B.Panel(B.row(B.named(B.row(*[B.pic("disc", 1.3) for _ in range(3)], pix.math(r"\cdots", GREY_A, 70), buff=0.2), r"1956: 5 million characters", GREY_A, 48), B.arrow(), B.named(B.pic("disc", 1.3), r"4 million times as much", YES, 48), buff=0.7), r"from fifty platters to one hand", GREY_A),
            ])
        self.clear_scene()

    def blocks(self):
        head = label(r"What the operating system sees: \ an array of blocks", font_size=34).to_edge(UP, buff=0.3)
        row = VGroup(*[blk(str(i), FILEC if i not in (3, 4) else KERN, w=0.72, h=0.72, font=17, fill=0.12)
                       for i in range(12)]).arrange(RIGHT, buff=0.06)
        dots = label(r"\ldots", font_size=30, color=GREY_B).next_to(row, RIGHT, buff=0.2)
        row = VGroup(row, dots).move_to(UP * 1.4)
        api = VGroup(mono("read(n)  -> block n", 22, DATA), mono("write(n, data)", 22, HEAD)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12).next_to(row, DOWN, buff=0.5)
        facts = VGroup(
            label(r"a block: \ 512 bytes or 4 KiB on the device; \ our file system uses 1 KiB", font_size=21,
                  color=WHITE),
            label(r"\textbf{one} block write is atomic: \ all of it reaches the disk, \ or none", font_size=21,
                  color=YES),
            label(r"\textbf{two} block writes are not: \ a crash can land between them, \ and the disk may reorder "
                  r"them", font_size=21, color=NO),
            label(r"everything above \ (file systems, \ databases) \ is built from these two facts", font_size=21,
                  color=LAM),
        ).arrange(DOWN, buff=0.18).next_to(api, DOWN, buff=0.5)
        with self.voiceover(
            "Underneath all the variety, the operating system sees one simple thing: a numbered array of blocks. "
            "<bookmark mark='a'/> It can read block n, or write block n; nothing smaller. Devices use blocks of 512 "
            "bytes or 4 kilobytes; our file system will use one kilobyte. <bookmark mark='b'/> Two facts about this "
            "interface carry the whole part. A single block write is atomic: after a crash, the block holds either "
            "the old contents or the new ones. <bookmark mark='c'/> But two block writes are not. A crash can come "
            "between them, and the disk may even have done the second one first. <bookmark mark='d'/> File systems "
            "and databases are, in the end, ways of building big atomic changes out of small ones."
        ) as vo:
            self.play(FadeIn(head), FadeIn(row))
            vo.wait_until("a")
            self.play(FadeIn(api), FadeIn(facts[0]))
            vo.wait_until("b")
            self.play(FadeIn(facts[1]))
            vo.wait_until("c")
            self.play(FadeIn(facts[2]))
            vo.wait_until("d")
            self.play(FadeIn(facts[3]))
        self.wait(0.3)
        self.clear_scene()
