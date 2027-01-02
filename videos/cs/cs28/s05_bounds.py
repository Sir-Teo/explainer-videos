from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs28.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, words)


class Bounds(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.plane()
        self.golay()

    def way_in(self):
        with self.voiceover(
            "It's a hot day, and people are putting towels on a beach. Everybody wants some space around them. "
            "<bookmark mark='a'/> The more space they want, the fewer towels fit. <bookmark mark='b'/> You can "
            "measure the beach and say: there's no room for more than this many. <bookmark mark='c'/> But a real "
            "crowd always leaves gaps. So what's the best way to lay them out? For messages, people have been "
            "trying to find that out for seventy years."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("sun",2.2) if 0 else D.sun(2.0),pix.grid([[1,0,1,0,1],[0,0,0,0,0],[1,0,1,0,1]],on="#FFD166",side=0.7),buff=0.9), r"space around every towel"),
                B.Panel(B.row(pix.grid([[1,0,1,0,1],[0,0,0,0,0],[1,0,1,0,1]],on="#FFD166",side=0.6),B.arrow(),pix.grid([[1,0,0,0,1],[0,0,0,0,0],[0,0,1,0,0]],on="#FFD166",side=0.6),buff=0.6), r"more space, fewer towels"),
                B.Panel(picture("ruler"), r"there is a limit"),
                B.Panel(B.people(6,"#9CA3AF",h=1.3,cols=3), r"but how close can you get?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"How good can a code be?", r"How much rate must each unit of distance cost?", lit=(1949, 1977), extra=((1949, r"Golay"), (1957, r"Gilbert--Varshamov"),
                                                     (1977, r"MRRW")), part=PART, said="Chapter four. How good can a code be?")

    def plane(self):
        self.ask(r"Random codes reach the Gilbert--Varshamov bound. \\ Does any known long binary family beat them?",
                 [r"yes", r"nobody knows"], 1,
                 say="Random codes meet the Gilbert-Varshamov bound. Does any explicit family of long binary codes do better?",
                 reveal="Nobody knows, since the 1950s.")
        b = load("bounds")
        head = label(r"The rate--distance plane", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 0.52, 0.1], y_range=[0, 1.02, 0.25], x_length=6.2, y_length=4.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.5).to_edge(
            LEFT, buff=1.0)
        xt = VGroup(*[label(f"{x:g}", font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (0.1, 0.2, 0.3, 0.4, 0.5)])
        yt = VGroup(*[label(f"{y:g}", font_size=15, color=GREY_A).next_to(ax.c2p(0, y), LEFT, buff=0.08)
                      for y in (0.25, 0.5, 0.75, 1.0)])
        xl = label(r"relative distance $\delta = d/n$", font_size=17, color=GREY_A).next_to(ax, DOWN, buff=0.35)
        yl = label(r"rate $R = k/n$", font_size=17, color=GREY_A).rotate(PI / 2).next_to(ax, LEFT, buff=0.45)
        ds = b["delta"]

        def curve(name, color, width=3):
            pts = [ax.c2p(d, v) for d, v in zip(ds, b["curves"][name]) if d <= 0.5]
            return VMobject(color=color, stroke_width=width).set_points_as_corners(pts)
        sing = curve("singleton", GREY_B, 2)
        ham = curve("hamming", HEAD)
        mrrw = curve("mrrw", NO)
        gv = curve("gv", YES)
        best = [min(h, m) for h, m in zip(b["curves"]["hamming"], b["curves"]["mrrw"])]
        band = Polygon(*[ax.c2p(d, u) for d, u in zip(ds, best) if d <= 0.5],
                       *[ax.c2p(d, g) for d, g in reversed(list(zip(ds, b["curves"]["gv"]))) if d <= 0.5],
                       stroke_width=0, fill_color=LAM, fill_opacity=0.25)
        keys = VGroup(label(r"Singleton: \ $R \le 1 - \delta$", font_size=17, color=GREY_B),
                      label(r"Hamming: \ balls must fit", font_size=17, color=HEAD),
                      label(r"linear programming \ (MRRW)", font_size=17, color=NO),
                      label(r"Gilbert--Varshamov: \ achievable", font_size=17, color=YES)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.1).next_to(ax.c2p(0.5, 1.07), DOWN, buff=0).align_to(ax.c2p(0.52, 0), RIGHT)
        pts = VGroup()
        for p in b["points"]:
            if p["delta"] > 0.5:
                continue
            d = Dot(ax.c2p(p["delta"], p["R"]), radius=0.07, color=DATA)
            pts.add(VGroup(d, label(p["name"], font_size=14, color=DATA).next_to(d, RIGHT, buff=0.08)))
        notes = VGroup(
            flush(r"curves: \ asymptotic binary code families \\ blue points: \ finite examples", font_size=20, color=WHITE),
            flush(r"upper bounds on limiting rate; \\ finite codes need finite-length bounds", font_size=20, color=NO),
            flush(r"Gilbert \ (1952), \ Varshamov \ (1957): \\ \textbf{random} codes reach $1 - H(\delta)$",
                  font_size=20, color=YES),
            flush(r"the shaded gap has been open \\ for almost 70 years", font_size=20, color=LAM),
            flush(r"binary codes beating GV \\ for long lengths: \ unknown", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.7).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "Here's the beach for codes. <bookmark mark='a'/> Going right, the codewords stand further apart. "
            "Going up, you waste less of the channel. <bookmark mark='b'/> Some things are impossible, and these "
            "curves show the limits. One is the towel argument: the balls around the codewords have to fit. A "
            "cleverer one comes from McEliece, Rodemich, Rumsey and Welch. <bookmark mark='c'/> And from below, "
            "Gilbert and Varshamov showed what you can surely do. Just pick codewords at random. <bookmark "
            "mark='d'/> Between the two there's a gap, and for nearly seventy years nobody has closed it. The "
            "blue points are short codes, and these curves are only for very long ones. <bookmark mark='e'/> "
            "Nobody even knows a family of long binary codes that beats picking at random."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(sing), FadeIn(keys[0]))
            self.play(Create(ham), FadeIn(keys[1]))
            self.play(Create(mrrw), FadeIn(keys[2]), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(Create(gv), FadeIn(keys[3]), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(band), FadeIn(pts), FadeIn(notes[3]))
            vo.wait_until("e")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def golay(self):
        g = load("golay")
        head = label(r"A perfect code: \ Golay \ (1949)", font_size=34).to_edge(UP, buff=0.3)
        dist = {int(k): v for k, v in g["dist"].items()}
        vals = [dist.get(w, 0) for w in range(24)]
        bars = VGroup()
        top = max(vals)
        for w, v in enumerate(vals):
            h = 3.0 * v / top if v else 0.02
            r = Rectangle(width=0.2, height=max(h, 0.02), stroke_width=0, fill_color=DATA if v else GREY_D,
                          fill_opacity=0.9)
            r.move_to([-6.3 + 0.27 * w, -2.6 + h / 2, 0])
            bars.add(r)
        blabs = VGroup(*[label(words(v), font_size=13, color=WHITE).rotate(PI / 2).next_to(bars[w], UP, buff=0.08)
                         for w, v in enumerate(vals) if v])
        wl = VGroup(*[label(str(w), font_size=13, color=GREY_A).next_to(bars[w], DOWN, buff=0.08)
                      for w, v in enumerate(vals) if v])
        bl = label(r"codewords of each weight", font_size=17, color=GREY_A).next_to(VGroup(bars, wl), DOWN, buff=0.2)
        lines = VGroup(
            flush(r"$g(x) = x^{11} + x^{10} + x^6 + x^5 + x^4 + x^2 + 1$: \\ 12 data bits, \ 23 bits sent", font_size=21,
                  color=WHITE),
            flush(rf"we enumerated all {words(g['count'])} codewords: \\ minimum weight {g['dmin']}, \ so it corrects 3 "
                  r"errors", font_size=21, color=DATA),
            flush(rf"each ball of radius 3 holds {words(g['ball'])} words; \\ $4{{,}}096 \times 2{{,}}048 = 2^{{23}}$: "
                  r"the balls tile the space", font_size=21, color=YES),
            flush(r"nontrivial perfect binary code parameters: \\ repetition, \ Hamming, \ and Golay \ (Tiet\"av\"ainen, "
                  r"1973)", font_size=21, color=HEAD),
            flush(r"Voyager 1 and 2 sent colour images \\ from Jupiter and Saturn with its extended form", font_size=21,
                  color=LAM),
            flush(r"its 24-bit cousin builds the Leech lattice: \\ the densest packing in 24 dimensions \ (2017)",
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(head, DOWN, buff=0.5)
        lines.next_to(bars, RIGHT, buff=0.6).align_to(lines, UP)
        fit_right(lines)
        with self.voiceover(
            
            "Very rarely, the towels fit with no gaps at all. <bookmark mark='a'/> In 1949 Marcel Golay found a "
            "code that carries twelve bits in twenty-three. <bookmark mark='b'/> We listed all four thousand and "
            "ninety-six codewords. Any two of them differ in at least seven places, so it repairs any three "
            "errors. <bookmark mark='c'/> Count the words within three flips of a codeword: two thousand and "
            "forty-eight. Together those balls fill the whole space, exactly once. <bookmark mark='d'/> In 1973 "
            "it was proved that no other sizes exist, apart from the repetition and Hamming codes. <bookmark "
            "mark='e'/> A slightly longer version carried Voyager's colour pictures of Jupiter and Saturn. "
            "<bookmark mark='f'/> It also leads to the best way of packing spheres in twenty-four dimensions, and "
            "that was proved in 2017."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in bars], lag_ratio=0.04), FadeIn(wl), FadeIn(bl),
                      run_time=2.0)
            self.play(FadeIn(blabs), FadeIn(lines[1]))
            for mk, ln in zip("cdef", lines[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why does Hamming(7,4) correct one flip?", r"Each position has its own syndrome"),
             (r"What is a perfect code?", r"Its radius balls tile the whole space")],
            narration="Checkpoint. Why does Hamming's code correct any single flip? And what makes a code perfect?",
            answers_narration="Each position has its own syndrome, a column of H. And the balls around its codewords tile the "
                              "space exactly.")
