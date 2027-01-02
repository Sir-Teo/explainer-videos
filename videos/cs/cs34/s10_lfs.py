from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs34.common import (FILEC, HEAD, JRN, KERN, LAM, META, NO, PART, YES, blk, curve, load)


class Lfs(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.idea()
        self.cost()

    def way_in(self):
        with self.voiceover(
            "A ship's logbook is never rubbed out. <bookmark mark='a'/> The captain doesn't correct Monday's "
            "position. She writes the new one on the next line. <bookmark mark='b'/> It's quick, because the pen "
            "is always in the right place. <bookmark mark='c'/> But most of the book is out of date. Could a disk "
            "be run like that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.book(2.6), B.pic('quill', 2.4), buff=0.9), r"a ship's logbook"),
                B.Panel(picture("compass > quill"), r"a new line every time"),
                B.Panel(B.row(pix.cells(['1','2','3','4',''], lit=(4,), side=1.15, size=60)), r"the pen never goes back"),
                B.Panel(picture("magnifier > clock"), r"only the last line is true"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"The log-structured file system", r"What if the disk were only ever written in order?", lit=(1992,), extra=((1992, r"Rosenblum and Ousterhout: \ Sprite LFS"),), part=PART, said="Chapter nine. The log-structured file system.")

    def idea(self):
        self.ask(r"1992: most reads are served by the cache. \\ So what does the disk mostly do?", [r"reads",
                 r"writes"], 1,
                 say="By 1992, most reads were served from the memory cache. So what was the disk mostly doing?",
                 reveal="Writing. So write everything as one long sequential log.")
        head = label(r"Make every write sequential", font_size=36).to_edge(UP, buff=0.3)
        seq = [("D", FILEC), ("D", FILEC), ("I", META), ("D", FILEC), ("I", META), ("map", JRN), ("D", FILEC),
               ("D", FILEC), ("I", META), ("map", JRN)]
        log = VGroup(*[blk(t, c, w=0.75, h=0.75, font=17, fill=0.3) for t, c in seq]).arrange(RIGHT, buff=0.05)
        log.next_to(head, DOWN, buff=1.0)
        segs = VGroup(Brace(log[:6], UP, color=GREY_B), Brace(log[6:], UP, color=GREY_B))
        segl = VGroup(label(r"segment 1", font_size=17, color=GREY_B).next_to(segs[0], UP, buff=0.05),
                      label(r"segment 2", font_size=17, color=GREY_B).next_to(segs[1], UP, buff=0.05))
        cp = blk(r"checkpoint", KERN, w=1.8, h=0.6, font=16, fill=0.25).next_to(log, DOWN, buff=1.0).to_edge(LEFT,
                                                                                                         buff=1.0)
        cpa = CurvedArrow(cp.get_right(), log[9].get_bottom() + DOWN * 0.05, angle=0.5, color=KERN, stroke_width=2)
        dead = VGroup(*[Cross(log[i], stroke_color=NO, stroke_width=3, scale_factor=0.6) for i in (0, 2, 5)])
        lines = VGroup(
            label(r"memory is large, \ so most reads hit the cache: \ the disk's work is mostly \textbf{writes}",
                  font_size=20, color=WHITE),
            label(r"buffer every change, \ data \textbf{and} inodes, \ and write them out as one long segment",
                  font_size=20, color=YES),
            label(r"inodes now move: \ an \textbf{inode map} \ (itself in the log) \ says where each is; \ a "
                  r"checkpoint says where the map is", font_size=20, color=JRN),
            label(r"an overwritten block leaves a dead copy behind: \ something must reclaim the space", font_size=20,
                  color=NO),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "In 1992 Rosenblum and Ousterhout asked whether a whole file system could be a logbook. <bookmark "
            "mark='a'/> Memories had grown so large that most reads were served from there, so a disk mostly "
            "wrote. And small writes, scattered all over, are the slowest thing it can do. <bookmark mark='b'/> "
            "So save up every change, file data and inodes alike, and write them out together as one long "
            "segment, at the disk's full speed. Never write anything in place. <bookmark mark='c'/> But now an "
            "inode moves every time it changes. So a map of where each inode is goes into the log too, and a "
            "fixed place on the disk, the checkpoint, says where the newest map is. After a crash, start there "
            "and read forward. <bookmark mark='d'/> The catch: every overwrite leaves a dead copy behind, and the "
            "disk fills with holes."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in log], lag_ratio=0.12), FadeIn(segs),
                      FadeIn(segl), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(cp), Create(cpa), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(Create(dead), FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def cost(self):
        d = load("lfs")
        head = label(r"The cleaner, \ and its cost", font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0.2, 0.9, 0.1], y_range=[1, 14, 2], x_length=6.6, y_length=4.2,
                  axis_config={"color": GREY_D, "include_numbers": False}).move_to([-2.0, -0.5, 0])
        xt = VGroup(*[label(rf"{x:.1f}", font_size=16, color=GREY_B).next_to(ax.c2p(x, 1), DOWN, buff=0.1)
                      for x in (0.3, 0.5, 0.7, 0.9)])
        yt = VGroup(*[label(str(y), font_size=16, color=GREY_B).next_to(ax.c2p(0.2, y), LEFT, buff=0.1)
                      for y in (1, 3, 5, 7, 9, 11, 13)])
        xl = label(r"disk utilization", font_size=17, color=GREY_A).next_to(xt, DOWN, buff=0.08)
        yl = label(r"write cost: \ disk traffic per byte of new data", font_size=17, color=GREY_A).next_to(
            ax, UP, buff=0.1).align_to(ax, LEFT)
        us = d["u"]
        f = VMobject(color=GREY_B, stroke_width=2.5).set_points_smoothly(
            [ax.c2p(u, 2 / (1 - u)) for u in [0.2 + 0.01 * i for i in range(67)]])
        cols = {"greedy, uniform": HEAD, "greedy, hot and cold": NO, "cost-benefit, hot and cold": YES}
        cs = VGroup(*[curve(ax, us, d["curves"][k], c, width=2.5) for k, c in cols.items()])
        keys = VGroup(
            flush(r"$2/(1-u)$: \ cleaning segments \\ as full as the disk", font_size=18, color=GREY_B),
            *[label(k, font_size=18, color=c) for k, c in cols.items()],
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([4.6, 1.0, 0])
        exp = VGroup(
            label(r"to free a segment at utilization $u$: \\ read it (1), \ write back its live $u$, \\ to gain "
                  r"$1 - u$ of space", font_size=18, color=WHITE),
        ).next_to(keys, DOWN, buff=0.5).align_to(keys, LEFT)
        foot = label(r"simulated: \ 200 segments of 64 blocks; \ one-block files overwritten 20 times over; \ "
                     r"hot and cold: \ 90\% of writes to 10\% of the files", font_size=16, color=GREY_B).to_edge(
            DOWN, buff=0.2)
        with self.voiceover(
            
            "So somebody has to clean up. The cleaner reads some segments, packs the live blocks together, writes "
            "them out, and the old segments are free again. <bookmark mark='a'/> What does that cost? Say a "
            "segment is eighty percent live. The cleaner reads all of it and writes back eighty percent, and "
            "gains only twenty percent for new data. In general, with a live fraction u, each byte of new data "
            "costs two over one minus u bytes of disk traffic. As the disk fills, that explodes. <bookmark "
            "mark='b'/> Our simulation, after Rosenblum's, does better than that line, because the cleaner can "
            "pick the emptiest segments. <bookmark mark='c'/> Now send ninety percent of the writes to a tenth of "
            "the files. The greedy cleaner gains only a little. <bookmark mark='d'/> Rosenblum's cost-benefit "
            "policy does much better, and the next picture shows why."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(foot))
            vo.wait_until("a")
            self.play(Create(f), FadeIn(keys[0]), FadeIn(exp))
            vo.wait_until("b")
            self.play(Create(cs[0]), FadeIn(keys[1]))
            vo.wait_until("c")
            self.play(Create(cs[1]), FadeIn(keys[2]))
            vo.wait_until("d")
            self.play(Create(cs[2]), FadeIn(keys[3]))
        self.wait(0.3)
        self.clear_scene()
