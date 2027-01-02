from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs34.common import (BITS, FILEC, HEAD, KERN, LAM, META, NO, PART, YES, grid_table, load, num)


def row_of(c, mode, **kw):
    for r in c["rows"]:
        if r["mode"] == mode and all(r.get(k) == v for k, v in kw.items()) and (kw or "barriers" not in r):
            return r
    raise KeyError(mode)


class Crash(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.invariants()
        self.checker()
        self.careful()
        self.fsck()

    def way_in(self):
        with self.voiceover(
            "At a small hotel, the clerk writes a new guest in the book, then marks the room as taken on a board. "
            "<bookmark mark='a'/> Tonight the phone rings in between. <bookmark mark='b'/> The board still says "
            "room twelve is free, and the next guest gets a key to it too. <bookmark mark='c'/> Somebody was "
            "interrupted, that's all. How should the hotel find such rooms in the morning?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('quill', 2.2), B.arrow(), D.book(2.4), B.arrow(), D.chalkboard(2.4), buff=0.6), r"first the book, then the board"),
                B.Panel(picture("phone"), r"interrupted in between"),
                B.Panel(picture("p1 + bed + p1"), r"two guests, room twelve"),
                B.Panel(picture("clipboard + magnifier"), r"how would you find them?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Crash consistency", r"What must be true after a crash at any moment?", lit=(1994,), extra=((1994, r"Ganger and Patt: \ soft updates"),), part=PART, said="Chapter seven. Crash consistency.")

    def invariants(self):
        with self.voiceover(
            "What does it mean for a file system to survive a crash? Its structures must agree with each other. The "
            "Unix tool fsck, the file system check, tests exactly these. <bookmark mark='a'/> Every block in use is "
            "marked used. <bookmark mark='b'/> Every block marked used belongs to some file; if not, it has leaked, "
            "which wastes space but harms nothing. <bookmark mark='c'/> No block belongs to two files. <bookmark "
            "mark='d'/> Every directory entry names a live inode. <bookmark mark='e'/> Link counts match the names. "
            "<bookmark mark='f'/> And sizes are covered by blocks. Our fsck checks all six, and can repair them. "
            "<bookmark mark='g'/> What no checker can see is a file that is perfectly consistent but full of the wrong "
            "bytes, as in the hook."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(D.magnifier(1.1), pix.mono("fsck", FILEC, 120), buff=0.7), r"does the structure still agree?", HEAD),
                B.Panel(B.row(pix.box(r"file", FILEC, 60), B.arrow(), pix.cells(("", "", ""), color=YES, side=1.1), pix.tick(1.1), buff=0.6), r"every block in use is marked used", NO),
                B.Panel(B.row(pix.cells(("", "", ""), color=HEAD, side=1.1), B.arrow(1.4).rotate(PI), pix.math("?", HEAD, 170), buff=0.6), r"every marked block has an owner", HEAD),
                B.Panel(B.row(pix.box(r"file A", FILEC, 60), B.arrow(), pix.cells(("",), color=NO, lit=(0,), hue=NO, side=1.3), B.arrow().rotate(PI), pix.box(r"file B", LAM, 60), buff=0.5), r"no block has two", NO),
                B.Panel(B.row(pix.mono("notes.txt", FILEC, 72), B.arrow(), pix.box(r"inode", META, 64), pix.tick(1.1), buff=0.6), r"every name leads somewhere", NO),
                B.Panel(B.row(pix.over(pix.mono("a", FILEC, 72), pix.mono("b", FILEC, 72), buff=0.4), B.arrow(), pix.box(r"links: 2", META, 64), buff=0.7), r"the count matches the names", KERN),
                B.Panel(B.row(pix.box(r"size", LAM, 64), pix.math(r"\le", LAM, 130), pix.cells([""] * 4, color=LAM, lit=range(4), side=1.0), buff=0.6), r"the blocks cover the size", LAM),
                B.Panel(B.row(pix.tick(1.2), pix.cells(("7", "\\#", "?", "3"), color=NO, side=1.2, size=62), buff=0.9), r"consistent, and full of the wrong bytes", NO),
            ])
        self.clear_scene()

    def checker(self):
        c = load("crash")
        head = label(r"Crash every write: \ the checker", font_size=36).to_edge(UP, buff=0.3)
        steps = VGroup(*[label(t, font_size=21, color=col) for t, col in (
            (r"1. \ record every block write and every flush of an operation", WHITE),
            (r"2. \ writes before the last flush are on the disk; \ of those after it, \ \textbf{any subset} may be "
             r"\ (the disk reorders)", HEAD),
            (r"3. \ for each such disk: \ mount it \ (replaying a journal, \ if there is one), \ run fsck, \ and read "
             r"the files", WHITE),
            (r"4. \ four operations: \ append to a file, \ create and write one, \ unlink, \ rename", GREY_A),
        )]).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(head, DOWN, buff=0.5)
        none = row_of(c, "none")
        ops = none["ops"]
        rows = [[nm, str(ops[nm]["writes"]), str(ops[nm]["states"]), str(ops[nm]["corrupt"]), str(ops[nm]["bad_data"])]
                for nm in ("append", "create", "unlink", "rename")]
        rows.append([r"all four", str(none["writes"]), str(none["states"]), str(none["corrupt"]),
                     str(none["bad_data"])])
        tab = grid_table([r"no ordering at all", r"writes", r"crash points", r"corrupt", r"wrong bytes"], rows,
                         widths=[3.2, 1.6, 2.2, 1.8, 2.2], row_h=0.42, font_size=19, mono_cols=())
        tab.next_to(steps, DOWN, buff=0.45)
        for r in range(1, 6):
            tab.cells[r][3].set_color(NO)
            tab.cells[r][4].set_color(NO)
        foot = label(r"\texttt{crash\_states} and \texttt{fsck} in \texttt{explainer/cs/store/fs.py}", font_size=17,
                     color=GREY_B).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            "To study this honestly we need every crash, not a few lucky ones. So the file system records every "
            "block write and every flush it makes. <bookmark mark='a'/> A flush is a barrier: writes before it are "
            "safely on the disk. Of the writes after the last flush, the disk may have done any subset, in any "
            "order. <bookmark mark='b'/> For every possible disk, the checker mounts it, runs fsck, and reads the "
            "files back. <bookmark mark='c'/> Four everyday operations: appending, creating, unlinking, renaming. "
            "<bookmark mark='d'/> Written with no care at all, as the hook did, they give 126 crash points. 34 leave "
            "the file system corrupt, and 22 more show the wrong bytes."
        ) as vo:
            self.play(FadeIn(head), FadeIn(steps[0]))
            room = (-5.75, 5.75, -2.9, 0.3)
            B.beside(self, vo, room, ["records every"], [("disc > clipboard", r"every write, written down")], until="a")
            self.play(FadeIn(steps[1]))
            B.beside(self, vo, room, [None, "Of the writes"], [
                ("barrier", r"a flush: all before it are safe"), ("shuffle", r"after it: any of them, in any order")], until="b")
            self.play(FadeIn(steps[2]))
            B.beside(self, vo, room, [None], [("disc*3 > magnifier", r"every disk there could be, examined")], until="c")
            self.play(FadeIn(steps[3]))
            B.beside(self, vo, room, [None], [("folder*4", r"four everyday operations")], until="d")
            self.play(FadeIn(tab), FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()

    def careful(self):
        self.ask(r"A crash can come between any two writes. \\ Which must reach the disk first?", [r"the pointer",
                 r"the block it points to"], 1,
                 say="A crash can come between any two writes. Which should reach the disk first: a pointer, or the block it points to?",
                 reveal="The block it points to. Then a crash can leak space, but never point at garbage.")
        c = load("crash")
        none, care = row_of(c, "none"), row_of(c, "careful")
        head = label(r"Order the writes: \ never point at something unwritten", font_size=34).to_edge(UP, buff=0.3)
        chain = VGroup(*[flow for flow in (
            VGroup(label(r"data", font_size=20, color=FILEC)), VGroup(label(r"bitmap", font_size=20, color=BITS)),
            VGroup(label(r"indirect", font_size=20, color=KERN)), VGroup(label(r"inode", font_size=20, color=META)),
            VGroup(label(r"directory", font_size=20, color=YES)))])
        boxes = VGroup()
        for t in chain:
            r = RoundedRectangle(width=1.9, height=0.6, corner_radius=0.08, stroke_color=t[0].get_color(),
                                 stroke_width=1.8)
            boxes.add(VGroup(r, t.move_to(r)))
        boxes.arrange(RIGHT, buff=0.55).next_to(head, DOWN, buff=0.6)
        bars = VGroup(*[DashedLine(UP * 0.4, DOWN * 0.4, color=GREY_B).move_to(
            (boxes[i].get_right() + boxes[i + 1].get_left()) / 2) for i in range(4)])
        al = label(r"allocating: \ left to right, \ a flush between groups", font_size=19, color=GREY_A).next_to(
            boxes, DOWN, buff=0.15)
        fl = label(r"freeing: \ right to left \ (clear the pointer before freeing the block)", font_size=19,
                   color=GREY_A).next_to(al, DOWN, buff=0.08)
        rows = [[r"no ordering", str(none["flushes"]), str(none["states"]), str(none["corrupt"]),
                 str(none["bad_data"]), str(none["leak_only"])],
                [r"careful ordering", str(care["flushes"]), str(care["states"]), str(care["corrupt"]),
                 str(care["bad_data"]), str(care["leak_only"])]]
        tab = grid_table([r"", r"flushes", r"crash points", r"corrupt", r"wrong bytes", r"only a leak"], rows,
                         widths=[2.8, 1.5, 2.0, 1.5, 1.9, 1.9], row_h=0.45, font_size=20, mono_cols=())
        tab.next_to(fl, DOWN, buff=0.5)
        tab.cells[1][3].set_color(NO)
        tab.cells[1][4].set_color(NO)
        tab.cells[2][3].set_color(YES)
        tab.cells[2][4].set_color(YES)
        tab.cells[2][5].set_color(HEAD)
        lines = VGroup(
            label(r"a crash can now only lose space, \ never damage: \ fsck can run later, \ in the background",
                  font_size=20, color=YES),
            label(rf"the price: \ {care['flushes']} waits for the disk instead of {none['flushes']}; \ \textbf{{soft "
                  rf"updates}} \ (Ganger and Patt, 1994) \ keep the order without waiting", font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.13).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "The first defence is order. Most of the damage comes from a pointer that reaches the disk before the "
            "thing it points to, like a guest in the book whose room was never marked. <bookmark mark='a'/> So "
            "when you allocate, write the data first, then the bitmap, then any indirect block, then the inode, "
            "then the directory entry, and flush between them. <bookmark mark='b'/> When you free, go the other "
            "way: clear the pointer first. <bookmark mark='c'/> The checker confirms it. With careful ordering, "
            "no crash corrupts anything, and no file shows the wrong bytes. At worst a block or an inode leaks, "
            "and fsck can reclaim it at leisure. <bookmark mark='d'/> The price is waiting: thirteen flushes "
            "instead of five. Ganger and Patt's soft updates keep the order without the waits, by tracking which "
            "buffered blocks depend on which. FreeBSD has used them for decades."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.25), FadeIn(bars), FadeIn(al))
            vo.wait_until("b")
            self.play(FadeIn(fl))
            vo.wait_until("c")
            self.play(FadeIn(tab), FadeIn(lines[0]))
            vo.wait_until("d")
            self.play(FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()

    def fsck(self):
        c = load("crash")
        head = label(r"The trouble with fsck", font_size=36).to_edge(UP, buff=0.3)
        sc = c["scan"]
        W = 6.0
        mx = max(s["fsck_reads"] for s in sc)
        bars = VGroup()
        for k, s in enumerate(sc):
            w = max(0.05, W * s["fsck_reads"] / mx)
            r = Rectangle(width=w, height=0.45, stroke_width=0, fill_color=NO, fill_opacity=0.85)
            bars.add(VGroup(label(rf"{num(s['blocks'])} blocks", font_size=19, color=GREY_A), r,
                            label(rf"{num(s['fsck_reads'])} blocks read", font_size=19, color=WHITE)))
        jr = sc[0]["journal_blocks"]
        tx = sum(1 for s in load("journal")["steps"] if s["kind"] in ("descriptor", "copy", "commit"))
        r = Rectangle(width=max(0.05, W * tx / mx), height=0.45, stroke_width=0, fill_color=YES, fill_opacity=0.85)
        bars.add(VGroup(label(r"replaying a journal", font_size=19, color=YES), r,
                        label(rf"{tx} blocks for one append; \ never more than {jr + 2}, \ whatever the disk",
                              font_size=19, color=WHITE)))
        for k, b in enumerate(bars):
            b[0].move_to([-4.4, 1.6 - 0.75 * k, 0], aligned_edge=RIGHT).shift(RIGHT * 1.0)
            b[1].next_to(b[0], RIGHT, buff=0.25)
            b[2].next_to(b[1], RIGHT, buff=0.2)
        lines = VGroup(
            label(r"fsck reads every inode and every directory: \ its cost grows with the disk, \ not with the damage",
                  font_size=21, color=NO),
            label(r"on a multi-terabyte disk, \ hours of downtime after every crash", font_size=21, color=NO),
            label(r"and it repairs consistency, \ not correctness: \ it cannot know which bytes a file should hold",
                  font_size=21, color=HEAD),
            label(r"next: \ write down what you are about to do, \ \textit{before} doing it", font_size=21,
                  color=YES),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Fsck itself has two problems. <bookmark mark='a'/> It must read every inode and every directory, whatever "
            "went wrong, so its cost grows with the disk: four times the disk, about four times the reads. <bookmark "
            "mark='b'/> On a disk of many terabytes that meant hours with the machine down, after every power cut. "
            "<bookmark mark='c'/> And it restores consistency, not correctness: it can make the structures agree, but "
            "it has no idea what any file should contain. <bookmark mark='d'/> What if, instead, the file system wrote "
            "down what it was about to do before doing it? Then recovery would only have to read that note."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in bars[:3]], lag_ratio=0.3), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(bars[3]), FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()
