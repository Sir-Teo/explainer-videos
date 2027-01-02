from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs32.common import (BG, DATA, HEAD, NO, PART, YES, load, mono)


def ptable(title, color, entries, pos):
    rows = VGroup(*[VGroup(Rectangle(width=2.8, height=0.52, stroke_color=color, stroke_width=1.2, fill_color=BG,
                                     fill_opacity=1), mono(e, 19, WHITE)) for e in entries])
    for r in rows:
        r[1].move_to(r[0])
    rows.arrange(DOWN, buff=0).move_to(pos)
    return VGroup(label(title, font_size=19, color=color).next_to(rows, UP, buff=0.1), rows)


class Cow(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.cow()
        self.measured()
        self.mmap()

    def way_in(self):
        with self.voiceover(
            "Thirty pupils need the same worksheet. <bookmark mark='a'/> You could copy it thirty times. "
            "<bookmark mark='b'/> Or you could pin one sheet to the wall, and let everybody read that. <bookmark "
            "mark='c'/> If somebody wants to write on it, copy it for them then. Most of them never will."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('two_docs', 2.2), B.arrow(), B.people(30, h=0.5, cols=10), buff=0.7), r"thirty pupils, one worksheet"),
                B.Panel(picture("two_docs*9"), r"copy it for everyone?"),
                B.Panel(picture("p10 > chalkboard"), r"share one"),
                B.Panel(picture("quill > two_docs"), r"copy only when someone writes"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Copy-on-write, \ zero pages and mmap", r"How can fork copy nothing?", lit=(1987,), extra=((1987, r"Mach: \ copy-on-write"),), part=PART, said="Chapter nine. Copy-on-write, zero pages, and memory-mapped files.")

    def cow(self):
        self.ask(r"Fork a 256 MiB process with copy-on-write. \\ Copied at the fork:", [r"256 MiB",
                 r"only the page tables"], 1,
                 say="Fork a process using two hundred and fifty-six mebibytes, with copy-on-write. What is copied at the fork?",
                 reveal="Only the page tables. A page is copied when one side first writes it.")
        head = label(r"fork without copying", font_size=36).to_edge(UP, buff=0.3)
        par = ptable(r"parent's table", DATA, ["page 0 -> A  RO", "page 1 -> B  RO", "page 2 -> C  RO"], [-4.9, 1.0, 0])
        chi = ptable(r"child's table", HEAD, ["page 0 -> A  RO", "page 1 -> B  RO", "page 2 -> C  RO"], [4.9, 1.0, 0])
        frames = VGroup(*[VGroup(Square(1.0, stroke_color=YES, fill_color=BG, fill_opacity=1), label(t, font_size=30,
                                                                                                   color=YES))
                          for t in ("A", "B", "C")]).arrange(RIGHT, buff=0.5).move_to([0, 1.0, 0])
        for f in frames:
            f[1].move_to(f[0])
        links = VGroup()
        for t in (par, chi):
            for row, f in zip(t[1], frames):
                links.add(Line(row.get_center(), f.get_center(), color=GREY_D, stroke_width=1.2).set_z_index(-1))
        newb = VGroup(Square(1.0, stroke_color=HEAD, fill_color=BG, fill_opacity=1), label(r"B$'$", font_size=30,
                                                                                            color=HEAD)).move_to(
            [2.4, -0.9, 0])
        newb[1].move_to(newb[0])
        wl = label(r"the child writes page 1: \ a fault; \ the kernel copies B to B$'$, \ maps it writable",
                   font_size=22, color=HEAD).next_to(newb, DOWN, buff=0.25)
        nl = Line(chi[1][1].get_center(), newb.get_center(), color=HEAD, stroke_width=2).set_z_index(-1)
        lines = VGroup(
            label(r"fork copies the \textbf{tables}, \ marks every page read-only in both, \ and shares the frames",
                  font_size=21, color=WHITE),
            label(r"only pages someone writes are ever copied; \ a fork followed by exec copies almost nothing",
                  font_size=21, color=YES),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Fork promises the child a copy of all the parent's memory. Virtual memory lets it keep that promise "
            "without copying. <bookmark mark='a'/> Fork copies only the page tables, so both processes point at the "
            "same frames, and it marks every page read-only in both. <bookmark mark='b'/> Reading costs nothing. "
            "<bookmark mark='c'/> When either process writes a page, the write faults. The kernel sees a page that is "
            "shared, not truly read-only, copies it into a fresh frame, maps the copy writable for the writer, and "
            "lets the write go ahead. <bookmark mark='d'/> Only pages that are actually written are ever copied. A "
            "fork followed at once by exec, the shell's pattern, copies almost nothing. The Mach kernel made this "
            "standard in the late nineteen-eighties."
        ) as vo:
            self.play(FadeIn(head), FadeIn(par), FadeIn(frames))
            vo.wait_until("a")
            self.play(FadeIn(chi), Create(links), FadeIn(lines[0]), run_time=2.0)
            vo.wait_until("b")
            self.wait(0.2)
            vo.wait_until("c")
            self.play(FadeIn(newb), FadeIn(wl), FadeOut(links[4]), Create(nl), chi[1][1][1].animate.become(
                mono("page 1 -> B' RW", 19, HEAD).move_to(chi[1][1][0])))
            vo.wait_until("d")
            self.play(FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        with self.voiceover(
            "On this machine: <bookmark mark='a'/> a parent using two hundred and fifty-six mebibytes forks in under "
            "six milliseconds, because only the tables are copied. <bookmark mark='b'/> Then the child writes one byte "
            "in every page. Each first write takes three microseconds: a fault, and a copy of four kibibytes. <bookmark "
            "mark='c'/> A second write to the same page takes twenty-six nanoseconds, an ordinary store. <bookmark "
            "mark='d'/> Part 31's fork with a gibibyte took thirty-three milliseconds, all of it tables. <bookmark "
            "mark='e'/> And a child that writes all its memory still pays for the copy in the end, one fault at a time."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.laptop(3.0), B.pic("clock", 2.4), buff=0.9), r"measured on this machine", HEAD),
                B.Panel(B.row(B.named(B.say_("256", DATA, 130), r"MiB in use", GREY_A, 54), B.arrow(), B.named(pix.math("< 6", YES, 130), r"ms to fork", GREY_A, 54), buff=0.9), r"it copies the tables, not the memory", WHITE),
                B.Panel(B.row(B.named(B.say_("3", NO, 170), r"microseconds", GREY_A, 54), pix.cells(("",), color=GREY_B, side=1.4), B.arrow(), pix.cells(("",), color=NO, lit=(0,), hue=NO, side=1.4), buff=0.6), r"the first write: a fault, and a copy", NO),
                B.Panel(B.bars([(3000, "3{,}000 ns", r"first write", NO), (26, "26 ns", r"second write", YES)], 2.2, 2.0), r"after that, an ordinary store", YES),
                B.Panel(B.row(B.named(B.say_("1", DATA, 150), r"GiB in use", GREY_A, 54), B.arrow(), B.named(B.say_("33", NO, 150), r"ms to fork", GREY_A, 54), buff=0.9), r"the tables grow with the memory", GREY_A),
                B.Panel(B.row(pix.cells([""] * 10, color=NO, lit=range(10), hue=NO, side=0.85), B.pic("hourglass", 1.8), buff=0.7), r"write it all, and you pay for the copy after all", HEAD),
            ])
        self.clear_scene()

    def mmap(self):
        with self.voiceover(
            "The same machinery, mapping and faulting, serves three more purposes. <bookmark mark='a'/> Memory a "
            "process has asked for but never written reads as zeros from one shared frame of zeros, and the first "
            "write gives it a private page. <bookmark mark='b'/> m-map puts a file's pages into the address space, so "
            "reading the file is just a load; the pages come from the kernel's cache of the disk. <bookmark mark='c'/> "
            "Shared libraries, the libc of Part 11, are mapped read-only into every process from the same frames, so a "
            "hundred processes hold one copy. <bookmark mark='d'/> The price is that a load from a mapped file can, "
            "invisibly, wait for the disk."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[pix.box(t, HEAD, 80, w=1.6, h=1.6) for t in "123"], buff=0.7), r"the same machinery, three more uses", HEAD),
                B.Panel(B.row(pix.grid([[1] * 4] * 3, on=GREY_D, side=0.6), B.arrow(), pix.cells(("0",), color=YES, side=1.5, size=84), buff=0.8), r"memory never written: one shared page of zeros", YES),
                B.Panel(B.row(D.folder(2.4), B.arrow(), pix.cells([""] * 5, color=DATA, lit=(1, 2), side=1.0), buff=0.8), r"a file, read as if it were memory", DATA),
                B.Panel(B.row(*[pix.box("", HEAD, 30, w=0.9, h=1.4) for _ in range(5)], B.arrow(), B.named(D.book(1.5, HEAD), r"libc", HEAD, 54), buff=0.3), r"a hundred programs, one copy of the library", HEAD),
                B.Panel(B.row(pix.mono("x = *p", HEAD, 90), B.pic("hourglass", 1.9), B.pic("disc", 1.9), buff=0.8), r"the price: a load may wait for the disk", NO),
            ])
        self.clear_scene()
