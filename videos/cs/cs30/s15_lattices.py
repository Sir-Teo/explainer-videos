from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono)


class Lattices(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.basis()
        self.knapsack()
        self.lwe()
        self.mlkem()

    def way_in(self):
        with self.voiceover(
            "A robot stands on a tiled floor. It knows only two moves. Both are giant leaps, and they point "
            "almost the same way. You'd like it to go to the tile next door. <bookmark mark='a'/> It can. It "
            "leaps out with one move and comes back with the other, over and over, and lands one step away. "
            "<bookmark mark='b'/> But how many of each? On a floor you can work it out. <bookmark mark='c'/> Now "
            "give it five hundred moves, in five hundred directions, and nobody on Earth knows a good way."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("robot_head",2.2),B.VGroup(B.arrow(4.5,"#FF7A7A").rotate(0.35),B.arrow(4.0,"#FFD166").rotate(0.5)).arrange(B.DOWN,buff=-0.6),buff=0.6), r"it knows two giant leaps"),
                B.Panel(B.row(B.VGroup(*[B.VGroup(B.arrow(3.2,"#FF7A7A"),B.arrow(2.9,"#FFD166").rotate(PI)).arrange(B.DOWN,buff=0.12) for _ in range(3)]).arrange(B.DOWN,buff=0.2),B.pic("robot_head",2.0),buff=0.7), r"out and back, out and back"),
                B.Panel(pix.grid([[0,0,0,0,0],[0,1,1,0,0],[0,0,0,0,0]],on="#4ADE80",side=0.85), r"just one tile away"),
                B.Panel(B.row(B.pic("robot_head",2.2),B.say_("500","#FF7A7A",150),B.say_("?","#FFD166",150),buff=0.6), r"five hundred directions"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Lattices", r"What problem might survive a quantum computer?", lit=(1982, 2005, 2024), extra=((1982, r"LLL"), (2005, r"Regev: \ LWE"), (2024, r"ML-KEM")), part=PART, said="Chapter fourteen. Lattices.")

    def basis(self):
        L = load("lattices")
        head = label(r"One lattice, \ two bases", font_size=34).to_edge(UP, buff=0.3)
        steps = L["gauss"]
        b1, b2 = steps[0]
        r1, r2 = L["reduced"]
        sc = 0.13
        o = np.array([-3.0, -0.4, 0])
        P = lambda v: o + sc * np.array([v[0], v[1], 0])   # noqa: E731
        pts = VGroup()
        for i in range(-14, 15):
            for j in range(-14, 15):
                v = (i * r1[0] + j * r2[0], i * r1[1] + j * r2[1])
                if abs(v[0]) <= 28 and abs(v[1]) <= 24:
                    pts.add(Dot(P(v), radius=0.028, color=GREY_B))
        good = VGroup(Arrow(P((0, 0)), P(r1), buff=0, color=YES, stroke_width=4, max_tip_length_to_length_ratio=0.25),
                      Arrow(P((0, 0)), P(r2), buff=0, color=YES, stroke_width=4, max_tip_length_to_length_ratio=0.25))
        far = VGroup(Arrow(P((0, 0)), P((b1[0] / 6, b1[1] / 6)), buff=0, color=NO, stroke_width=3),
                     Arrow(P((0, 0)), P((b2[0] / 6, b2[1] / 6)), buff=0, color=NO, stroke_width=3))
        notes = VGroup(
            flush(r"a \textbf{lattice}: \ all integer combinations \\ of some basis vectors", font_size=21, color=WHITE),
            flush(rf"bad basis: \ $({b1[0]}, {b1[1]})$, \ $({b2[0]}, {b2[1]})$ \\ (red, \ drawn at a sixth of their length)",
                  font_size=21, color=NO),
            flush(rf"Gauss's reduction, \ {len(steps) - 1} steps: \\ $({r1[0]}, {r1[1]})$, \ $({r2[0]}, {r2[1]})$: \ "
                  r"the same points", font_size=21, color=YES),
            flush(r"in 2 dimensions, easy; \ in 500, \\ finding a short vector is \textbf{hard}, \\ even for quantum "
                  r"computers, \ as far as known", font_size=21, color=HEAD),
            flush(r"LLL \ (1982): \ in polynomial time, \\ a vector within $2^{n/2}$ of the shortest", font_size=21,
                  color=DATA),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.2, 0.2, 0])
        fit_right(notes)
        with self.voiceover(
            
            "The robot's floor is called a lattice: every place you can get to with a few given moves. <bookmark "
            "mark='a'/> These two long moves, nearly side by side, reach exactly the same places as these two "
            "short ones. <bookmark mark='b'/> To get from the long ones to the short ones, take one away from the "
            "other, again and again. Gauss knew that, and it takes a few steps. <bookmark mark='c'/> In two "
            "dimensions it's easy. In hundreds, nobody knows how to find the short moves, and no quantum method "
            "is known that would really help. <bookmark mark='d'/> In 1982 Arjen Lenstra, Hendrik Lenstra and "
            "László Lovász found a fast way to get fairly short ones. Fairly short isn't the shortest, though, "
            "and the gap between them is where we hide our secrets."
        ) as vo:
            self.play(FadeIn(head), FadeIn(pts), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(GrowArrow(far[0]), GrowArrow(far[1]), FadeIn(notes[1]))
            vo.wait_until("b")
            self.play(GrowArrow(good[0]), GrowArrow(good[1]), FadeIn(notes[2]))
            vo.wait_until("c")
            self.play(FadeIn(notes[3]))
            vo.wait_until("d")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def knapsack(self):
        self.ask(r"Merkle--Hellman knapsack encryption, 1978. \\ Did it survive?", [r"yes",
                 r"no: lattice reduction broke it"], 1,
                 say="Merkle and Hellman proposed knapsack encryption in 1978. Did it survive?",
                 reveal="No. Shamir broke it in 1982, and lattice reduction breaks its variants.")
        with self.voiceover(
            
            
            "That method first came into our story as a burglar's tool. <bookmark mark='a'/> In 1978 Merkle and "
            "Hellman had a fine idea. Take a list of public weights. Your message, in bits, says which ones to "
            "put on the scales, and you send only the total. <bookmark mark='b'/> These are some of our twenty. "
            "<bookmark mark='c'/> The owner can read it, because underneath it's an easy puzzle, shuffled to look "
            "hard. <bookmark mark='d'/> Adi Shamir broke it in 1982. Later Jeffrey Lagarias and Andrew Odlyzko "
            "showed that the hidden bits are a very short move in a certain lattice. <bookmark mark='e'/> So our "
            "program looks for short moves, and out come all twenty bits. <bookmark mark='f'/> The same tool "
            "finds keys from careless signatures, and breaks RSA when its numbers are badly chosen. <bookmark "
            "mark='g'/> So stay far out of its reach."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.pair(D.gavel(), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"first, a way to break things"),
                B.Panel(B.then(B.pair(pix.bits("10110")), B.pair(D.scales(2.4))), r"1978: hide the bits in a sum of weights"),
                B.Panel(B.row(B.pic("weights"), B.named(B.pair(B.say_(r"20", "#4CD98A")), r"public weights", size=40), buff=0.9), r"ours"),
                B.Panel(B.then(B.pair(pix.cells(["1", "2", "4", "8"], color="#5BC98C")), B.pair(B.pic("shuffle"))), r"an easy puzzle in disguise"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"1982", "#FF9F43")), r"Shamir", size=40), B.pic("chain_break"), buff=0.9), r"broken within four years"),
                B.Panel(B.then(B.pair(pix.graph({(i, j): (1.1 * i + 0.35 * j, 0.9 * j) for i in range(5) for j in range(4)}, [((1, 1), (2, 1))], directed=True, lit=((1, 1), (2, 1)), hot=[((1, 1), (2, 1))], r=0.13, names={(i, j): "" for i in range(5) for j in range(4)})), B.pair(pix.bits("10110"))), r"the shortest arrow spells the message"),
                B.Panel(B.pair(pix.box("ECDSA", "#FF7A7A", 52), pix.box("RSA", "#FF7A7A", 52), h=2.6, w=3.6, buff=0.7), r"the same tool breaks careless keys"),
                B.Panel(B.pair(pix.box("safe size", "#5BC98C", 60), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"so new schemes stay far out of its reach"),
            ])
        self.clear_scene()

    def lwe(self):
        L = load("lattices")
        q = L["q"]
        head = label(r"Learning with errors", font_size=34).to_edge(UP, buff=0.3)
        eq = MathTex(r"b = A s + e \pmod q", font_size=42, color=WHITE).next_to(head, DOWN, buff=0.45)
        lo, hi, bw = -q // 4, 3 * q // 4, 32
        shift = lambda v: v if v < hi else v - q      # noqa: E731
        counts = {}
        for bit, vals in ((0, L["lwe_d0"]), (1, L["lwe_d1"])):
            for v in vals:
                b_ = (shift(v) - lo) // bw
                counts[(bit, b_)] = counts.get((bit, b_), 0) + 1
        top = max(counts.values())
        ax = Axes(x_range=[lo, hi, q // 4], y_range=[0, top * 1.15, max(1, top // 2)], x_length=7.2, y_length=2.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(eq, DOWN, buff=0.6)

        def hist(bit, col):
            g = VGroup()
            for (bb, b_), n in counts.items():
                if bb != bit:
                    continue
                x0 = lo + b_ * bw
                base, tp = ax.c2p(x0 + bw / 2, 0), ax.c2p(x0 + bw / 2, n)
                g.add(Rectangle(width=ax.c2p(bw, 0)[0] - ax.c2p(0, 0)[0], height=tp[1] - base[1], stroke_width=0,
                                fill_color=col, fill_opacity=0.85).move_to(base, aligned_edge=DOWN))
            return g
        h0, h1 = hist(0, DATA), hist(1, HEAD)
        xt = VGroup(*[label(t, font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x, t in ((lo, r"$-q/4$"), (0, "0"), (q // 4, r"$q/4$"), (q // 2, r"$q/2$"),
                                   (3 * q // 4, r"$3q/4$"))])
        k = VGroup(label(r"encrypted 0", font_size=17, color=DATA), label(r"encrypted 1", font_size=17, color=HEAD)
                   ).arrange(RIGHT, buff=0.5).next_to(ax, UP, buff=0.1)
        lines = VGroup(
            label(r"Regev \ (2005): \ without the small noise $e$, \ Gaussian elimination finds $s$; \ with it, \ "
                  r"believed hard", font_size=21, color=WHITE),
            label(r"hard on \textbf{average} if lattice problems are hard in the \textbf{worst case} \ (a quantum "
                  r"reduction)", font_size=21, color=YES),
            label(r"decryption leaves $\textrm{bit} \cdot q/2$ plus small noise: \ near 0 means 0, \ near $q/2$ "
                  r"means 1 \ (ours: \ 400 of 400)", font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "The lock people use now comes from Oded Regev, in 2005. <bookmark mark='a'/> Take a secret list of "
            "numbers. Publish many sums made from it, and make every answer slightly wrong. If the answers were "
            "exact, you'd find the secret at once, as you did at school. That bit of noise makes it, as far as "
            "anyone knows, hopeless. Underneath, it's the robot again. <bookmark mark='b'/> And Regev proved "
            "something rare. If you could break random locks of this kind, you could solve the very hardest "
            "lattice puzzles, at least with a quantum computer. <bookmark mark='c'/> To send one bit, add up a "
            "few of the public sums. For a one, add half a turn of the clock. The owner takes away the secret "
            "part, and what's left is near nothing, or near half a turn. Here are four hundred of them. Every one "
            "came out right."
        ) as vo:
            self.play(FadeIn(head), FadeIn(eq))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(Create(ax), FadeIn(xt), FadeIn(k), FadeIn(h0), FadeIn(h1), FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()

    def mlkem(self):
        L = load("lattices")
        nbits = f"{L['kpke_trials'] * 256:,}".replace(",", "{,}")
        with self.voiceover(
            
            "Done like that, the keys would be enormous. So the standard adds some order. <bookmark mark='a'/> "
            "ML-KEM does its sums with polynomials of two hundred and fifty-six terms, on a clock with three "
            "thousand three hundred and twenty-nine hours. <bookmark mark='b'/> It multiplies them with a fast "
            "transform, which in our Python is about twelve times quicker than doing it by hand. <bookmark "
            "mark='c'/> We built the arithmetic, and sent a hundred random messages. Every bit arrived. <bookmark "
            "mark='d'/> A key takes eight hundred bytes. That's bigger than on a curve, and it still fits into "
            "that first hello. <bookmark mark='e'/> For signing there's another scheme on lattices, and a more "
            "cautious one that uses nothing but hashes. <bookmark mark='f'/> That goes back to Leslie Lamport in "
            "1979. Take two secrets for every bit, and publish their hashes. To sign, reveal one of each two. "
            "It's bulky, and you can use it only once. <bookmark mark='g'/> But put many of them under a hash "
            "tree, and you can sign again and again. All you have to trust is the hash."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(pix.grid(["1011010010"] * 1 + ["0110101101", "1101001011", "0010110110", "1001101001", "0101010110"], on=NO, side=0.42), B.arrow(), pix.cells([""] * 3, colors=[YES] * 3, side=0.7), buff=0.8), r"plain keys are huge: use structure", HEAD),
                B.Panel(pix.math(r"\mathbb{Z}_{3329}[x] \,/\, (x^{256} + 1)", DATA, 130), r"polynomials instead of numbers", WHITE),
                B.Panel(B.row(B.bars([(12, r"12", r"schoolbook", GREY_B), (1, r"1", r"NTT", YES)], 2.6, 1.8)), r"multiplied by an FFT, twelve times faster", DATA),
                B.Panel(B.row(B.named(B.say_(nbits, YES, 120), r"bits sent", GREY_A, 50), B.named(B.say_("0", YES, 120), r"wrong", GREY_A, 50), buff=1.6), r"our own ML-KEM-512", YES),
                B.Panel(B.bars([(32, "32", r"X25519", GREY_B), (800, "800", r"key", HEAD), (768, "768", r"ciphertext", LAM)], 1.8, 1.4), r"bytes: bigger, but it fits in a handshake", HEAD),
                B.Panel(B.row(B.named(pix.box(r"ML-DSA", DATA, 60), r"lattices", GREY_A, 48), B.named(pix.box(r"SLH-DSA", YES, 60), r"hashes alone", GREY_A, 48), buff=1.5), r"two ways to sign", WHITE),
                B.Panel(B.row(*[VGroup(pix.box("$s_0$", YES if b == "0" else GREY_D, 44, w=1.2), pix.box("$s_1$", YES if b == "1" else GREY_D, 44, w=1.2), pix.bits(b, size=54)).arrange(DOWN, buff=0.18) for b in "10110"], buff=0.5), r"Lamport, 1979: one secret revealed for each bit", GREY_A),
                B.Panel(pix.tree((r"root", ("", "k1", "k2"), ("", "k3", "k4")), dx=1.7, dy=1.25, lit=(0,), size=34, r=0.5), r"a Merkle tree: many one-time keys, one public key", LAM),
            ])
        self.clear_scene()
