from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, words)


class FineGrained(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.hypotheses()
        self.williams()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "In a class of thirty, is there a pair with no hobby in common? Compare everybody with everybody. "
            "That's four hundred and thirty-five pairs, so an afternoon's work. <bookmark mark='a'/> In a town of "
            "a million, it's half a trillion pairs. <bookmark mark='b'/> Clever people have looked for a real "
            "short cut for years. <bookmark mark='c'/> Are they missing a trick, or is there a reason it can't be "
            "done?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("crowd"), r"compare everyone with everyone"),
                B.Panel(picture("skyline > hourglass"), r"half a trillion pairs"),
                B.Panel(B.row(B.pic("maze",2.6),D.magnifier(1.4),buff=0.8), r"looking for a short cut"),
                B.Panel(picture("key or barrier"), r"a trick, or a reason?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Fine-grained complexity", r"Why can't we beat quadratic time?", lit=(1995, 2015), extra=((1995, r"3SUM-hardness"), (2005, r"Williams: OV"), (2015, r"edit distance")), part=PART, said="Chapter eleven. Fine-grained complexity.")

    def hypotheses(self):
        self.ask(r"$n$ vectors: is any pair orthogonal? Naive: $n^2$. \\ An $n^{1.99}$ algorithm would...",
                 [r"be a minor speed-up", r"refute the Strong Exponential Time Hypothesis"], 1,
                 say="Orthogonal vectors takes n squared time naively. What would an n to the one point nine nine algorithm mean?",
                 reveal="It would refute the Strong Exponential Time Hypothesis, and give faster SAT algorithms.")
        head = label(r"Three conjectures, \ and what they explain", font_size=32).to_edge(UP, buff=0.3)
        rows = [[r"\textbf{SETH}: \ $k$-SAT needs $2^{(1 - o(1))n}$ as $k \to \infty$", r"orthogonal vectors, \ edit "
                 r"distance, \ LCS \ (Part 21), \ graph diameter"],
                [r"\textbf{3SUM}: \ no $n^{2 - \varepsilon}$ algorithm", r"collinear points \ (Part 22), \ triangle "
                 r"listing, \ polygon covering"],
                [r"\textbf{APSP}: \ no $n^{3 - \varepsilon}$ all-pairs shortest paths", r"negative triangle, \ "
                 r"radius, \ betweenness \ (Part 18)"]]
        tab = grid_table([r"hypothesis", r"conditionally optimal, \ given it"], rows, widths=[6.4, 6.4], row_h=0.62,
                         font_size=20, mono_cols=(), colors=[[HEAD, WHITE], [DATA, WHITE], [LAM, WHITE]])
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        lines = VGroup(
            label(r"Williams \ (2005): \ split the $n$ variables in two; \ list the $2^{n/2}$ half-assignments as "
                  r"vectors, \ one coordinate per clause", font_size=21, color=WHITE),
            label(r"two vectors are orthogonal $\iff$ together they satisfy every clause", font_size=21, color=DATA),
            label(r"so OV in $N^{2 - \varepsilon}$ would solve SAT in $2^{(1 - \varepsilon/2)n}$: \ refuting SETH",
                  font_size=21, color=NO),
            label(r"these are not P vs NP questions: \ they ask for the \textbf{exponent}", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.2).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "Here we care about the exact speed. People have settled on three guesses. <bookmark mark='a'/> The "
            "first is about SAT: you can't do much better than trying every assignment. <bookmark mark='b'/> The "
            "other two are about finding three numbers that add up to zero, and about all the shortest routes in "
            "a network. Quadratic for one and cubic for the other, and no real improvement on either. <bookmark "
            "mark='c'/> Now watch how SAT becomes the puzzle about hobbies. Split the variables into two halves. "
            "Each half-assignment gets a list of the rules it fails. <bookmark mark='d'/> Two lists with nothing "
            "in common satisfy every rule together. So a real short cut for pairs would be a short cut for SAT. "
            "<bookmark mark='e'/> These are guesses, and nobody has proved that one implies another."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.5), run_time=4.0)
            for mk, ln in zip("bcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def williams(self):
        w = load("williams")
        N = w["N"]
        head = label(r"SAT as orthogonal vectors, \ run", font_size=34).to_edge(UP, buff=0.3)
        rows = [[str(r["seed"]), r"satisfiable" if r["sat"] else r"unsatisfiable",
                 r"orthogonal pair" if r["ov"] else r"none", f"{r['ov_s'] * 1000:.0f} ms"] for r in w["rows"]]
        tab = grid_table([r"formula", r"our CDCL solver", r"OV search", r"OV time"], rows,
                         widths=[1.8, 3.2, 3.2, 2.0], row_h=0.42, font_size=20, mono_cols=(),
                         colors=[[GREY_A, YES if r["sat"] else NO, YES if r["ov"] else NO, DATA] for r in w["rows"]])
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        tl = label(rf"random 3-SAT, \ $n = {w['n']}$ variables, \ {w['m']} clauses", font_size=18,
                   color=GREY_A).next_to(tab, DOWN, buff=0.12)
        lines = VGroup(
            label(rf"each half: \ $2^{{{w['n'] // 2}}}$ = {words(N)} vectors with {w['m']} coordinates", font_size=21,
                  color=WHITE),
            label(r"the two answers agree on every formula", font_size=21, color=YES),
            label(rf"$N^2$ = {words(N * N)} pairs \ = $2^{{{w['n']}}}$: \ exactly the number of assignments",
                  font_size=21, color=HEAD),
            label(r"so beating $N^2$ by any polynomial factor beats $2^n$ for SAT: \ unsatisfiable formulas, "
                  r"\ which check every pair, \ are the slow rows", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.22).next_to(tl, DOWN, buff=0.35)
        with self.voiceover(
            
            "We ran this on six formulas. <bookmark mark='a'/> Each has twenty-four variables and a hundred and "
            "one rules. <bookmark mark='b'/> The search for pairs agreed with a separate SAT solver every time, "
            "and every pair it found really does satisfy the formula. <bookmark mark='c'/> Two halves of twelve "
            "variables make two to the twenty-four pairs, exactly as many as there are full assignments. "
            "<bookmark mark='d'/> If there's a solution, the search can stop early. If there isn't, it has to "
            "look at every pair."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(tl))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), run_time=2.5)
            for mk, ln in zip("bcd", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        f = load("finegrained")
        head = label(r"Quadratic, \ measured", font_size=34).to_edge(UP, buff=0.35)
        rows = [[words(o["n"]), f"{o['seconds'] * 1000:.0f} ms", f"{t['seconds'] * 1000:.0f} ms"]
                for o, t in zip(f["ov"], f["three_sum"])]
        tab = grid_table([r"$n$", r"orthogonal vectors \ (64-bit)", r"3SUM \ (sort + two pointers)"], rows,
                         widths=[1.8, 4.0, 4.4], row_h=0.45, font_size=20, mono_cols=(),
                         colors=[[WHITE, DATA, HEAD]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        lines = VGroup(
            label(r"no-instances, \ so both algorithms do all their work", font_size=21, color=GREY_A),
            label(r"each doubling of $n$ costs about $4\times$: \ quadratic, \ as the conjectures say it must be",
                  font_size=21, color=WHITE),
            label(r"3SUM's conjecture was refined: \ $n^2 / \mathrm{polylog}$ algorithms exist \ (Gr\o nlund and "
                  r"Pettie, 2014), \ $n^{2 - \varepsilon}$ is still open", font_size=21, color=NO),
            label(r"in practice: \ a conditional lower bound says \textbf{stop optimizing the exponent}; \ attack "
                  r"constants, \ or approximate", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.25).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "Here are the timings. <bookmark mark='a'/> We chose cases that have no answer, so that nothing can "
            "stop early. In one, every list shares an item. In the other, all the numbers are odd, and three odd "
            "numbers never add up to zero. <bookmark mark='b'/> <bookmark mark='c'/> Double the size, and the "
            "time goes up about four times. That's the quadratic growth the guesses say we can't really escape. "
            "<bookmark mark='d'/>"
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
