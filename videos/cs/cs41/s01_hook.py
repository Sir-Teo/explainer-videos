from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs41.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, load, mono)


class Hook(WatchScene):
    def construct(self):
        self.overnight()
        self.same()
        self.title(PART)

    def overnight(self):
        with self.voiceover(
            "In April 2005 the people who write Linux lost the tool that held their work together. <bookmark "
            "mark='a'/> Programmers all over the world were changing the same millions of lines, and a company "
            "had let them use its program for free to keep track of it all. Then it took that back. <bookmark "
            "mark='b'/> Linus Torvalds, who had started Linux, stopped working on it and began to write a "
            "replacement. <bookmark mark='c'/> Within days the new tool was looking after its own code. Within "
            "weeks it was looking after Linux. <bookmark mark='d'/> He called it git. Most of the software you "
            "use is kept in it now. How can something built so fast hold the whole world's work, and hardly ever "
            "lose any of it?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("penguin"), r"April 2005: Linux loses its tool"),
                B.Panel(picture("p10 > code_page"), r"one program, thousands of hands"),
                B.Panel(picture("p1 > laptop"), r"Torvalds starts to write his own"),
                B.Panel(picture("calendar > commits"), r"ready in days"),
                B.Panel(picture("world > commits"), r"how does it hold the world's code?"),
            ])
        self.clear_scene()

    def same(self):
        o = load("objects")
        head = label(r"Our git, \ and the real one", font_size=36).to_edge(UP, buff=0.3)
        names = [r"\texttt{README.md}", r"\texttt{src/job.py}", r"\texttt{src/util/io.py}", r"root tree", r"commit"]
        ours = [o["ours"]["blobs"]["README.md"], o["ours"]["blobs"]["src/job.py"], o["ours"]["blobs"]["src/util/io.py"],
                o["ours"]["tree"], o["ours"]["commit"]]
        real = [o["git"]["blobs"]["README.md"], o["git"]["blobs"]["src/job.py"], o["git"]["blobs"]["src/util/io.py"],
                o["git"]["tree"], o["git"]["commit"]]
        grid = VGroup()
        hdr = VGroup(label(r"object", font_size=20, color=GREY_B), label(r"our store", font_size=20, color=GREY_B),
                     label(r"git 2.43", font_size=20, color=GREY_B))
        grid.add(hdr)
        for n, a, b in zip(names, ours, real):
            grid.add(VGroup(label(n, font_size=20, color=WHITE), mono(a[:20] + "...", size=17,
                                                                     color=YES if a == b else NO),
                            mono(b[:20] + "...", size=17, color=GREY_A)))
        for row in grid:
            row[0].move_to([-5.0, 0, 0])
            row[1].move_to([-0.6, 0, 0])
            row[2].move_to([4.0, 0, 0])
        for i, row in enumerate(grid):
            row.shift(UP * (1.9 - i * 0.6))
        foot = wrapped_label(r"every object is named by the SHA-1 of its content \ (Part 29): \ write the same files "
                             r"with the same author and date, \ and any git anywhere computes the same names", 12.4,
                             font_size=22, color=HEAD).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "Git is simpler inside than its commands suggest, simple enough to rebuild. <bookmark mark='a'/> We wrote "
            "a small object store, a few dozen lines, and asked it and the real git to record the same three files "
            "with the same author and time. <bookmark mark='b'/> Every name is identical: the three files, the "
            "directory tree, and the commit. Each object's name is the hash of its contents, Part 29's SHA-1, so "
            "any copy of git anywhere computes the same names for the same history. This part opens up the three "
            "machines every change passes through: version control, the build, and the package manager."
        ) as vo:
            self.play(FadeIn(head), FadeIn(hdr))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(r[0], r[2])) for r in grid[1:]], lag_ratio=0.2))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r[1]) for r in grid[1:]], lag_ratio=0.2), FadeIn(foot))
        self.wait(0.5)
        self.clear_scene()



_ = (DATA, KERN, LAM)
