from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from explainer.boards import board_section
from videos.stats.stats64.common import *  # noqa: F403


class Hook(LectureMixin, StatsScene):
    def construct(self):
        self.story()
        self.intervals()
        self.flips()
        self.everywhere()
        self.lesson()
        self.taxonomy()
        self.upgrade()
        self.title(PART)

    def story(self):
        tag = simulated_tag(r"simulated: \ no real model is scored in this part")
        with self.voiceover(
            "<bookmark mark='a'/> A familiar announcement. A new model scores 85.2 percent on a benchmark, against 84.7 percent for the previous best: a new state of the art. <bookmark mark='b'/> The benchmark has a thousand questions. <bookmark mark='c'/> How much of the half point is the model, and how much is the particular thousand questions that happened to be written? This part answers that question, and its relatives, for a field that now runs on leaderboards. The opening table is explicitly constructed for illustration; the remaining examples are seeded simulations or exact calculations. None evaluates a real system."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.trophy(2.0), B.bars([(84.7, r"84.7", r"previous best", "#5AC8FA"), (85.2, r"85.2", r"new model", "#FF7A7A")], width=1.5, buff=1.6, size=48), buff=0.9), r"a new state of the art!"),
                B.Panel(B.row(B.pic("clipboard"), B.named(B.pair(B.say_(r"1{,}000", "#FF7A7A")), r"questions", size=40), buff=0.9), r"the test"),
                B.Panel(B.pair(B.say_(r"$+0.5$", "#4CD98A"), B.pic("robot_head"), B.pic("clipboard"), B.say_("?", "#4CD98A"), h=1.9, w=2.4), r"the model, or the questions?"),
            ], tag=tag)
        self.clear_scene()

    def intervals(self):
        d = load("leaderboard")
        pc = d["paired"]
        A = axes([0.80, 0.90], [0, 3], x_length=7.4, y_length=2.6, xlabel=r"accuracy on the benchmark", ylabel=r"",
                 xticks=[0.80, 0.82, 0.84, 0.86, 0.88, 0.90], xfmt=lambda v: f"{100 * v:.0f}\\%", center=[0.6, 0.6, 0])
        ax = A.ax
        lb = Leaderboard(ax, [r"new model", r"previous best"], [d["acc_a"], d["acc_b"]], [d["se_a"], d["se_b"]], colors=[MODB, MODA])
        rows = lb.rows(font_size=26)
        side = fit_rows(VGroup(
            label(rf"each: \ $\pm 1.96 \times$ {100 * d['se_a']:.1f} points: \ about $\pm$2.2", font_size=24, color=GREY_A),
            label(rf"the difference: \ {100 * pc['diff']:.1f} points, \ paired 95\% interval ({100 * pc['paired'][0]:.1f}, {100 * pc['paired'][1]:.1f})", font_size=24, color=MODB),
            label(rf"McNemar: \ {d['mcnemar']['n10']} vs {d['mcnemar']['n01']} discordant questions, \ $p = {d['mcnemar']['p']:.2f}$", font_size=24, color=NAIVEC),
        ), 12.4, 0.25, [0, -2.2, 0])
        with self.voiceover(
            f"<bookmark mark='a'/> Part eleven's error bars. A thousand yes-or-no questions at 85 percent give a standard "
            f"error of about {100 * d['se_a']:.1f} points, so each score is uncertain by about 2.2 points either way. "
            f"<bookmark mark='b'/> The intervals overlap almost entirely. <bookmark mark='c'/> The better question is about "
            f"the difference, on the same questions: half a point, with a paired ninety-five percent interval from "
            f"{100 * pc['paired'][0]:.1f} to {100 * pc['paired'][1]:.1f} points. <bookmark mark='d'/> Only the questions the "
            f"models disagree on carry information: {d['mcnemar']['n10']} that the new model got right and the old one wrong, "
            f"and {d['mcnemar']['n01']} the other way. McNemar's test gives p of {d['mcnemar']['p']:.2f}."
        ) as vo:
            self.play(FadeIn(A))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[1]))
            vo.wait_until("d")
            self.play(FadeIn(side[2]))
        self.wait(1.0)
        self.clear_scene()

    def flips(self):
        d = load("leaderboard")
        self.lad_voiceover(
            f"<bookmark mark='a'/> Another way to see it. Suppose the two models really are 85.2 and 84.7 percent accurate on "
            f"the population of questions the benchmark samples. <bookmark mark='b'/> Write a fresh thousand independent questions under this same latent-probit joint model, "
            f"and score both again. <bookmark mark='c'/> In {d['reps']:,} simulated re-writings, the previous best comes out "
            f"ahead {100 * d['flip']:.0f} percent of the time. <bookmark mark='d'/> A third of the time, the announcement "
            f"would have gone the other way. A leaderboard is an estimate, and its order is a random variable.",
            [(r"\text{truth}", r":", r"85.2\% \ \text{vs} \ 84.7\%", 40),
             (r"\text{re-write}", r":", r"\text{a fresh 1{,}000 questions}", 40),
             (r"P(\text{order flips})", r"\approx", rf"{d['flip']:.2f}", 40),
             (r"\text{so}", r":", r"\text{the ranking is a random variable}", 40)],
            [r"a population of questions", rf"{d['reps']:,} re-writings".replace(",", "{,}"), r"one in three", r"chapter 2"],
            colors=[(2, NAIVEC)])

    def everywhere(self):
        self.lad_voiceover(
            "<bookmark mark='a'/> And the benchmark is the easy case. <bookmark mark='b'/> Arenas rank models by people's "
            "votes between pairs of answers: a logistic regression, Part twenty-four's. <bookmark mark='c'/> Labels are "
            "increasingly produced by other models, which makes them measurements with error, Part forty-one's. Training data "
            "is increasingly produced by models too, which feeds a fitted distribution back into its own fit. <bookmark "
            "mark='d'/> And when a model is deployed, its users interact, Part sixty-two's interference. Every lesson of the "
            "degree has a new home.",
            [(r"\text{benchmarks}", r":", r"\text{samples of questions}", 40),
             (r"\text{arenas}", r":", r"\text{Bradley--Terry regressions}", 40),
             (r"\text{labels and data}", r":", r"\text{from models}", 40),
             (r"\text{deployment}", r":", r"\text{interference}", 40)],
            [r"Parts 8 and 11", r"Part 24", r"Parts 34 and 41", r"Part 62"],
            colors=[(2, JUDGEC)])

    def lesson(self):
        self.lad_voiceover(
            "<bookmark mark='a'/> The thesis of this part is modest. <bookmark mark='b'/> Machine learning's evaluations "
            "are statistical estimates, made from samples, often reused, sometimes graded by machines. <bookmark mark='c'/> "
            "The tools to report them honestly already exist: clustered standard errors, paired designs, sandwich "
            "intervals, prediction-powered inference, conformal guarantees, randomized designs. <bookmark mark='d'/> What is "
            "new is the scale, and a few genuinely new questions, such as what happens when a model learns from its own "
            "output.",
            [(r"\text{evaluations}", r":", r"\text{statistical estimates}", 40),
             (r"\text{often}", r":", r"\text{reused, \ machine-graded}", 40),
             (r"\text{the tools}", r":", r"\text{already in the degree}", 40),
             (r"\text{new}", r":", r"\text{scale, \ and self-consumption}", 40)],
            [r"the thesis", r"the setting", r"Parts 11--58", r"chapter 7"],
            colors=[(2, HONC)])

    def taxonomy(self):
        board_section(self, [
            ("robot_head ruler ?", r"how do we measure a model?"),
            ("exam trophy", r"benchmarks, arenas, and reused tests", MODB),
            ("robot_head quill repeat", r"labels, data and doubt made by models", JUDGEC),
            ("seal photo world", r"watermarks, simulators, and real use", HONC),
        ], narration=("<bookmark mark='a'/> The plan. <bookmark mark='b'/> Chapters one to five: benchmarks as samples, paired "
            "comparisons, arenas, item response theory, and the reuse of test sets. <bookmark mark='c'/> Chapters six to "
            "eight: labels from models, synthetic data and model collapse, and uncertainty for language models. <bookmark "
            "mark='d'/> Chapters nine to twelve: watermarks as tests, simulation-based inference, generative models as "
            "density estimators, and causal questions about deployments."))

    def upgrade(self):
        cards = [
            upgrade_card(11, r"an interval from $n$ independent observations", r"the questions are independent and used once",
                         r"chapters 1, 2, 5: \ clusters, \ pairs, \ and adaptive reuse"),
            upgrade_card(34, r"prediction-powered inference with a fixed model", r"the predictions are just data",
                         r"chapters 6--7: \ model-made labels, \ and models trained on models"),
        ]
        VGroup(*cards).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        with self.voiceover(
            "<bookmark mark='a'/> Two promises come due. Part eleven built intervals from independent observations, each "
            "used once; chapters one, two and five handle questions that cluster, models that share questions, and test sets "
            "used again and again. <bookmark mark='b'/> Part thirty-four treated a model's predictions as given data; "
            "chapters six and seven ask what happens when the labels, and then the training data, come from models."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(cards[0], shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(cards[1], shift=UP * 0.2))
        self.wait(1.0)
        self.clear_scene()
