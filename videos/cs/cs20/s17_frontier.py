from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.derandomized()
        self.hardness()
        self.sketches()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "Somebody hands you two long strings of heads and tails. <bookmark mark='a'/> One came from a real "
            "coin. The other came from a short program that only looks random. <bookmark mark='b'/> You study "
            "them all night, and you can't tell which is which. <bookmark mark='c'/> If nobody could ever tell, "
            "would it matter that one of them is fake? And would anyone still need the coin?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(VGroup(pix.bits('1101000110'), pix.bits('0110101001')).arrange(DOWN, buff=0.6), r"two strings of coin tosses"),
                B.Panel(picture("coin vs code_page"), r"one real, one from a program"),
                B.Panel(picture("magnifier > ?"), r"you can't tell which"),
                B.Panel(picture("!coin > ?"), r"then who needs the coin?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ does randomness help?", r"Is every coin flip removable?", lit=(1997, 2002, 2016), extra=((1997, r"hardness against randomness"),
                                                           (2002, r"PRIMES is in P"),
                                                           (2016, r"matching in quasi-NC")), part=PART, said='Chapter sixteen. Frontier: does randomness help?')

    def derandomized(self):
        self.ask(r"Is primality testable deterministically \\ in polynomial time?", [r"no", r"yes, since 2002"], 1,
                 say="Can primality be decided deterministically in polynomial time?",
                 reveal="Yes, since 2002: Agrawal, Kayal and Saxena. Miller-Rabin is still what everyone runs.")
        head = label(r"Coins that were removed", font_size=34).to_edge(UP, buff=0.35)
        rows = [
            [r"primality", r"Miller--Rabin \ (1976--80)", r"AKS \ (2002)"],
            [r"undirected connectivity in log space", r"a random walk", r"Reingold \ (2005)"],
            [r"minimum cut, \ near-linear time", r"Karger \ (2000)", r"Kawarabayashi--Thorup \ (2015); \ "
                                                                    r"Henzinger, \ Li, \ Rao, \ Wang \ (2024)"],
            [r"bipartite matching, \ in parallel", r"Tutte matrix \ (1979--87)", r"quasi-NC squared: \ Fenner, \ Gurjar, \ "
                                                                                r"Thierauf \ (2016)"],
        ]
        tab = grid_table([r"problem", r"with coins", r"without"], rows, widths=[4.4, 3.4, 5.2], row_h=0.62,
                         font_size=19, mono_cols=(), colors=[[WHITE, LAM, YES]] * len(rows)).next_to(head, DOWN,
                                                                                                buff=0.5)
        tab.set_x(0)
        note_ = label(r"each took decades, \ and none was a general method", font_size=22, color=HEAD
                      ).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            (
            
            "Some famous coins have been removed. <bookmark mark='a'/> In 2002 came a test for primes that needs "
            "no luck. In 2005, a way to find your way through a network with almost no memory. In 2015, a quick "
            "way to find the smallest cut of a simple graph, and in 2024 one for graphs with weights. And in "
            "2016, for pairing people up in parallel, a result that comes close. <bookmark mark='b'/> Each took a "
            "new idea of its own. Is there one idea that would work for all of them?"
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.7), run_time=8.0)
            vo.wait_until("b")
            self.play(FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()

    def hardness(self):
        head = label(r"Hardness against randomness", font_size=34).to_edge(UP, buff=0.35)
        pts = VGroup(
            label(r"BPP: \ polynomial-time decision, \ error $\le1/3$ on every input", font_size=21, color=GREY_A),
            label(r"efficient PRG: \ logarithmic seed; \ fools all circuits of the required polynomial size",
                  font_size=20, color=WHITE),
            label(r"enumerate polynomially many seeds; \ acceptance majority preserves the decision gap",
                  font_size=20, color=LAM),
            label(r"Nisan--Wigderson (1994); \ Impagliazzo--Wigderson (1997)", font_size=20, color=WHITE),
            MathTex(r"\mathsf E=\mathrm{DTIME}(2^{O(n)}),\quad"
                    r"\exists f\in\mathsf E:\mathrm{CircuitSize}(f_n)\ge2^{\Omega(n)}\ \Longrightarrow\ \mathsf P=\mathsf{BPP}",
                    font_size=29, color=YES),
            label(r"conditional decision simulation; \ arbitrary sampling and search need separate guarantees",
                  font_size=19, color=HEAD),
        ).arrange(DOWN, buff=0.23).next_to(head, DOWN, buff=0.3)
        boxes = VGroup()
        for title,subtitle,color in [(r"seed $s$",r"$O(\log n)$ bits",DATA),(r"generator $G$",r"poly$(n)$ random bits",LAM),
                                    (r"decision circuit",r"fixed input $x$",CTRL),(r"majority",r"over every seed",YES)]:
            frame = RoundedRectangle(width=2.6,height=0.95,corner_radius=0.12,stroke_color=color,fill_color=color,fill_opacity=0.10)
            content = VGroup(label(title,font_size=22,color=color),label(subtitle,font_size=17,color=GREY_A)).arrange(DOWN,buff=0.1).move_to(frame)
            boxes.add(VGroup(frame,content))
        boxes.arrange(RIGHT,buff=0.48).to_edge(DOWN,buff=0.65)
        arrows = VGroup(*[Arrow(a.get_right(),b.get_left(),buff=0.07,color=GREY_B,stroke_width=2,
                                max_tip_length_to_length_ratio=0.18) for a,b in zip(boxes,boxes[1:])])
        with self.voiceover(
            (
            
            "There may be, if a certain guess is right. <bookmark mark='a'/> Call BPP the yes-or-no questions "
            "that a quick program with coins gets right at least two times in three. <bookmark mark='b'/> Now "
            "suppose a generator can stretch a very short random seed into a long string, and no small circuit "
            "can tell it from real coins. Feed that to the program. <bookmark mark='c'/> The seed is so short "
            "that you can simply try every one, and take a vote. No luck is left. <bookmark mark='d'/> Nisan, "
            "Wigderson and Impagliazzo showed how to build such a generator from a problem that's hard enough. "
            "<bookmark mark='e'/> In 1997 Impagliazzo and Wigderson made it precise. If some problem that takes "
            "exponential time also needs circuits of exponential size, then P equals BPP, and coins never make a "
            "real difference to questions like these. <bookmark mark='f'/> So hard problems can stand in for "
            "luck. Whether there really is one that's hard enough, nobody has proved."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(boxes), FadeIn(arrows))
            for mk, p in zip("abcdef", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
                if mk == "c":
                    self.play(Indicate(boxes[-1], color=YES))
        self.wait(0.3)
        self.clear_scene()


    def sketches(self):
        head = label(r"How small can a sketch be?", font_size=34).to_edge(UP, buff=0.35)
        rows = [
            [r"distinct, \ insertion-only $[n]$", r"$O(\varepsilon^{-2}+\log n)$ bits", r"constant success, e.g. $2/3$; \ KNW 2010"],
            [r"$F_2$, \ relative approximation", r"AMS counters + confidence groups", r"space depends on bits and success target"],
            [r"higher moments, \ $p>2$", r"polynomial dependence on universe", r"model and approximation must be fixed"],
            [r"fixed-item Count-Min query", r"$O(\varepsilon^{-1}\log(1/\delta))$ counters", r"insertion-only; \ independent row hashes"],
            [r"exact unrestricted top items", r"can require growing space", r"our fixed candidate heap is empirical"],
        ]
        tab = grid_table([r"question", r"space", r"status"], rows, widths=[3.8, 3.6, 5.2], row_h=0.5,
                         font_size=19, mono_cols=(), colors=[[WHITE, YES, GREY_A]] * len(rows)).next_to(head, DOWN,
                                                                                                    buff=0.45)
        tab.set_x(0)
        how = label(r"the lower bounds come from communication complexity: \ a small sketch would let two "
                    r"people solve a problem \\ that provably needs a long conversation \ (Part 27)", font_size=20,
                    color=HEAD).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            (
            
            "How small can a sketch be? <bookmark mark='a'/> For counting different items, the answer is known. "
            "In 2010 Kane, Nelson and Woodruff got down to about one over epsilon squared bits, plus log n, when "
            "you want to be right at least two times in three. Being surer costs more. Other questions have other "
            "limits. Getting the exact top twenty can need far more, and nothing here proves that ours will "
            "always be right. <bookmark mark='b'/> And how do you prove that less won't do? Imagine that you stop "
            "halfway, and send the sketch to a friend, who carries on. If it were too small, the two of you could "
            "solve a problem with fewer messages than it's known to need."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.6), run_time=7.0)
            vo.wait_until("b")
            self.play(FadeIn(how))
        self.wait(0.3)
        self.clear_scene()

    def open_(self):
        def k6():
            a = [PI / 2 - 2 * PI * k / 6 for k in range(6)]
            red = {(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)} - {(0, 2), (3, 5)} | {(0, 3), (2, 5)}
            p = [np.array([1.6 * np.cos(t), 1.6 * np.sin(t), 0]) for t in a]
            return VGroup(*[Line(p[i], p[j], stroke_width=6, color=NO if (i, j) in red else DATA) for i in range(6) for j in range(i + 1, 6)], *[Dot(q, radius=0.18) for q in p])
        with self.voiceover(
            (
            
            "Here's what nobody knows. <bookmark mark='a'/> Do coins ever really help with a yes-or-no question, "
            "or does P equal BPP? <bookmark mark='b'/> Can you check whether two formulas are equal, quickly, and "
            "without coins? <bookmark mark='c'/> Can anyone write down a colouring as good as a random one? "
            "There's been great progress since 2016, but not enough. <bookmark mark='d'/> And can you pair people "
            "up quickly in parallel, without coins, in every network? <bookmark mark='e'/> The research problem "
            "in the notes is the second one."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"open questions", HEAD),
                B.Panel(B.row(B.pic("dice", 2.2), pix.math(r"\mathsf{P} \stackrel{?}{=} \mathsf{BPP}", HEAD, 140), buff=0.9), r"do coins add any power at all?", GREY_A),
                B.Panel(B.row(pix.math(r"p(x, y) \equiv 0\,?", DATA, 140), B.crossed(B.pic("dice", 2.0)), buff=0.9), r"test an identity without coins", GREY_A),
                B.Panel(B.row(k6(), label(r"written down", font_size=66, color=HEAD), buff=1.0), r"a colouring as good as a random one", GREY_A),
                B.Panel(pix.graph({(i, j): (3.2 * j, 0.95 * i) for i in range(4) for j in range(2)}, [((0, 0), (0, 1)), ((0, 0), (1, 1)), ((1, 0), (1, 1)), ((2, 0), (1, 1)), ((2, 0), (3, 1)), ((3, 0), (3, 1)), ((3, 0), (2, 1)), ((1, 0), (0, 1))], names={(i, j): "" for i in range(4) for j in range(2)}, hot=[((0, 0), (0, 1)), ((1, 0), (1, 1)), ((2, 0), (3, 1)), ((3, 0), (2, 1))], hue=YES, r=0.27), r"perfect matchings, fast in parallel, no luck", GREY_A),
                B.Panel(B.row(pix.math(r"p(x, y) \equiv 0\,?", LAM, 180), buff=0), r"this part's research problem", LAM),
            ])
        self.clear_scene()
