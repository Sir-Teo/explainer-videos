from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono,
                                   words)


def lit_tex(l):
    return rf"x_{l}" if l > 0 else rf"\bar x_{-l}"


class Sumcheck(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.arith()
        self.rounds()
        self.cheat()
        self.ipspace()

    def way_in(self):
        with self.voiceover(
            "A charity says it raised exactly a million pounds, in small gifts. You can't add them all up. "
            "<bookmark mark='a'/> So you ask for the total of each half of the year. The two must add up. "
            "<bookmark mark='b'/> Then you pick one half and ask for its halves, and so on, down to a single "
            "receipt. <bookmark mark='c'/> But a lie could be hiding in the half you didn't pick. Could you leave "
            "it nowhere to hide?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("piggy > ?"), r"a million, in small gifts"),
                B.Panel(picture("calendar + calendar = piggy"), r"two halves must add up"),
                B.Panel(B.row(D.stack(1) if 0 else pix.cells(["1/2","1/4","1/8","1/16"],color="#5AC8FA",side=1.4,size=42),B.arrow(),D.invoice(2.4),buff=0.6), r"down to one receipt"),
                B.Panel(picture("mask > ?"), r"where could a lie hide?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Sum-check and IP = PSPACE", r"How can a verifier check an exponential sum?", lit=(1990,), extra=((1990, r"Lund--Fortnow--Karloff--Nisan; \ Shamir"),), part=PART, said="Chapter six. Sum-check and IP equals PSPACE.")

    def arith(self):
        s = load("sumcheck")
        head = label(r"Arithmetization: \ formulas become polynomials", font_size=32).to_edge(UP, buff=0.35)
        f = MathTex(r" \wedge ".join("(" + r" \vee ".join(lit_tex(l) for l in c) + ")" for c in s["clauses"]),
                    font_size=30, color=HEAD).next_to(head, DOWN, buff=0.4)
        if f.width > 13:
            f.width = 13
        rules = VGroup(
            MathTex(r"\bar x \;\to\; 1 - x \qquad a \wedge b \;\to\; a \cdot b \qquad a \vee b \vee c \;\to\; "
                    r"1 - (1-a)(1-b)(1-c)", font_size=32, color=WHITE),
            MathTex(r"\#\mathrm{SAT}(\varphi) \;=\; \sum_{x \in \{0,1\}^n} P_\varphi(x)", font_size=38, color=YES),
        ).arrange(DOWN, buff=0.35).next_to(f, DOWN, buff=0.45)
        notes = VGroup(
            label(r"on 0/1 inputs $P_\varphi$ equals the formula; \ but it is defined on any field: \ here $\mathbb{F}_{97}$",
                  font_size=21, color=WHITE),
            label(rf"degree $\le m$ = {len(s['clauses'])} in each variable \ (one factor per clause)", font_size=21,
                  color=DATA),
            label(rf"the prover claims the sum is {s['true']}: \ the number of satisfying assignments", font_size=21,
                  color=HEAD),
            label(r"a sum of $2^n$ terms: \ too many for the verifier to add up", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.2).next_to(rules, DOWN, buff=0.45)
        with self.voiceover(
            
            "Now a formula of trues and falses becomes ordinary arithmetic. <bookmark mark='a'/> True is one and "
            "false is zero. Not x becomes one minus x, and becomes times, and a clause turns into one minus a "
            "product. <bookmark mark='b'/> Put in zeros and ones, and you get exactly the formula's answer. Add "
            "that up over every choice, and you've counted the ways to satisfy it. <bookmark mark='c'/> But now "
            "you can also put in two, or fifty. We count round a clock with ninety-seven numbers, and the degree "
            "here is at most five. <bookmark mark='d'/> This formula can be satisfied in seven ways. <bookmark "
            "mark='e'/> Seven fits on that clock. For bigger counts you'd need a bigger clock."
        ) as vo:
            self.play(FadeIn(head), FadeIn(f))
            vo.wait_until("a")
            self.play(FadeIn(rules[0]))
            vo.wait_until("b")
            self.play(FadeIn(rules[1]))
            for mk, n_ in zip("cde", [VGroup(notes[0], notes[1]), notes[2], notes[3]]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def rounds(self):
        self.ask(r"A sum over $2^n$ points. \\ How many rounds does sum-check need?", [r"$2^n$", r"$n$", r"$1$"], 1,
                 say="The claim is a sum over two to the n points. How many rounds of conversation does sum-check need?",
                 reveal="n: one round per variable.")
        s = load("sumcheck")
        head = label(r"One variable at a time", font_size=34).to_edge(UP, buff=0.3)
        log = [r for r in s["log"] if "round" in r]
        rows = []
        prev = s["true"]
        for r in log:
            g = r["g"]
            rows.append([str(r["round"]), ", ".join(map(str, g)), f"{g[0]} + {g[1]} = {(g[0] + g[1]) % s['p']}",
                         str(prev), str(r["r"]), str(r["next"])])
            prev = r["next"]
        tab = grid_table([r"round $i$", r"$g_i(0), \ldots, g_i(5)$", r"$g_i(0) + g_i(1)$", r"claim", r"random $r_i$",
                          r"new claim $g_i(r_i)$"], rows, widths=[1.4, 3.6, 2.4, 1.2, 1.8, 2.6], row_h=0.48,
                         font_size=19, mono_cols=(1,), colors=[[WHITE, DATA, YES, HEAD, LAM, HEAD]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        fin = s["log"][-1]
        lines = VGroup(
            label(r"$g_i(X)$ = the sum with $x_1..x_{i-1}$ fixed to the random values so far, \ $x_i = X$, \ and the "
                  r"rest summed over 0/1", font_size=20, color=WHITE),
            label(r"the verifier checks $g_i(0) + g_i(1)$ = the current claim, \ then replaces the claim by $g_i$ at "
                  r"a random point", font_size=20, color=DATA),
            label(rf"at the end one evaluation of $P_\varphi$ at the random point: \ {fin['final']} = {fin['claim']}: "
                  r"\ accepted", font_size=20, color=YES),
            label('$n$ rounds, degree-dependent field work, one final evaluation; field-valued sum',
                  font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.18).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "Here's how to leave a lie nowhere to hide. <bookmark mark='a'/> The prover sends the whole curve for "
            "the first variable, described by six numbers. <bookmark mark='b'/> The values at zero and at one are "
            "the two halves, so they must add up to the claim. Then the checker picks a random point anywhere on "
            "the curve, and its value becomes the new claim. <bookmark mark='c'/> Do that four times, and every "
            "variable has a number. The checker puts all four into the formula, just once, and compares. "
            "<bookmark mark='d'/> So a sum with exponentially many terms is checked with a few small messages."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]), FadeIn(VGroup(*tab.cells[1][:2])))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[1][2:])), FadeIn(lines[1]))
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[2:]], lag_ratio=0.5), run_time=3.0)
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def cheat(self):
        s = load("sumcheck")
        head = label(r"Catching a liar", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(rf"a cheater claims {s['true'] + 1}: \ its round-1 polynomial cannot be the true one", font_size=22,
                  color=WHITE),
            label(r"two different polynomials of degree $\le d$ agree on at most $d$ points", font_size=22,
                  color=DATA),
            label(r"so the random $r_i$ hits a point where the lie becomes true \ with probability $\le d/p$",
                  font_size=22, color=HEAD),
            label(r"otherwise the lie is carried into the next round, \ and caught at the end", font_size=22,
                  color=WHITE),
            label(rf"over $\mathbb{{F}}_{{{s['p']}}}$: \ the best cheater survives {s['cheat_survive'] * 100:.1f}\% "
                  rf"of {words(s['trials'])} runs; \ the bound $1 - (1 - 5/97)^4$ is {s['bound'] * 100:.1f}\%",
                  font_size=22, color=NO),
            label(rf"over a field of about a million: \ survival 0 in 300 runs \ (bound {s['big_bound']:.0e})",
                  font_size=22, color=YES),
        ).arrange(DOWN, buff=0.32).next_to(head, DOWN, buff=0.55)
        with self.voiceover(
            
            "What can a liar do? <bookmark mark='a'/> If the claim is false, the liar has to send a false curve, "
            "or the two halves won't add up. <bookmark mark='b'/> But two different curves of low degree can "
            "cross at only a few points. <bookmark mark='c'/> So the random point almost surely lands where they "
            "differ, and then the liar has to defend a new lie. <bookmark mark='d'/> In the last round there's "
            "nothing left to hide behind, because the checker works it out alone. The chance of slipping through "
            "is at most the number of rounds times the degree, over the size of the clock. <bookmark mark='e'/> "
            "Here's our best liar, in three thousand tries. <bookmark mark='f'/> With a clock of about a million, "
            "it never got through."
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def ipspace(self):
        def chess(n=6, s=0.45):
            return VGroup(*[Square(side_length=s, stroke_width=0, fill_color=GREY_B if (i + j) % 2 else GREY_D, fill_opacity=1).move_to([j * s, -i * s, 0]) for i in range(n) for j in range(n)],
                          *[Circle(radius=0.16, stroke_width=0, fill_color=c, fill_opacity=1).move_to([j * s, -i * s, 0]) for i, j, c in ((0, 2, NO), (1, 4, NO), (4, 1, YES), (3, 3, YES), (5, 4, YES))])
        with self.voiceover(
            
            "This was a breakthrough. <bookmark mark='a'/> A conversation can prove how many solutions there are, "
            "and nobody knows a short written proof for that. <bookmark mark='b'/> Weeks later Adi Shamir went "
            "further, to formulas with for all and there exists. For all becomes a product, and there exists "
            "becomes another. <bookmark mark='c'/> One more trick keeps the curves simple. <bookmark mark='d'/> "
            "In the other direction, a perfect prover can be worked out with a polynomial amount of memory. "
            "<bookmark mark='e'/> So talking with coins proves exactly what polynomial memory can compute. You "
            "can be convinced who wins a board game, without ever seeing the winning line in full. <bookmark "
            "mark='f'/> And it was the first big idea to get past one of the barriers that had stopped people on "
            "P and NP."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(pix.math(r"\mathrm{IP} = \mathrm{PSPACE}", HEAD, 200), r"Shamir, 1990", HEAD),
                B.Panel(B.row(pix.math(r"\#\mathrm{SAT}", DATA, 130), B.arrow(), B.pic("speech", 2.0), pix.tick(1.1), buff=0.7), r"even counting can be checked by talking", WHITE),
                B.Panel(pix.lines((r"\forall x \;\to\; \prod_x", DATA), (r"\exists x \;\to\; 1 - \prod_x (1 - \cdot)", YES), size=100, buff=0.5), r"for-all and exists become products", DATA),
                B.Panel(B.row(B.plot((lambda x: 0.5 + 0.4 * __import__("math").sin(19 * x), NO), w=4.2, h=2.4), B.arrow(), B.plot((lambda x: 0.1 + 0.8 * x, YES), w=4.2, h=2.4), buff=0.6), r"keep the degree low, round after round", GREY_A),
                B.Panel(B.row(pix.box(r"best prover", LAM, 60), B.arrow(), pix.box(r"polynomial space", HEAD, 60), buff=0.7), r"and small memory can play the prover", HEAD),
                B.Panel(B.row(chess(), B.arrow(), D.person(2.2, DATA), pix.tick(1.0), buff=0.7), r"who wins from here? you can be convinced", YES),
                B.Panel(B.row(B.crossed(pix.box(r"relativizes", NO, 70)), buff=0), r"the first way past Part 26's first barrier", NO),
            ])
        self.clear_scene()
