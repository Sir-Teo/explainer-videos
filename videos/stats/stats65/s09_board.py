from __future__ import annotations

from explainer.boards import board_section
from videos.stats.stats65.common import *  # noqa: F403


class FullBoard(LectureMixin, StatsScene):
    def construct(self):
        self.card_voiceover("Chapter eight. The full Coverage Board: every promise of the degree, tested.", 8,
                            r"The full Coverage Board", r"Every promise, \ kept or broken")
        self.ask("Across the degree, broken promises on the Board came mostly from...",
                 ["violated assumptions and habits", "random bad luck"], 0,
                 say="The full Coverage Board: every promise made in sixty-five parts, kept or broken. Where did "
                     "most of the broken rows come from?",
                 reveal="Violated assumptions and habits: skewed data, peeking, selection, too few clusters. Not "
                        "bad luck, which the Monte Carlo error accounts for.")
        self.recall()
        self.mosaic()
        self.breaks()
        self.keeps()
        self.stages_()
        self.memorable()
        self.cannot()
        self.lesson()
        self.answer()

    def recall(self):
        f = load("fullboard")
        self.lad_voiceover(
            "<bookmark mark='a'/> The Coverage Board collects repeated-sampling experiments across the course. <bookmark mark='b'/> A row has a specific target, nominal level, simulation design and achieved rate; some coverage rows average many correlated intervals within a replicate. <bookmark mark='c'/> Its kept, conservative and broken labels use a three-Monte-Carlo-SE screening rule. Where supplied, the SE comes from independent dataset-level averages. Legacy rows use a nominal Bernoulli reference. These labels are descriptive diagnostics rather than simultaneous hypothesis tests across the course. <bookmark mark='d'/> The rebuilt mosaic derives its row count, part count and stage totals from all current cached Board inputs. Missing inputs are rebuilt before totals are quoted, and their hashes are saved with this part.",
            [(r"\text{a row}", r":", r"\text{a method's promise}", 40),
             (r"\text{tested}", r":", r"\text{by simulation, \ many times}", 40),
             (r"\text{verdict}", r":", r"\text{kept, \ conservative, \ broken}", 40),
             (r"\text{now}", r":", rf"{f['n']} \ \text{{rows, \ {f['parts']} parts}}", 40)],
            [r"Part 1", r"nominal level", r"three Monte Carlo SEs", r"the degree"],
            colors=[(3, S.ACCENT)])

    def mosaic(self):
        f = load("fullboard")
        bm = BoardMosaic(f["rows"], width=12.6, tile_h=0.17, center=[0, -2.3, 0])
        ax = bm.axis()
        v = f["verdict"]
        head = label(r"The Coverage Board, \ the whole degree", font_size=34).to_edge(UP, buff=0.4)
        leg = VGroup(*[VGroup(Square(0.2, stroke_width=0, fill_color=c, fill_opacity=0.9), label(rf"{t}: \ {v.get(k, 0)}", font_size=24, color=c)).arrange(RIGHT, buff=0.15)
                       for k, c, t in (("kept", S.KEPT, r"kept"), ("conservative", S.EST, r"conservative"), ("broken", S.RESID, r"broken"))])
        leg.arrange(RIGHT, buff=0.6).next_to(head, DOWN, buff=0.3)
        with self.voiceover(
            f"<bookmark mark='a'/> Here it is, every row as a tile, stacked above its part, from the first course on the "
            f"left to the research frontier on the right. <bookmark mark='b'/> {v.get('kept', 0)} promises kept. <bookmark "
            f"mark='c'/> {v.get('conservative', 0)} conservative under this simulation criterion, potentially paying in width or power. <bookmark mark='d'/> "
            f"And {v.get('broken', 0)} broken. The exact fraction is determined by the current computations. These are deliberately selected demonstrations, not an estimate of how often statistical methods fail in practice. Most broken rows were put "
            f"on the Board on purpose, as the naive method beside its repair: the iid error bar beside the clustered one, the "
            f"in-sample value beside the split one, the unweighted interval beside the weighted one."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ax))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(t) for t in bm.tiles()], lag_ratio=0.004), run_time=4)
            vo.wait_until("b")
            self.play(FadeIn(leg[0]), Indicate(bm.verdict("kept"), color=S.KEPT, scale_factor=1.0))
            vo.wait_until("c")
            self.play(FadeIn(leg[1]), Indicate(bm.verdict("conservative"), color=S.EST, scale_factor=1.0))
            vo.wait_until("d")
            self.play(FadeIn(leg[2]), Indicate(bm.verdict("broken"), color=S.RESID, scale_factor=1.0))
        self.wait(1.5)
        self.clear_scene()

    def breaks(self):
        board_section(self, [
            ("!shield_check ?", r"what breaks a promise?"),
            ("links p5", r"counting friends as strangers", S.RESID),
            ("eye star", r"peeking, and picking winners", S.RESID),
            ("phone /= world", r"asking the wrong people", S.RESID),
            ("cloud ruler", r"forgetting the noise in the measuring", S.RESID),
        ], narration=("<bookmark mark='a'/> What breaks a promise, in the Board's own words. <bookmark mark='b'/> Ignored dependence: "
            "clustered pupils analysed as independent in Part thirty-five, two random walks regressed on each other in Part "
            "thirty-eight, benchmark questions in Part sixty-four. <bookmark mark='c'/> Selection and adaptivity: peeking at "
            "five looks in Part thirty-five, the winner's Wald interval in Part fifty-six, intervals after Thompson sampling in "
            "Part fifty-eight. <bookmark mark='d'/> A sample that is not the population: the opt-in poll of Part forty-one, the "
            "shifted sample of Part sixty, this part's unweighted intervals. <bookmark mark='e'/> And noise left out of the "
            "model: measurement error in Part forty-one, privacy noise in Part sixty-three, a judge's errors in Part "
            "sixty-four."))

    def keeps(self):
        board_section(self, [
            ("shield_check key", r"and what keeps one?"),
            ("dice scales", r"randomize, and let the lottery speak", S.KEPT),
            ("shuffle = shuffle", r"things you may swap without harm", S.KEPT),
            ("umbrella ruler", r"errors that don't trust the model", S.KEPT),
            ("quill snip", r"honesty about what you chose", S.KEPT),
        ], narration=("<bookmark mark='a'/> What keeps one. <bookmark mark='b'/> Randomization, which makes a design's own "
            "probabilities the basis of inference: Fisher's tests, Neyman's intervals, PPI's random human labels. <bookmark "
            "mark='c'/> Exchangeability, used carefully: permutation tests, conformal prediction, and weights when it fails. "
            "<bookmark mark='d'/> Robust variances that do not trust the model: the sandwich, cluster-robust errors, the "
            "bootstrap of clusters. <bookmark mark='e'/> And honest bookkeeping of what was chosen from the data: sample "
            "splitting, selective inference, anytime-valid tests."))

    def lesson(self):
        f = load("fullboard")
        self.lad_voiceover(
            "<bookmark mark='a'/> The degree's lesson, in one line of the Board. <bookmark mark='b'/> A procedure's promise is a statement about repeated use, and it can be checked: by proof where possible, by simulation in the modeled settings. Passing finitely many simulations cannot establish a theorem for every distribution. <bookmark mark='c'/> The methods that keep their promises are the ones whose assumptions are made true by design, or made weak enough to be believable. <bookmark mark='d'/> And a broken row is not an embarrassment. It is the most useful thing a statistician can show a colleague: here is the method you were about to use, and here is what it actually does.",
            [(r"\text{a promise}", r":", r"\text{about repeated use, \ checkable}", 40),
             (r"\text{check it}", r":", r"\text{proof if possible, \ simulation always}", 40),
             (r"\text{kept by}", r":", r"\text{design, \ or weak assumptions}", 40),
             (r"\text{a broken row}", r":", r"\text{the most useful thing to show}", 40)],
            [r"frequentist calibration", r"Part 7", r"the pattern", r"the Board's purpose"],
            colors=[(2, HONC)])

    def stages_(self):
        f = load("fullboard")
        bs = f["by_stage"]
        names = ("foundations", "methods", "the master's", "theory", "the frontier")
        hues = {"kept": S.KEPT, "conservative": S.EST, "broken": S.RESID}

        def stage(k):                                               # a tile for every row of the stage, by its verdict
            c = bs.get(str(k), {})
            tiles = [Square(0.36, stroke_width=0, fill_color=hues[v], fill_opacity=0.95) for v in hues for _ in range(c.get(v, 0))]
            words = ", ".join(f"{c.get(v, 0)} {v}" for v in hues if c.get(v, 0))
            return VGroup(*tiles).arrange_in_grid(cols=min(20, max(len(tiles), 1)), buff=0.08), rf"{names[k - 1]}: {words}"

        board_section(self, [("clipboard shield_check", r"the Board, stage by stage")] + [stage(k) for k in range(1, 6)], narration=(
            "<bookmark mark='a'/> The Board by stage. <bookmark mark='b'/> The foundations tested a handful of promises, "
            "mostly the first intervals and their small-sample failures. <bookmark mark='c'/> The methods stage tested the "
            "everyday tools, and found the classic traps: unadjusted multiple comparisons, overdispersion, the wrong "
            "variance. <bookmark mark='d'/> The master's stage holds the most rows, because it holds the most methods. "
            "<bookmark mark='e'/> The theory stage tested what theorems promise in finite samples, and found many "
            "conservative rows, the price of worst-case guarantees. <bookmark mark='f'/> And the frontier tested the newest "
            "methods against the naive ones they replace."))

    def memorable(self):
        f = load("fullboard")
        def achieved(part, token):
            matches = [r for r in f["rows"] if r["part"] == part and token in r["method"]]
            if len(matches) != 1:
                raise ValueError((part, token, len(matches)))
            return 100 * matches[0]["achieved"]
        poll = achieved(41, "opt-in poll")
        immortal = achieved(40, "immortal time")
        peek = achieved(35, "peeking:")
        pupil = achieved(35, "pupil-level CI")
        reused = 100 * f["holdout_reuse_accuracy"]
        board_section(self, [
            ("star*5", r"five results to remember"),
            (rf"phone {poll:.1f}\%", r"a ``90\%'' interval, from an opt-in poll", S.RESID),
            (rf"clock heart {immortal:.1f}\%", r"another, counting time that couldn't be lost", S.RESID),
            (rf"eye*3 {peek:.1f}\%", r"a 5\% error rate, after five peeks", S.RESID),
            (rf"schoolhouse {pupil:.1f}\%", r"an interval that forgot the classrooms", S.RESID),
            (rf"coin {reused:.1f}\%", r"``accuracy'' for a coin flip, by reusing a test", S.RESID),
        ], narration=(f"<bookmark mark='a'/> Five results worth remembering, with figures read from the current computations. "
            f"<bookmark mark='b'/> The opt-in poll of Part forty-one, whose ninety percent interval covered the truth "
            f"{poll:.1f} percent of the time in its simulation. <bookmark mark='c'/> The Cox model that counted immortal "
            f"time in Part forty covered {immortal:.1f} percent. <bookmark mark='d'/> Peeking at a z test five times "
            f"in Part thirty-five turned a five percent test into a {peek:.1f} percent test. "
            f"<bookmark mark='e'/> Its pupil-level interval for a school-randomized trial covered {pupil:.1f} percent. "
            f"<bookmark mark='f'/> And, from off the Board, Part sixty-four's reused holdout reported {reused:.1f} "
            f"percent accuracy for a coin flip. These are selected examples from particular simulation designs, "
            f"not universal numerical failure rates for those methods."))

    def cannot(self):
        self.lad_voiceover(
            "<bookmark mark='a'/> What the Board cannot show. <bookmark mark='b'/> Coverage is one property. A kept interval can be uselessly wide, and a test of the right size can have no power: the Board's rows recorded widths and power where they mattered, but the verdict ignores them. <bookmark mark='c'/> Coverage is marginal, over repeated samples from one simulated world; Part fifty-seven showed that conditional coverage is a different, harder promise. <bookmark mark='d'/> And every row is about the World or the Museum as simulated. A kept row means compatibility with its nominal rate in this experiment, and does not establish the assumptions on new data. A non-rejection of miscalibration is not proof of correct coverage. The Board is evidence, not proof.",
            [(r"\text{not shown}", r":", r"\text{width, \ power}", 40),
             (r"\text{marginal}", r":", r"\text{not conditional}", 40),
             (r"\text{simulated}", r":", r"\text{flaws nobody imagined}", 40),
             (r"\text{so}", r":", r"\text{evidence, \ not proof}", 40)],
            [r"efficiency", r"Part 57", r"the World's limits", r"humility"],
            colors=[(3, NAIVEC)])
