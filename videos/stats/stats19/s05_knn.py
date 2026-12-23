from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from explainer.stats.kit import learn as L
from videos.stats.stats19.common import *  # noqa: F403


class Neighbours(StatsScene):
    def construct(self):
        self.card()
        self.ask("In 100 dimensions, a point's nearest neighbour is...",
                 ["very close", "nearly as far as its farthest"], 1,
                 say="Predict like your neighbours. But in a hundred dimensions, how close is a point's nearest "
                     "neighbour?",
                 reveal="Nearly as far as its farthest. In high dimensions distances concentrate, and "
                        "neighbourhoods stop being local: the curse of dimensionality.")
        self.regions()
        self.curse_cube()
        self.distances()
        self.irrelevant()
        self.cover_hart()
        self.lessons()
        self.answer()

    def card(self):
        self.chapter(4, r"$k$-nearest neighbours", r"Predict like your neighbours, \ if you have any", part=PART, said="Chapter four. Nearest neighbours.")

    def region_map(self, ax, X, v, k, nx=36, ny=26):
        xs = np.linspace(0.6, 2.6, nx)
        ys = np.linspace(18, 95, ny)
        G = np.array([[a, b] for b in ys for a in xs])
        sc = np.array([1.0, 1 / 35.0])  # put log income and age on comparable scales
        pr = L.knn_predict(X * sc, v, G * sc, k)
        dx, dy = xs[1]-xs[0], ys[1]-ys[0]
        cells = VGroup()
        for (a, b), p in zip(G, pr):
            cells.add(plot_cell(ax, a, b, dx, dy, BLUE if p > 0.5 else RED,
                                0.18+0.3*abs(p-0.5)))
        return cells

    def regions(self):
        d = load("tree")
        X, v = np.asarray(d["sample_x"]), np.asarray(d["sample_v"])
        panels = VGroup()
        for j, k in enumerate((1, 51)):
            A = axes([0.6, 2.6], [18, 95], x_length=5.4, y_length=3.8, xlabel=r"income, \ thousands \ (log scale)", ylabel=r"age",
                     xticks=[1, 1.5, 2, 2.5], yticks=[20, 40, 60, 80], center=[-3.4 + 6.8 * j, 0.55, 0], font_size=16,
                     xfmt=lambda u: f"{10 ** u:.0f}")
            ax = A.ax
            cells = self.region_map(ax, X, v, k)
            dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.035, color=BLUE if c else RED) for (a, b), c in zip(X, v) if 0.6 <= a <= 2.6 and 18 <= b <= 95])
            t = label(rf"$k = {k}$", font_size=24, color=GREY_A).next_to(A, UP, buff=0.1)
            panels.add(VGroup(A, cells, dots, t))
        rows = fit_rows(VGroup(
            label(r"600 adults from the World: \ income, \ age, \ and the vote", font_size=22),
            label(r"$k = 1$: \ a patchwork that copies every point", font_size=22, color=RES),
            label(r"$k = 51$: \ smooth regions: \ richer adults lean Blue", font_size=22, color=HIT),
        ), 12.4, 0.25, [0, -2.6, 0])
        tag = simulated_tag(r"the World's survey block", corner=UR)
        with self.voiceover(
            "<bookmark mark='a'/> Nearest neighbours classify too. Here are six hundred adults from the World, by "
            "income and age, coloured by their vote. Shade each spot of the plane by the vote of its nearest "
            "neighbours. <bookmark mark='b'/> With one neighbour, the map is a patchwork: every point claims a little"
            " territory, noise included. It interpolates the training labels and can have high variance; that does "
            "not make its predictions at new points unbiased. <bookmark mark='c'/> With fifty-one neighbours, the map"
            " is smooth, and shows the real pattern: Blue's support grows with income. The vote is hard to predict "
            "from income and age alone, and the smoother map is honest about that."
        ) as vo:
            self.add(tag)
            vo.wait_until("a")
            self.play(FadeIn(rows[0]), FadeIn(panels[0][0]), FadeIn(panels[0][2]), FadeIn(panels[1][0]), FadeIn(panels[1][2]))
            vo.wait_until("b")
            self.play(FadeIn(panels[0][1]), FadeIn(panels[0][3]), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(panels[1][1]), FadeIn(panels[1][3]), FadeIn(rows[2]))
        self.clear_scene()

    def curse_cube(self):
        d = load("curse")
        tab = table_rows([
            [r"dimensions $p$", *[str(p) for p in d["dims"]]],
            [r"edge of a cube holding 10\%", *[f"{s:.2f}" for s in d["side"]]],
        ], font_size=26, colors=[GREY_B, OBS]).move_to([0, 1.2, 0])
        rows = fit_rows(VGroup(
            MathTex(r"\text{edge} = 0.1^{1/p}", font_size=32),
            label(r"in 10 dimensions, \ a ``neighbourhood'' with 10\% of the data spans 79\% of every axis", font_size=24, color=RES),
            label(r"local is no longer local", font_size=26, color=OBS),
            label(r"Bellman (1961): \ the curse of dimensionality", font_size=22, color=GREY_A),
        ), 12.4, 0.35, [0, -1.4, 0])
        intro = label('Neighbourhoods spread across high-dimensional cubes', font_size=36)
        with self.voiceover(
            "Nearest neighbours rely on there being near neighbours, and in many dimensions there aren't. "
            "<bookmark mark='a'/> Spread data uniformly in a unit cube, and ask how big a sub-cube must be to hold ten percent "
            "of it. Its edge is point one to the power one over p. <bookmark mark='b'/> In one dimension, a tenth of the axis. "
            "In ten dimensions, seventy-nine percent of every axis. In a hundred, ninety-eight. <bookmark mark='c'/> A "
            "neighbourhood that holds enough points to average is no longer local at all. <bookmark mark='d'/> Richard Bellman "
            "called this the curse of dimensionality, in 1961."
        ) as vo:
            intro.scale_to_fit_width(min(intro.width, 12.5))
            self.play(FadeIn(intro))
            vo.wait_until("a")
            self.play(FadeOut(intro), run_time=0.25)
            self.play(FadeIn(tab[0]), FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(tab[1]), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def distances(self):
        d = load("curse")
        dims = np.log10(np.asarray(d["dims"], float))
        A = axes([-0.1, 2.1], [0, 1], x_length=7.6, y_length=4.0, xlabel=r"dimensions $p$",
                 ylabel=r"nearest distance / average distance", xticks=[0, 1, 2], yticks=[0, 0.5, 1], center=[-1.8, 0.3, 0],
                 xfmt=lambda u: f"{10 ** u:.0f}")
        ax = A.ax
        c = polyline(ax, dims, d["nn_ratio"], RES, 3.5)
        dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.07, color=RES) for a, b in zip(dims, d["nn_ratio"])])
        rows = fit_rows(VGroup(
            label(r"500 random points in the unit cube", font_size=22),
            label(r"how near is the nearest, \ compared with the average?", font_size=22),
            MathTex(rf"p = 1:\ {d['nn_ratio'][0]:.3f};\ \ p = 100:\ {d['nn_ratio'][-1]:.2f}", font_size=26, color=RES),
            label(r"in high dimensions, \ everyone is about equally far away", font_size=22, color=OBS),
        ), 4.4, 0.4, [4.8, 0.3, 0])
        tag = simulated_tag(r"uniform points", corner=DR)
        with self.voiceover(
            "<bookmark mark='a'/> Another way to see it: scatter five hundred random points in a cube, and compare one point's "
            "nearest neighbour with its average distance to the others. <bookmark mark='b'/> In one dimension the nearest point "
            "is three thousandths as far as the average. <bookmark mark='c'/> In a hundred dimensions it's eighty-one percent as "
            "far. <bookmark mark='d'/> Everyone is about equally distant, so the nearest neighbour is barely nearer than a "
            "random point, and averaging neighbours is little better than averaging everyone."
        ) as vo:
            self.play(FadeIn(A), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]), Create(c), FadeIn(dots))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def irrelevant(self):
        d = load("curse")
        dims = np.log10(np.asarray(d["dims"], float))
        A = axes([-0.1, 2.1], [0, 0.5], x_length=7.6, y_length=4.0, xlabel=r"dimensions: \ 1 relevant, \ the rest noise",
                 ylabel=r"10-NN test error", xticks=[0, 1, 2], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], center=[-1.8, 0.3, 0],
                 xfmt=lambda u: f"{10 ** u:.0f}")
        ax = A.ax
        c = polyline(ax, dims, d["err"], OBS, 3.5)
        dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.07, color=OBS) for a, b in zip(dims, d["err"])])
        nz = DashedLine(ax.c2p(-0.1, 0.09), ax.c2p(2.1, 0.09), color=GREY_B, stroke_width=2)
        rows = fit_rows(VGroup(
            label(r"chapter one's curve in $x_1$; \ $x_2, \ldots, x_p$ irrelevant", font_size=22),
            MathTex(rf"p = 1:\ {d['err'][0]:.3f}\ \ \to\ \ p = 100:\ {d['err'][-1]:.2f}", font_size=26, color=OBS),
            label(r"the noise dimensions drown the signal in the distances", font_size=22, color=RES),
            label(r"remedies: \ choose variables, \ or methods with structure", font_size=22, color=HIT),
        ), 4.4, 0.4, [4.8, 0.3, 0])
        with self.voiceover(
            "<bookmark mark='a'/> And irrelevant variables do real damage. Predict chapter one's curve, which depends on one "
            "variable, from that variable plus p minus one that are pure noise. <bookmark mark='b'/> With the relevant variable "
            "alone, ten nearest neighbours have a test error of point oh eight six, close to the noise. With ninety-nine "
            "irrelevant ones added, point four three, barely better than the point four five of simply predicting the average. <bookmark mark='c'/> The noise "
            "dimensions dominate the distances, so the neighbours aren't really neighbours in the dimension that matters. "
            "<bookmark mark='d'/> The remedies are to choose variables, or to use methods with more structure, like the "
            "linear models, trees and penalties that follow."
        ) as vo:
            self.play(FadeIn(A), Create(nz))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(Create(c), FadeIn(dots), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def cover_hart(self):
        d = load("coverhart")
        ns = np.log10(np.asarray(d["ns"], float))
        A = axes([0.9, 3.6], [0.15, 0.4], x_length=8.0, y_length=4.4, xlabel=r"training points $n$ \ (log scale)",
                 ylabel=r"error on 12,000 new points", xticks=[1, 2, 3], yticks=[0.15, 0.2, 0.25, 0.3, 0.35, 0.4],
                 center=[-1.6, 0.3, 0], xfmt=lambda v: f"{10 ** v:,.0f}", yfmt=lambda v: f"{100 * v:.0f}\\%")
        ax = A.ax
        bayes = DashedLine(ax.c2p(0.9, d["bayes"]), ax.c2p(3.6, d["bayes"]), color=HIT, stroke_width=2.5)
        bound = DashedLine(ax.c2p(0.9, d["bound"]), ax.c2p(3.6, d["bound"]), color=RES, stroke_width=2, dash_length=0.08)
        limit = DashedLine(ax.c2p(0.9, d["nn_limit"]), ax.c2p(3.6, d["nn_limit"]), color=BLUE, stroke_width=1.5, dash_length=0.05)
        c1 = polyline(ax, ns, d["err1"], BLUE, 3.5)
        d1 = VGroup(*[Dot(ax.c2p(a, b), radius=0.06, color=BLUE) for a, b in zip(ns, d["err1"])])
        ck = polyline(ax, ns, d["errk"], OBS, 3.5)
        dk = VGroup(*[Dot(ax.c2p(a, b), radius=0.06, color=OBS) for a, b in zip(ns, d["errk"])])
        rows = fit_rows(VGroup(
            label(r"two normal classes, \ means 0 and 1.5, \ SD 1", font_size=22),
            label(rf"green: \ the Bayes rule, \ {100 * d['bayes']:.1f}\%", font_size=22, color=HIT),
            label(rf"blue: \ 1-NN, \ toward {100 * d['nn_limit']:.1f}\%", font_size=22, color=BLUE),
            label(rf"red: \ $2R^*(1 - R^*) = {100 * d['bound']:.1f}\%$, \ the bound", font_size=22, color=RES),
            label(rf"gold: \ $\sqrt n$-NN, \ down to {100 * d['errk'][-1]:.1f}\%", font_size=22, color=OBS),
            label(r"Cover \& Hart (1967); \ Stone (1977)", font_size=20, color=GREY_B),
        ), 3.45, 0.38, [5.1, 0.3, 0])
        # the two classes themselves, cut halfway: shown until there is an error rate to plot
        C = axes([-3, 4.5], [0, 0.45], x_length=8.4, y_length=3.6, xlabel=r"$x$", ylabel=r"", xticks=[0, 0.75, 1.5], yticks=[],
                 xfmt=lambda v: f"{v:g}", center=[-1.6, -0.1, 0])
        xs = np.linspace(-3, 4.5, 160)
        bell = [np.exp(-(xs - m) ** 2 / 2) / np.sqrt(2 * np.pi) for m in (0.0, 1.5)]
        hills = VGroup(*[polyline(C.ax, xs, b_, c_, 4) for b_, c_ in zip(bell, (BLUE, OBS))])
        cut = DashedLine(C.ax.c2p(0.75, 0), C.ax.c2p(0.75, 0.43), color=HIT, stroke_width=4)
        wrong = VGroup(*[Polygon(*[C.ax.c2p(a, b) for a, b in zip(xs[m_], b_[m_])],
                                 *[C.ax.c2p(a, 0) for a in xs[m_][[-1, 0]]], stroke_width=0, fill_color=c_,
                                 fill_opacity=0.55)
                         for b_, c_, m_ in ((bell[0], BLUE, xs >= 0.75), (bell[1], OBS, xs <= 0.75))])
        cutl = label(r"cut here", font_size=26, color=HIT).next_to(cut, UP, buff=0.1)
        tag = simulated_tag(r"simulated: \ 20 training sets per $n$")
        with self.voiceover(
            "Nearest neighbours have one beautiful guarantee, in low dimensions. <bookmark mark='a'/> Take two "
            "classes, normal with means zero and one and a half, and the same spread. <bookmark mark='b'/> The best "
            "possible rule, the Bayes rule, knows the distributions and cuts halfway between the means. Its error is "
            "twenty-two point seven percent, and no rule can do better. <bookmark mark='c'/> One nearest neighbour "
            "knows nothing about normal distributions, yet as the data grows its error settles at thirty-one percent."
            " <bookmark mark='d'/> Thomas Cover and Peter Hart proved in 1967 that this limit is never more than "
            "twice the Bayes error: two R star times one minus R star, here thirty-five percent. Half the information"
            " in the data, they put it, is in the nearest neighbour. <bookmark mark='e'/> And let k grow with n, here"
            " the square root of n, and the error falls toward the Bayes rate itself, twenty-two point six percent on"
            " this finite test sample at three thousand training points. Sample error can fall slightly below the "
            "population Bayes rate by chance. Charles Stone showed in 1977 that with IID observations in a fixed "
            "finite-dimensional Euclidean space, consistency holds as k tends to infinity while k over n tends to "
            "zero. High dimension can make the required sample size enormous; it affects the rate, rather than "
            "invalidating that fixed-dimension limit."
        ) as vo:
            self.add(tag)
            self.play(FadeIn(C))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(h_) for h_ in hills], lag_ratio=0.5), FadeIn(rows[0]), run_time=2.0)
            vo.wait_until("b")
            self.play(Create(cut), FadeIn(cutl), FadeIn(wrong), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeOut(VGroup(C, hills, cut, cutl, wrong)), run_time=0.5)
            self.play(FadeIn(A), Create(bayes), Create(c1), FadeIn(d1), Create(limit), FadeIn(rows[2]), run_time=2.0)
            vo.wait_until("d")
            self.play(Create(bound), FadeIn(rows[3]))
            vo.wait_until("e")
            self.play(Create(ck), FadeIn(dk), FadeIn(rows[4]), FadeIn(rows[5]), run_time=2.0)
        self.wait(1.0)
        self.clear_scene()

    def lessons(self):
        with self.voiceover(
            "<bookmark mark='a'/> So nearest neighbours impose no parametric response model, while relying on the "
            "sampling assumptions and a meaningful distance: they just average locally. <bookmark mark='b'/> In low "
            "dimensions with plenty of data, that works remarkably well. <bookmark mark='c'/> In high dimensions, "
            "neighbourhoods stop being local. <bookmark mark='d'/> There, structure beats proximity: assumptions "
            "about the form of the rule, such as linearity or sparsity, buy back what the dimensions take away. "
            "<bookmark mark='e'/> Parts 29, 51 and 52 take this further."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.house(1.4), D.house(1.4), D.house(1.4), h=2.2, w=3.0, buff=0.6), r"ask the neighbours"),
                B.Panel(B.pair(B.pic("map_dots"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"few dimensions, much data: superb"),
                B.Panel(B.pair(B.pic("sphere"), B.say_("?", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"many dimensions: nobody lives nearby"),
                B.Panel(B.pair(Line([-2, -0.6, 0], [2, 0.6, 0], color="#5AC8FA", stroke_width=14), B.say_(r"$>$", "#B79CFF"), D.house(1.4), h=2.2, w=3.0, buff=0.6), r"there, structure beats nearness"),
                B.Panel(B.pair(D.book(1.8), B.pic("sphere"), h=2.6, w=3.6, buff=0.7), r"more in Parts 29, 51 and 52"),
            ])
        self.clear_scene()
