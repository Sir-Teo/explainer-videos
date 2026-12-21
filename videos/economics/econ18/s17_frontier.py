from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ18.common import *  # noqa: F403


def votes_square(n, color, cell=0.36):
    """n votes cost n^2 credits: an n-by-n square of cells."""
    g = VGroup(*[Square(cell, stroke_color=color, stroke_width=1.5, fill_color=color, fill_opacity=0.35)
                 for _ in range(n * n)])
    g.arrange_in_grid(n, n, buff=0.03)
    return g


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ new votes, \ and choosing for machines", r"Can a vote measure how much people "
             r"care, \ and whose preferences should a machine learn?",
             "Chapter fifteen. Frontier: new votes, and choosing for machines.",
             lit={2009: r"Bernheim and Rangel", 2018: r"Lalley and Weyl", 2024: r"social choice for AI"},
             scale=("person", "nation", "world"), horizon=("a decade",))
        self.behavioural()
        self.quadratic()
        self.machines()

    def behavioural(self):
        tag = published_tag(r"Bernheim and Rangel, QJE 124(1) (2009)", corner=DR, font_size=16)
        def ballot(order, h=2.6):
            slip = RoundedRectangle(width=1.5, height=0.62 * len(order) + 0.3, corner_radius=0.08, stroke_width=0, fill_color="#EEF1F6", fill_opacity=1)
            rows = VGroup(*[VGroup(RoundedRectangle(width=1.2, height=0.5, corner_radius=0.08, stroke_width=0, fill_color=VOTE[o], fill_opacity=1),
                                   label(o, font_size=34, color=BLACK)) for o in order]).arrange(DOWN, buff=0.12)
            g = VGroup(slip, rows.move_to(slip))
            return g.scale(h / g.height)
        
        def chip(o, h=1.3):
            return B.note_(o, VOTE[o], 80, 1.3).set(height=h)
        with self.voiceover(
            "The first frontier is inside each person. <bookmark mark='a'/> Welfare economics assumed that what "
            "people choose shows what is good for them. <bookmark mark='b'/> But choices shift with framing, with "
            "defaults, with the moment, as parts seven and forty-five show. <bookmark mark='c'/> Douglas Bernheim and "
            "Antonio Rangel proposed in 2009 to count x as better than y only when y is never chosen while x is "
            "available. <bookmark mark='d'/> The result is a ranking with gaps: where a person's choices conflict, "
            "welfare economics stays silent rather than guess. <bookmark mark='e'/> Deciding which choices to trust, "
            "the planner's in January or the doer's in December, is the new form of Robbins's old question."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(3.0, color=E.ACCENT), D.magnifier(1.2), buff=0.8), r"the first frontier is inside each person", E.ACCENT),
                B.Panel(B.then(D.person(2.0, color=GREY_A), B.note_(r"chooses", GREY_B, 46), B.note_(r"wants", WELF, 46)), r"the old assumption: choice shows welfare", GREY_A),
                B.Panel(B.row(B.note_(r"90\% survive", WELF, 50), label(r"$\neq$", font_size=110, color=CYCLE), B.note_(r"10\% die", CYCLE, 50), buff=0.7), r"but choices bend with the frame (an example)", CYCLE),
                B.Panel(B.row(label(r"$x \succ y$", font_size=120, color=WELF), B.crossed(B.note_(r"ever chose $y$", GREY_B, 48)), buff=1.0), r"count it only if $y$ is never chosen over $x$", WELF),
                B.Panel(B.row(chip("A"), B.arrow(), chip("B"), label("?", font_size=110, color=GREY_B), chip("C"), B.arrow(), chip("D"), buff=0.4), r"a ranking with honest gaps", GREY_A),
                B.Panel(B.row(B.named(D.person(2.0, color=WELF), r"January", WELF, 42), label(r"vs", font_size=60), B.named(D.person(2.0, color=CYCLE), r"December", CYCLE, 42), buff=1.1), r"which self do we trust?", GREY_B),
            ], tag=tag)
        self.clear_scene()

    def quadratic(self):
        sq = VGroup(*[VGroup(votes_square(n, VOTE["E"]), label(rf"{n} vote{'s' if n > 1 else ''}: \ {n * n} "
                                                                  rf"credit{'s' if n > 1 else ''}", font_size=19,
                                                                  color=GREY_A))
                      for n in (1, 2, 3, 4)])
        for g in sq:
            g.arrange(DOWN, buff=0.15)
        sq.arrange(RIGHT, buff=0.7, aligned_edge=DOWN).move_to(UP * 1.25)
        head = label(r"quadratic voting: \ a budget of credits, \ and each extra vote costs more", font_size=28,
                     color=E.ACCENT).to_edge(UP, buff=0.35)
        rows = VGroup(
            label(r"the $n$th vote costs $n^2 - (n-1)^2 = 2n - 1$ credits more", font_size=23, color=RULE),
            label(r"so each voter buys votes until the next costs more than the issue is worth to them", font_size=22),
            label(r"votes in proportion to how much you care: \ intensity, \ not only direction", font_size=23,
                  color=WELF),
            label(r"Lalley and Weyl: \ in large electorates, \ close to the efficient decision; \ collusion is its "
                  r"weak point", font_size=21, color=GREY_A),
            label(r"Colorado's House Democrats ranked spending bills this way in 2019; \ a court later required the "
                  r"votes be public", font_size=21, color=E.ACCENT),
        ).arrange(DOWN, buff=0.25).next_to(sq, DOWN, buff=0.4)
        tag = published_tag(r"Lalley and Weyl, AEA P\&P 108 (2018); \ Posner and Weyl, \emph{Radical Markets} "
                            r"(2018)", corner=DR, font_size=12)
        with self.voiceover(
            "The second frontier is the ballot. One person, one vote cannot record how much anyone cares: a "
            "majority that mildly prefers one plan beats a minority that badly needs another. Quadratic voting gives "
            "each voter a budget of credits. <bookmark mark='a'/> One vote on an issue costs one credit, two votes cost four, "
            "three cost nine, four cost sixteen. <bookmark mark='b'/> So each extra vote costs more than the last: "
            "the nth costs two n minus one. <bookmark mark='c'/> A voter keeps buying until the next vote costs more "
            "than the issue is worth to them, <bookmark mark='d'/> and so casts votes in proportion to how much they "
            "care. <bookmark mark='e'/> Steven Lalley and Glen Weyl showed that in large electorates the result comes "
            "close to the efficient decision. Its weak point is collusion: two people who agree can split their "
            "votes and pay less. <bookmark mark='f'/> In 2019 the Democrats in Colorado's House used it to rank "
            "competing spending bills; a court later required that the votes be made public."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(sq[0], shift=UP * 0.1))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(g, shift=UP * 0.1) for g in sq[1:]], lag_ratio=0.5), run_time=3)
            for mk, r in zip("bcdef", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
        self.clear_scene()

    def machines(self):
        tag = published_tag(r"ICLR 2024 (arXiv 2312.08358); \ ICML 2024, PMLR 235; \ Huang et al., FAccT 2024",
                            corner=DR, font_size=16)
        def ballot(order, h=2.6):
            slip = RoundedRectangle(width=1.5, height=0.62 * len(order) + 0.3, corner_radius=0.08, stroke_width=0, fill_color="#EEF1F6", fill_opacity=1)
            rows = VGroup(*[VGroup(RoundedRectangle(width=1.2, height=0.5, corner_radius=0.08, stroke_width=0, fill_color=VOTE[o], fill_opacity=1),
                                   label(o, font_size=34, color=BLACK)) for o in order]).arrange(DOWN, buff=0.12)
            g = VGroup(slip, rows.move_to(slip))
            return g.scale(h / g.height)
        
        def chip(o, h=1.3):
            return B.note_(o, VOTE[o], 80, 1.3).set(height=h)
        with self.voiceover(
            "The newest frontier is choosing for machines. <bookmark mark='a'/> Large language models are tuned on "
            "many people's comparisons between pairs of answers. <bookmark mark='b'/> Fitting a single reward to "
            "everyone's comparisons aggregates their preferences, so it is a social choice rule. But which one? "
            "<bookmark mark='c'/> Anand Siththaranjan, Cassidy Laidlaw and Dylan Hadfield-Menell showed in 2024 that, "
            "when annotators differ in ways the data don't record, the standard method implicitly runs Borda's "
            "count. <bookmark mark='d'/> Which means, by Gibbard and Satterthwaite, that annotators can gain by "
            "misreporting. <bookmark mark='e'/> Vincent Conitzer and colleagues argued the same year that the "
            "questions of alignment, who gives feedback, what kind, and how to combine it, are social choice's "
            "questions. <bookmark mark='f'/> And in 2023 Anthropic and the Collective Intelligence Project asked "
            "about a thousand Americans to propose and vote on rules for a model, then trained one on the result. "
            "Condorcet's problem has a new electorate."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pic("robot_head", 3.2), r"the newest: choosing for machines", E.ACCENT),
                B.Panel(B.row(B.note_(r"answer 1", WELF, 50), label(r"or", font_size=60), B.note_(r"answer 2", GREY_B, 50), B.people(4, GREY_A, 1.4), buff=0.6), r"people compare pairs of answers", GREY_A),
                B.Panel(B.then(B.people(6, GREY_A, 1.0, 3), D.gear(0.9, color=RULE), B.pic("robot_head", 2.2)), r"one reward from many people: a voting rule!", RULE),
                B.Panel(B.row(ballot("DEBCA", 3.0), B.arrow(), B.pic("robot_head", 2.4), buff=0.9), r"2024: and the rule is Borda's", VOTE["D"]),
                B.Panel(B.row(D.person(2.4, color=CYCLE), B.pic("mask", 2.0), buff=0.8), r"so annotators can gain by misreporting", CYCLE),
                B.Panel(B.row(*[B.note_(t, RULE, 46, 3.2) for t in (r"who?", r"what kind?", r"combined how?")], buff=0.5), r"alignment's questions are social choice's", RULE),
                B.Panel(B.row(B.people(30, WELF, 0.7, 10, buff=0.1), B.arrow(), B.pic("robot_head", 2.4), buff=0.8), r"2023: about 1,000 Americans vote on its rules", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
