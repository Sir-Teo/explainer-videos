from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, cells_row, grid_table, load, mono, words)


class Searching(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.answer()
        self.pitfalls()
        self.gallop()

    def way_in(self):
        with self.voiceover(
            "You're moving house and need to hire a van. How big? <bookmark mark='a'/> Try one in your head. "
            "Would it all fit in a small van? No. <bookmark mark='b'/> In the largest? Yes, easily. <bookmark "
            "mark='c'/> And if one van is big enough, every bigger van is too. So try one in the middle, and "
            "throw away half the choices. You never needed a sorted list for that."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("house > carton*3 > ?"), r"how big a van?"),
                B.Panel(picture("!van"), r"too small"),
                B.Panel(picture("semi"), r"big enough"),
                B.Panel(B.row(D.van(1.5), D.van(2.3), D.semi(3.4), buff=0.7), r"try the one in the middle"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Searching for the answer", r"When can you binary-search something that isn't an array?", lit=(1946, 1976), extra=((1946, r"Mauchly's binary search"), (1976, r"Bentley--Yao")), part=PART, said="Chapter six. Searching for the answer.")

    def answer(self):
        d = load("search")
        w, days = d["w"], d["days"]
        head = label(r"Binary search on the answer", font_size=34).to_edge(UP, buff=0.3)
        pk = cells_row(w, w=0.6, h=0.55, font=20, labels=False).next_to(head, DOWN, buff=0.45)
        pkl = label(rf"packages, \ shipped in order, \ within {days} days", font_size=20, color=GREY_A).next_to(pk, DOWN,
                                                                                                         buff=0.15)
        pred = d["pred"]
        cw = 0.27
        strip = VGroup(*[Rectangle(width=cw, height=0.42, stroke_width=0.6, stroke_color=GREY_D)
                         .set_fill(YES if p["ok"] else NO, 0.65) for p in pred]).arrange(RIGHT, buff=0)
        strip.next_to(pkl, DOWN, buff=0.6)
        ends = VGroup(mono(str(pred[0]["cap"]), 16, GREY_A).next_to(strip, LEFT, buff=0.15),
                      mono(str(pred[-1]["cap"]), 16, GREY_A).next_to(strip, RIGHT, buff=0.15))
        sl = label(r"each capacity: \ red if it fails, \ green if it works", font_size=20, color=GREY_A).next_to(
            strip, UP, buff=0.3)
        probes = VGroup()
        for c, ok in d["trace"]:
            i = c - pred[0]["cap"]
            probes.add(Triangle(color=WHITE, fill_opacity=1).scale(0.09).rotate(PI).next_to(strip[i], UP, buff=0.03))
        notes = VGroup(
            label(r"the question ``can capacity $c$ do it?'' \ is \textbf{monotone}: \ false, \ \ldots, \ false, \ true, "
                  r"\ \ldots, \ true", font_size=21, color=WHITE),
            label(rf"binary-search the boundary: \ {d['calls']} checks, \ each a greedy $O(n)$ pass: \ capacity "
                  rf"{d['cap']}", font_size=21, color=YES),
            label(r"the pattern: \ minimize the largest load, \ maximize the smallest gap, \ the earliest day that "
                  r"works", font_size=21, color=LAM),
            label(r"Knuth: \ binary search was published in 1946; \ the first version correct for every $n$, \ in 1960",
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "So binary search doesn't need a sorted list. It needs a question whose answers go no, no, no, and "
            "then yes for ever. <bookmark mark='a'/> These packages must be shipped, in order, within four days. "
            "How big a truck? <bookmark mark='b'/> To test one size, load each day until the next package won't "
            "fit. Too small, and it takes more than four days. Once a size works, every larger one works. "
            "<bookmark mark='c'/> So search between the heaviest single package and everything at once. The "
            "smallest truck that works holds eighteen. <bookmark mark='d'/> The same pattern finds the smallest "
            "largest load, or the earliest day that works. <bookmark mark='e'/> It sounds easy. Yet the first "
            "binary search was published in 1946, and the first one that was right for every length in 1960."
        ) as vo:
            self.play(FadeIn(head), FadeIn(pk))
            vo.wait_until("a")
            self.play(FadeIn(pkl))
            vo.wait_until("b")
            self.play(FadeIn(strip), FadeIn(ends), FadeIn(sl), FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.1) for p in probes], lag_ratio=0.5), FadeIn(notes[1]),
                      run_time=2.5)
            vo.wait_until("d")
            self.play(FadeIn(notes[2]))
            vo.wait_until("e")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def pitfalls(self):
        self.ask(r"A binary-search bug that sat in Java's library for nine years. \\ It was...",
                 [r"an off-by-one in the loop", r"$(lo + hi)/2$ overflowing"], 1,
                 say="Java's standard binary search had a bug for nine years. What was it?",
                 reveal="lo plus hi overflowed for arrays over a billion elements. Write lo plus hi minus lo over two.")
        head = label(r"Getting binary search right", font_size=34).to_edge(UP, buff=0.35)
        code_ = VGroup(*[mono(t, 21, c) for t, c in (
            ("lo, hi = 0, n          # search elements in [lo, hi)", WHITE),
            ("while lo < hi:", WHITE),
            ("    mid = lo + (hi - lo) // 2", YES),
            ("    if a[mid] < x: lo = mid + 1", WHITE),
            ("    else:          hi = mid", WHITE),
            ("return lo             # first i with a[i] >= x, or n", WHITE))]).arrange(DOWN, aligned_edge=LEFT,
                                                                                    buff=0.08)
        code_.next_to(head, DOWN, buff=0.45)
        notes = VGroup(
            label(r"\textbf{the invariant}: \ everything left of \texttt{lo} is $< x$, \ everything from \texttt{hi} on "
                  r"is $\ge x$; \ the gap shrinks every step", font_size=21, color=YES),
            label(r"half-open ranges $[lo, hi)$: \ no $\pm 1$ guesswork, \ and an empty range is $lo = hi$", font_size=21,
                  color=DATA),
            label(r"\texttt{(lo + hi) / 2} overflows once arrays pass $2^{30}$ elements: \ the bug Bloch found in Java's "
                  r"library \ (2006), \ there for nine years", font_size=21, color=NO),
            label(r"return the \textbf{boundary}, \ not ``found'': \ lower and upper bounds answer more questions",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.22).next_to(code_, DOWN, buff=0.45)
        with self.voiceover(
            
            "Binary search is famous for being easy to get wrong, so here's a version to trust. <bookmark "
            "mark='a'/> Everything to the left of lo is too small. Everything from hi onwards isn't. Each step "
            "shrinks the gap, and when it closes, lo is the answer. <bookmark mark='b'/> Count the range from lo "
            "up to, but not including, hi. Then an empty range is simply lo equal to hi, and there's no guessing "
            "about plus or minus one. <bookmark mark='c'/> And find the middle as lo plus half the difference. "
            "Adding lo and hi first overflows once an array has a billion elements. Joshua Bloch found that bug "
            "in Java's own library in 2006, where it had sat for nine years. <bookmark mark='d'/> Finally, return "
            "the boundary, rather than just found or not found. It answers more questions."
        ) as vo:
            self.play(FadeIn(head), FadeIn(code_))
            for mk, n_ in zip("abcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def gallop(self):
        d = load("search")
        head = label(r"Galloping: \ search near where you are", font_size=34).to_edge(UP, buff=0.3)
        rows = [[words(r["d"]), str(r["gallop"]), str(r["binary"])] for r in d["gallop"]]
        tab = grid_table([r"answer $d$ places away", r"galloping probes", r"binary search probes"], rows,
                         widths=[3.2, 2.6, 3.0], row_h=0.38, font_size=20, mono_cols=(),
                         colors=[[WHITE, YES, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).to_edge(LEFT, buff=0.5)
        notes = VGroup(
            flush(r"probe $1, 2, 4, 8, \ldots$ places ahead \\ until you pass the target, \\ then binary-search the "
                  r"last gap", font_size=21, color=WHITE),
            flush(r"$O(1+\log(d+1))$ reads for distance $d$: \\ Bentley and Yao (1976)", font_size=21, color=YES),
            flush(r"the measured crossover depends on \\ the exact loops and target", font_size=21, color=HEAD),
            flush(r"used where searches are local: \\ merging sorted runs \ (Timsort), \\ intersecting posting lists \ "
                  r"(Part 47)", font_size=21, color=LAM),
            flush(r"\textbf{ternary search}: \ for the peak of a \\ unimodal function, \ discard a third each step",
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).next_to(tab, RIGHT, buff=0.5).align_to(tab, UP)
        room = 7.0 - notes.get_left()[0]
        if notes.width > room:
            notes.width = room
            notes.next_to(tab, RIGHT, buff=0.5).align_to(tab, UP)
        with self.voiceover(
            
            "Sometimes you already know roughly where to look, just ahead of where you are. <bookmark mark='a'/> "
            "So step one place ahead, then two, then four, then eight. Once you've gone too far, binary-search "
            "the last gap. That is called galloping. <bookmark mark='b'/> It takes about log of the distance, not "
            "log of the whole list. The table counts every key that each method reads. <bookmark mark='c'/> When "
            "the answer is close, galloping reads fewer. When it's far away, plain binary search can win. "
            "<bookmark mark='d'/> It's used when merging sorted runs, and when a search engine compares two lists "
            "of pages. <bookmark mark='e'/> A cousin, ternary search, finds the top of a hill: a function that "
            "rises and then falls. On any other shape it can be fooled."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.15))
            for mk, n_ in zip("abcde", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()
