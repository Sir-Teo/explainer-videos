from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES)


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
        head = label(rf"Part {PART}: \ Public Keys", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            
            "We started with a box and two padlocks. Then came Merkle's puzzles, sums on a clock, and hops round "
            "a ring. Diffie-Hellman and its paint let strangers agree in public. RSA from scratch gave us a "
            "letterbox, and a server that said too much gave it away. Factoring by loops and by sieves tells you "
            "how long a key has to be. Elliptic curves keep it short, as long as you never use the same k twice. "
            "Certificates and roots tell you whose key it is, and one question and one answer bring it all "
            "together. Then there's Shor's threat, and the robot on its floor that may hold it off."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (B.row(D.person(2.0, DATA), B.pic("key", 1.1), D.person(2.0, HEAD), buff=0.35), r"Diffie--Hellman; \ groups", DATA),
                (B.pic("lock"), r"RSA; \ its padding", HEAD),
                (pix.tree(("91", "7", "13")), r"factoring; \ discrete logs", NO),
                (VGroup(*[B.curve(lambda x, s=s: s * np.sqrt(max(x ** 3 - 2 * x + 2, 0)), -1.7693, 1.7, YES, 10) for s in (1, -1)]), r"curves; \ signatures", YES),
                (B.pic("seal"), r"certificates; \ handshake", LAM),
                (pix.lattice(), r"Shor; \ lattices", CTRL),
            ], cols=3, vo=vo, marks=["Diffie-Hellman and", "RSA from", "Factoring by", "Elliptic curves", "Certificates and", "Shor's threat"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Why does Shor threaten RSA and ECC?", r"Period finding solves factoring and discrete logs"),
             (r"What is learning with errors?", r"Recover $s$ from $As + e$, with small noise $e$")],
            narration="Last checkpoint. Why does Shor's algorithm threaten both RSA and elliptic curves? And what is learning with errors?",
            answers_narration="Period finding solves factoring and discrete logarithms alike. And recovering s from A s plus a "
                              "small error, modulo q.")

    def payoffs(self):
        card = payoff_card([
            (r"QUIC: \ TLS 1.3 inside the transport", [37]),
            (r"signatures in Byzantine agreement", [38]),
            (r"signed releases, \ SBOMs and SLSA", [41]),
            (r"mutual TLS between services", [43]),
            (r"Shor's algorithm factors 15 on our simulator", [53]),
            (r"passkeys; \ Needham--Schroeder and Lowe's attack", [55]),
        ], font_size=23)
        with self.voiceover(
            
            "You'll see all this again. In Part 37 the newest way of moving web pages has this handshake built "
            "in. In Part 38 signatures help machines agree when some of them lie. Part 41 signs software, and in "
            "Part 43 every service checks every other one's papers. Part 53 runs Shor's algorithm on our own "
            "simulator. And Part 55 has a famous protocol with a hole that nobody noticed for seventeen years."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"transport", r"TLS 1.3 everywhere, \ certificates from an automated CA \ (ACME)"),
            (r"key types", r"X25519 and Ed25519 or P-256; \ RSA only at 3072 bits or more"),
            (r"signatures", r"deterministic or well-seeded nonces; \ a vetted library, \ never your own"),
            (r"post-quantum", r"enable hybrid X25519 + ML-KEM; \ list which secrets must outlive a decade"),
            (r"private keys", r"in hardware \ (HSMs, \ enclaves); \ backups split with Shamir"),
        ])
        with self.voiceover(
            
            "If you build things, here's the short version. Use TLS 1.3, and let your certificates renew "
            "themselves. Choose a modern curve, or RSA with a long key. Let a tested library do the signing, and "
            "let it pick k. Turn on the new key exchange next to the old one, and make a list of what must still "
            "be secret in ten years. And keep your private keys in hardware, with the backup split among several "
            "people."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Prove that RSA decryption is correct for \textbf{every} $m$ in $\mathbb{Z}_n$, \ including those "
            r"sharing a factor with $n$, \ using the CRT.",
            r"Show that knowing $\varphi(n)$ for $n = pq$ factors $n$; \ and that knowing $e$ and $d$ factors $n$ "
            r"with high probability.",
            r"Show that Pohlig--Hellman takes $O\bigl(\sum_i e_i (\log n + \sqrt{q_i})\bigr)$ group operations "
            r"in a group of order $\prod_i q_i^{e_i}$.",
            r"Derive ECDSA's nonce-reuse recovery, \ and show that knowing $k$ for a \textbf{single} signature "
            r"reveals $d$.",
            r"\textit{Build.} \ Extend the TLS-like handshake to a \textbf{hybrid}, \ X25519 + this part's K-PKE, "
            r"\ and check both sides derive the same keys.",
            r"$\bigstar$ \textit{Research.} \ For LWE with $q = 3329$ and small secrets, \ find the dimension where "
            r"LLL and BKZ stop recovering $s$, \ against the lattice estimator.",
        ], font_size=22)
        with self.voiceover(
            "Six problems, with full solutions in the part's notes. Pause on any of them. The fifth is a build problem: "
            "a hybrid post-quantum handshake between our machines. The last, marked with a star, is a research problem: "
            "where small lattice attacks stop working is a question the standards depend on, and the notes say where "
            "to start."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            
            "That's the end of our films on limits and secrets. Next we open up the computer itself. <bookmark "
            "mark='a'/> There's only one machine in there, and yet every program thinks it has it all to itself. "
            "<bookmark mark='b'/> So they have to be kept apart. <bookmark mark='c'/> We'll build the part that "
            "does it, the kernel, with its processes and its scheduler. <bookmark mark='d'/> And you'll find out "
            "why a busy server feels so much slower than a quiet one."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.laptop(3.2), pix.over(*[pix.box(rf"program {k}", c, 40, w=3.0) for k, c in ((1, DATA), (2, YES), (3, LAM))], buff=0.2), buff=0.9), r"next: Part 31, The Kernel", HEAD),
                B.Panel(B.row(D.person(1.9, DATA), D.person(1.9, YES), D.person(1.9, LAM), B.arrow(), D.server_rack(2.6), buff=0.6), r"one machine, and everyone thinks it is theirs", DATA),
                B.Panel(pix.over(pix.box(r"user programs", DATA, 52, w=7), pix.box(r"kernel", YES, 52, w=7), buff=0.3), r"which means keeping programs apart", YES),
                B.Panel(B.row(pix.box(r"fork", LAM, 60), B.arrow(), pix.box(r"exec", LAM, 60), B.arrow(), B.pic("clock", 2.0), buff=0.5), r"processes, system calls, the scheduler", LAM),
                B.Panel(B.plot((lambda x: min(0.98, 0.06 / (1.03 - x)), HEAD), w=7, h=3.2), r"why a busy server feels so much slower (schematic)", HEAD),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Katz and Lindell, \textit{Introduction to Modern Cryptography}; \ Boneh and Shoup, \textit{A Graduate "
             r"Course in Applied Cryptography}",
             r"Silverman, \textit{The Arithmetic of Elliptic Curves}; \ Washington, \textit{Elliptic Curves}; \ "
             r"Crandall and Pomerance, \textit{Prime Numbers}",
             r"Peikert, \textit{A Decade of Lattice Cryptography}; \ Galbraith, \textit{Mathematics of Public Key "
             r"Cryptography}"],
            [r"Diffie and Hellman (1976); \ Rivest, Shamir and Adleman (1978); \ Merkle (1978); \ Pollard (1975); \ "
             r"Pomerance (1982)",
             r"Bleichenbacher (1998); \ Bellare and Rogaway (1994); \ Koblitz (1987); \ Miller (1985); \ Bernstein "
             r"(2006)",
             r"Shor (1994); \ LLL (1982); \ Regev (2005); \ FIPS 203--205 (2024); \ RFC 8446, \ 7748, \ 6979, \ 5869",
             r"Schnorr (1991); \ Fiat and Shamir (1986); \ Shamir (1979); \ Gentry (2009); \ Castryck and Decru (2023)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
