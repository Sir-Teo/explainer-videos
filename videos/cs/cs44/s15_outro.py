from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs44.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        head = label(rf"Part {PART}: \ People and Products", font_size=34).to_edge(UP, buff=0.3)
        with self.voiceover(
            
            "What we built. Fitts's law, out of a hand that corrects itself, and Hick's law, out of the entropy "
            "of a choice. Colour as formulas, with this series' own palette put to the test. The number of users "
            "a study needs, and why five can be too few. The A/B test, the false winners that come from looking "
            "every day, and a test that's safe to look at. And CUPED, which takes away what the past already "
            "explains. One idea runs through it: you can measure people, if you take the care that any experiment "
            "deserves."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (B.pic("target"), r"Fitts's law", HEAD),
                (B.pic("options"), r"Hick--Hyman", DATA),
                (B.pic("two_squares"), r"contrast", YES),
                (B.people(5, h=1.7, lit=(0, 1, 2)), r"how many users", LAM),
                (B.pic("ab"), r"sample size", KERN),
                (VGroup(B.curve(lambda x: 1.0 * np.exp(-x * x / 2.2), -3, 3, GREY_B, 8), B.curve(lambda x: 2.1 * np.exp(-x * x / 0.3), -3, 3, NO, 10)), r"CUPED", NO),
            ], cols=3, vo=vo, marks=["Fitts's law", "Hick's law", "Colour as", "The number", "The A/B", "and CUPED"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"What does a sample ratio mismatch mean?", r"The split is broken; distrust the metrics"),
             (r"What is Goodhart's law?", r"A measure made a target stops measuring")],
            narration="Last checkpoint. What does a sample ratio mismatch tell you? And what is Goodhart's law?",
            answers_narration="The assignment is broken, so every metric is suspect. And when a measure becomes a target, it "
                              "ceases to be a good measure.")

    def payoffs(self):
        card = payoff_card([
            (r"experiments on infrastructure: \ canaries and rollouts", [45, 50]),
            (r"logging events at scale for analysis", [46]),
            (r"ranking and its evaluation", [47]),
            (r"glyphs, \ colour and the GPU", [51]),
            (r"learning theory's view of generalization", [57]),
        ], font_size=23)
        with self.voiceover(
            
            "Where this comes back. Parts 45 and 50 experiment on the machines themselves, with canaries and "
            "staged rollouts. Part 46 builds the pipelines that log all these events. Part 47 ranks search "
            "results, and measures whether it helps. Part 51 draws letters and colour on the GPU. And Part 57 "
            "asks the deeper question: when does what we saw in some people hold for everyone else?"
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"interfaces", r"big targets near the pointer; \ edges and corners for frequent actions"),
            (r"perception", r"respond within 0.1 s, \ show progress past 1 s, \ let people leave past 10 s"),
            (r"colour", r"contrast of 4.5 to 1 for text; \ never colour alone; \ check a colour-blind view"),
            (r"research", r"test with a few users, \ often; \ fix, \ then test again"),
            (r"experiments", r"fix the sample size in advance, \ or use a sequential test; \ check the split"),
        ])
        with self.voiceover(
            
            "In practice. Make the things people use most big and close, and use the edges of the screen. Answer "
            "within a tenth of a second, show progress after one, and after ten let people do something else. "
            "Give text a contrast of at least four and a half to one, never rely on colour alone, and look at "
            "your design as a colour-blind person sees it. Test with a few users, often. And fix the size of an "
            "experiment before it starts, or use a sequential test, and always check the split."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Derive Fitts's law from submovements whose endpoint error is proportional to the distance they cover, "
            r"\ and say what sets the slope $b$.",
            r"Show that the best yes/no questioning for a menu with item probabilities $p_i$ needs between $H$ and "
            r"$H + 1$ questions on average.",
            r"Derive $n \approx 16\sigma^2/\delta^2$ per arm for $\alpha = 0.05$ and power 0.8, \ and the sample size "
            r"for a 5\% lift on a 5\% conversion rate.",
            r"Prove that CUPED's estimator is unbiased and that its variance is $(1-\rho^2)$ times the plain one, \ "
            r"for the optimal $\theta$.",
            r"\textit{Build.} \ Simulate daily peeking with a Bonferroni correction over 30 looks, \ and compare its "
            r"power with the mixture SPRT.",
            r"$\bigstar$ \textit{Research.} \ An always-valid sequential test for experiments with interference.",
        ], font_size=22)
        with self.voiceover(
            "Six problems, with full solutions in the part's notes. Pause on any of them. The fifth is a build "
            "problem: correct for daily peeking the old-fashioned way, by dividing alpha among thirty looks, and "
            "compare its power with the sequential test. The last, marked with a star, is a research problem: a "
            "sequential test that stays valid when the people in an experiment affect each other."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time, Part 45, and the start of Act Nine: the cloud. <bookmark mark='a'/> A modern application rents its computer by "
            "the second, <bookmark mark='b'/> from a building the size of a stadium. <bookmark mark='c'/> Underneath sit power and cooling budgets, <bookmark mark='d'/> virtual "
            "machines shrunk to micro-VMs, <bookmark mark='e'/> containers placed by bin packing, <bookmark mark='f'/> and control loops that keep making "
            "what is match what should be."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("cloud", 2.4), D.server_rack(2.8), buff=1.0), r"next: the cloud", HEAD),
                B.Panel(B.row(D.laptop(2.4), B.pic("clock", 2.2), D.coin(1.0), buff=0.8), r"a computer, rented by the second", HEAD),
                B.Panel(B.row(*[D.server_rack(2.6) for _ in range(9)], buff=0.18), r"a building the size of a stadium", HEAD),
                B.Panel(B.row(D.pylon(2.8, WHITE).set_stroke(width=7), B.pic("thermometer", 2.6), buff=1.4), r"power, and cooling", KERN),
                B.Panel(B.row(pix.box(r"VM", GREY_B, 110, w=3.2, h=2.6), B.arrow(), *[pix.box("", DATA, 30, w=0.7, h=0.6) for _ in range(4)], buff=0.4), r"virtual machines, shrunk", DATA),
                B.Panel(B.row(*[VGroup(*[Rectangle(width=1.6, height=h - 0.08, stroke_width=4, color=c, fill_color=c, fill_opacity=0.45) for h, c in hs]).arrange(UP, buff=0.08) for hs in (((1.6, DATA), (1.2, YES)), ((1.0, HEAD), (1.8, DATA)), ((2.0, YES), (0.8, HEAD)))], buff=0.6), r"containers, packed into bins", DATA),
                B.Panel(B.row(pix.box(r"what is", GREY_B, 64), B.pic("repeat", 1.9), pix.box(r"what should be", YES, 64), buff=0.6), r"loops that keep making them match", YES),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Norman, \textit{The Design of Everyday Things}; \ Card, \ Moran and Newell, \textit{The Psychology of "
             r"Human-Computer Interaction}",
             r"MacKenzie, \textit{Human-Computer Interaction}; \ Kohavi, \ Tang and Xu, \textit{Trustworthy Online "
             r"Controlled Experiments}"],
            [r"Fitts \ (1954); \ Hick \ (1952); \ Hyman \ (1953); \ Meyer et al. \ (1988)",
             r"Nielsen and Landauer \ (1993); \ Machado, \ Oliveira and Fernandes \ (2009); \ Ottosson \ (2020)",
             r"Deng et al. \ (2013, \ CUPED); \ Johari et al. \ (2017); \ Ugander et al. \ (2013)",
             r"Athey et al. \ (2019); \ Warner \ (1965); \ WCAG 2.2"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(2.0)


_ = (NO, YES, KERN, LAM, DATA)
