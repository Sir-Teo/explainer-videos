from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.stats.stats34.common import *  # noqa: F403


def nature_box(center, inner, color, width=3.2):
    box = RoundedRectangle(width=width, height=1.3, corner_radius=0.15, stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.12).move_to(center)
    t = label(inner, font_size=24, color=color).move_to(box)
    if t.width > width - 0.3:
        t.width = width - 0.3
    x = label(r"$x$", font_size=30).next_to(box, LEFT, buff=0.9)
    y = label(r"$y$", font_size=30).next_to(box, RIGHT, buff=0.9)
    a1 = Arrow(x.get_right(), box.get_left(), buff=0.1, color=GREY_B, stroke_width=3)
    a2 = Arrow(box.get_right(), y.get_left(), buff=0.1, color=GREY_B, stroke_width=3)
    return VGroup(box, t, x, y, a1, a2)


class Hook(StatsScene):
    def construct(self):
        self.story()
        self.boxes()
        self.lessons()
        self.replies()
        self.since()
        self.question()
        self.title(PART)

    def story(self):
        tl = timeline(lit=(2001,)).to_edge(UP, buff=0.35)
        hc = history_card(2001, r"Leo Breiman, \ \emph{Statistical Modeling: The Two Cultures}",
                          r"A Berkeley probabilist who spent thirteen years as a consultant, \ predicting ozone levels "
                          r"and classifying chemical compounds, \ comes back to the university and tells statisticians "
                          r"that they have been solving the wrong problem", color=PREDC, width=11.0,
                          font_size=23, pic="forest").move_to([0, 0.9, 0])
        rows = fit_rows(VGroup(
            label(r"`98\% of all statisticians' model the data; \ 2\% use algorithms", font_size=24),
            label(r"his verdict: \ the 98\% have led statistics into `irrelevant theory'", font_size=24, color=MISSC),
        ), 12.0, 0.35, [0, -1.7, 0])
        with self.voiceover(
            "<bookmark mark='a'/> In 2001 Leo Breiman published a paper in Statistical Science called Statistical Modeling: "
            "The Two Cultures. Breiman was a probabilist who had left a professorship to work as a consultant for thirteen "
            "years, predicting next-day ozone levels for Los Angeles and identifying chemical compounds from their mass "
            "spectra. When he came back to Berkeley he found his colleagues doing something he no longer recognised as "
            "useful. <bookmark mark='b'/> There are two cultures, he wrote. In one, which he estimated held ninety-eight "
            "percent of statisticians, you assume the data come from a stochastic model and estimate its parameters. In "
            "the other, two percent, you treat the mechanism as unknown and find an algorithm that predicts well. "
            "<bookmark mark='c'/> His verdict was blunt: the commitment to data models had led to irrelevant theory and "
            "questionable conclusions, and kept statisticians away from the most interesting problems of the day."
        ) as vo:
            self.play(FadeIn(tl))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(rows[0]))
            vo.wait_until("c")
            self.play(FadeIn(rows[1]))
        self.clear_scene()

    def boxes(self):
        top = nature_box([-0.6, 2.2, 0], r"nature", GREY_B)
        mid = nature_box([-0.6, 0.0, 0], r"linear regression, \ logistic, \ Cox", TRUEC, width=4.4)
        bot = nature_box([-0.6, -2.2, 0], r"unknown: \ find $f(x) \approx y$", PREDC, width=4.4)
        tags = VGroup(
            label(r"the problem", font_size=20, color=GREY_A).next_to(top, LEFT, buff=0.5),
            label(r"data modelling", font_size=20, color=TRUEC).next_to(mid, LEFT, buff=0.5),
            label(r"algorithmic modelling", font_size=20, color=PREDC).next_to(bot, LEFT, buff=0.5),
        )
        checks = VGroup(
            label(r"checked by: \ goodness of fit, \ residuals", font_size=20, color=TRUEC).next_to(mid, RIGHT, buff=0.4),
            label(r"checked by: \ accuracy on new data", font_size=20, color=PREDC).next_to(bot, RIGHT, buff=0.4),
        )
        for c in list(checks) + list(tags):
            if c.get_right()[0] > 6.9:
                c.width = 6.9 - c.get_left()[0]
            if c.get_left()[0] < -6.9:
                c.width = c.get_right()[0] + 6.9
                c.align_to([-6.9, 0, 0], LEFT)
        with self.voiceover(
            "<bookmark mark='a'/> His picture was a box. Nature takes inputs x, does something inside the box, and "
            "produces responses y. <bookmark mark='b'/> The data modeller fills the box with a model: a linear regression, "
            "a logistic regression, a proportional hazards model, with parameters to estimate and test. The model is "
            "judged by goodness of fit tests and residual plots, which, Breiman argued, rarely reject anything. "
            "<bookmark mark='c'/> The algorithmic modeller leaves the box closed. Find any function f of x that predicts "
            "y well: a decision tree, a neural network, a forest. <bookmark mark='d'/> Judge it by one standard only: its "
            "accuracy on data it has not seen."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(top), FadeIn(tags[0]))
            vo.wait_until("b")
            self.play(FadeIn(mid), FadeIn(tags[1]), FadeIn(checks[0]))
            vo.wait_until("c")
            self.play(FadeIn(bot), FadeIn(tags[2]))
            vo.wait_until("d")
            self.play(FadeIn(checks[1]))
        self.clear_scene()

    def lessons(self):
        with self.voiceover(
            "<bookmark mark='a'/> He named three lessons. The Rashomon effect, after Kurosawa's film in which four "
            "witnesses tell four different stories of one crime: many quite different models fit the data equally "
            "well, so which one tells the truth? <bookmark mark='b'/> Occam's dilemma: the most accurate predictors, "
            "forests and ensembles, are the least interpretable, and simplicity may cost accuracy in some problems; "
            "this is an empirical tradeoff, not a universal law. <bookmark mark='c'/> And Bellman's dimensionality: "
            "for prediction, more features are often a blessing, not the curse that classical theory fears. <bookmark"
            " mark='d'/> His examples were medical: on a hepatitis survival data set and others, random forests, "
            "which he had just invented, beat logistic regression."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.film_roll(), B.people(4, "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"Rashomon: many stories fit"),
                B.Panel(B.row(B.named(B.pair(B.pic("map_dots")), r"accurate", size=40), B.say_(r"or", "#FF7A7A"), B.named(B.pair(B.pic("straight")), r"simple", size=40), B.say_("?", "#FF7A7A"), buff=0.9), r"Occam's dilemma"),
                B.Panel(B.pair(B.pic("growth_line"), B.pic("hues"), h=2.6, w=3.6, buff=0.7), r"more features can be a blessing"),
                B.Panel(B.pair(D.hospital(2.4), B.pic("multiply_tree"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"his example: a forest won"),
            ])
        self.clear_scene()

    def replies(self):
        cox = history_card(2001, r"D. R. Cox, \ in reply",
                           r"Predictive accuracy is not the only aim. \ Much of statistics is about understanding, \ about "
                           r"which data to collect, \ and about questions where the future does not resemble the past",
                           color=TRUEC, width=6.2, font_size=21, pic="speech").move_to([-3.4, 0.6, 0])
        efr = history_card(2001, r"Bradley Efron, \ in reply",
                           r"`At first glance Leo Breiman's stimulating paper looks like an argument against parsimony and "
                           r"scientific insight, \ and in favor of black boxes with lots of knobs to twiddle. \ At second "
                           r"glance it still looks that way'", color=BOOSTC, width=6.2, font_size=21, pic="speech").move_to([3.4, 0.6, 0])
        bottom = label(r"Breiman's rejoinder: \ `the best available solution to a data problem might be a data model; \ "
                       r"it might also be an algorithmic model'", font_size=22, color=GREY_A).to_edge(DOWN, buff=0.7)
        if bottom.width > 12.6:
            bottom.width = 12.6
        with self.voiceover(
            "<bookmark mark='a'/> The journal printed replies. David Cox agreed that prediction mattered, but said it was "
            "rarely the only aim. Much of statistics is about understanding a process, about deciding which data to "
            "collect, and about questions where the future will not resemble the past, so that a model of the mechanism "
            "is the only thing that transfers. <bookmark mark='b'/> Bradley Efron opened with a sentence that is still "
            "quoted. At first glance, he wrote, Breiman's stimulating paper looks like an argument against parsimony and "
            "scientific insight, and in favor of black boxes with lots of knobs to twiddle. At second glance it still looks "
            "that way. <bookmark mark='c'/> Breiman's rejoinder was more conciliatory than his paper: the best solution to "
            "a data problem might be a data model, and it might be an algorithm. Use whatever works, and check it."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(cox, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(efr, shift=UP * 0.2))
            vo.wait_until("c")
            self.play(FadeIn(bottom))
        self.clear_scene()

    def since(self):
        with self.voiceover(
            "<bookmark mark='a'/> In the twenty-five years since, prediction contests went Breiman's way. The Netflix"
            " Prize in 2009 was won by a large blend of models. <bookmark mark='b'/> In 2012 a deep convolutional "
            "network won the ImageNet image-recognition competition by a wide margin, and machine learning took over "
            "vision, speech and language. <bookmark mark='c'/> On ordinary tables of data, gradient boosted trees are"
            " still the ones to beat, as Grinsztajn, Oyallon and Varoquaux found in 2022. <bookmark mark='d'/> So the"
            " algorithms won prediction. But that left statistics with a new question, and it is the question of this"
            " part."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.film_roll(), D.trophy(2.0), B.say_(r"2009", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"the Netflix Prize, won by a blend"),
                B.Panel(B.pair(B.pic("eye"), B.pic("robot_head"), B.say_(r"2012", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"then vision, speech and language"),
                B.Panel(B.pair(B.table_(2.4, 1.8), B.pic("multiply_tree"), h=2.6, w=3.6, buff=0.7), r"on tables, boosted trees still win"),
                B.Panel(B.pair(D.trophy(2.0), B.say_("?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"they win prediction; so what's left for statistics?"),
            ])
        self.clear_scene()

    def question(self):
        d = load("forest")
        rows = fit_rows(VGroup(
            label(r"569 breast biopsies, \ 30 features of the cell nuclei", font_size=24),
            label(rf"a forest: \ {100 * d['acc_rf']:.1f}\% correct on 169 held-out cases", font_size=24, color=TREEC),
            label(r"this patient: \ `malignant, \ probability 0.83'", font_size=24, color=PREDC),
            label(r"is 0.83 honest? \ how wrong could it be? \ what is it estimating?", font_size=24, color=CALC),
        ), 5.6, 0.45, [3.6, 0.3, 0])
        rng_ = np.random.default_rng(4)
        cells = VGroup()
        for i in range(12):
            r = 0.18 + 0.09 * rng_.random()
            e = Ellipse(width=2 * r * (1 + 0.3 * rng_.random()), height=2 * r, stroke_color=PREDC, stroke_width=2,
                        fill_color=PREDC, fill_opacity=0.15).rotate(rng_.random() * PI)
            e.move_to([-4.6 + 2.6 * rng_.random(), -1.4 + 3.2 * rng_.random(), 0])
            cells.add(e)
        cap = label(r"a fine-needle aspirate, \ digitized", font_size=20, color=GREY_B).move_to([-3.3, -2.3, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Here is a problem of Breiman's kind. In the early 1990s William Wolberg, Nick Street "
            "and Olvi Mangasarian digitized the cells of five hundred and sixty-nine breast biopsies at the University of "
            "Wisconsin, and measured thirty features of the nuclei: their radius, texture, concavity and so on. "
            "<bookmark mark='b'/> A random forest trained on four hundred of them classifies the other hundred and "
            "sixty-nine with ninety-four percent accuracy. <bookmark mark='c'/> For a new patient it says: malignant, "
            "probability point eight three. <bookmark mark='d'/> A statistician asks: is point eight three honest? How "
            "wrong could the forest be about this patient? And what, exactly, is the forest estimating?"
        ) as vo:
            self.add(bc_tag())
            self.play(FadeIn(cells), FadeIn(cap))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()
