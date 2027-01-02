from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, cells_row, load, mono)


class Monotone(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.window()
        self.substring()
        self.stacks()

    def way_in(self):
        with self.voiceover(
            "A coach always sends out the strongest player on the bench, and players leave as they grow too old. "
            "<bookmark mark='a'/> Today a newcomer arrives who's younger and stronger than two of the others. "
            "<bookmark mark='b'/> Those two can hand in their shirts. Whenever they might have been picked, the "
            "newcomer will be there, and will be better. <bookmark mark='c'/> The coach can forget about them for "
            "good."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("jersey + jersey + jersey"), r"the strongest one plays"),
                B.Panel(picture("star > jersey"), r"younger, and stronger"),
                B.Panel(picture("!jersey"), r"never picked again"),
                B.Panel(picture("wheelie_bin"), r"safe to forget"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Two pointers and monotonic stacks", r"How can a nested loop run in linear time?", lit=(1977,), extra=((1977, r"Knuth--Morris--Pratt's amortization"),), part=PART, said="Chapter five. Two pointers, and monotonic stacks.")

    def window(self):
        self.ask(r"The maximum of every window of $k$, \\ across $n$ elements. With a deque, the total work?",
                 [r"$n \cdot k$", r"$n \log k$", r"$n$"], 2,
                 say="The maximum of every window of width k, across n numbers, with a monotonic deque. How much work in total?",
                 reveal="Linear: each element enters and leaves the deque once.")
        d = load("monotone")
        a, k, tr, mx = d["a"], d["k"], d["trace"], d["max"]
        head = label(r"The maximum of every window", font_size=34).to_edge(UP, buff=0.3)
        row = cells_row(a, w=0.66, h=0.58, font=22).move_to(UP * 1.6)
        win = SurroundingRectangle(VGroup(*row.boxes[0:k]), color=HEAD, buff=0.05, stroke_width=3)
        dql = label('deque values \\ (newer equal values survive)', font_size=20, color=LAM).move_to(LEFT * 4.6 + DOWN * 0.1)

        def dq_mob(ix):
            g = VGroup(*[VGroup(Rectangle(width=0.66, height=0.58, stroke_color=LAM, stroke_width=2).set_fill(LAM, 0.2),
                                mono(str(a[i]), 22, WHITE)) for i in ix])
            for b in g:
                b[1].move_to(b[0])
            g.arrange(RIGHT, buff=0.08).next_to(dql, RIGHT, buff=0.4)
            return g
        dq = dq_mob(tr[0])
        outl = label(r"maxima", font_size=20, color=YES).move_to(LEFT * 4.6 + DOWN * 1.3)
        outs = VGroup(*[mono(str(v), 22, YES) for v in mx]).arrange(RIGHT, buff=0.3).next_to(outl, RIGHT, buff=0.4)
        notes = VGroup(
            label('arriving: pop smaller or equal values; the newer equal expires later',
                  font_size=21, color=LAM),
            label(r"leaving: \ drop the front once it falls out of the window; \ the front is always the maximum",
                  font_size=21, color=HEAD),
            label(rf"each index enters once and leaves at most once: \ {d['pops']} pops for {len(a)} elements; \ "
                  r"$O(n)$, \ not $O(nk)$", font_size=21, color=YES),
            label(r"\textbf{two pointers}: \ both ends of the window only move forward, \ so the total work is linear",
                  font_size=21, color=WHITE),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "A window four wide slides along a row of numbers, and at each stop we want the largest inside. "
            "Looking at all four every time is n times k work. <bookmark mark='a'/> Instead, keep a short list of "
            "candidates. When a new number arrives, cross off every smaller or equal one at the back of the list. "
            "The newcomer beats them, and will stay longer. <bookmark mark='b'/> When the window moves past the "
            "front candidate, drop it. Whoever is at the front now is the largest. <bookmark mark='c'/> Each "
            "number joins the list once and leaves at most once, so the whole job is linear. <bookmark mark='d'/> "
            "One step may cross off several numbers, but they can't be crossed off twice. That's the same "
            "argument we'd use for any window whose two ends only move forward."
        ) as vo:
            self.play(FadeIn(head), FadeIn(row), FadeIn(dql), FadeIn(outl))
            self.play(Create(win), FadeIn(dq))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            for i in range(1, len(a)):
                lo = max(0, i - k + 1)
                new_win = SurroundingRectangle(VGroup(*row.boxes[lo:i + 1]), color=HEAD, buff=0.05, stroke_width=3)
                new_dq = dq_mob(tr[i])
                anims = [Transform(win, new_win), Transform(dq, new_dq)]
                if i >= k - 1:
                    anims.append(FadeIn(outs[i - k + 1]))
                self.play(*anims, run_time=0.55)
                if i == 6:
                    vo.wait_until("b")
                    self.play(FadeIn(notes[1]), run_time=0.6)
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def substring(self):
        text = "abcabcbbdaef"
        head = label(r"Two pointers: \ the longest stretch without a repeat", font_size=32).to_edge(UP, buff=0.35)
        cw = 0.66
        cells = VGroup(*[VGroup(Rectangle(width=cw, height=0.58, stroke_color=GREY_B, stroke_width=1.2),
                                mono(ch, 24, WHITE)) for ch in text])
        for c in cells:
            c[1].move_to(c[0])
        cells.arrange(RIGHT, buff=0).next_to(head, DOWN, buff=0.7)
        steps, last, lo, best = [], {}, 0, (0, 0)
        for hi, ch in enumerate(text):
            if ch in last and last[ch] >= lo:
                lo = last[ch] + 1
            last[ch] = hi
            if hi - lo + 1 > best[1] - best[0]:
                best = (lo, hi + 1)
            steps.append((lo, hi))
        win = SurroundingRectangle(cells[0], color=HEAD, buff=0.04, stroke_width=3)
        notes = VGroup(
            label(r"the right end advances one letter at a time; \ a repeat moves the left end just past its last "
                  r"occurrence", font_size=21, color=HEAD),
            label(r"a table of last positions makes each move $O(1)$; \ the left end never moves back", font_size=21,
                  color=WHITE),
            label(rf"best here: \ ``{text[best[0]:best[1]]}'', \ {best[1] - best[0]} letters; \ $2n$ pointer moves at "
                  r"most, \ against $O(n^2)$ windows", font_size=21, color=YES),
            label('budget-sum windows require nonnegative values; \\\\ other window problems need their own monotonicity invariant', font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.22).next_to(cells, DOWN, buff=0.8)
        with self.voiceover(
            
            "The window can also stretch and shrink. <bookmark mark='a'/> What's the longest stretch of these "
            "letters with no repeat? Move the right end forward. If the new letter is already inside, move the "
            "left end to just after its last appearance. <bookmark mark='b'/> A small table remembers where each "
            "letter was last seen. <bookmark mark='c'/> Neither end ever moves back, so the work is linear. "
            "<bookmark mark='d'/> But take care. For a shopping budget, this works only if nothing has a negative "
            "price. Otherwise a longer window could cost less, and the rule breaks."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cells), Create(win))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            for lo, hi in steps:
                self.play(Transform(win, SurroundingRectangle(VGroup(*cells[lo:hi + 1]), color=HEAD, buff=0.04,
                                                              stroke_width=3)), run_time=0.45)
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            best_box = SurroundingRectangle(VGroup(*cells[best[0]:best[1]]), color=YES, buff=0.1, stroke_width=3)
            self.play(Create(best_box), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def stacks(self):
        d = load("monotone")
        h = d["h"]
        area, lo, hi, hh = d["rect"]
        head = label(r"Monotonic stacks: \ the largest rectangle under a histogram", font_size=30).to_edge(UP, buff=0.3)
        bw, sc = 0.5, 0.46
        x0, y0 = -6.6, -1.6
        bars = VGroup(*[Rectangle(width=bw, height=v * sc, stroke_color=GREY_B, stroke_width=1.2).set_fill(DATA, 0.55)
                        .move_to([x0 + i * bw + bw / 2, y0 + v * sc / 2, 0]) for i, v in enumerate(h)])
        vals = VGroup(*[mono(str(v), 16, GREY_A).next_to(b, DOWN, buff=0.08) for v, b in zip(h, bars)])
        best = Rectangle(width=(hi - lo + 1) * bw, height=hh * sc, stroke_color=YES, stroke_width=3).set_fill(YES, 0.3)
        best.move_to([x0 + (lo + hi + 1) * bw / 2, y0 + hh * sc / 2, 0])
        side = VGroup(
            flush(r"\textbf{next greater element}: \ keep a stack of positions still waiting; \\ each new value "
                  r"answers every smaller one on top", font_size=21, color=LAM),
            flush(r"the stack's values are monotone, \ hence the name; \\ each position is pushed and popped once",
                  font_size=21, color=WHITE),
            flush('histogram: pop equal heights too; \\\\ equal-height pops are not strictly-lower right boundaries', font_size=21, color=HEAD),
            flush(rf"best here: \ height {hh}, \ bars {lo}--{hi}, \ area {area} \\ (brute force agrees: "
                  rf"{d['rect_brute']})", font_size=21, color=YES),
            flush(r"the same idea: \ stock spans, \ trapping rain water, \\ the skyline problem, \ maximal "
                  r"rectangles of 1s", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.2)
        if side.width > 6.2:
            side.width = 6.2
            side.to_edge(RIGHT, buff=0.35).shift(DOWN * 0.2)
        with self.voiceover(
            
            "The same idea works with a stack. <bookmark mark='a'/> For each number, we want the next one that's "
            "larger. Keep the numbers that are still waiting for an answer. When a larger one arrives, it answers "
            "every smaller one on top, and they leave. <bookmark mark='b'/> Each number is pushed once and popped "
            "at most once, so this is linear too. <bookmark mark='c'/> Now a harder question: the largest "
            "rectangle that fits under these bars. A bar waits on the stack until a bar of the same height or "
            "lower arrives, and then we know how far it could stretch. If the two are equally high, the later bar "
            "carries on for both. <bookmark mark='d'/> Here the best rectangle has an area of sixteen, and trying "
            "every rectangle agrees. <bookmark mark='e'/> What you keep is always a short, ordered list of those "
            "who still matter. Only the rule for ties changes from one puzzle to the next."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.06),
                      FadeIn(vals))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(best), FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does a difference array make cheap?", r"Adding to a whole range at once"),
             (r"Fenwick or segment tree for range minimum?", r"Segment tree")],
            narration="Checkpoint. What does a difference array make cheap? And which tree handles range minimums?",
            answers_narration="Adding a value to a whole range in constant time. And the segment tree.")
