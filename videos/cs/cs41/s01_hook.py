from __future__ import annotations

from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs41.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, load, mono)


class Hook(WatchScene):
    def construct(self):
        self.history()
        self.same()
        self.title(PART)

    def history(self):
        """One locked file; one server everyone depends on; copies everywhere, on licence; and git's graph."""
        def sheet(h=1.5, color=GREY_A):
            return VGroup(Rectangle(width=0.75 * h, height=h, stroke_color=color, stroke_width=2.5, fill_color=BG_, fill_opacity=1),
                          *[Line(LEFT * 0.24 * h, RIGHT * w * h, stroke_color=color, stroke_width=3).shift(UP * y * h)
                            for w, y in ((0.24, 0.3), (0.1, 0.12), (0.24, -0.06), (0.0, -0.24))])

        BG_ = "#121722"
        lock = VGroup(Arc(radius=0.3, start_angle=0, angle=PI, stroke_width=9, color=NO).shift(UP * 0.28),
                      RoundedRectangle(corner_radius=0.08, width=0.9, height=0.68, stroke_width=0, fill_color=NO, fill_opacity=1))
        locked = VGroup(sheet(2.6), lock.move_to(DOWN * 0.1)).move_to(UP * 0.7)
        yl = label(r"SCCS 1972, RCS 1982", font_size=38, color=GREY_A).to_edge(UP, buff=0.35)
        spots = [np.array([4.4 * np.cos(x), 2.0 * np.sin(x) + 0.55, 0]) for x in np.linspace(0, TAU, 8, endpoint=False) + 0.39]
        desks = VGroup(*[D.laptop(1.15, screen=DATA).move_to(p) for p in spots])
        server = D.server_rack(1.9).move_to(UP * 0.55)
        spokes = VGroup(*[Line(server.get_center(), p, stroke_color=DATA, stroke_width=4) for p in spots])
        yc = label(r"CVS 1990, Subversion 2000", font_size=38, color=GREY_A).move_to(yl)
        web = VGroup(*[Line(spots[i], spots[j], stroke_color=HEAD, stroke_width=2.5, stroke_opacity=0.6)
                       for i in range(8) for j in range(i + 1, 8)])
        yb = label(r"2002", font_size=38, color=HEAD).move_to(yl)
        ya = label(r"April 2005", font_size=38, color=NO).move_to(yl)
        stamp = D.rating_stamp("WITHDRAWN", 3.0, NO).move_to(UP * 0.55)
        # git's commits: a line that forks and merges
        at = [(-5.4, 0), (-3.8, 0), (-2.2, 0), (-0.6, 0), (1.0, 0), (2.6, 0), (4.2, 0), (-2.2, 1.35), (-0.6, 1.35), (1.0, 1.35), (1.0, -1.2),
              (2.6, -1.2)]
        links = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (1, 7), (7, 8), (8, 9), (9, 5), (3, 10), (10, 11), (11, 6)]
        P_ = [np.array([x, y + 0.6, 0]) for x, y in at]
        edges = VGroup(*[Line(P_[i], P_[j], stroke_width=6, stroke_color=LAM if 7 <= max(i, j) <= 9 or i in (7, 8, 9) else
                              (DATA if 10 <= max(i, j) or i in (10, 11) else YES)) for i, j in links])
        dots = VGroup(*[Dot(p, radius=0.2, color=LAM if 7 <= k <= 9 else (DATA if k >= 10 else YES)) for k, p in enumerate(P_)])
        with self.voiceover(
            "Version control is older than most of computing's habits. <bookmark mark='a'/> In the seventies and "
            "eighties, SCCS and RCS tracked one file at a time, and you locked a file to change it. CVS, in 1990, "
            "tracked whole projects on a central server; Subversion, in 2000, made commits atomic. "
            "<bookmark mark='b'/> From 2002 the Linux kernel used BitKeeper, a proprietary distributed system, "
            "under a free licence. <bookmark mark='c'/> In April 2005 that licence was withdrawn. "
            "<bookmark mark='d'/> Linus Torvalds started writing a replacement. Within days it could manage its own "
            "source code, and within a few weeks the kernel's. He called it git."
        ) as vo, self.wide():
            self.play(FadeIn(yl), FadeIn(locked[0]))
            vo.wait_until("a")
            self.play(FadeIn(lock, shift=DOWN * 0.3), *self.phrase(label(r"one file at a time, locked", font_size=46, color=NO)))
            if vo.mark_time("b") - vo.elapsed() > 7.0:
                self.wait(vo.mark_time("b") - vo.elapsed() - 6.8)
            self.play(FadeOut(locked), FadeOut(yl), FadeIn(yc), FadeIn(server), LaggedStart(*[Create(s) for s in spokes], lag_ratio=0.08),
                      LaggedStart(*[FadeIn(d) for d in desks], lag_ratio=0.08),
                      *self.phrase(label(r"whole projects, one central server", font_size=46, color=DATA)), run_time=1.6)
            vo.wait_until("b")
            self.play(FadeOut(server), FadeOut(spokes), FadeOut(yc), FadeIn(yb), LaggedStart(*[Create(w) for w in web], lag_ratio=0.03),
                      *self.phrase(label(r"BitKeeper: a full copy for everyone", font_size=46, color=HEAD)), run_time=1.6)
            vo.wait_until("c")
            self.play(FadeOut(yb), FadeIn(ya), web.animate.set_stroke(opacity=0.12), desks.animate.set_opacity(0.35), GrowFromCenter(stamp),
                      *self.phrase(label(r"the free licence ends", font_size=46, color=NO)), run_time=0.8)
            vo.wait_until("d")
            self.play(FadeOut(VGroup(web, desks, stamp)), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.15, run_time=3.2),
                      LaggedStart(*[Create(e) for e in edges], lag_ratio=0.15, run_time=3.2),
                      *self.phrase(label(r"git", font_size=80, color=YES), at=DOWN * 2.75))
        self.wait(0.4)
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
