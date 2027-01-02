from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs46.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES


def box(name, color, w=2.3, h=0.7, size=19):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, stroke_width=2, fill_color=BG,
                         fill_opacity=1)
    return VGroup(r, label(name, font_size=size, color=color).move_to(r))


class Hook(WatchScene):
    def construct(self):
        self.watching()
        self.everywhere()
        self.pipes()
        self.title(PART)

    def watching(self):
        with self.voiceover(
            "How many people are watching this video right now? <bookmark mark='a'/> By the time you have counted "
            "them, the answer is wrong. Someone new has come. Someone has gone to bed. <bookmark mark='b'/> And a "
            "phone that went into a tunnel ten minutes ago has just come out, and is only now reporting what its "
            "owner saw. <bookmark mark='c'/> You can't wait for the last message, because there isn't one. "
            "<bookmark mark='d'/> So how do you count something that never stops arriving, and arrives late, in "
            "the wrong order, and sometimes twice?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("browser > eye > ?"), r"how many are watching now?"),
                B.Panel(picture("crowd_dots"), r"the answer changes as you count"),
                B.Panel(picture("phone > hourglass > envelope"), r"some news arrives late"),
                B.Panel(picture("stream"), r"there is no last message"),
                B.Panel(picture("shuffle > ?"), r"late, out of order, and twice"),
            ])
        self.clear_scene()

    def everywhere(self):
        head = label(r"The same structure, \ again and again", font_size=36).to_edge(UP, buff=0.3)
        cells = VGroup(*[Square(0.55, stroke_color=GREY_B, stroke_width=1.5) for _ in range(12)]).arrange(RIGHT, buff=0)
        cells.move_to(UP * 1.4)
        nums = VGroup(*[label(f"{i}", font_size=16, color=GREY_B).next_to(c, UP, buff=0.08) for i, c in
                        enumerate(cells)])
        arrow = Arrow(cells[-1].get_right() + RIGHT * 0.1, cells[-1].get_right() + RIGHT * 1.0, buff=0, color=HEAD)
        al = label(r"append", font_size=18, color=HEAD).next_to(arrow, UP, buff=0.05)
        uses = VGroup(*[label(t, font_size=21, color=c) for t, c in (
            (r"Part 35: \ a database's write-ahead log", DATA),
            (r"Part 38: \ Raft's replicated log", YES),
            (r"Part 41: \ git's history, \ append-only and content-addressed", LAM),
            (r"Part 43: \ the transactional outbox", KERN))]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        uses.next_to(cells, DOWN, buff=0.7)
        quote = wrapped_label(r"Jay Kreps, \ ``The Log: \ what every software engineer should know about real-time "
                              r"data's unifying abstraction'' \ (LinkedIn, \ 2013)", 12.0, font_size=19,
                              color=GREY_B).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "It starts with the simplest data structure that remembers time. It is called a log: records written "
            "down one after another, each with its number, and never changed. <bookmark mark='a'/> You have used "
            "hundreds of them today without knowing. A database writes every change to a log before it touches "
            "the data. A group of servers agrees on a log, and every one of them follows it in order. Git's "
            "history is a log of snapshots. <bookmark mark='b'/> In 2013 Jay Kreps, who had built LinkedIn's data "
            "infrastructure, argued that the log is the right way to move data between all of a company's "
            "systems."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.08), FadeIn(nums))
            self.play(GrowArrow(arrow), FadeIn(al))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(u, shift=RIGHT * 0.15) for u in uses], lag_ratio=0.5), run_time=4)
            vo.wait_until("b")
            self.play(FadeIn(quote))
        self.wait(0.4)
        self.clear_scene()

    def pipes(self):
        head = label(r"Pipes, \ or a log", font_size=36).to_edge(UP, buff=0.3)
        srcs = [r"orders DB", r"users DB", r"clicks", r"payments"]
        dsts = [r"search", r"cache", r"warehouse", r"fraud model"]
        left = VGroup(*[box(t, DATA) for t in srcs]).arrange(DOWN, buff=0.35).move_to([-5.2, -0.3, 0])
        right = VGroup(*[box(t, YES) for t in dsts]).arrange(DOWN, buff=0.35).move_to([-0.6, -0.3, 0])
        mesh = VGroup(*[Line(a.get_right(), b.get_left(), color=NO, stroke_width=1.5) for a in left for b in right])
        ml = label(r"$4 \times 4 = 16$ pipelines", font_size=20, color=NO).next_to(VGroup(left, right), UP, buff=0.3)
        left2 = left.copy().move_to([1.6, -0.3, 0]).scale(0.85)
        right2 = right.copy().move_to([6.0, -0.3, 0]).scale(0.85)
        hub = box(r"the log", HEAD, w=1.4, h=3.2, size=20).move_to([3.8, -0.3, 0])
        spokes = VGroup(*[Line(a.get_right(), hub.get_left(), color=HEAD, stroke_width=1.5) for a in left2],
                        *[Line(hub.get_right(), b.get_left(), color=HEAD, stroke_width=1.5) for b in right2])
        hl = label(r"$4 + 4 = 8$ connections", font_size=20, color=HEAD).next_to(VGroup(left2, right2), UP, buff=0.3)
        foot = wrapped_label(r"each consumer reads at its own pace, \ from its own offset, \ and can replay "
                             r"history; \ a new consumer starts from the beginning", 12.4, font_size=20,
                             color=WHITE).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Here is the argument. <bookmark mark='a'/> A company has sources of data, databases and streams of "
            "clicks, and systems that need them: a search index, a cache, a warehouse, a fraud model. Connect each "
            "source to each consumer directly and you build sixteen pipelines, each with its own format and its own "
            "failures. <bookmark mark='b'/> Put a log in the middle instead. Every source appends to it, and every "
            "consumer reads from it: eight connections. <bookmark mark='c'/> Each consumer keeps its own position, "
            "reads at its own pace, and can go back and replay history. A new consumer starts at the beginning and "
            "catches up."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(left), FadeIn(right))
            self.play(Create(mesh), FadeIn(ml), run_time=1.5)
            vo.wait_until("b")
            self.play(FadeIn(left2), FadeIn(right2), FadeIn(hub))
            self.play(Create(spokes), FadeIn(hl))
            vo.wait_until("c")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()

_ = (KERN, LAM, NO, YES)
