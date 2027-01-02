from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (fit_right, BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, wang, wang_grid,
                                   words)


class Tiles(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.wang_()
        self.computing()
        self.hat()

    def way_in(self):
        with self.voiceover(
            "Wallpaper is printed with a roller. One turn makes a strip of flowers, and the next turn makes the "
            "same flowers again. <bookmark mark='a'/> So a small roller can cover a whole house. <bookmark "
            "mark='b'/> In 1961 the logician Hao Wang guessed that every set of tiles that can cover a floor can "
            "do it like that, by repeating. <bookmark mark='c'/> He was wrong. There can be a computer hiding in "
            "the floor."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("repeat"), r"the same flowers, every turn"),
                B.Panel(picture("house"), r"a small roller, a whole house"),
                B.Panel(picture("tiles > repeat"), r"can every floor repeat?"),
                B.Panel(B.row(B.pic('tiles', 2.6), B.say_('='), D.chip(2.0), buff=0.6), r"a computer in the floor"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Tiling the plane", r"Can a finite set of tiles hide a computer?", lit=(1961, 2023), extra=((1961, r"Wang"), (1966, r"Berger"), (2023, r"the hat")), part=PART, said="Chapter six. Tiling the plane.")

    def wang_(self):
        self.ask(r"Eleven Wang tiles. \\ Can they tile the plane, but never periodically?", [r"impossible", r"yes"], 1,
                 say="Could a set of tiles cover the whole plane, but never in a repeating pattern?",
                 reveal="Yes. Jeandel and Rao's eleven tiles do exactly that, and eleven is the minimum.")
        t = load("tiles")
        head = label(r"Wang tiles", font_size=34).to_edge(UP, buff=0.3)
        tiles = VGroup(*[VGroup(wang(tt, 0.55), mono(str(i), 14, GREY_B)) for i, tt in enumerate(t["tiles"])])
        for g in tiles:
            g[1].next_to(g[0], DOWN, buff=0.06)
        tiles.arrange(RIGHT, buff=0.12).next_to(head, DOWN, buff=0.35)
        g12 = next(r for r in t["rects"] if r["n"] == 12)["grid"]
        grid = wang_grid(t["tiles"], g12, s=0.26).next_to(tiles, DOWN, buff=0.4).to_edge(LEFT, buff=0.8)
        rows = [[f"{r['n']} $\\times$ {r['n']}", words(r["nodes"]), (r"$<0.001$ s" if r["seconds"] < 0.001 else f"{r['seconds']:.3f} s")] for r in t["rects"]]
        tab = grid_table([r"square", r"tiles tried", r"time"], rows, widths=[1.8, 2.2, 1.4], row_h=0.36, font_size=19,
                         mono_cols=(), colors=[[WHITE, DATA, GREY_A]] * len(rows))
        tab.next_to(grid, RIGHT, buff=0.6).align_to(grid, UP)
        notes = VGroup(
            label(r"rules: \ no rotations; \ touching edges must match in colour", font_size=20, color=WHITE),
            flush('DFS: 62 completed refutations, 2 cutoffs; \\\\ independent row DAGs exclude ALL heights at widths 1--8', font_size=20, color=NO),
            label('Jeandel--Rao: five-color set T; full-plane aperiodicity theorem; minimum among oriented Wang squares', font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(tab, DOWN, buff=0.35).align_to(tab, LEFT)
        fit_right(notes)
        with self.voiceover(
            
            "These are Wang's tiles, squares with coloured edges. <bookmark mark='a'/> You may not turn them, and "
            "edges that touch must match. Can they cover the whole plane? <bookmark mark='b'/> Our program fills "
            "larger and larger squares with them, and it manages every one we tried. <bookmark mark='c'/> But do "
            "they ever repeat? We looked for a block that could be stamped again and again. For any block up to "
            "eight wide, however tall, we can prove there is none. <bookmark mark='d'/> That's as far as our "
            "computer goes. The theorem that they never repeat is Jeandel and Rao's. And eleven is the fewest: no "
            "smaller set of Wang tiles does this."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(x) for x in tiles], lag_ratio=0.08))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(x) for x in grid], lag_ratio=0.003), FadeIn(VGroup(*tab.cells[0])),
                      FadeIn(tab.rule), LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2),
                      run_time=3.0)
            vo.wait_until("c")
            self.play(FadeIn(notes[1]))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def computing(self):
        head = label(r"Why tiling is undecidable", font_size=34).to_edge(UP, buff=0.35)
        rows_ = ["#q10#", "#1p0#", "#10a#"]
        cw = 0.55
        grid = VGroup()
        for r, s in enumerate(rows_):
            for c, ch in enumerate(s):
                sq = Square(side_length=cw, stroke_color=GREY_B, stroke_width=1.2).move_to(
                    [-5.4 + c * cw, 1.4 - r * cw, 0])
                if ch in "qpa":
                    sq.set_fill(HEAD, 0.45)
                grid.add(VGroup(sq, mono(ch, 20, WHITE).move_to(sq)))
        gl = label(r"row $t$ = the tape at time $t$", font_size=19, color=GREY_A).next_to(grid, DOWN, buff=0.15)
        lines = VGroup(
            label(r"make one tile per (symbol, state) cell of a Turing machine's tableau:", font_size=21, color=WHITE),
            flush(r"the colours on each tile's top and bottom force the next row \\ to be the machine's next step",
                  font_size=21, color=DATA),
            label('full-plane reduction ALSO needs hierarchical forcing of initialized computations at all scales', font_size=21, color=NO),
            label(r"Berger \ (1966): \ tiling is undecidable; \ his proof needed an \textbf{aperiodic} set: \ 20,426 "
                  r"tiles", font_size=21, color=HEAD),
            label(r"then Robinson \ (1971), \ Penrose \ (1974, \ two shapes), \ Kari and Culik \ (13), \ "
                  r"Jeandel--Rao \ (11)", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(grid, RIGHT, buff=0.6).align_to(grid, UP)
        fit_right(lines)
        with self.voiceover(
            
            "How do you hide a computer in a floor? <bookmark mark='a'/> Let each row of tiles be a computer's "
            "memory at one moment, and the row below it the next moment. <bookmark mark='b'/> The colours see to "
            "it that each row really does follow from the one above. So if the machine stops, the floor can't go "
            "on. <bookmark mark='c'/> There's a catch. A floor might never start the machine at all. So the tiles "
            "must also force a start, again and again, at every size. <bookmark mark='d'/> In 1966 Robert Berger "
            "found out how. He needed twenty thousand, four hundred and twenty-six different tiles, and they "
            "never repeat. <bookmark mark='e'/> Others brought that down, step by step, to the eleven you've "
            "seen."
        ) as vo:
            self.play(FadeIn(head), FadeIn(grid), FadeIn(gl))
            for mk, ln in zip("abcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def hat(self):
        h = load("hat")
        P = np.array(h["P"])
        head = label(r"2023: \ one tile, \ the hat", font_size=34).to_edge(UP, buff=0.35)
        sc = 0.62
        poly = Polygon(*[np.array([x * sc, y * sc, 0]) for x, y in P], color=HEAD, stroke_width=3).set_fill(HEAD, 0.35)
        poly.move_to(LEFT * 4.2 + DOWN * 0.2)
        lines = VGroup(
            flush(r"Smith, \ Myers, \ Kaplan and Goodman-Strauss \ (2023): \\ a single shape that tiles the "
                  r"plane, \ and only aperiodically", font_size=21, color=HEAD),
            flush(rf"13 vertices, \ 8 kites of the hexagonal grid: \\ area {h['area']:.3f} \ $= 8\sqrt3$",
                  font_size=21, color=WHITE),
            flush(r"it needs its mirror image too; \\ the ``spectre'' \ (May 2023) \ does without", font_size=21,
                  color=LAM),
            flush(r"David Smith, \ a retired print technician, \\ found it by hand, \ playing with shapes",
                  font_size=21, color=GREY_A),
            flush(r"the einstein problem, \ open since Berger: \\ one stone, \ no period", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(poly, RIGHT, buff=0.8)
        fit_right(lines)
        with self.voiceover(
            "The sequence ended in 2023, with an amateur. <bookmark mark='a'/> David Smith, a retired print technician "
            "who played with shapes, found a single tile that covers the plane, but only aperiodically. With Joseph "
            "Myers, Craig Kaplan and Chaim Goodman-Strauss he proved it. <bookmark mark='b'/> It is called the hat: "
            "thirteen vertices, eight kites cut from a hexagonal grid. <bookmark mark='c'/> The hat needs reflected "
            "copies as well; two months later the same team found the spectre, which does not. <bookmark mark='d'/> "
            "It answered the einstein problem, German for one stone, which had been open since Berger's aperiodic "
            "sets. <bookmark mark='e'/> And it is still true that no algorithm can tell, for an arbitrary finite set "
            "of tiles, whether it covers the plane."
        ) as vo:
            self.play(FadeIn(head), DrawBorderThenFill(poly), run_time=2.0)
            for mk, ln in zip("abcde", [lines[0], lines[1], lines[2], lines[4], lines[3]]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
