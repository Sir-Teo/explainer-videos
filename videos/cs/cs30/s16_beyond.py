from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono)


class Beyond(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.schnorr()
        self.sharing()
        self.computing()

    def way_in(self):
        with self.voiceover(
            "Three friends want to know what they earn on average, and none of them will say what they're paid. "
            "<bookmark mark='a'/> So the first one thinks of a huge random number, adds their pay, and whispers "
            "the total to the second. The second adds theirs and whispers to the third. <bookmark mark='b'/> The "
            "third adds theirs, and whispers it back to the first, who takes the random number off again. "
            "<bookmark mark='c'/> Now they know the sum, and nobody has told anybody anything. How far can you "
            "take that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[B.VGroup(picture("person").scale_to_fit_height(1.7),B.say_(r"\$?","#FFD166",60)).arrange(B.DOWN,buff=0.2) for _ in range(3)],buff=1.0), r"nobody will say"),
                B.Panel(B.row(B.pic("dice",1.7),B.say_("+","#9CA3AF",90),picture("coin").scale_to_fit_height(1.8),B.arrow(),B.pic("ear",1.8),buff=0.4), r"whisper the total on"),
                B.Panel(B.row(B.pic("speech",1.9),B.arrow(),B.crossed(B.pic("dice",1.8)),buff=0.6), r"take the random part off"),
                B.Panel(B.people(3,"#4ADE80",h=2.0), r"they know only the sum"),
            ])
        self.clear_scene()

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
            
            "First, how do you prove that you know a secret, and not say it? Claus Schnorr found a neat way. "
            "<bookmark mark='a'/> You hop a random number of times, and say where you landed. <bookmark "
            "mark='b'/> The other side throws you a random challenge, e. <bookmark mark='c'/> You answer with k "
            "plus e times x. Because k is random, that says nothing about x by itself. <bookmark mark='d'/> The "
            "other side checks one equation, and is convinced. <bookmark mark='e'/> They've learned nothing, "
            "because anyone who knew the challenge in advance could have made up the same conversation without "
            "the secret. <bookmark mark='f'/> Amos Fiat and Adi Shamir had a good trick: let a hash of the "
            "message throw the challenge. Then you need nobody on the other side, and the proof becomes a "
            "signature. <bookmark mark='g'/> Ours checks out. <bookmark mark='h'/> You'll find it in SSH and in "
            "Signal, and since 2021 in Bitcoin."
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
            
            
            "A key that opens everything shouldn't be in one place, or with one person. In 1979 Adi Shamir used a "
            "curve to split it. <bookmark mark='a'/> Draw a random curve that starts at your secret. Hand out "
            "five points on it, one to each friend. <bookmark mark='b'/> Three points are enough to fix a curve "
            "like this. So any three friends can follow it back to the start. Ours can: one, two and three get "
            "thirty-one thousand three hundred and thirty-seven, and so do two, four and five. <bookmark "
            "mark='c'/> And two friends? For every possible secret there's a curve through both their points. So "
            "they know nothing at all, and here they get rubbish. <bookmark mark='d'/> It's the same curve that "
            "repaired our QR code. It also guards a master key for the internet's address book."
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
            
            "Now back to the three friends and their pay. <bookmark mark='a'/> Can people work out something "
            "together, and learn only the result? <bookmark mark='b'/> In 1986 Andrew Yao, and a year later "
            "Goldreich, Micali and Wigderson, showed that you can do it for anything a computer can calculate. "
            "<bookmark mark='c'/> In 2008 Danish farmers set the price of sugar beet in an auction like that, and "
            "nobody saw anybody's bids. Today it can check whether your password has leaked, and nobody sees the "
            "password. <bookmark mark='d'/> You can go further: hand your data to a stranger, locked, and have "
            "them do the sums without opening it. <bookmark mark='e'/> Lattices can do that. But each step adds "
            "noise, and in the end it drowns the message. In 2009 Craig Gentry found the way out: clean it while "
            "it's still locked. <bookmark mark='f'/> It used to be a trillion times slower than ordinary sums. "
            "Now phones use it for some private lookups. <bookmark mark='g'/> And there's a way to publish "
            "statistics without giving away the people in them, called differential privacy."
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
