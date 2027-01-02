from __future__ import annotations

import textwrap
from pathlib import Path

import numpy as np

from manim import Text as Glyphs

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs44.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load

ROOT = Path(__file__).resolve().parents[3]


def _inside(points: np.ndarray, x: float, y: float) -> bool:
    """Even-odd test of (x, y) against a glyph's cubic outline, flattened to short edges."""
    t = np.linspace(0, 1, 9)
    crossings = 0
    for k in range(0, len(points) - 3, 4):
        p0, p1, p2, p3 = points[k:k + 4, :2]
        c = ((1 - t) ** 3)[:, None] * p0 + (3 * (1 - t) ** 2 * t)[:, None] * p1 + \
            (3 * (1 - t) * t ** 2)[:, None] * p2 + (t ** 3)[:, None] * p3
        for (xa, ya), (xb, yb) in zip(c[:-1], c[1:]):
            if (ya > y) != (yb > y) and x < xa + (y - ya) * (xb - xa) / (yb - ya):
                crossings += 1
    return crossings % 2 == 1


def _pixel_row(cover, x0, y, cell=0.42, color=WHITE, rows=3):
    """A strip of pixels (``rows`` tall) whose columns glow with the given coverage, 0 to 1."""
    g = VGroup()
    for r in range(rows):
        for i, c in enumerate(cover):
            g.add(Square(cell, stroke_color=GREY_D, stroke_width=1, fill_color=color, fill_opacity=0.92 * c)
                  .move_to([x0 + (i + 0.5) * cell, y - r * cell, 0]))
    return g


class Text(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.outlines()
        self.raster()
        self.hinting()
        self.subpixel()

    def way_in(self):
        with self.voiceover(
            "Try to sew your name onto graph paper, one square at a time. <bookmark mark='a'/> The straight "
            "letters are easy. Then you come to an S, and it turns out like a staircase. <bookmark mark='b'/> So "
            "you cheat. Where the curve only clips a square, you use a paler thread. <bookmark mark='c'/> Step "
            "back a little, and the staircase is gone. Most of the letters you read on a screen are sewn that "
            "way."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[pix.box('', c, 20, w=0.8, h=0.8) for c in ('#5AC8FA',)*7], buff=0.06), r"one square at a time"),
                B.Panel(B.row(B.say_('S', '#5AC8FA', 230), B.arrow(), B.pic('steps', 2.2), buff=0.8), r"a curve turns into stairs"),
                B.Panel(B.row(*[Square(0.95, stroke_width=0, fill_color='#5AC8FA', fill_opacity=o) for o in (1, 1, 0.75, 0.5, 0.25, 0.1)], buff=0.06), r"paler thread at the edge"),
                B.Panel(picture("eye + newspaper"), r"step back, and it's smooth"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Text on screens", r"How does a curve become letters people can read?", lit=(1991, 2001), extra=((1991, r"TrueType"), (2001, r"ClearType in Windows XP")), part=PART, said="Chapter five. Text on screens.")

    def outlines(self):
        head = label(r"A letter is a curve", font_size=36).to_edge(UP, buff=0.3)
        word = Glyphs("Job", font="DejaVu Serif", font_size=200).move_to([-3.4, 0.1, 0])
        word.set_fill(opacity=0).set_stroke(WHITE, 2.5)
        anchors, handles = VGroup(), VGroup()
        for g in word:
            P = g.points
            for k in range(0, len(P) - 3, 4):
                p0, p1, p2, p3 = P[k:k + 4]
                anchors.add(Dot(p0, radius=0.04, color=DATA))
                chord = p3 - p0
                n = np.linalg.norm(chord)
                off = [abs(chord[0] * (q - p0)[1] - chord[1] * (q - p0)[0]) for q in (p1, p2)]
                bent = n > 1e-6 and max(off) / n > 0.02
                if bent:      # straight pieces have their handles on the line: show only the curved ones
                    handles.add(Line(p0, p1, color=HEAD, stroke_width=1), Line(p3, p2, color=HEAD, stroke_width=1),
                                Dot(p1, radius=0.03, color=HEAD), Dot(p2, radius=0.03, color=HEAD))
        # a coarse pixel grid over the word; a pixel is on when its centre lies inside the outline
        cell = 0.24
        x0, x1 = word.get_left()[0] - 0.1, word.get_right()[0] + 0.1
        y0, y1 = word.get_bottom()[1] - 0.1, word.get_top()[1] + 0.1
        nx, ny = int((x1 - x0) / cell) + 1, int((y1 - y0) / cell) + 1
        grid, lit = VGroup(), VGroup()
        for i in range(nx):
            for j in range(ny):
                cx, cy = x0 + (i + 0.5) * cell, y0 + (j + 0.5) * cell
                sq = Square(cell, stroke_color=GREY_D, stroke_width=0.8).move_to([cx, cy, 0])
                grid.add(sq)
                if any(_inside(g.points, cx, cy) for g in word):
                    lit.add(Square(cell, stroke_width=0, fill_color=YES, fill_opacity=0.55).move_to([cx, cy, 0]))
        notes = VGroup(
            wrapped_label(r"a font stores each letter as an \textbf{outline}: \ closed paths of B\'ezier curves, \ "
                          r"pinned by anchor points \ (blue) \ on the curve and pulled by control points \ "
                          r"(yellow) \ off it", 5.6, font_size=20, color=WHITE),
            wrapped_label(r"TrueType \ (Apple, \ 1991) \ uses quadratic curves, \ PostScript and OpenType CFF "
                          r"cubic ones; \ either scales to any size", 5.6, font_size=20, color=GREY_A),
            wrapped_label(r"to draw it, \ ask of each pixel: \ is its centre inside? \ \ Count the outline's "
                          r"crossings of a ray from the centre, \ each decided by Part 22's orientation test; \ "
                          r"Part 51 rasterizes triangles the same way", 5.6, font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.7, 0.1, 0])
        cap = label(r"DejaVu Serif, \ as Manim stores it: \ cubic curves", font_size=17, color=GREY_B).next_to(
            word, DOWN, buff=0.45)
        with self.voiceover(
            
            "A letter begins as a shape, not as pixels. <bookmark mark='a'/> A font stores its outline: closed "
            "loops of Bézier curves, held by points on the curve, and pulled towards points off it. <bookmark "
            "mark='b'/> TrueType, from Apple in 1991, uses quadratic curves, and PostScript cubic ones. Either "
            "way, one outline does for every size. <bookmark mark='c'/> To draw it, lay a grid of pixels on top, "
            "and ask of each one: is its centre inside? Send a ray out from the centre, and count how often it "
            "crosses the outline, with Part 22's orientation test. An odd number means inside. Part 51 fills "
            "triangles the same way."
        ) as vo:
            self.play(FadeIn(head), Create(word), FadeIn(cap), run_time=2)
            vo.wait_until("a")
            self.play(FadeIn(anchors), FadeIn(handles), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeOut(handles), FadeOut(anchors), FadeIn(grid), FadeIn(notes[2]))
            self.play(LaggedStart(*[FadeIn(s) for s in lit], lag_ratio=0.01), run_time=2.5)
        self.wait(0.4)
        self.clear_scene()

    def raster(self):
        g = load("glyph")
        rows = {(r["px"], r["mode"]): r for r in g["rows"]}
        sizes = sorted({r["px"] for r in g["rows"]})
        head = label(r"\texttt{Job}, \ rasterized by FreeType", font_size=36).to_edge(UP, buff=0.3)
        h = 1.3
        cols = []
        for px in sizes:
            cells = Group(label(rf"{px} px", font_size=21, color=HEAD))
            for mode, color in (("mono", NO), ("antialiased", YES)):
                r = rows[(px, mode)]
                img = ImageMobject(str(ROOT / r["png"]))
                img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
                img.stretch_to_fit_height(h)
                img.stretch_to_fit_width(h * r["w"] / r["h"])
                frame = SurroundingRectangle(img, buff=0.0, color=GREY_D, stroke_width=1.2)
                lv = label(rf"{r['w']} $\times$ {r['h']} pixels, \ {r['grey_levels']} levels", font_size=17,
                           color=color)
                cells.add(Group(img, frame, lv.next_to(img, DOWN, buff=0.1)))
            cells.arrange(DOWN, buff=0.22)
            cols.append(cells)
        cols = Group(*cols).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).next_to(head, DOWN, buff=0.35).shift(
            RIGHT * 0.6)
        names = VGroup(label(r"one bit \\ per pixel", font_size=19, color=NO),
                       label(r"grey \\ levels", font_size=19, color=YES))
        names[0].next_to(cols[0][1][0], LEFT, buff=0.3)
        names[1].next_to(cols[0][2][0], LEFT, buff=0.3)
        lines = VGroup(
            wrapped_label(r"each picture enlarged so its pixels show; \ DejaVu Serif, \ drawn by FreeType through "
                          r"Python's imaging library", 12.4, font_size=19, color=GREY_A),
            wrapped_label(r"\textbf{antialiasing}: \ a pixel's grey is the share of it the outline covers, \ so an "
                          r"edge that falls a third of the way across a pixel still shows where it is", 12.4,
                          font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.3)
        lo, hi = rows[(sizes[0], "antialiased")], rows[(sizes[-1], "antialiased")]
        with self.voiceover(
            "Here is the word Job, drawn by FreeType, the open-source rasterizer, at four sizes. "
            f"<bookmark mark='a'/> With one bit per pixel, each pixel is on or off. At {sizes[0]} pixels the whole "
            f"word gets {lo['w']} by {lo['h']} of them, and the curves turn into staircases. <bookmark mark='b'/> "
            "Antialiasing lets a pixel be partly on: its grey is the share of it the outline covers, so an edge a "
            "third of the way across a pixel still shows where it is. <bookmark mark='c'/> The small word uses "
            f"{lo['grey_levels']} levels of grey, the large one {hi['grey_levels']}. At eight pixels a stroke is "
            "about one pixel wide, and where it lands matters."
        ) as vo:
            self.play(FadeIn(head), *[FadeIn(c[0]) for c in cols], FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(*[FadeIn(c[1]) for c in cols], FadeIn(names[0]))
            vo.wait_until("b")
            self.play(*[FadeIn(c[2][:2]) for c in cols], FadeIn(names[1]), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(*[FadeIn(c[2][2]) for c in cols])
        self.wait(0.4)
        self.clear_scene()

    def hinting(self):
        self.ask(r"Three stems, each $1.4$ px wide, at different offsets. \\ Unhinted, they render...",
                 [r"identical and crisp", r"blurred, and different"], 1,
                 say="Three identical stems, each one point four pixels wide, start at different fractions of a pixel. How do they render without hinting?",
                 reveal="Blurred, and each one differently. Hinting snaps them to the grid.")
        head = label(r"Hinting: \ fitting outlines to the grid", font_size=36).to_edge(UP, buff=0.3)
        width, starts, n = 1.4, (1.3, 4.0, 6.7), 10          # three equal stems, an illustrative 10-pixel row
        cell = 0.5

        def coverage(stems):
            return [sum(max(0.0, min(i + 1, s + w) - max(i, s)) for s, w in stems) for i in range(n)]
        raw = [(s, width) for s in starts]
        snapped = [(float(round(s)), float(round(width))) for s in starts]

        def panel(stems, title, color, y):
            strip = _pixel_row(coverage(stems), -5.9, y, cell=cell)
            outl = VGroup(*[Rectangle(width=w * cell, height=3 * cell, stroke_color=color, stroke_width=2.5)
                            .move_to([-5.9 + (s + w / 2) * cell, y - cell, 0]) for s, w in stems])
            t = label(title, font_size=20, color=color).next_to(strip, UP, buff=0.12).align_to(strip, LEFT)
            vals = VGroup(*[label(f"{c:.1f}", font_size=16, color=GREY_B).move_to(
                [-5.9 + (i + 0.5) * cell, y - 2.75 * cell, 0]) for i, c in enumerate(coverage(stems))])
            return VGroup(strip, outl, t, vals)
        top = panel(raw, r"as drawn: \ three stems 1.4 pixels wide", NO, 1.85)
        bot = panel(snapped, r"hinted: \ each snapped to whole pixels", YES, -0.75)
        ill = note(r"illustrative \ (coverage shown under each pixel)", font_size=16).next_to(bot, DOWN, buff=0.15
                                                                                          ).align_to(bot, LEFT)
        notes = VGroup(
            wrapped_label(r"the same stem looks sharp, \ smeared or lopsided depending on where it falls", 5.6,
                          font_size=20, color=NO),
            wrapped_label(r"TrueType fonts carry \textbf{hinting} programs, \ bytecode for a small stack machine "
                          r"in the rasterizer, \ that move outline points onto pixel boundaries at each size; \ "
                          r"FreeType can also hint automatically", 5.6, font_size=20, color=WHITE),
            wrapped_label(r"it matters most where it is hardest: \ at 8 to 12 pixels a stem is one pixel, \ and a "
                          r"tenth of a pixel moves it; \ on dense screens it matters less", 5.6, font_size=20,
                          color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([3.7, 0.2, 0])
        with self.voiceover(
            
            "Greys alone don't make small text sharp. <bookmark mark='a'/> Here are three identical stems, like "
            "the legs of an m, each one and four tenths of a pixel wide. One is a smear over two pixels, one is "
            "solid on one side, and one spreads over three. They're the same, and they look different. <bookmark "
            "mark='b'/> Hinting puts that right. A TrueType font carries little programs, which nudge the outline "
            "onto the edges of the pixels at each size, so that every stem comes out one crisp pixel wide. "
            "<bookmark mark='c'/> It matters most at eight to twelve pixels, and much less on today's dense "
            "screens."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(top[0]), Create(top[1]), FadeIn(top[2]), FadeIn(top[3]), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(TransformFromCopy(top[1], bot[1]), FadeIn(bot[0]), FadeIn(bot[2]), FadeIn(bot[3]),
                      FadeIn(ill), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.4)
        self.clear_scene()

    def subpixel(self):
        head = label(r"Subpixel rendering", font_size=36).to_edge(UP, buff=0.3)
        cell, n, x0 = 0.9, 5, -6.0
        stem = (1 + 1 / 3, 1.0)                        # a one-pixel stem starting a third of the way into pixel 1
        rgb = ("#FF3B30", "#34C759", "#2F7BFF")

        def lcd(y, sub):
            g = VGroup()
            for i in range(n):
                for k in range(3):
                    a, b = i + k / 3, i + (k + 1) / 3
                    cov = max(0.0, min(b, stem[0] + stem[1]) - max(a, stem[0])) * 3
                    if not sub:      # whole-pixel antialiasing: all three stripes share the pixel's coverage
                        cov = max(0.0, min(i + 1, stem[0] + stem[1]) - max(i, stem[0]))
                    g.add(Rectangle(width=cell / 3, height=cell * 1.6, stroke_width=0, fill_color=rgb[k],
                                    fill_opacity=0.12 + 0.85 * cov).move_to([x0 + (i + (k + 0.5) / 3) * cell, y, 0]))
                g.add(Rectangle(width=cell, height=cell * 1.6, stroke_color=GREY_C, stroke_width=1.5).move_to(
                    [x0 + (i + 0.5) * cell, y, 0]))
            return g
        whole = lcd(1.3, False)
        sub = lcd(-1.1, True)
        outl = VGroup(*[Rectangle(width=stem[1] * cell, height=cell * 1.8, stroke_color=WHITE, stroke_width=2.5)
                        .move_to([x0 + (stem[0] + stem[1] / 2) * cell, y, 0]) for y in (1.3, -1.1)])
        t1 = label(r"whole pixels: \ two dim greys \ (equal stripes)", font_size=20, color=NO).next_to(
            whole, UP, buff=0.15).align_to(whole, LEFT)
        t2 = label(r"stripes: \ the edge placed to a third of a pixel", font_size=20, color=YES).next_to(
            sub, UP, buff=0.15).align_to(sub, LEFT)
        ill = note(r"illustrative \ (one LCD row, \ red, \ green, \ blue stripes)", font_size=16).next_to(
            sub, DOWN, buff=0.2).align_to(sub, LEFT)
        notes = VGroup(
            wrapped_label(r"each LCD pixel is three stripes; \ light them separately and the horizontal resolution "
                          r"triples", 5.4, font_size=20, color=WHITE),
            wrapped_label(r"Microsoft's \textbf{ClearType}, \ shipped in Windows XP \ (2001); \ a filter spreads "
                          r"each edge over neighbouring stripes to tame the colour fringes", 5.4, font_size=20,
                          color=YES),
            wrapped_label(r"it must know the stripe order: \ rotate a tablet, \ or change the screen, \ and it is "
                          r"wrong; \ Apple turned it off in macOS in 2018, \ when dense screens made it unnecessary",
                          5.4, font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([3.8, 0.1, 0])
        with self.voiceover(
            "A liquid-crystal pixel is really three stripes: red, green and blue. <bookmark mark='a'/> Treat the "
            "pixel as a unit, and a stem starting a third of the way in becomes two dim greys. <bookmark mark='b'/> "
            "Light the stripes one by one, and the edge can be placed to a third of a pixel: the horizontal "
            "resolution triples. <bookmark mark='c'/> "
            "Microsoft shipped this as ClearType in Windows XP, with a filter that spreads each edge across "
            "neighbouring stripes to hide the colour fringes. <bookmark mark='d'/> It needs to know the stripe order, "
            "so rotating a tablet breaks it; once screens were dense enough, Apple turned it off in macOS, in 2018."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(whole), Create(outl[0]), FadeIn(t1))
            vo.wait_until("b")
            self.play(FadeIn(sub), Create(outl[1]), FadeIn(t2), FadeIn(ill), FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(notes[1]))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]))
        self.wait(0.4)
        self.clear_scene()



_ = (BG, DATA, KERN, LAM)
