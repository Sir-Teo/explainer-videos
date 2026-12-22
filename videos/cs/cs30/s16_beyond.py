from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono)


class Beyond(WatchScene):
    def construct(self):
        self.card()
        self.schnorr()
        self.sharing()
        self.computing()

    def card(self):
        self.chapter(15, r"Zero knowledge, \ sharing and computing on secrets", r"What else can public-key ideas do?", lit=(1979, 1986, 2009), extra=((1979, r"Shamir's secret sharing"), (1986, r"Yao's garbled circuits"),
                                   (2009, r"Gentry: \ FHE")), part=PART, said="Chapter fifteen. Zero knowledge, secret sharing, and computing on secrets.")

    def schnorr(self):
        b = load("beyond")
        head = label(r"Schnorr: \ prove you know $x$, \ reveal nothing", font_size=34).to_edge(UP, buff=0.3)
        lx, rx = -4.4, 4.4
        P = label(r"prover \ (knows $x$, \ $y = g^x$ public)", font_size=21, color=HEAD).move_to([lx, 2.3, 0])
        V = label(r"verifier", font_size=21, color=DATA).move_to([rx, 2.3, 0])
        msgs = [(1.5, r"commit: \ $R = g^k$, \ $k$ random", "R", HEAD), (0.7, r"challenge: \ random $e$", "L", DATA),
                (-0.1, r"response: \ $s = k + e x$", "R", HEAD)]
        arrows = VGroup()
        for y, t, d, c in msgs:
            a, bb = ([lx + 0.6, y, 0], [rx - 0.6, y, 0]) if d == "R" else ([rx - 0.6, y, 0], [lx + 0.6, y, 0])
            ar = Arrow(a, bb, buff=0, stroke_width=2.5, color=c, max_tip_length_to_length_ratio=0.03)
            arrows.add(VGroup(ar, label(t, font_size=21, color=WHITE).next_to(ar, UP, buff=0.05)))
        check = label(r"check: \ $g^s = R \cdot y^e$", font_size=24, color=YES).move_to([rx - 0.6, -0.8, 0])
        lines = VGroup(
            label(r"zero knowledge \ (Part 27): \ a simulator can fake transcripts without $x$", font_size=21,
                  color=WHITE),
            label(r"\textbf{Fiat--Shamir} \ (1986): \ replace the verifier by a hash, \ $e = H(R \,\|\, m)$: \ a "
                  r"\textbf{signature} on $m$", font_size=21, color=HEAD),
            label(rf"ours, \ in a 1024-bit group with a 160-bit subgroup: \ verifies: \ "
                  rf"{'yes' if b['schnorr_ok'] else 'no'}", font_size=21, color=YES),
            label(r"Ed25519 is Schnorr on an Edwards curve; \ Bitcoin added Schnorr signatures in 2021", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.17).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Public-key ideas do more than encrypt and sign. Claus Schnorr's protocol proves that you know a discrete "
            "logarithm without revealing it. <bookmark mark='a'/> The prover commits to a random power of g. <bookmark "
            "mark='b'/> The verifier sends a random challenge. <bookmark mark='c'/> The prover answers with k plus e "
            "times x, which, because k is random, says nothing about x by itself. <bookmark mark='d'/> The verifier "
            "checks one equation. <bookmark mark='e'/> As in Part 27, a simulator who knows the challenge in advance "
            "can produce transcripts that look the same without knowing x: zero knowledge. <bookmark mark='f'/> Amos "
            "Fiat and Adi Shamir's trick replaces the verifier with a hash of the commitment and a message, and the "
            "proof becomes a signature. <bookmark mark='g'/> Ours verifies. <bookmark mark='h'/> Ed25519, the "
            "signature in SSH and Signal, is Schnorr on an elliptic curve, and Bitcoin adopted Schnorr signatures in "
            "2021."
        ) as vo:
            self.play(FadeIn(head), FadeIn(P), FadeIn(V))
            for mk, a in zip("abc", arrows):
                vo.wait_until(mk)
                self.play(GrowArrow(a[0]), FadeIn(a[1]))
            vo.wait_until("d")
            self.play(FadeIn(check))
            for mk, ln in zip("efgh", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()

    def sharing(self):
        self.ask(r"A key split into five shares, any three recover it. \\ What do two shares reveal?",
                 [r"two thirds of the key", r"nothing at all"], 1,
                 say="A key is split five ways, so that any three shares recover it. What do two shares reveal?",
                 reveal="Nothing: every key is equally consistent with them.")
        b = load("beyond")
        head = label(r"Shamir's secret sharing", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 10, 2], x_length=4.6, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.6).to_edge(
            LEFT, buff=0.9)
        f = lambda x: 2 + 2.6 * x - 0.36 * x * x    # noqa: E731
        curve = ax.plot(f, x_range=[0, 5.6], color=HEAD, stroke_width=3)
        dots = VGroup(*[Dot(ax.c2p(x, f(x)), radius=0.08, color=DATA) for x in range(1, 6)])
        sec = Dot(ax.c2p(0, f(0)), radius=0.1, color=YES)
        sl = label(r"secret $= f(0)$", font_size=18, color=YES).next_to(sec, RIGHT, buff=0.1)
        cap = label(r"the picture over the reals; \ the real thing is in GF($p$)", font_size=16, color=GREY_A).next_to(
            ax, DOWN, buff=0.15)
        tab = grid_table([r"share", r"$x$", r"$f(x) \bmod (2^{61} - 1)$"],
                         [[str(i + 1), str(x), f"{y}"] for i, (x, y) in enumerate(b["shares"])],
                         widths=[1.0, 0.6, 3.6], row_h=0.42, font_size=19, mono_cols=(1, 2))
        tab.next_to(ax, RIGHT, buff=0.7).align_to(ax, UP)
        res = VGroup(
            label(rf"shares 1, 2, 3 $\to$ \texttt{{{b['from_3']}}}", font_size=20, color=YES),
            label(rf"shares 2, 4, 5 $\to$ \texttt{{{b['from_other_3']}}}", font_size=20, color=YES),
            label(rf"shares 1, 2 $\to$ \texttt{{{b['from_2']}}}: \ nothing", font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(tab, DOWN, buff=0.3).align_to(tab, LEFT)
        lines = VGroup(
            label(r"hide the secret as $f(0)$ of a random degree-2 polynomial; \ give out $f(1), \ldots, f(5)$:\ any 3 "
                  r"rebuild $f$ \ (Lagrange), \ any 2 reveal nothing", font_size=20, color=WHITE),
            label(r"the shares are a Reed--Solomon codeword \ (Part 28); \ used for backup and threshold keys, \ "
                  r"like DNSSEC's root key", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "A key that unlocks everything should not live in one place, or with one person. Adi Shamir's answer, "
            "from 1979, is a polynomial. <bookmark mark='a'/> Make the secret the value at zero of a random "
            "polynomial of degree two. Hand out its values at one, two, three, four and five as shares. <bookmark "
            "mark='b'/> Any three shares determine the polynomial, by Part 28's Lagrange interpolation, and so the "
            "secret. Over the integers modulo a prime, with our five shares: shares one, two and three give "
            "thirty-one thousand three hundred and thirty-seven, and so do two, four and five. <bookmark mark='c'/> "
            "Two shares are consistent with every possible secret, so they reveal nothing at all: here they produce "
            "garbage. <bookmark mark='d'/> The shares are exactly a Reed-Solomon codeword. The scheme guards backup "
            "keys and threshold signatures, including the recovery of the internet's DNSSEC root key."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(cap))
            vo.wait_until("a")
            self.play(Create(curve), FadeIn(sec), FadeIn(sl), FadeIn(dots), FadeIn(lines[0]))
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(res[0]), FadeIn(res[1]))
            vo.wait_until("c")
            self.play(FadeIn(res[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()

    def computing(self):
        def noise(big):
            rng = np.random.default_rng(3)
            ys = rng.normal(0, 0.45 if big else 0.08, 60)
            pts = [np.array([-2 + 4 * k / 59, y + 0.6 * np.sin(k / 9), 0]) for k, y in enumerate(ys)]
            return VMobject(stroke_color=NO if big else YES, stroke_width=6).set_points_as_corners(pts)
        with self.voiceover(
            "Two more ideas complete the picture. <bookmark mark='a'/> In multiparty computation, several parties each "
            "hold a private input, and together compute a function of all of them, learning only the result. "
            "<bookmark mark='b'/> Andrew Yao's garbled circuits of 1986, and Goldreich, Micali and Wigderson's protocol "
            "a year later, showed that any function can be computed this way. <bookmark mark='c'/> In 2008 Danish "
            "sugar-beet farmers set their contract prices by an auction run as a multiparty computation; today it "
            "checks passwords against breach lists without revealing them. <bookmark mark='d'/> Fully homomorphic "
            "encryption goes further: anyone can compute on ciphertexts, and only the key holder can read the result. "
            "<bookmark mark='e'/> Lattice encryption allows it, but each operation adds noise, and after a while the "
            "noise swamps the message. In 2009 Craig Gentry found the way out, bootstrapping: evaluate the decryption "
            "itself homomorphically, which removes the old noise. <bookmark mark='f'/> Once a trillion times slower "
            "than plain computation, it now runs in production for some private lookups. <bookmark mark='g'/> And "
            "differential privacy, from AI, Built part 31, protects what is learned from data that is released."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(B.pic("lock", 2.4), D.gear(1.2, color=HEAD), buff=0.9), r"computing on secrets", HEAD),
                B.Panel(B.row(*[B.named(D.person(1.7, c), t, c, 60) for t, c in (("$x_1$", DATA), ("$x_2$", LAM), ("$x_3$", YES))], B.arrow(), pix.math("f(x_1, x_2, x_3)", HEAD, 80), buff=0.6), r"together, learning only the result", WHITE),
                B.Panel(B.row(B.pic("gate", 2.2), label("+", font_size=100), B.pic("lock", 2.0), label(r"any $f$", font_size=100, color=HEAD), buff=0.7), r"garbled circuits: 1986, 1987", HEAD),
                B.Panel(B.row(D.sack(2.0), D.gavel(2.4), D.person(1.9, YES), D.person(1.9, YES), buff=0.8), r"2008: a sugar-beet auction nobody could see into", GREY_A),
                B.Panel(B.row(B.pic("lock", 1.8), B.arrow(), D.gear(1.0, color=YES), B.arrow(), B.pic("lock", 1.8), B.arrow(), B.pic("key", 1.5), buff=0.35), r"homomorphic: compute without opening it", YES),
                B.Panel(B.row(noise(True), B.arrow(1.4), noise(False), buff=0.7), r"noise grows; Gentry's bootstrap cleans it", YES),
                B.Panel(B.row(pix.math(r"10^{12}\times", NO, 150), B.arrow(1.4), D.phone(2.6), buff=0.9), r"once that much slower; now in a phone", DATA),
                B.Panel(B.row(B.people(12, GREY_B, 0.8, 6, None), B.arrow(), B.pic("hist", 2.2), buff=0.8), r"differential privacy: the statistics, not the people", LAM),
            ])
        self.clear_scene()
