from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs4.common import BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, fmt, load, say, sci

QCOL = {-2: "#4C6EF5", -1: "#74C0FC", 0: "#5C677D", 1: "#FFD43B", 2: "#FF922B"}


class Divide(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.restoring()
        self.srt()
        self.table_plot()
        self.fdiv()

    def way_in(self):
        with self.voiceover(
            "Of all the sums you learned at school, division is the odd one out. It's the only one where you have "
            "to guess. <bookmark mark='a'/> How many thirteens in two hundred? You try a number, you multiply, "
            "and sometimes you rub it out. <bookmark mark='b'/> A chip can't afford to rub things out. So its "
            "designers gave it a table of good guesses. <bookmark mark='c'/> One company got a handful of those "
            "guesses wrong, and paid a fortune for it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'$200 \div 13$', '#FFD166', 150), B.say_(r'?', WHITE, 150), buff=0.6), r"you have to guess"),
                B.Panel(B.row(B.crossed(B.say_(r'17', '#FF7A7A', 140)), B.crossed(B.say_(r'16', '#FF7A7A', 140)), B.say_(r'15', '#4CD98A', 170), buff=1.0), r"try, multiply, rub out"),
                B.Panel(B.row(D.chip(2.3), B.arrow(), B.table_(), buff=0.8), r"a table of good guesses"),
                B.Panel(B.row(B.crossed(B.table_()), B.arrow(), D.sack(2.4), buff=0.8), r"a few wrong guesses, a fortune lost"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Division, \ and a famous bug", r"Why is dividing the hardest of the four?", lit=(1958, 1994), part=PART, said="Chapter seven. Division, and a famous bug.")

    # ------------------------------------------------------------------
    def restoring(self):
        d = load("divide")["restoring"]
        with self.voiceover(
            "Division is the hard one, because each digit depends on the remainder left by the one before. "
            "<bookmark mark='a'/> The schoolbook method, in binary: bring down the next bit of two hundred, and try "
            "subtracting thirteen. If it fits, the quotient bit is one and the difference becomes the remainder. If it "
            "does not, the bit is zero and the old remainder is restored. <bookmark mark='b'/> Eight steps give "
            "fifteen, remainder five. <bookmark mark='c'/> That is one quotient bit per subtraction, and every "
            "subtraction waits for the last, so a sixty-four-bit division takes sixty-four of them. Skipping the "
            "restore, and adding the divisor back on the next step instead, saves a little; it is called "
            "non-restoring division. To go faster, you have to produce more than one bit per step, and that needs a "
            "cleverer idea."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.math(rf"{d['x']} \div {d['d']}", HEAD, 190), buff=0), r"division, one bit at a time", HEAD),
                B.Panel(B.row(pix.math(r"r - 13", DATA, 130), B.arrow(), pix.over(label(r"it fits: write 1", font_size=64, color=YES), label(r"it does not: write 0, put it back", font_size=64, color=NO), buff=0.6, align=LEFT), buff=0.6), r"bring down a bit, and try to subtract", GREY_A),
                B.Panel(pix.over(VGroup(*[pix.box(str(s['q']), YES if s['q'] else GREY_C, 64, w=1.0, h=1.0) for s in d['steps']]).arrange(RIGHT, buff=0.12), pix.math(rf"{d['x']} = {d['d']} \times {d['q']} + {d['r']}", YES, 100), buff=0.6), r"eight steps, eight bits", YES),
                B.Panel(B.row(B.named(B.say_("64", NO, 170), r"subtractions in a row", GREY_A, 52), B.pic("hourglass", 2.4), buff=1.1), r"each must wait for the one before", NO),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def srt(self):
        head = label(r"SRT division: \ two bits per step, \ by guessing", font_size=36).to_edge(UP, buff=0.35)
        rec = MathTex(r"w_{j+1} = 4\,w_j - q_{j+1}\, d, \qquad q \in \{-2, -1, 0, 1, 2\}", font_size=38,
                      color=CODE).move_to(UP * 2.0)
        inv = MathTex(r"|w_j| \le \tfrac{2}{3}\, d", font_size=36, color=HEAD).next_to(rec, DOWN, buff=0.35)
        # the overlap picture: which q keep the next remainder in range, as a function of p = 4w over d
        ax = NumberLine(x_range=[-8 / 3, 8 / 3, 2 / 3], length=10.0, color=GREY_C).move_to(DOWN * 0.9)
        bands = VGroup()
        for q in (-2, -1, 0, 1, 2):
            lo, hi = q - 2 / 3, q + 2 / 3
            y = -0.25 - 0.22 * (q + 2)
            bands.add(Line(ax.n2p(max(lo, -8 / 3)) + UP * (y + 0.0), ax.n2p(min(hi, 8 / 3)) + UP * y,
                           color=QCOL[q], stroke_width=8))
            bands.add(MathTex(f"q = {q:+d}" if q else "q = 0", font_size=20, color=QCOL[q]).next_to(
                ax.n2p(min(hi, 8 / 3)) + UP * y, RIGHT, buff=0.1))
        bands.shift(DOWN * 0.3)
        axl = MathTex(r"4 w / d", font_size=26, color=GREY_B).next_to(ax, LEFT, buff=0.25)
        axn = VGroup(*[MathTex(str(k), font_size=22, color=GREY_B).next_to(ax.n2p(k), UP, buff=0.15) for k in range(-2, 3)])
        axl.add(axn)
        expl = VGroup(
            label(r"each $q$ works on an interval of width $\tfrac43$; \ neighbours overlap by $\tfrac13$", font_size=26,
                  color=GREY_A),
            label(r"so $q$ can be chosen from a few leading bits of $w$ and $d$: \ a small table", font_size=26,
                  color=HEAD),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "In 1958 three people found that idea independently, in New York, Illinois and London: Sweeney, "
            "Robertson and Tocher. Their initials gave it its name, SRT. <bookmark mark='a'/> Work in base four, "
            "so that each step gives two bits of the answer. And allow negative digits: minus two, minus one, "
            "zero, one or two. <bookmark mark='b'/> Here's why that helps. For each digit, draw the range of "
            "remainders it can cope with. The ranges overlap. So near a boundary two different digits are both "
            "fine, and if you guess a bit high, the next digits put it right. <bookmark mark='c'/> That means the "
            "hardware needn't know the exact remainder before it chooses. A few leading bits are enough to look "
            "up a digit in a small table. Meanwhile the real subtraction goes on in carry-save form, with no "
            "carries to wait for."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rec))
            vo.wait_until("a")
            self.play(Indicate(rec, scale_factor=1.02), FadeIn(inv))
            vo.wait_until("b")
            self.play(Create(ax), FadeIn(axl), LaggedStart(*[Create(b) for b in bands], lag_ratio=0.15), run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(expl))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def plot(self, d, x0=-2.8, y0=0.0, cw=0.32, ch=0.058):
        cells = {}
        g = VGroup()
        for pi, di, q in d["table"]:
            r = Rectangle(width=cw, height=ch, stroke_width=0, fill_color=QCOL[q], fill_opacity=0.9)
            r.move_to([x0 + cw * (di - 16 + 0.5), y0 + ch * (pi + 0.5), 0])
            g.add(r)
            cells[(pi, di)] = r
        frame = Rectangle(width=16 * cw, height=88 * ch, stroke_color=GREY_D, stroke_width=1).move_to(
            [x0 + 8 * cw, y0, 0])
        xl = VGroup(*[MathTex(t, font_size=20, color=GREY_B).move_to([x0 + cw * k, y0 - 44 * ch - 0.25, 0])
                      for k, t in ((0, "1"), (8, "1.5"), (16, "2"))])
        xt = label(r"divisor $d$", font_size=22, color=GREY_B).next_to(xl, DOWN, buff=0.1)
        yt = label(r"estimate of $4w$", font_size=22, color=GREY_B).rotate(PI / 2).next_to(frame, LEFT, buff=0.3)
        yl = VGroup(*[MathTex(t, font_size=20, color=GREY_B).next_to([x0, y0 + ch * 8 * v, 0], LEFT, buff=0.1)
                      for v, t in ((-4, "-4"), (0, "0"), (4, "4"))])
        return g, cells, VGroup(frame, xl, xt, yt, yl)

    def table_plot(self):
        d = load("divide")
        head = label(r"The quotient-digit table, \ computed", font_size=36).to_edge(UP, buff=0.3)
        g, cells, axes = self.plot(d, x0=-6.2)
        keys = VGroup(*[VGroup(Square(0.25, stroke_width=0, fill_color=QCOL[q], fill_opacity=0.9),
                               MathTex(f"{q:+d}" if q else "0", font_size=24, color=GREY_A)).arrange(RIGHT, buff=0.15)
                        for q in (2, 1, 0, -1, -2)]).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(LEFT * 0.4 + UP * 1.4)
        txt = VGroup(
            label(rf"{say(d['cells'])} cells: \ remainder to $\tfrac18$, \ divisor to $\tfrac1{{16}}$", font_size=26,
                  color=GREY_A),
            flush(rf"every one checked: \ its digit keeps the remainder in range \\ for every point of the cell", font_size=24,
                  color=GREY_A),
            label(rf"400{{,}}000 random divisions \ never visit {d['never']} of them", font_size=26, color=HEAD),
            label(rf"quotients correct to ${sci(d['good_max_rel_err'])}$ \ after {d['steps']} steps", font_size=26,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(RIGHT * 0.5 + DOWN * 1.0, aligned_edge=LEFT)
        with self.voiceover(
            "Here is that table, built for this video: the same shape as a real radix-four divider's. "
            "<bookmark mark='a'/> Across, the divisor, from one to two; up, an estimate of four times the remainder. "
            "Each little cell is coloured by the quotient digit it holds, and each digit was checked against every "
            "point of its cell: whatever the true values inside, that digit keeps the next remainder in range. "
            "<bookmark mark='b'/> The staircases are the overlaps of the last picture, seen in two dimensions. "
            "<bookmark mark='c'/> Run four hundred thousand random divisions through it, and a striking thing "
            "appears: hundreds of cells, near the top and bottom edges, are never visited at all. The divisions come "
            "out right to the last bit. And the never-visited cells are exactly where trouble hides."
        ) as vo:
            self.play(FadeIn(head), FadeIn(axes))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c) for c in g], lag_ratio=0.0015), FadeIn(keys), run_time=3.0)
            self.play(FadeIn(txt[0]), FadeIn(txt[1]))
            vo.wait_until("c")
            self.play(FadeIn(txt[2]), FadeIn(txt[3]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def fdiv(self):
        self.ask(r"The Pentium's division bug (1994). \\ How many entries of its lookup table were wrong?",
                 [r"1", r"5", r"about a thousand"], 1,
                 say="In 1994 the Pentium divided some numbers wrongly. How many entries of its table were wrong?",
                 reveal="Five, out of a thousand and sixty-six. It cost Intel four hundred and seventy-five million dollars.")
        d = load("divide")
        p = d["pentium"]
        head = label(r"1994: \ five missing entries", font_size=38).to_edge(UP, buff=0.3)
        g, cells, axes = self.plot(d, x0=-6.2, y0=-0.2)
        bad = VGroup(*[SurroundingRectangle(cells[(pi, di)], buff=0.04, color=NO, stroke_width=3)
                       for pi, di in d["bad_cells"]])
        story = VGroup(
            flush(r"Thomas Nicely, \ summing reciprocals of twin primes, \\ finds wrong answers", font_size=22,
                  color=GREY_A),
            MathTex(rf"\frac{{{p['x']}}}{{{p['d']}}} = {p['true']:.9f}", font_size=32, color=YES),
            MathTex(rf"\text{{Pentium: }} {p['pentium']:.9f}", font_size=32, color=NO),
            flush(r"5 of 1{,}066 table entries were 0 instead of 2, \\ at the upper edge, \ thought unreachable",
                  font_size=22, color=GREY_A),
            flush(r"about 1 random division in 9 billion; \\ the recall cost Intel \$475 million", font_size=22,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(LEFT * 0.4 + UP * 0.8, aligned_edge=LEFT)
        ours = VGroup(
            label(rf"our toy: \ empty the highest visited cell in five columns", font_size=22, color=NO),
            flush(rf"{say(d['bad_wrong'])} of {say(d['bad_divisions'])} random divisions come out wrong, \\ by up to "
                  rf"{100 * d['bad_max_rel']:.0f}\%", font_size=22, color=NO),
            note(r"a wrong digit pushes the remainder out of range, \\ and no later digit can bring it back", font_size=20),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.35)
        ours.align_to(story, LEFT)
        with self.voiceover(
            
            "In 1994 a mathematician in Virginia, Thomas Nicely, was adding up a long series on his new Intel "
            "Pentium, and the sums came out wrong. <bookmark mark='a'/> The cause was the table. It had one "
            "thousand and sixty-six entries, and five of them, on the upper edge, held zero where they should "
            "have held two. Somebody had assumed they could never be reached. <bookmark mark='b'/> The most "
            "famous example should come out as one point three three three eight two. The Pentium said one point "
            "three three three seven three. It was wrong in the fourth decimal place. <bookmark mark='c'/> We can "
            "do the same to our table. Empty the highest cell that random divisions ever visit, in five columns, "
            "and run two million divisions. Almost one in a hundred now comes out wrong, because no later digit "
            "can undo a mistake that big. Intel's bad cells turned up about once in nine billion random "
            "divisions, so its tests missed them. Intel first said that most users would never notice. Then it "
            "replaced the chips, and paid four hundred and seventy-five million dollars."
        ) as vo:
            self.play(FadeIn(head), FadeIn(axes), FadeIn(g), FadeIn(story[0]))
            vo.wait_until("a")
            self.play(Create(bad), FadeIn(story[3]))
            vo.wait_until("b")
            self.play(FadeIn(story[1]), FadeIn(story[2]))
            vo.wait_until("c")
            self.play(*[c.animate.set_fill(BG, 1) for c in [cells[(pi, di)] for pi, di in d["bad_cells"]]])
            self.play(FadeIn(ours, lag_ratio=0.3), FadeIn(story[4]))
        self.wait(0.3)
        self.clear_scene()
