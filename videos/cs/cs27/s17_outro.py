from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES)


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
        head = label(rf"Part {PART}: \ Proofs and Randomness", font_size=38).to_edge(UP, buff=0.3)
        tiles = Group(
            tile(MathTex(r"\mathrm{BPP} \subseteq \mathrm{P/poly}", font_size=44, color=DATA),
                 r"randomness and hardness", DATA),
            tile(MathTex(r"\oplus \notin \mathrm{AC}^0", font_size=50, color=HEAD), r"circuits; \ communication",
                 HEAD),
            tile(MathTex(r"\mathrm{IP} = \mathrm{PSPACE}", font_size=44, color=YES), r"sum-check, \ run", YES),
            tile(MathTex(r"(1 - \tfrac1m)^k", font_size=54, color=LAM), r"zero knowledge", LAM),
            tile(MathTex(r"\tfrac78", font_size=64, color=NO), r"PCP; \ approximation; \ UGC", NO),
            tile(MathTex(r"2^k, \ \mathrm{perm}", font_size=50, color=CTRL), r"fine-grained; \ FPT; \ \#P", CTRL),
        ).arrange_in_grid(rows=2, cols=3, buff=(0.35, 0.35)).move_to(DOWN * 0.2)
        with self.voiceover(
            'This part built executable examples of amplification, fingerprints, random restrictions, interactive proofs and sum-check; checked salted-hash commitments and opened-colour marginals; explored PCP and approximation theorems, unique games, fine-grained and parameterized algorithms; and compared exact counting with average-case experiments. Full finite inputs, models and transcripts support the measurements. A marginal simulator histogram and a small hash-challenge demonstration do not independently establish cryptographic security.'
        ):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.25), run_time=4.0)
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"What does zero knowledge mean?", r"A simulator could produce the verifier's view alone"),
             (r"What does SETH predict for orthogonal vectors?", r"No $n^{2-\epsilon}$ algorithm")],
            narration="Last checkpoint. What does zero knowledge mean? And what does SETH predict for orthogonal vectors?",
            answers_narration="Whatever the verifier sees, it could have simulated alone. And no algorithm beats n squared by a "
                              "polynomial factor.")

    def payoffs(self):
        card = payoff_card([
            (r"codes: \ Reed--Solomon, \ locally testable codes", [28]),
            (r"pseudorandom generators from one-way functions", [29]),
            (r"Fiat--Shamir, \ lattices, \ SNARKs", [30]),
            (r"BQP, \ entanglement and the CHSH game", [53]),
            (r"expanders and Dinur's gap amplification", [56]),
            (r"the hardness of learning", [57]),
        ], font_size=23)
        with self.voiceover(
            'Where this returns: Part 28 develops error-correcting codes and local testing; Part 29 studies pseudorandom generators and one-way functions; Part 30 develops suitable identification, signature, lattice and succinct-argument constructions with their assumptions. Part 53 studies quantum entanglement; Part 56 returns to expanders; Part 57 connects learning hardness with specified computational assumptions. Each connection uses a precise construction rather than a universal conversion between proof systems.'
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"fingerprints", r"compare huge files by a hash or a polynomial: \ $O(\log n)$ bits"),
            (r"proofs you can check", r"rollups, \ zkVMs, \ delegated computation: \ sum-check inside"),
            (r"zero knowledge", r"prove you know a secret without revealing it: \ identity, \ private payments"),
            (r"stopping rules", r"a SETH or 3SUM lower bound: \ stop chasing the exponent"),
            (r"small parameters", r"exponential in $k$, \ not $n$: \ kernels first, \ then search"),
        ])
        with self.voiceover(
            'In practice, choose the object and guarantee first. Fingerprints need a length, field or hash model and an error bound. Succinct verification needs a specified computation and proof-system assumptions. Zero knowledge needs a simulator-based definition for the full verifier view. Fine-grained lower bounds apply conditionally to their exact input and machine models. Parameterized methods trade parameter dependence against input-size work; a small kernel and measured implementation costs help decide whether that trade is useful.'
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Show that $O(k)$ independent runs and a majority vote reduce a BPP algorithm's error from $\tfrac13$ "
            r"to $2^{-k}$, \ using a Chernoff bound.",
            r"Prove that deterministic communication for equality on $n$ bits needs $n$ bits, \ with a fooling set.",
            r"Prove that in sum-check a cheating prover survives with probability at most $nd/p$, \ where $d$ is the "
            r"degree in each variable.",
            r"Show that for vertex cover, \ after Buss's rule, \ a yes-instance has at most $k^2$ edges and $k^2 + k$ "
            r"non-isolated vertices.",
            '\\textit{Build.} Transcript-bound hash challenges for the structured 20-variable example; serialize canonically and test mutations.',
            r"$\bigstar$ \textit{Research.} \ For functions on $n \le 4$ bits, \ find by exhaustive search the "
            r"minimum BLR rejection rate at each distance $\delta$, \ and compare it with $3\delta - 6\delta^2$, "
            r"\ $\delta$, \ and the known bounds.",
        ], font_size=22)
        with self.voiceover(
            'Six exercises connect the definitions with complete finite checks. Prove amplification and the deterministic equality lower bound. Prove sum-check soundness using conditional probabilities, and verify Buss’s kernel argument. Build the transcript-bound hash-challenge demonstration for the structured twenty-variable formula, with canonical serialization, domain separation, uniform challenges and explicit mutation checks; it is not a general security proof. Finally compare all sixty-five thousand five hundred and thirty-six four-bit Boolean functions with the exact BLR minima and inspect witnesses before proposing a higher-dimensional theorem.'
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        def poly():
            f = lambda x: 0.35 * x ** 3 - 1.3 * x
            c = FunctionGraph(f, x_range=[-2.35, 2.35])
            c.set_stroke(YES, 7)
            pts = VGroup(*[Dot([x, f(x), 0], radius=0.14, color=HEAD) for x in (-2.2, -1.3, -0.5, 1.2, 2.2)], *[pix.cross(0.35).move_to([x, f(x), 0]) for x in (0.4, 1.8)])
            return VGroup(c, pts).scale(1.35)
        with self.voiceover(
            "Next time: errors. <bookmark mark='a'/> In 1947 Richard Hamming's weekend jobs kept dying on bad bits, so he taught the "
            "machine to fix them. <bookmark mark='b'/> Polynomials, the same ones that powered sum-check, become codes that survive "
            "scratches. <bookmark mark='c'/> Claude Shannon proved how much noise costs, and it took fifty years to reach his limit. "
            "<bookmark mark='d'/> We will scratch a QR code and recover its message. Part 28, Error-Correcting Codes."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.bits("1011010", size=110), buff=0), r"next: Part 28, Error-Correcting Codes", HEAD),
                B.Panel(B.row(pix.bits("101"), B.crossed(pix.bits("1", size=100)), pix.bits("010"), B.arrow(), B.pic("tape", 2.0), buff=0.4), r"Hamming's weekend jobs, and one bad bit", DATA),
                B.Panel(poly(), r"polynomials that survive scratches", YES),
                B.Panel(B.row(B.plot((lambda x: 0.5 + 0.4 * __import__("math").sin(9 * x) + 0.08 * __import__("math").sin(71 * x), LAM), w=6.5, h=2.8), buff=0), r"Shannon: what noise costs", LAM),
                B.Panel(B.row(VGroup(q := D.qr(3.0), Line(q.get_corner(UL) + DR * 0.3, q.get_corner(DR) + UL * 0.5, stroke_width=22, color=BG)), B.arrow(), D.qr(3.0), buff=0.8), r"a scratched QR code, recovered", HEAD),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Arora and Barak, \textit{Computational Complexity}, \ ch. 7--11, 13--14, 18--22; \ Wigderson, "
             r"\textit{Mathematics and Computation}",
             r"Goldreich, \textit{Computational Complexity: A Conceptual Perspective}; \ Thaler, \textit{Proofs, "
             r"Arguments, and Zero-Knowledge}",
             r"Kushilevitz and Nisan, \textit{Communication Complexity}; \ Cygan et al., \textit{Parameterized "
             r"Algorithms}; \ O'Donnell, \textit{Analysis of Boolean Functions}"],
            [r"Lund, Fortnow, Karloff and Nisan (1990); \ Shamir (1990); \ Goldreich, Micali and Wigderson (1986)",
             r"Arora and Safra (1992); \ Arora, Lund, Motwani, Sudan and Szegedy (1992); \ H\aa stad (2001); \ Dinur "
             r"(2007)",
             r"Khot (2002); \ Khot, Minzer and Safra (2018); \ Impagliazzo and Wigderson (1997); \ Valiant (1979)",
             r"Vassilevska Williams (2018); \ Ji, Natarajan, Vidick, Wright and Yuen (2020)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
