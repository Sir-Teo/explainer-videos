from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (BG, COST, CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono, wang_grid)


def tile(content, caption, color, TW=3.6, TH=2.3):
    frame = RoundedRectangle(width=TW + 0.3, height=TH + 0.75, corner_radius=0.15, stroke_color=GREY_D,
                             stroke_width=1.5, fill_color=BG, fill_opacity=1)
    if content.width > TW:
        content.scale_to_fit_width(TW)
    if content.height > TH:
        content.scale_to_fit_height(TH)
    content.move_to(frame.get_center() + UP * 0.25)
    cap = label(caption, font_size=22, color=color).move_to(frame.get_bottom() + UP * 0.3)
    return Group(frame, content, cap)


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
        t = load("tiles")
        g8 = next(r for r in t["rects"] if r["n"] == 8)["grid"]
        hat = load("hat")
        hp = Polygon(*[np.array([x, y, 0]) for x, y in hat["P"]], color=HEAD, stroke_width=3).set_fill(HEAD, 0.35)
        tiles = Group(
            tile(MathTex(r"A \le_m B", font_size=50, color=DATA), r"reductions; \ Rice", DATA),
            tile(mono("print(s % s)", 30, LAM), r"quines; \ Kleene", LAM),
            tile(wang_grid(t["tiles"], g8, s=0.26), r"dominoes and tiles", YES),
            tile(MathTex(r"x^2 - 61y^2 = 1", font_size=44, color=CTRL), r"Hilbert's tenth", CTRL),
            tile(MathTex(r"C(x),\ \Omega", font_size=50, color=NO), r"G\"odel; \ Chaitin", NO),
            tile(hp, r"the hat \ (2023)", HEAD),
        ).arrange_in_grid(rows=2, cols=3, buff=(0.35, 0.35)).move_to(DOWN * 0.2)
        head = label(rf"Part {PART}: \ Undecidable", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            "What we built in this part. Decidable, recognizable and co-recognizable, and reductions that carry impossibility from one problem to the next. Rice's theorem for nontrivial extensional properties of unbounded programs. Programs that print their own source, in Python and in Pebble. Dominoes, tiles and Diophantine equations, each hiding a Turing machine, and the hat. Gödel's theorems, proved from halting; oracles and the arithmetic hierarchy; Kolmogorov complexity and Chaitin's Omega; and the busy beaver, where proof runs out."
        ):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t_, shift=UP * 0.15) for t_ in tiles], lag_ratio=0.25), run_time=4.0)
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Is halting recognizable?", r"Yes; its complement isn't"),
             (r"What is $\Omega$?", r"The halting probability of a universal prefix machine")],
            narration="Last checkpoint. Is halting recognizable? And what is Omega?",
            answers_narration="Yes, though its complement is not. And Omega is the probability that a universal prefix-free "
                              "machine halts on random input.")

    def payoffs(self):
        card = payoff_card([
            (r"the time hierarchy, \ by the same diagonal", [26]),
            ('Rice: restricted fragments and incomplete proof search', [54]),
            (r"safety in access control is undecidable \ (HRU)", [55]),
            (r"the trojan compiler, \ built from a quine", [55]),
            (r"Occam's razor and compression", [57]),
            (r"recursion as a fixed point", [58]),
        ], font_size=23)
        with self.voiceover(
            "Where this comes back. Part 26 proves the time hierarchy theorem with the same diagonal, and asks the question this part cannot answer: not whether, but how fast. Part 54 checks proofs and specifications, using restrictions or incomplete proof search where general decision is impossible. Part 55 shows that safety in access control is undecidable, and builds Ken Thompson's trojan compiler on a quine. Part 57 turns Kolmogorov's idea into Occam's razor for learning, and Part 58 makes recursion a fixed point, the semantic cousin of Kleene's theorem."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"static analysis", 'unbounded nontrivial extensional properties: exact total analysis is impossible'),
            (r"security", 'unbounded semantic malware classification; sandbox a specified finite model'),
            (r"language design", r"type systems and build files that are \textbf{deliberately} not Turing "
                                 r"complete"),
            (r"compilers", r"depth limits on templates and type checking; \ timeouts on optimization"),
            (r"testing", 'unbounded domains cannot be exhausted; finite exhaustive model tests can prove absence'),
        ])
        with self.voiceover(
            'In practice, specify the model and the exact question. Terminating exact analysis of a nontrivial extensional property over universal unbounded programs is impossible; practical tools use approximations or restrictions. Finite compiler limits are different from ideal universality. Testing an unbounded input domain cannot exhaust it. Exhaustive testing of a fully specified FINITE model, however, can establish absence of bugs within that model. Keep those scopes distinct.'
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Prove that $EQ_{TM}$ is neither recognizable nor co-recognizable.",
            r"Use Rice's theorem to show that ``$M$ accepts a palindrome'' is undecidable, \ and explain why ``$M$ has "
            r"a palindrome as its \textit{description}'' is not.",
            r"Prove that a language is decidable iff some machine enumerates it in increasing order.",
            r"Show that $C(x) \le |x| + c$, \ and that $C(x\,x) \le C(x) + c$; \ conclude that at most half of all "
            r"strings of each length have $C(x) < |x| - 1$.",
            r"\textit{Build.} \ A Pebble-language program that prints its own source \textbf{backwards}; \ run it on "
            r"the emulator.",
            '$\\bigstar$ \\textit{Research.} PCP with 3 dominoes: certify cases with word length $\\le3$; seek an explicit general shortest-match bound.',
        ], font_size=22)
        with self.voiceover(
            'Six problems. The notes give worked solutions to the first five, including an executed Pebble program that prints its own source backwards. The starred task explores finite three-domino PCP instances with explicit certificates and cutoff statuses, then asks about a computable general bound. Finiteness alone guarantees that some bound exists for a fixed finite family; finding a useful explicit bound is a different task. The unrestricted three-domino decision problem remains the research lead.'
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            'Next time: this part asked what can be computed at all. <bookmark mark=\'a\'/> Part 26 asks what can be computed quickly. <bookmark mark=\'b\'/> In 1956 Gödel wrote to John von Neumann about the cost of finding proofs compared with checking them. <bookmark mark=\'c\'/> Cook and Levin later proved SAT complete for NP, and Karp linked twenty-one further problems by reductions. <bookmark mark=\'d\'/> The P versus NP question remains open after more than fifty years. Part 26, P versus NP.'
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.tick(1.1), pix.math(r"\text{or}", GREY_B, 70), pix.cross(1.0), buff=0.7), r"what can be computed at all?", GREY_A),
                B.Panel(B.row(B.pic("clock", 2.6), pix.math(r"\mathsf{P} \overset{?}{=} \mathsf{NP}", HEAD, 140), buff=1.0), r"next: what can be computed quickly?", HEAD),
                B.Panel(B.row(B.pic("envelope", 2.2), B.named(pix.math(r"\text{find}\ \ ?\ \ \text{check}", DATA, 90), r"G\"odel to von Neumann, 1956", GREY_A, 50), buff=1.0), r"is finding a proof harder than checking one?", DATA),
                B.Panel(B.row(pix.box(r"SAT", YES, 80), pix.over(*[pix.cells([""] * 7, color=LAM, side=0.6) for _ in range(3)], buff=0.05), buff=1.0), r"one complete problem, then twenty-one more", LAM),
                B.Panel(B.row(B.pic("hourglass", 2.6), B.named(B.say_("50", HEAD, 170), r"years, and still open", GREY_A, 52), buff=1.0), r"Part 26, P versus NP", HEAD),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Sipser, \textit{Introduction to the Theory of Computation}, \ ch. 4--6; \ Rogers; \ Soare, "
             r"\textit{Turing Computability}",
             r"Boolos, Burgess and Jeffrey, \textit{Computability and Logic}; \ Li and Vit\'anyi, \textit{An "
             r"Introduction to Kolmogorov Complexity}",
             r"Matiyasevich, \textit{Hilbert's Tenth Problem}; \ Gr\"unbaum and Shephard, \textit{Tilings and "
             r"Patterns}"],
            [r"Post (1946); \ Rice (1953); \ Berger (1966); \ Davis (1973); \ Jones, Sato, Wada and Wiens (1976)",
             r"Chaitin (1975); \ Calude, Dinneen and Shu (2002); \ Aaronson (2020); \ Neary (2015)",
             r"Jeandel and Rao (2015); \ Smith, Myers, Kaplan and Goodman-Strauss (2023); \ Cubitt et al. (2015)",
             r"Koymans and Pagano (2024); \ Alp\"oge, Bhargava, Ho and Shnidman (2025); \ Koenigsmann (2016)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
