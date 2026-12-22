from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs61.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES

SHELF = [(r"the machine", r"Harris and Harris; \ Patterson and Hennessy; \ Bryant and O'Hallaron", DATA),
         (r"languages", r"Abelson and Sussman; \ Appel; \ Pierce, \ \textit{Types and Programming Languages}", HEAD),
         (r"algorithms", r"Cormen, \ Leiserson, \ Rivest and Stein; \ Kleinberg and Tardos", YES),
         (r"theory", r"Sipser; \ Arora and Barak; \ Motwani and Raghavan", NO),
         (r"systems", r"Arpaci-Dusseau, \ \textit{OSTEP}; \ Kurose and Ross; \ Kleppmann", KERN),
         (r"software", r"Brooks, \ \textit{The Mythical Man-Month}; \ Ousterhout", LAM),
         (r"research", r"Hamming, \ ``You and Your Research''; \ P\'olya, \ \textit{How to Solve It}", WHITE)]


class Outro(WatchScene):
    def construct(self):
        self.act11()
        self.map_()
        self.problems()
        self.shelf()
        self.goodbye()
        end_screen(self)

    def act11(self):
        head = label(r"Act XI, \ the research frontier", font_size=36).to_edge(UP, buff=0.3)
        rows = VGroup()
        for n, t, d, c in ((56, r"Spectral Graphs and Expanders", r"eigenvalues that know a graph", HEAD),
                           (57, r"Learning Theory", r"when learning is possible", YES),
                           (58, r"Semantics", r"what a program means", DATA),
                           (59, r"Distributed Computing Theory", r"what many processes can compute", LAM),
                           (60, r"Domain-Specific Hardware", r"machines built for one job", KERN),
                           (61, r"Doing Research", r"how results are made", NO)):
            rows.add(VGroup(label(rf"{n}", font_size=28, color=c), label(t, font_size=26, color=WHITE),
                            label(d, font_size=21, color=GREY_A)).arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to(DOWN * 0.2)
        with self.voiceover(
            "The last act went past the degree, to the first year of research. <bookmark mark='a'/> Eigenvalues that "
            "know a graph's shape; theorems about when learning is possible; three meanings for every program; the "
            "limits of what distributed processes can compute; hardware built for a single job; and, in this part, "
            "the methods by which every result in the series was made."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.35), run_time=4)
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"What makes a claim credible?", r"Evidence matched to it, and others able to check"),
             (r"What labels does every number here wear?", r"Computed, measured, published, illustrative")],
            narration="The last checkpoint of the series. What makes a claim credible? And what labels does every number in this series carry?",
            answers_narration="Evidence of the right kind for that claim, and the means for others to check it. And whether it "
                              "was computed, measured, published, or only an illustration.")

    def map_(self):
        title = label(r"Computer Science, \ Built: \ sixty-one parts", font_size=36).to_edge(UP, buff=0.3)
        smap = series_map(current=PART, done=PART).scale(1.0).next_to(title, DOWN, buff=0.4)
        foot = wrapped_label(r"from two piles of pebbles to the open problems: \ every layer built on the one "
                             r"below, \ and every one of them built here", 12.4, font_size=21, color=WHITE).to_edge(
            DOWN, buff=0.4)
        with self.voiceover(
            "And that is the whole map: sixty-one parts. <bookmark mark='a'/> It began with two piles of pebbles and "
            "a rule, and it ends on questions nobody can yet answer. Every layer was built on the one below it, and "
            "every one of them was built here, from gates to a cluster, from a proof to a protocol."
        ) as vo:
            self.play(FadeIn(title))
            vo.wait_until("a")
            self.play(FadeIn(smap), FadeIn(foot))
        self.wait(1.0)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Thirty-three settings, \ five runs each, \ and no real effect: \ show why the spread of the 33 medians "
            r"grows with the number of settings, \ and estimate the runs per setting that bring it under 2\%.",
            r"Prove that the geometric mean of speedups does not depend on the reference machine, \ and build two "
            r"programs on which the arithmetic mean of ratios favours each machine in turn.",
            r"Derive the bootstrap percentile interval for a median, \ and show its width falls like $1/\sqrt{n}$; "
            r"\ check it on chapter 3's thirty runs.",
            r"Twenty independent comparisons are each tested at $\alpha = 0.05$. \ Derive the chance of at least one "
            r"false positive, \ and the Bonferroni threshold that keeps it under 5\%.",
            r"\textit{Build.} \ Rerun chapter 2's experiment with stack randomization turned off, \ more runs per "
            r"setting, \ and a permutation test: \ does environment size move the time on this machine?",
            r"$\bigstar$ \textit{Research.} \ Pick one star from chapter 9's map, \ find its smallest open special "
            r"case, \ and settle it.",
        ], font_size=22)
        with self.voiceover(
            "Six problems, the last of the series, with full solutions in the part's notes. Pause on any of them. "
            "The fifth is a build problem: repeat this part's own experiment with the stack held still, and decide, "
            "with a permutation test, whether the effect that noise hid is really there. The last, marked with a "
            "star, is the research problem of chapter nine, and it is the series' last word: pick one open problem, "
            "find its smallest open case, and settle it."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def shelf(self):
        def names_(*who, c):
            return pix.over(*[label(w, font_size=64, color=c) for w in who], buff=0.3, align=LEFT)
        with self.voiceover(
            "If you want to keep going, here is a shelf. <bookmark mark='a'/> For the machine, Harris and Harris, "
            "Patterson and Hennessy, and Bryant and O'Hallaron. <bookmark mark='b'/> For languages, Abelson and Sussman, Appel, and "
            "Pierce. <bookmark mark='c'/> For algorithms, the book by Cormen, Leiserson, Rivest and Stein, and Kleinberg and Tardos. <bookmark mark='d'/> For "
            "theory, Sipser, Arora and Barak, and Motwani and Raghavan. <bookmark mark='e'/> For systems, the Arpaci-Dusseaus, Kurose and "
            "Ross, and Kleppmann. <bookmark mark='f'/> For software, Brooks and Ousterhout. <bookmark mark='g'/> And for research itself, Hamming's lecture "
            "and Pólya's How to Solve It."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(D.bookshelf(4.0), r"to keep going, a shelf", HEAD),
                B.Panel(B.row(D.chip(2.0), names_(r"Harris, Harris", r"Patterson, Hennessy", r"Bryant, O'Hallaron", c=HEAD), buff=1.0), r"the machine", HEAD),
                B.Panel(B.row(pix.math(r"\lambda", LAM, 220), names_(r"Abelson, Sussman", r"Appel", r"Pierce", c=LAM), buff=1.0), r"languages", LAM),
                B.Panel(B.row(B.pic("graph", 2.2), names_(r"Cormen, Leiserson,", r"Rivest, Stein", r"Kleinberg, Tardos", c=DATA), buff=1.0), r"algorithms", DATA),
                B.Panel(B.row(B.pic("maze", 2.2), names_(r"Sipser", r"Arora, Barak", r"Motwani, Raghavan", c=NO), buff=1.0), r"theory", NO),
                B.Panel(B.row(D.server_rack(2.8), names_(r"the Arpaci-Dusseaus", r"Kurose, Ross", r"Kleppmann", c=KERN), buff=1.0), r"systems", KERN),
                B.Panel(B.row(B.pic("code_page", 2.2), names_(r"Brooks", r"Ousterhout", c=YES), buff=1.0), r"software", YES),
                B.Panel(B.row(B.pic("light_bulb", 2.6), names_(r"Hamming's lecture", r"P\'olya, \textit{How to Solve It}", c=HEAD), buff=1.0), r"and research itself", HEAD),
            ])
        self.clear_scene()

    def goodbye(self):
        title = label(r"Thank you", font_size=48, color=HEAD).move_to(UP * 0.8)
        sub = wrapped_label(r"the pebbles are still there: \ take one, \ and start", 10.0, font_size=26,
                            color=WHITE).next_to(title, DOWN, buff=0.5)
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.2)
        with self.voiceover(
            "This is the end of Computer Science, Built. Thank you for watching all of it. The open problems are "
            "real, and some of them will be solved by people who started exactly where this series did, with a few "
            "pebbles and a rule. Take one, and start."
        ):
            self.play(FadeIn(title), FadeIn(sub), FadeIn(credit))
        self.wait(4.0)


_ = (BG, DATA, KERN, LAM, NO, YES)
