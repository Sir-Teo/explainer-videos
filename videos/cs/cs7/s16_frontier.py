from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs7.common import (chapter, BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, box, fmt,
                                  load, mono)


class Frontier(WatchScene):
    """The research tier (videos/cs/SYLLABUS.md 1.1): how close do predictors come to the limit of what history can
    tell them, and what can a perceptron never learn?"""

    def construct(self):
        self.card()
        self.way_in()
        self.storage()
        self.mixing()
        self.xor()
        self.now()

    def way_in(self):
        with self.voiceover(
            "Play rock, paper, scissors against a friend for long enough, and you may start to win. People have "
            "habits. <bookmark mark='a'/> Play against a coin, and you never will. A coin has no habits. "
            "<bookmark mark='b'/> But when you're losing, how do you know which one you're up against? <bookmark "
            "mark='c'/> Maybe there's no pattern. Or maybe there is one, and you haven't looked far enough back."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('hand', 2.3), B.pic('snip', 2.3), Dot(radius=0.9, color='#8E9AAD'), buff=1.0), r"people have habits"),
                B.Panel(B.row(D.coin(1.2), B.say_(r'?', '#FFD166', 150), buff=0.9), r"a coin has none"),
                B.Panel(B.row(D.person(2.3), B.say_(r'or', GREY_A, 80), D.coin(1.0), B.say_(r'?', '#FFD166', 140), buff=0.7), r"which one are you up against?"),
                B.Panel(B.row(D.magnifier(1.2), pix.cells((1, 0, 1, 1, 0, 0, 1), side=0.95, size=60), buff=0.6), r"look further back?"),
            ])
        self.clear_scene()

    def card(self):
        chapter(self, 15, r"Frontier: \ the limits of prediction", r"How good could a branch predictor be?", lit=(1991, 1996, 2016, 2020), extra=((1991, r"Wall's limits of ILP"), (1996, r"prediction as compression"), (2016, r"TAGE-SC-L"), (2020, r"BranchNet")))

    # ------------------------------------------------------------------
    def storage(self):
        _fr = load("frontier")
        card = self.predict(r"An ideal predictor with unlimited memory \\ on the Job's branches: \\ how often right?",
                            [r"about 95\%", rf"about {100 * _fr['ppm']['accuracy']:.1f}\%", r"100\%"],
                            narration="Give a predictor unlimited memory, every history length at once. On the Job's "
                                      "branches, how often can it be right?")
        self.park(card)
        self.expect(card, 1, narration=f"{100 * _fr['ppm']['accuracy']:.1f} percent: some branches depend on the "
                                       "text itself, and no history can know it.")
        d = load("frontier")
        two = load("predictors")["table"]["the Job, chapter 1"]["rows"]["2-bit"]["accuracy"]
        head = label('One trace: empirical accuracy versus nominal table payload', font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[-1, 3, 1], y_range=[91, 98, 1], x_length=7.4, y_length=4.4, tips=False,
                  axis_config={"color": GREY_C, "font_size": 18}).move_to(LEFT * 1.6 + DOWN * 0.3)
        ax.y_axis.add_numbers(list(range(92, 99, 2)), font_size=18, num_decimal_places=0)
        xt = VGroup(*[label(t, font_size=18, color=GREY_B).next_to(ax.c2p(k, 91), DOWN, buff=0.15)
                      for k, t in zip(range(-1, 4), (r"0.1", r"1", r"10", r"100", r"1000"))])
        xl = note('nominal table payload, KiB (log scale)', font_size=20).next_to(xt, DOWN, buff=0.12)
        yl = note(r"the Job's branches predicted right, \ \%", font_size=20).next_to(ax, UP, buff=0.1).align_to(ax,
                                                                                                          LEFT)
        lg = np.log10
        tage = d["tage"]
        tpts = [ax.c2p(lg(r["kb"]), 100 * r["accuracy"]) for r in tage]
        tline = VMobject(color=YES, stroke_width=3).set_points_as_corners(tpts)
        tdots = VGroup(*[Dot(p, radius=0.06, color=YES) for p in tpts])
        tl = label(r"TAGE \ (ours, simplified)", font_size=20, color=YES).next_to(tpts[3], UP + LEFT, buff=0.1)
        per = d["perceptron"]
        ppts = [ax.c2p(lg(r["kb"]), 100 * r["accuracy"]) for r in per]
        pline = VMobject(color=FUNC, stroke_width=3).set_points_as_corners(ppts)
        pdots = VGroup(*[Dot(p, radius=0.06, color=FUNC) for p in ppts])
        pl = label(r"perceptron", font_size=20, color=FUNC).next_to(ppts[-1], DOWN, buff=0.15)
        tb = Dot(ax.c2p(lg(0.25), 100 * two), radius=0.07, color=GREY_A)
        tbl = label(r"2-bit", font_size=18, color=GREY_A).next_to(tb, UP, buff=0.1)
        top = 100 * d["ppm"]["accuracy"]
        ppm = DashedLine(ax.c2p(-1, top), ax.c2p(3, top), color=HEAD, stroke_width=2.5)
        ppml = label(rf"growing context tables, max $h=64$ (PPM): \ {top:.1f}\%", font_size=20, color=HEAD).next_to(
            ax.c2p(3, top), UP, buff=0.1).align_to(ax.c2p(3, top), RIGHT)
        side = VGroup(
            flush('table payload estimates exclude history, \\\\ validity and implementation overhead',
                  font_size=20, color=GREY_A),
            label(rf"the Job: \ {100 * (1 - two):.1f}\% wrong $\to$ {100 * (1 - tage[2]['accuracy']):.1f}\% "
                  rf"$\to$ {100 - top:.1f}\%", font_size=20, color=COST),
            flush('this tested perceptron plateaus; \\\\ size alone does not establish its cause', font_size=20, color=FUNC),
            flush('one trace, online training; \\\\ compare algorithms, not an absolute ceiling', font_size=18, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.3).shift(DOWN * 0.2)
        with self.voiceover(
            
            
            "How good can a predictor get? We tried several on one program. So this is an experiment, not a law "
            "of nature. <bookmark mark='a'/> One chapter of the Job gives us about a quarter of a million "
            "branches. The simple two-bit table is the one to beat. <bookmark mark='b'/> Our small TAGE gets "
            "better as we give it more memory. <bookmark mark='c'/> The perceptron hardly changes at the sizes we "
            "tried. <bookmark mark='d'/> The dashed line is another method, one that's allowed to remember as "
            "much as it likes. It does better still. But it's a different algorithm, so we can't put that down to "
            "memory alone. And the mistakes it still makes might not be impossible to avoid."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(xl), FadeIn(yl), FadeIn(side[0]))
            self.play(FadeIn(tb), FadeIn(tbl))
            vo.wait_until("b")
            self.play(Create(tline), FadeIn(tdots), FadeIn(tl), run_time=2.0)
            vo.wait_until("c")
            self.play(Create(pline), FadeIn(pdots), FadeIn(pl), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(Create(ppm), FadeIn(ppml))
            self.play(FadeIn(side[1]), FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def mixing(self):
        d = load("frontier")
        head = label('History length and online learning on this trace', font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 32, 8], y_range=[91, 98, 1], x_length=6.6, y_length=4.2, tips=False,
                  axis_config={"color": GREY_C, "font_size": 18, "include_numbers": True}).move_to(
            LEFT * 2.6 + DOWN * 0.4)
        xl = note(r"history length $h$", font_size=20).next_to(ax, DOWN, buff=0.35)
        yl = note(r"\% right", font_size=20).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        sg = d["single"]
        on = VMobject(color=DATA, stroke_width=3).set_points_as_corners(
            [ax.c2p(r["h"], 100 * r["online"]) for r in sg])
        hi = DashedVMobject(VMobject(color=GREY_B, stroke_width=2).set_points_as_corners(
            [ax.c2p(r["h"], 100 * r["hindsight"]) for r in sg]), num_dashes=40)
        best = max(sg, key=lambda r: r["online"])
        bd = Dot(ax.c2p(best["h"], 100 * best["online"]), color=DATA, radius=0.08)
        onl = label(rf"one unlimited table per length: \ best {100 * best['online']:.1f}\% at $h = {best['h']}$",
                    font_size=18, color=DATA).move_to(ax.c2p(16, 91.5))
        hil = label('hindsight majority: offline oracle for these features', font_size=18, color=GREY_B).next_to(
            ax.c2p(32, 100 * sg[-1]["hindsight"]), LEFT, buff=0.15).shift(UP * 0.25)
        ppm = 100 * d["ppm"]["accuracy"]
        tage = 100 * d["tage"][2]["accuracy"]
        lines = VGroup(DashedLine(ax.c2p(0, ppm), ax.c2p(32, ppm), color=HEAD, stroke_width=2),
                       DashedLine(ax.c2p(0, tage), ax.c2p(32, tage), color=YES, stroke_width=2))
        ll = VGroup(label(rf"PPM, \ configured lengths up to 64: \ {ppm:.1f}\%", font_size=18, color=HEAD).next_to(
            lines[0], UP, buff=0.05),
            label(rf"TAGE, \ nominal 9 KiB: \ {tage:.1f}\%", font_size=18, color=YES).next_to(lines[1], UP, buff=0.05))
        side = VGroup(
            flush(r"long histories see sharper patterns \\ but must learn each context from scratch", font_size=20,
                  color=GREY_A),
            flush('PPM-style backoff among configured lengths, \\\\ up to 64 outcomes; context tables may grow', font_size=20, color=HEAD),
            flush('probabilistic prediction relates to code length; \\\\ entropy is not directly an accuracy ceiling', font_size=20, color=YES),
            label(rf"{fmt(d['ppm']['contexts'])} contexts stored, \ no aliasing", font_size=18, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.3).shift(DOWN * 0.1)
        with self.voiceover(
            
            
            "How far back is it worth looking? <bookmark mark='a'/> We gave each length of history its own table, "
            "and always guessed before we looked. Twelve outcomes back was best on this program. Look further, "
            "and every situation is so rare that you've hardly ever seen it before. <bookmark mark='b'/> The "
            "dashed line cheats. It has seen the whole program already, and gives the best single answer for each "
            "situation. No real predictor could do that. <bookmark mark='c'/> A smarter method tries the longest "
            "history first. If it has never seen it, it falls back to a shorter one. It goes as far as "
            "sixty-four. <bookmark mark='d'/> The same trick is used to squeeze text files. Predicting well and "
            "compressing well are close relatives."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl))
            self.play(Create(on), FadeIn(onl), run_time=2.0)
            self.play(FadeIn(bd), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(hi), FadeIn(hil), run_time=1.5)
            vo.wait_until("c")
            self.play(Create(lines[0]), FadeIn(ll[0]), FadeIn(side[1]), FadeIn(side[3]))
            vo.wait_until("d")
            self.play(Create(lines[1]), FadeIn(ll[1]), FadeIn(side[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def xor(self):
        d = load("frontier")
        head = label('XOR: no perfect fixed affine separator of two bits', font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[-1.6, 1.6, 1], y_range=[-1.6, 1.6, 1], x_length=3.6, y_length=3.6, tips=False,
                  axis_config={"color": GREY_C}).move_to(LEFT * 4.3 + UP * 0.3)
        axl = VGroup(label(r"A", font_size=22, color=GREY_B).next_to(ax.x_axis.get_right(), DOWN, buff=0.12),
                     label(r"C", font_size=22, color=GREY_B).next_to(ax.y_axis.get_top(), LEFT, buff=0.12))
        pts = VGroup()
        for a in (-1, 1):
            for c in (-1, 1):
                taken = a != c
                pts.add(Dot(ax.c2p(a, c), radius=0.14, color=YES if taken else NO))
        lines = [Line(ax.c2p(-1.6, -1.6 + 3.2 * t), ax.c2p(1.6, 1.6 - 3.2 * t), color=FUNC, stroke_width=2.5)
                 for t in (0.1, 0.5, 0.9)]
        # A shifted affine line gets three uniform XOR cases right, never all four.
        lines.append(Line(ax.c2p(-1.6, 0.6), ax.c2p(0.6, -1.6), color=HEAD, stroke_width=2.5))
        line = lines[0].copy()
        rule = MathTex(r"B = A \oplus C", font_size=34, color=HEAD).next_to(ax, UP, buff=0.25)
        cap = label('no fixed affine separator classifies all four; \\\\ best fixed line: 3/4 for uniform cases', font_size=20,
                    color=FUNC).next_to(ax, DOWN, buff=0.55)
        names = [("2-bit", GREY_B), ("perceptron", FUNC), ("gshare", DATA), ("TAGE", YES),
                 ("PPM, unlimited", HEAD)]
        bars = VGroup()
        for k, (n, c) in enumerate(names):
            v = d["parity"][n]
            y = 1.6 - 0.62 * k
            r = Rectangle(width=4.0 * v, height=0.4, stroke_width=0, fill_color=c, fill_opacity=0.7).move_to(
                [0.9 + 2.0 * v, y, 0])
            nl = label(n, font_size=20, color=c).next_to([0.8, y, 0], LEFT, buff=0.1)
            vl = label(rf"{100 * v:.0f}\%", font_size=20, color=GREY_A).next_to(r, RIGHT, buff=0.1)
            bars.add(VGroup(nl, r, vl))
        bh = label(r"branch B of the parity benchmark, \% right", font_size=20, color=GREY_A).next_to(
            bars, UP, buff=0.25)
        fix = VGroup(
            label("piecewise-linear: path-selected functions; \\\\ multiperspective: hashed history features (Jim\\'enez, 2005, 2016)", font_size=20, color=GREY_A),
            label('TAGE-SC-L (Seznec, 2016): TAGE + statistical corrector + loop predictor; \\\\ components, not necessarily three serial hardware stages', font_size=20, color=YES),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            
            "Here's a pattern that a perceptron can never learn. <bookmark mark='a'/> Branch B is taken when "
            "exactly one of two earlier branches was taken. Draw it, and the taken cases sit on opposite corners. "
            "<bookmark mark='b'/> A perceptron can only draw one straight line. Try it. Wherever you put the "
            "line, at least one corner is on the wrong side. The best it can do is three out of four. <bookmark "
            "mark='c'/> In our run it did worse than that: about forty-nine percent, no better than a coin. "
            "<bookmark mark='d'/> So researchers give it more to work with. They mix in the path that led here, "
            "or several kinds of history at once."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(axl))
            self.play(FadeIn(pts), Write(rule))
            vo.wait_until("b")
            self.play(Create(line))
            for ln in lines[1:]:
                self.play(Transform(line, ln), run_time=0.8)
            self.play(FadeIn(cap))
            wrong = SurroundingRectangle(pts[3], buff=0.08, color=HEAD)
            three = label(r"3/4 right: one wrong corner", font_size=18, color=HEAD).next_to(ax, DOWN, buff=0.15)
            self.play(Create(wrong), FadeIn(three), run_time=0.6)
            vo.wait_until("c")
            self.play(FadeIn(bh), LaggedStart(*[AnimationGroup(FadeIn(b[0]), GrowFromEdge(b[1], LEFT), FadeIn(b[2]))
                                                for b in bars], lag_ratio=0.3), run_time=2.5)
            vo.wait_until("d")
            self.play(FadeIn(fix[0]))
            self.play(FadeIn(fix[1]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def now(self):
        with self.voiceover(
            
            
            "Where is there still something to win? <bookmark mark='a'/> Look at which branches cause the "
            "mistakes. Often it's just a few. If what they depend on is truly random, no history will help. "
            "<bookmark mark='b'/> In 2020 a project called BranchNet trained neural networks in advance on those "
            "few stubborn branches, and let an ordinary predictor handle the rest. <bookmark mark='c'/> Big "
            "programs have another problem: so many branches that the predictor runs out of room. <bookmark "
            "mark='d'/> And there's a trap. If you test on the same data you trained on, a predictor can simply "
            "learn the answers by heart. So keep some chapters back, and don't look at them until the end."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("two_paths", 2.4), D.magnifier(1.0), pix.math("?", HEAD, 180), buff=0.8), r"which branches are still hard?", HEAD),
                B.Panel(B.bars([(9, "", "", NO), (6, "", "", NO), (1, "", "", GREY_B), (0.8, "", "", GREY_B), (0.6, "", "", GREY_B), (0.5, "", "", GREY_B), (0.4, "", "", GREY_B)], 2.4, 0.8), r"find the few that miss the most (schematic)", GREY_A),
                B.Panel(B.row(B.pic("neuron", 2.2), pix.math("+", GREY_A, 130), D.chip(2.2), buff=0.7), r"BranchNet, 2020: a network trained in advance", DATA),
                B.Panel(B.row(B.pic("code_page", 2.2), B.pic("code_page", 2.2), B.pic("code_page", 2.2), B.arrow(), D.chip(1.5), buff=0.4), r"huge programs crowd the predictor's memory", CTRL),
                B.Panel(B.row(B.named(D.book(1.6, DATA), r"to train on", DATA, 52), pix.math(r"\neq", NO, 130), B.named(D.book(1.6, YES), r"to test on", YES, 52), buff=0.9), r"and test on chapters it has never seen", HEAD),
            ])
        self.clear_scene()
