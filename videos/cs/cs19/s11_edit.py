from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class Edit(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.recurrence()
        self.table()
        self.uses()

    def way_in(self):
        with self.voiceover(
            "An old parish book has a Meyer, a Maier and a Mayr. <bookmark mark='a'/> Are they one family, and a "
            "careless clerk? <bookmark mark='b'/> Change one letter here, drop one there, and you get from one "
            "name to the next. So they're close. <bookmark mark='c'/> The same question is asked about two "
            "strands of DNA. What's the fewest changes that turn one into the other?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'Meyer', '#5AC8FA', 110), B.say_(r'Maier', '#FFD166', 110), B.say_(r'Mayr', '#4CD98A', 110), buff=1.0), r"three names in an old book"),
                B.Panel(picture("family > ?"), r"are they one family?"),
                B.Panel(B.row(B.say_(r'Meyer', '#5AC8FA', 100), B.arrow(), B.say_(r'Mayer', '#5AC8FA', 100), B.arrow(), B.say_(r'Mayr', '#4CD98A', 100), buff=0.5), r"two small changes"),
                B.Panel(picture("helix > helix"), r"how few changes does it take?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Edit distance", r"How different are two strings?", lit=(1974,), extra=((1965, r"Levenshtein"), (1970, r"Needleman and Wunsch"),
                                   (1974, r"Wagner and Fischer")), part=PART, said="Chapter ten. Edit distance.")

    def recurrence(self):
        def step3():
            sq = lambda x, y, t, c: VGroup(Square(1.5, stroke_width=4, stroke_color=c, fill_color=c, fill_opacity=0.15), MathTex(t, font_size=60, color=c)).move_to([x, y, 0])
            g = VGroup(sq(0, 2.2, "", HEAD), sq(2.6, 2.2, "", NO), sq(0, 0, "", YES), sq(2.6, 0, "?", WHITE))
            g.add(Arrow([0.75, 1.5, 0], [1.9, 0.7, 0], buff=0.05, stroke_width=8, color=HEAD), Arrow([2.6, 1.45, 0], [2.6, 0.75, 0], buff=0.0, stroke_width=8, color=NO), Arrow([0.75, 0, 0], [1.85, 0, 0], buff=0.0, stroke_width=8, color=YES))
            return g
        with self.voiceover(
            
            "You may add a letter, remove one, or change one. Each costs one. <bookmark mark='a'/> The "
            "Levenshtein distance is the fewest such edits that turn one word into the other. <bookmark "
            "mark='b'/> Ask the question for the beginnings of both words: the first i letters of one, the first "
            "j of the other. If one is empty, the answer is just the length of the other. <bookmark mark='c'/> "
            "Now look at the last step. It removed a letter, added one, or dealt with the two last letters "
            "together. <bookmark mark='d'/> Take the cheapest of the three. If the letters match, that one is "
            "free. <bookmark mark='e'/> So there's one small step for every pair of letters: n times m in all, "
            "plus a border around the edge."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(*[pix.box(t, c, 58) for t, c in ((r"insert", YES), (r"delete", NO), (r"substitute", HEAD))], buff=0.6), r"three ways to change a word", HEAD),
                B.Panel(B.row(pix.mono("kitten", DATA, 80), B.arrow(), pix.mono("sitting", LAM, 80), pix.math("3", HEAD, 170), buff=0.6), r"the fewest edits between two strings", GREY_A),
                B.Panel(B.row(pix.grid([[1] * 6] + [[1] + [0] * 5] * 3, on=DATA, side=0.65), pix.math(r"D(i, j)", HEAD, 130), buff=1.0), r"compare the first $i$ letters with the first $j$", HEAD),
                B.Panel(step3(), r"the last step: only three ways in", YES),
                B.Panel(B.row(pix.math(r"\min", YES, 130), pix.over(pix.math(r"\text{left} + 1", YES, 70), pix.math(r"\text{up} + 1", NO, 70), pix.math(r"\text{diagonal} + 0 \text{ or } 1", HEAD, 70), buff=0.35, align=LEFT), buff=0.7), r"take the cheapest", YES),
                B.Panel(B.row(pix.grid([[1] * 6] * 4, on=LAM, side=0.65), pix.math(r"n \times m", LAM, 130), buff=1.0), r"and fill in the table", LAM),
            ])
        self.clear_scene()

    def table(self):
        self.ask(r"Edit distance from \textsf{intention} to \textsf{execution}?", [r"3", r"5", r"8"], 1,
                 say="How many single-letter edits turn intention into execution?",
                 reveal="Five, read off the table's last cell.")
        d = load("edit")
        a, b, D = d["a"], d["b"], d["D"]
        head = label(rf"\texttt{{{a}}} \ $\to$ \ \texttt{{{b}}}", font_size=34).to_edge(UP, buff=0.3)
        cw, ch = 0.52, 0.44
        x0, y0 = -6.0, 2.3
        cells = {}
        grid = VGroup()
        for i in range(len(a) + 1):
            for j in range(len(b) + 1):
                sq = Square(side_length=0.48, stroke_color=GREY_D, stroke_width=1).move_to(
                    [x0 + cw * (j + 1), y0 - ch * (i + 1), 0]).stretch_to_fit_height(0.4)
                num = mono(str(D[i][j]), 15, GREY_A).move_to(sq)
                cells[(i, j)] = VGroup(sq, num)
                grid.add(sq)
        colh = VGroup(*[mono(c, 16, LAM).move_to([x0 + cw * (j + 2), y0, 0]) for j, c in enumerate(b)])
        rowh = VGroup(*[mono(c, 16, DATA).move_to([x0, y0 - ch * (i + 2), 0]) for i, c in enumerate(a)])
        path = d["path"]
        hl = VGroup(*[cells[tuple(p)][0].copy().set_fill(HEAD, 0.35).set_stroke(HEAD, 2) for p in path])
        ops = d["ops"]
        ali = VGroup(
            mono(" ".join(a), 20, DATA),
            mono(" ".join("|" if o == "=" else "*" for o in ops), 20, GREY_B),
            mono(" ".join(b), 20, LAM),
        ).arrange(DOWN, buff=0.12).to_edge(RIGHT, buff=0.8).shift(UP * 0.6)
        side = VGroup(
            label(r"fill row by row: \ each cell needs its left, \ upper and diagonal neighbours", font_size=20,
                  color=GREY_A),
            label(rf"distance {D[-1][-1]}: \ the bottom-right cell", font_size=23, color=YES),
            label(r"walk back from it, \ always to a neighbour that produced its value: \ an optimal edit",
                  font_size=20, color=HEAD),
            label(rf"here: \ {sum(o != '=' for o in ops)} substitutions, \ then four letters kept", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(ali, DOWN, buff=0.5).to_edge(RIGHT, buff=0.4)
        if side.width > 5.4:
            side.scale_to_fit_width(5.4).to_edge(RIGHT, buff=0.4)
        empty = VGroup(MathTex(r"\epsilon",font_size=19,color=LAM).move_to([x0+cw,y0,0]),
                       MathTex(r"\epsilon",font_size=19,color=DATA).move_to([x0,y0-ch,0]))
        i=j=5
        local=VGroup(*[SurroundingRectangle(cells[p],buff=.01,color=c,stroke_width=2) for p,c in
                       [((i-1,j),NO),((i,j-1),DATA),((i-1,j-1),LAM),((i,j),YES)]])
        witness=VGroup(label("one interior update",font_size=19,color=HEAD),
            MathTex(rf"D(5,5)=\min({D[4][5]}+1,\ {D[5][4]}+1,\ {D[4][4]}+1)={D[5][5]}",font_size=23,color=YES)
        ).arrange(DOWN,buff=.13).move_to([3.5,2.0,0])
        with self.voiceover(
            "Here is the table for intention and execution, a classic example. <bookmark mark='a'/> The first row "
            "and column count the cost of building a prefix from nothing. Every other cell takes the minimum of "
            "its three neighbours, so the table fills row by row, each cell ready when it is needed. <bookmark "
            "mark='b'/> The bottom-right corner holds the answer: five. <bookmark mark='c'/> To recover the edits "
            "themselves, walk back from the corner, each time to a neighbour that could have produced the value. "
            "<bookmark mark='d'/> Here the path runs down the diagonal: five substitutions, and the final four "
            "letters, t i o n, kept."
        ) as vo:
            self.play(FadeIn(head), FadeIn(grid), FadeIn(colh), FadeIn(rowh),FadeIn(empty))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            rows = [VGroup(*[cells[(i, j)][1] for j in range(len(b) + 1)]) for i in range(len(a) + 1)]
            self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.35), run_time=4)
            self.play(Create(local),FadeIn(witness))
            vo.wait_until("b")
            self.play(FadeOut(local))
            self.play(Indicate(cells[(len(a), len(b))], color=YES), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(h) for h in reversed(hl)], lag_ratio=0.2), FadeIn(side[2]), run_time=2.5)
            vo.wait_until("d")
            self.play(FadeIn(ali), FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def uses(self):
        d = load("edit")
        head = label(r"Where it runs", font_size=34).to_edge(UP, buff=0.3)
        rows = [[f"{r['n']:,}", f"{r['cells']:,}", f"{r['s'] * 1000:.0f} ms" if r["s"] < 1 else f"{r['s']:.2f} s"]
                for r in d["rows"]]
        tab = grid_table([r"letters each", r"table cells", r"time, \ Python"], rows, widths=[1.9, 2.3, 1.9],
                         row_h=0.46, font_size=20, colors=[[WHITE, GREY_A, NO]] * len(rows)).next_to(
            head, DOWN, buff=0.8).to_edge(LEFT, buff=0.5)
        pts = VGroup(
            label('doubling both lengths quadruples interior updates; timings are observations', font_size=21, color=NO),
            flush(rf"LCS: matches and skips, a different objective; \\ "
                  rf"\texttt{{ABCBDAB}}, \ \texttt{{BDCABA}}: \ \texttt{{{d['lcs'][1]}}}, \ length {d['lcs'][0]}",
                  font_size=20, color=GREY_A),
            flush('insert/delete scripts connect LCS to file comparison \\\\ production diff also uses heuristics', font_size=20, color=HEAD),
            flush(r"biology: \ aligning DNA and proteins \\ (Needleman and Wunsch, \ 1970)", font_size=20,
                  color=YES),
            flush(r"spelling correction, \ speech recognition, \\ plagiarism detection", font_size=20, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if pts.width > 6.0:
            pts.scale_to_fit_width(6.0).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "How long does the whole table take? Here it is on random DNA. <bookmark mark='a'/> Twice the length "
            "means four times the cells. The clock doesn't follow exactly. Every distance was checked in a second "
            "way. <bookmark mark='b'/> A close relative asks for the longest thread of letters two texts share. "
            "<bookmark mark='c'/> That's how programs compare two versions of a file, with plenty of shortcuts on "
            "top. <bookmark mark='d'/> Biologists line up genes in this way, with their own scores for each "
            "change and each gap. <bookmark mark='e'/> Could you avoid filling in the whole table? For the exact "
            "answer in the worst case, there are strong reasons to doubt it. They come at the end."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, p in zip("abcde", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()
