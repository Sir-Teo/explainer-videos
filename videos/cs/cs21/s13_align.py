from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as SB
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import strings as SA
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Align(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.global_()
        self.local()
        self.affine()
        self.scale()

    def way_in(self):
        with self.voiceover(
            "Two witnesses tell you the same story. One of them leaves something out. The other adds a detail, "
            "and uses different words. <bookmark mark='a'/> You can still tell which parts belong together. "
            "<bookmark mark='b'/> You slide one story along the other, and leave a gap where something's missing. "
            "<bookmark mark='c'/> How would you teach that to a machine, and have it find the best fit?"
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(picture("p1 + speech vs speech + p1"), r"the same story, told twice"),
                SB.Panel(picture("two_docs > links"), r"you can see what belongs together"),
                SB.Panel(VGroup(pix.cells(list('abcde'), side=0.95), pix.cells(['a','b','','d','e'], lit=(2,), side=0.95)).arrange(DOWN, buff=0.15), r"leave a gap where something's missing"),
                SB.Panel(picture("robot_head > ?"), r"can a machine find the best fit?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Alignment", r"How do you line up two texts that almost agree?", lit=(1970, 1981), extra=((1970, r"Needleman--Wunsch"), (1981, r"Smith--Waterman")), part=PART, said="Chapter twelve. Alignment.")

    def global_(self):
        d = load("align")
        a, b = d["nw_a"], d["nw_b"]
        S = d["nw"]
        head = label(r"Global alignment: \ Part 19's edit distance, \ with scores", font_size=32).to_edge(UP, buff=0.3)
        cw = 0.48
        grid = VGroup()
        for i in range(len(a) + 1):
            for j in range(len(b) + 1):
                v = S[i][j]
                col = YES if v > -2 else (GREY_A if v > -5 else GREY_D)
                grid.add(mono(str(v), 14, col).move_to([-5.6 + j * cw, 1.8 - i * 0.42, 0]))
        top = VGroup(*[mono(c, 16, DATA).move_to([-5.6 + (j + 1) * cw, 2.25, 0]) for j, c in enumerate(b)])
        left = VGroup(*[mono(c, 16, LAM).move_to([-6.1, 1.8 - (i + 1) * 0.42, 0]) for i, c in enumerate(a)])
        side = VGroup(
            label(r"Needleman and Wunsch (1970): \ score every pair of prefixes", font_size=21, color=WHITE),
            MathTex(r"S(i, j) = \max \begin{cases} S(i-1, j-1) + s(a_i, b_j) \\ S(i-1, j) - g \\ S(i, j-1) - g "
                    r"\end{cases}", font_size=30, color=LAM),
            label(r"match $+1$, \ mismatch $-1$, \ gap $-1$", font_size=20, color=GREY_A),
            label(rf"\texttt{{{a}}} against \texttt{{{b}}}: \ score {d['nw_score']}", font_size=21, color=YES),
            flush(r"biology: \ substitution matrices \ (PAM, \ BLOSUM) \\ and \textbf{affine gaps}: \ "
                  r"opening a gap costs more \\ than extending it", font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if side.width > 6.6:
            side.width = 6.6
            side.to_edge(RIGHT, buff=0.4)
        cells = {}
        k = 0
        for i in range(len(a) + 1):
            for j in range(len(b) + 1):
                cells[i, j] = grid[k]
                k += 1
        i, j, path, top_s, bot_s = len(a), len(b), [(len(a), len(b))], [], []
        while i or j:
            if i and j and S[i][j] == S[i - 1][j - 1] + (1 if a[i - 1] == b[j - 1] else -1):
                top_s.append(a[i - 1]); bot_s.append(b[j - 1]); i -= 1; j -= 1  # noqa: E702
            elif i and S[i][j] == S[i - 1][j] - 1:
                top_s.append(a[i - 1]); bot_s.append("-"); i -= 1  # noqa: E702
            else:
                top_s.append("-"); bot_s.append(b[j - 1]); j -= 1  # noqa: E702
            path.append((i, j))
        top_s, bot_s = top_s[::-1], bot_s[::-1]
        boxes = VGroup(*[SurroundingRectangle(cells[c], color=HEAD, buff=0.04, stroke_width=1.8) for c in path[::-1]])
        aln = _aligned_rows(list(zip(top_s, bot_s)), 40, 22)[0]
        aln.next_to(VGroup(grid, left), DOWN, buff=0.35).align_to(left, LEFT)
        with self.voiceover(
            
            "Biologists ask this about genes and proteins. <bookmark mark='a'/> In 1970 Saul Needleman and "
            "Christian Wunsch filled in the table you know from edit distance, with one change. Now there are "
            "points to win: for letters that match, and points to lose for a mismatch or a gap. <bookmark "
            "mark='b'/> Each cell takes the best of three: match up two letters, or leave a gap on one side or "
            "the other. <bookmark mark='c'/> Here are intention and execution again. <bookmark mark='d'/> Real "
            "biology has finer scores, learned from evolution. And one long gap costs less than many short ones, "
            "because a single event often adds or removes a whole stretch."
        ) as vo:
            self.play(FadeIn(head), FadeIn(top), FadeIn(left))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.005), FadeIn(side[0]), run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(side[1]), FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(side[3]), Indicate(grid[-1], color=YES))
            self.play(LaggedStart(*[Create(x) for x in boxes], lag_ratio=0.12), run_time=1.6)
            self.play(FadeIn(aln))
            vo.wait_until("d")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()

    def local(self):
        self.ask(r"Smith--Waterman local alignment \\ differs from Needleman--Wunsch by...",
                 [r"a zero in every cell: start fresh", r"a different alphabet"], 0,
                 say="What does local alignment add to global alignment's table?",
                 reveal="A zero option in every cell: start the alignment afresh wherever it pays.")
        d = load("align")
        head = label(r"Local alignment: \ the best matching \textit{part}", font_size=32).to_edge(UP, buff=0.3)
        lines = VGroup(
            label(r"Smith and Waterman (1981): \ add a fourth choice, \ $0$: \ start afresh anywhere", font_size=21,
                  color=WHITE),
            MathTex(r"H(i, j) = \max\{\,0,\ H(i-1, j-1) + s(a_i, b_j),\ H(i-1, j) - g,\ H(i, j-1) - g\,\}",
                    font_size=30, color=LAM),
            label(r"the answer is the best cell anywhere, \ traced back to its first nonzero", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.22).next_to(head, DOWN, buff=0.35)
        xs, ys = d["sw_x_part"].split(), d["sw_y_part"].split()
        M = SA.needleman_wunsch(xs, ys)
        i, j, pairs = len(xs), len(ys), []
        while i or j:
            if i and j and M[i, j] == M[i - 1, j - 1] + (1 if xs[i - 1] == ys[j - 1] else -1):
                pairs.append((xs[i - 1], ys[j - 1])); i -= 1; j -= 1  # noqa: E702
            elif i and M[i, j] == M[i - 1, j] - 1:
                pairs.append((xs[i - 1], "")); i -= 1  # noqa: E702
            else:
                pairs.append(("", ys[j - 1])); j -= 1  # noqa: E702
        pairs = pairs[::-1][:44]
        rows_ = _aligned_rows(pairs, 96, 16)
        A = VGroup(*rows_).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        if A.width > 12.8:
            A.width = 12.8
        A.next_to(lines, DOWN, buff=0.45).set_x(0)
        B = VGroup(
            label(r"top: \ the first version", font_size=18, color=NO),
            label(r"bottom: \ the second, \ reworded", font_size=18, color=YES),
            label(r"grey: \ the same word", font_size=18, color=GREY_A),
        ).arrange(RIGHT, buff=0.8).next_to(A, DOWN, buff=0.35)
        cap = label(rf"the anonymous letter in \textit{{The Count of Monte Cristo}}, \ two of its versions: \ "
                    rf"{words(d['cells'])} cells, \ best score {d['sw_best']}", font_size=20, color=HEAD
                    ).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "Often only part of two texts is related. <bookmark mark='a'/> Temple Smith and Michael Waterman added "
            "a fourth choice to every cell: zero, meaning start a fresh alignment here. <bookmark mark='b'/> The "
            "best local alignment is the highest cell anywhere in the table, traced back until the score drops to "
            "zero. <bookmark mark='c'/> Here are the two versions of the anonymous letter from The Count of Monte "
            "Cristo that Part 20's MinHash flagged. Smith–Waterman finds the stretch they share and lines it up, "
            "word for word, around the places where the second version was reworded."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]), FadeIn(lines[1]))
            vo.wait_until("b")
            self.play(FadeIn(lines[2]))
            vo.wait_until("c")
            self.play(FadeIn(A), FadeIn(B), FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()

    def affine(self):
        def three(lit=None):
            # the three tables of affine alignment
            g = VGroup(*[SB.named(pix.grid([[1 if k == lit else 0] * 5] * 4, on=c, side=0.42), t, c, 60) for k, (t, c) in enumerate((("$M$", LAM), ("$X$", DATA), ("$Y$", YES)))])
            return g.arrange(RIGHT, buff=1.0)
        with self.voiceover(
            
            "How do you make one long gap cheaper than many short ones? <bookmark mark='a'/> Charge a lot to open "
            "a gap, and a little for each letter in it. <bookmark mark='b'/> But then one table isn't enough. A "
            "cell doesn't know whether it's already inside a gap. <bookmark mark='c'/> Osamu Gotoh's answer is to "
            "keep three tables. M is for endings where two letters meet. <bookmark mark='d'/> X is for a gap on "
            "one side, <bookmark mark='e'/> and Y for a gap on the other. Going from M into a gap costs the "
            "opening. Staying in it costs only the small charge. <bookmark mark='f'/> The time still grows as one "
            "length times the other. The memory can be brought right down, with the trick of Hirschberg's from "
            "Part 19. Our own measurements here use simple gaps."
        ) as vo:
            SB.storyboard(self, vo, "abcdef", [
                SB.Panel(three(), r"three tables instead of one", HEAD),
                SB.Panel(pix.over(pix.mono("GATTACA", GREY_A, 90), pix.mono("GA---CA", YES, 90), pix.math(r"o + 3e", HEAD, 90), buff=0.35), r"a gap: pay to open it, little to extend it", WHITE),
                SB.Panel(SB.row(pix.cells(("?", ""), colors=[NO, HEAD], side=1.5, size=80), pix.math(r"\text{in a gap already?}", NO, 70), buff=0.9), r"one table cannot tell", NO),
                SB.Panel(SB.row(three(0), pix.over(pix.mono("A", LAM, 100), pix.mono("A", LAM, 100), buff=0.45), buff=1.0), r"$M$: ends with a pair of letters", LAM),
                SB.Panel(SB.row(three(1), pix.over(pix.mono("A", DATA, 100), pix.mono("-", DATA, 100), buff=0.45), buff=1.0), r"$X$: ends in a gap in one string", DATA),
                SB.Panel(SB.row(three(2), pix.over(pix.mono("-", YES, 100), pix.mono("A", YES, 100), buff=0.45), buff=1.0), r"$Y$: ends in a gap in the other", YES),
                SB.Panel(SB.row(SB.named(pix.math(r"n \cdot m", GREY_A, 130), r"time", GREY_A, 52), SB.named(pix.math(r"n + m", HEAD, 130), r"memory", HEAD, 52), buff=1.6), r"Gotoh, with Hirschberg's trick", HEAD),
            ])
        self.clear_scene()

    def scale(self):
        with self.voiceover(
            
            "What about whole genomes? <bookmark mark='a'/> Two of them, with billions of letters each, would "
            "need about ten to the nineteen cells. Nobody can fill that in. <bookmark mark='b'/> So BLAST looks "
            "for short exact matches first, and only works outwards from those. It can miss the very best answer. "
            "<bookmark mark='c'/> FM-indexes find such starting points quickly. <bookmark mark='d'/> For the "
            "exact edit distance in the worst case, there's good reason to think that no really fast method "
            "exists. Real data is often kinder. <bookmark mark='e'/> And if you know that the two differ in at "
            "most k places, you only need a narrow band of the table, and the answer is still exact."
        ) as vo:
            SB.storyboard(self, vo, "abcde", [
                SB.Panel(SB.row(SB.pic("helix", 2.6), pix.math(r"\leftrightarrow", GREY_A, 130), SB.pic("helix", 2.6), buff=0.9), r"line up two whole genomes", HEAD),
                SB.Panel(pix.math(r"10^{19} \text{ cells}", NO, 170), r"the full table is out of reach", NO),
                SB.Panel(SB.row(pix.cells([""] * 9, color=GREY_B, lit=(3, 4, 5), side=0.8), SB.arrow(), pix.cells([""] * 9, colors=[GREY_C] + [YES] * 7 + [GREY_C], side=0.55), buff=0.5), r"find a short seed, then grow it", DATA),
                SB.Panel(SB.row(D.book(1.9, LAM), D.magnifier(0.9), SB.arrow(), pix.mono("GATTACA", LAM, 76), buff=0.6), r"an index finds the seeds", LAM),
                SB.Panel(SB.row(pix.math(r"n^{2-\varepsilon}", GREY_B, 150), pix.cross(1.0), buff=0.8), r"exact, for every input: probably never faster", HEAD),
                SB.Panel(SB.row(pix.grid([[1 if abs(i - j) <= 1 else 0 for j in range(8)] for i in range(8)], on=YES, side=0.4), pix.math(r"n\,(k+1)", YES, 130), buff=1.1), r"within distance $k$: only a band, and exact", YES),
            ])
        self.clear_scene()


def _span(t, col):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<span foreground="{col}">{t}</span>'


def _aligned_rows(pairs, width, size, sep=" "):
    """Two monospaced lines per row, one per string, padded so that aligned tokens sit in the same columns."""
    rows, cur = [], []
    used = 0
    for u, v in pairs:
        w = max(len(u), len(v), 1)
        if cur and used + w > width:
            rows.append(cur)
            cur, used = [], 0
        cur.append((u, v, w))
        used += w + len(sep)
    if cur:
        rows.append(cur)
    out = VGroup()
    for r in rows:
        top, bot = [], []
        for u, v, w in r:
            same = u == v
            cu = GREY_A if same else (NO if u else GREY_D)
            cv = GREY_A if same else (YES if v else GREY_D)
            top.append(_span((u or "·" * len(v)).ljust(w), cu))
            bot.append(_span((v or "·" * len(u)).ljust(w), cv))
        lines = VGroup(*[MarkupText(_span(sep, GREY_A).join(x), font="DejaVu Sans Mono", font_size=size)
                         for x in (top, bot)]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        out.add(lines)
    return out
