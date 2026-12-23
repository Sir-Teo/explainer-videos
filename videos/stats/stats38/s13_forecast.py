from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.stats.stats38.common import *  # noqa: F403


class Forecast(StatsScene):
    def construct(self):
        self.card()
        self.ask("The M4 competition, 2018: which methods won?",
                 ["pure machine learning", "hybrids and combinations", "the naive forecast"], 1,
                 say="Makridakis's fourth competition, a hundred thousand series. Which methods did best?",
                 reveal="Hybrids and combinations: the winner joined exponential smoothing with a neural network. "
                        "Pure machine learning methods did poorly.")
        self.competitions()
        self.pretrained()
        self.rolling()
        self.table()
        self.leakage()
        self.lesson()
        self.answer()
        self.checkpoint([("$x$ Granger-causes $y$ means?", "past $x$ improves forecasts of $y$"),
                         ("The i.i.d. bootstrap on autocorrelated data?", "SEs too small: resample blocks")],
                        narration="Checkpoint. Many series.",
                        answers_narration="Better forecasts. And resample blocks.")

    def card(self):
        self.chapter(12, r"The forecasting frontier", r"Big models, \ and honest evaluation", lit=(2018, 2020, 2024), part=PART, said="Chapter twelve. The forecasting frontier.")

    def competitions(self):
        with self.voiceover(
            "<bookmark mark='a'/> Part seventeen told the story of Spyros Makridakis's competitions, in which simple "
            "methods proved hard to beat. <bookmark mark='b'/> The fourth competition, in 2018, with a hundred "
            "thousand series, was won by Slawek Smyl's hybrid of exponential smoothing and a recurrent neural "
            "network. <bookmark mark='c'/> The fifth, in 2020, on Walmart's sales, was dominated by gradient-boosted "
            "trees, Part thirty-four's machinery, trained across thousands of related series at once. <bookmark "
            "mark='d'/> The lesson was that learning across many series pays, and that combinations often perform "
            "well; no method wins universally."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.trophy(2.2), B.pic("straight"), h=2.6, w=3.6, buff=0.7), r"simple methods were hard to beat"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("straight"), B.say_(r"100{,}000", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"2018: a hybrid wins"),
                B.Panel(B.pair(B.pic("trolley"), B.pic("multiply_tree"), h=2.6, w=3.6, buff=0.7), r"2020: trees win at Walmart"),
                B.Panel(B.pair(B.pic("links"), B.pic("wave"), B.pic("wave"), h=2.2, w=3.0, buff=0.6), r"learn across many series; combine"),
            ])
        self.clear_scene()

    def pretrained(self):
        with self.voiceover(
            "<bookmark mark='a'/> The next step borrows from language models: train one large model on a huge corpus "
            "of time series, then use it on new series without fitting anything. <bookmark mark='b'/> Nixtla's "
            "TimeGPT, Lag-Llama, Google's TimesFM, Amazon's Chronos and Salesforce's Moirai appeared in 2023 and "
            "2024, and successors keep coming. <bookmark mark='c'/> Given a history, different models return point, "
            "quantile or distributional forecasts, without task-specific fitting. <bookmark mark='d'/> On public "
            "benchmarks they are often competitive with tuned statistical methods, and sometimes beaten by a seasonal"
            " naive forecast. The rankings change quickly; what does not change is how to evaluate them."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("robot_head"), B.pic("wave"), B.pic("wave"), B.pic("wave"), h=1.9, w=2.4), r"learn from a huge pile of series"),
                B.Panel(B.then(B.pair(B.say_(r"2023", "#FF7A7A")), B.pair(D.rocket(2.4))), r"and then they came in a rush"),
                B.Panel(B.then(B.pair(B.pic("wave")), B.pair(B.pic("crystal"))), r"a history in, a forecast out"),
                B.Panel(B.pair(D.trophy(2.0), B.say_("?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"often good, sometimes beaten by ``same as last year''"),
            ])
        self.clear_scene()

    def rolling(self):
        rows = [
            cmath(r"\text{rolling origin}", r":", r"\text{fit on } y_{1:o}, \text{ forecast } y_{o+1:o+h}, \text{ move } o, \text{ repeat}", font_size=28),
            cmath(r"\text{scale-free}", r":", r"\text{MASE: \ error relative to the seasonal naive in-sample}", font_size=28),
            cmath(r"\text{probabilistic}", r":", r"\text{CRPS or quantile loss, \ and interval coverage (Parts 24, 34)}", font_size=28),
            cmath(r"\text{no leakage}", r":", r"\text{nothing from the test period touches training or tuning}", font_size=28),
        ]
        rows[3][-1].set_color(MISSC)
        whys = [why(r"never one split"), why(r"Hyndman \& Koehler (2006)"), why(r"forecasts are distributions"),
                why(r"pretraining corpora may contain the test series")]
        with self.voiceover(
            "<bookmark mark='a'/> Honest evaluation has four rules. Use a rolling origin: fit on the data up to some time, "
            "forecast the next stretch, move the origin forward, repeat, and average. <bookmark mark='b'/> Use a "
            "scale-free error such as Rob Hyndman and Anne Koehler's MASE, the error relative to the seasonal naive "
            "forecast. <bookmark mark='c'/> Score the whole forecast distribution, by the continuous ranked probability "
            "score of Part twenty-four, and check interval coverage. <bookmark mark='d'/> And allow no leakage: nothing from "
            "the test period may touch training or tuning. For pretrained models that is hard to guarantee, because their "
            "training corpora may already contain the benchmark series."
        ) as vo:
            intro=label('Rolling-origin evaluation respects the time ordering',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def table(self):
        d = load("forecast")
        m = d["mase"]
        rows = [[r"method", r"MASE, \ 2 years ahead, \ 11 origins"],
                [r"naive \ (last value)", f"{m['naive']:.2f}"],
                [r"seasonal naive \ (last year)", f"{m['snaive']:.2f}"],
                [r"seasonal naive plus last year's trend", f"{m['drift']:.2f}"],
                [r"Holt--Winters \ (Part 17)", f"{m['hw']:.2f}"]]
        tab = table_rows(rows, font_size=28, col_buff=1.2, row_buff=0.32, colors=[GREY_A, MISSC, GREY_B, TAUC, BANDC]).move_to([0, 0.7, 0])
        foot = label(r"Mauna Loa CO$_2$, \ monthly, \ origins 1990--2000; \ below 1 beats the seasonal naive's in-sample error",
                     font_size=22, color=GREY_A).move_to([0, -1.9, 0])
        with self.voiceover(
            "<bookmark mark='a'/> A small honest evaluation, on Mauna Loa's carbon dioxide record: eleven origins, a year "
            "apart, each forecasting two years ahead. <bookmark mark='b'/> The naive forecast and the seasonal naive score "
            "above one. <bookmark mark='c'/> Adding last year's trend to the seasonal pattern brings it to " + say(m["drift"], 2)
            + ". <bookmark mark='d'/> Holt-Winters exponential smoothing, from Part seventeen, scores " + say(m["hw"], 2)
            + ". Any new method, pretrained or not, should be put through exactly this, on data it cannot have seen."
        ) as vo:
            self.add(co2_tag())
            vo.wait_until("a")
            self.play(FadeIn(tab[0]), FadeIn(foot))
            vo.wait_until("b")
            self.play(FadeIn(tab[1]), FadeIn(tab[2]))
            vo.wait_until("c")
            self.play(FadeIn(tab[3]))
            vo.wait_until("d")
            self.play(FadeIn(tab[4]))
        self.clear_scene()

    def leakage(self):
        d = load("forecast")
        tag = co2_tag()
        with self.voiceover(
            "<bookmark mark='a'/> Leakage in miniature. Take the Holt-Winters forecast at the last origin and make fifty "
            "small random adjustments to it. <bookmark mark='b'/> Keep whichever scores best on the test period itself. "
            "<bookmark mark='c'/> Its error is " + say(d["leak_best"], 2) + ", against the honest " + say(d["leak_honest"], 2)
            + ". <bookmark mark='d'/> This selected score is optimistic evidence: the adjustments were chosen using the"
            " test outcomes. Whether they improve a future period requires fresh data, which this example does not "
            "provide. It is Part twenty-eight's optimism of the training error, in time."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("dice"), B.say_(r"50", "#5AC8FA"), B.pic("lever"), h=2.2, w=3.0, buff=0.6), r"fifty small, random tweaks"),
                B.Panel(B.pair(D.trophy(2.0), B.pic("eye"), h=2.6, w=3.6, buff=0.7), r"keep the best, on the test itself"),
                B.Panel(B.row(B.named(B.pair(B.say_(rf"{d['leak_best']:.2f}", "#4CD98A")), r"it seems", size=40), B.named(B.pair(B.say_(rf"{d['leak_honest']:.2f}", "#4CD98A")), r"honest", size=40), buff=0.9), r"the error"),
                B.Panel(B.pair(B.crossed(B.pic("crystal")), h=3.2, w=6.0), r"chosen by looking: no proof at all"),
            ], tag=tag)
        self.clear_scene()

    def lesson(self):
        with self.voiceover(
            "<bookmark mark='a'/> Big models change what is possible, not how to judge it. <bookmark mark='b'/> Rolling "
            "origins, scale-free errors, scores for the whole forecast distribution, no leakage, and strong simple baselines. "
            "<bookmark mark='c'/> And the structure of this part still matters: a forecaster that ignores a unit root, a "
            "volatility cluster, a break or long memory will be confidently wrong. <bookmark mark='d'/> Part sixty-four "
            "returns to statistics in the age of large models."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("robot_head"), D.scales(), h=2.6, w=3.6, buff=0.7), r"bigger models, same exam"),
                B.Panel(B.pair(B.pic("lock"), B.pic("repeat"), B.pic("straight"), h=2.2, w=3.0, buff=0.6), r"no leaks, fair scores, simple rivals"),
                B.Panel(B.pair(B.pic("random_walk"), B.pic("explosion"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"ignore the structure: confidently wrong"),
                B.Panel(B.pair(B.pic("robot_head"), D.book(1.8), h=2.6, w=3.6, buff=0.7), r"more, in Part 64"),
            ])
        self.clear_scene()
