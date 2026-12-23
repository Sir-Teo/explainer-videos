from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych49.common import *  # noqa: F403
from explainer.chapter_art import title_art


def yes_grid(yes, cell: float = 0.085, gap: float = 0.012) -> VGroup:
    """Paths as columns, hypotheses as rows: a filled square where a path says yes."""
    yes = np.asarray(yes)
    g = VGroup()
    for j in range(yes.shape[1]):
        for i in range(yes.shape[0]):
            sq = Square(cell, stroke_width=0, fill_color=THRESH if yes[i, j] else "#20252E", fill_opacity=1)
            sq.move_to([i * (cell + gap), -j * (cell + 4 * gap) * 3.2, 0])
            g.add(sq)
    return g


class Hook(VoiceoverScene):
    def construct(self):
        self.teams()
        self.multiverse()
        self.question()
        self.part()

    def teams(self):
        tag = published_tag(r"Botvinik-Nezer et al.\ (2020)")
        with self.voiceover(
            "In 2020, one brain-imaging dataset, from over a hundred people doing a gambling task, was given to "
            "seventy research teams. <bookmark mark='a'/> Each team got the same nine yes-or-no questions. Does this "
            "region respond to gains? To losses? <bookmark mark='b'/> No two teams chose the same analysis pipeline. "
            "<bookmark mark='c'/> And for several of the questions, some teams said yes and others said no, from the "
            "same data. <bookmark mark='d'/> The variation came from the analysis, not from the brains."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.then(B.pair(B.pic("brain"), B.say_(r"$\times 100$", "#5AC8FA")), B.named(B.pair(B.people(5, "#5AC8FA")), r"70 teams", size=40)), r"seventy teams, one dataset"),
                B.Panel(B.row(B.say_(r"9", "#FF7A7A"), B.named(B.pair(B.say_("?", "#FF7A7A")), r"yes or no", size=40), buff=0.9), r"the same nine questions"),
                B.Panel(B.pair(B.pic("two_paths"), D.gear(), D.gear(), h=2.2, w=3.0, buff=0.6), r"no two used the same pipeline"),
                B.Panel(B.row(B.named(B.pair(B.pic("shield_check")), r"yes", size=40), B.say_(r"or", "#B79CFF"), B.named(B.pair(B.crossed(B.pic("brain"))), r"no", size=40), B.say_("?", "#B79CFF"), buff=0.9), r"same data, opposite answers"),
                B.Panel(B.pair(B.crossed(B.pic("brain")), D.gear(), h=2.6, w=3.6, buff=0.7), r"the difference was the analysis, not the brains"),
            ], tag=tag)
        self.clear_scene()

    def multiverse(self):
        d = load("multiverse")
        head = heading(r"Seventy-two pipelines, \ five questions")
        grid = yes_grid(d["yes"]).move_to([-2.0, 0.6, 0])
        names = VGroup(*[label(rf"H{j + 1}: \ effect {e:g}", font_size=14, color=GREY_A)
                         .next_to(grid[j * d["n_paths"]], LEFT, buff=0.15) for j, e in enumerate(d["effects"])])
        shares = VGroup(*[label(rf"{100 * s:.0f}\% yes", font_size=15, color=THRESH)
                          .next_to(grid[j * d["n_paths"] + d["n_paths"] - 1], RIGHT, buff=0.15)
                          for j, s in enumerate(d["share"])])
        rows = rows_of([
            (r"Psyche's synthetic brain: \ 30 people, \ five regions with planted effects from none to large", WHITE),
            (r"72 defensible pipelines: \ 3 smoothings, \ 6 thresholds, \ 2 exclusion rules, \ 2 covariate choices", MODEL),
            (rf"no region: \ every pipeline says no; \ the largest: \ {100 * d['share'][-1]:.0f}\% say yes; \ "
             rf"in between, \ {100 * d['share'][2]:.0f}\% and {100 * d['share'][3]:.0f}\%", PERSON),
            (rf"72 pipelines, \ {d['distinct']} different maps", AUTH),
        ], 12.4, 20, 0.3).move_to([0, -2.4, 0])
        tag = psyche_tag(r"\texttt{neurodata.multiverse}")
        with self.voiceover(
            "Psyche can do the same where the truth is known. <bookmark mark='a'/> A synthetic brain, thirty people, "
            "and five regions with planted effects, from none to large. <bookmark mark='b'/> Seventy-two defensible "
            "pipelines: three amounts of smoothing, six thresholds, two exclusion rules, and with or without a "
            "covariate. Each column is a pipeline, each row a question, and gold means yes. <bookmark mark='c'/> "
            "Where nothing was planted, every pipeline says no. For the largest effect, about three quarters say yes. "
            "In between, the pipelines split. <bookmark mark='d'/> Seventy-two pipelines gave forty-four different "
            "maps."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(rows[0]))
            vo.wait_until("a")
            self.play(FadeIn(names))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]), LaggedStart(*[FadeIn(s) for s in grid], lag_ratio=0.003), run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), FadeIn(shares))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks what must be true for a brain map to be evidence. <bookmark mark='a'/> The pipeline: "
            "preprocessing, the model at two levels, and thresholds. <bookmark mark='b'/> Patterns: decoding, "
            "geometry, and encoding models. <bookmark mark='c'/> Connections, waves, and populations of neurons. "
            "<bookmark mark='d'/> And reading the brain out, and how many people a claim needs."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("brain"), B.pic("world"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"when is a brain map evidence?"),
                B.Panel(B.pair(D.gear(), B.pic("steps"), h=2.6, w=3.6, buff=0.7), r"the pipeline"),
                B.Panel(B.pair(B.pic("map_dots"), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"patterns, decoded"),
                B.Panel(B.pair(B.pic("links"), B.pic("wave"), B.pic("neuron"), h=2.2, w=3.0, buff=0.6), r"connections, waves and populations"),
                B.Panel(B.then(B.pair(B.pic("brain")), B.pair(B.pic("speech"), B.people(5, "#FF9F43"))), r"reading it out, and how many people it takes"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 49", font_size=34, color=GREY_B), label(r"Modelling the Brain's Data", font_size=56))
        title_art("psych49", head, 0.25)
        with self.voiceover(
            "This is Part 49 of Psychology, Built: modelling the brain's data."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
