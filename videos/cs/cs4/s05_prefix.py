from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs4.common import BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, KIND_COLOR, NO, PART, YES, load

N = 16


def network(levels, x0=4.6, dx=0.6, y0=2.15, dy=0.6, color=HEAD):
    """A prefix network drawn as dots: column i is bit position i (bit 0 on the right); row k is level k.  Each
    combine is a dot at (i, k) fed by the value at (j, k - 1).  Returns (wires, combines per level, xs, ys)."""
    X = lambda i: x0 - dx * i  # noqa: E731
    L = len(levels)
    dy = min(dy, 4.4 / L)
    Y = lambda k: y0 - dy * k  # noqa: E731
    rails = VGroup(*[Line([X(i), Y(0) + 0.3, 0], [X(i), Y(L) - 0.15, 0], color=GREY_D, stroke_width=2) for i in range(N)])
    tops = VGroup(*[MathTex(rf"{i}", font_size=18, color=GREY_B).move_to([X(i), Y(0) + 0.5, 0]) for i in range(N)])
    per_level = []
    for k, level in enumerate(levels, start=1):
        g = VGroup()
        for i, j in level:
            g.add(Line([X(j), Y(k - 1), 0], [X(i), Y(k), 0], color=color, stroke_width=2.2),
                  Dot([X(i), Y(k), 0], radius=0.075, color=color))
        per_level.append(g)
    outs = VGroup(*[MathTex(rf"c_{{{i + 1}}}", font_size=18, color=YES).move_to([X(i), Y(L) - 0.4, 0]) for i in range(N)])
    return rails, tops, per_level, outs


class Prefix(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.gpk()
        self.operator()
        self.networks()
        self.compare()

    def way_in(self):
        with self.voiceover(
            "There's a rumour about, and you want to know if it will reach the last house in the street. "
            "<bookmark mark='a'/> You could wait and see. <bookmark mark='b'/> Or you could ask every house at "
            "once: what sort of people are you? Some start rumours. Some pass on whatever they hear. And some "
            "never say a word. <bookmark mark='c'/> Now you can work out the answer before anyone has spoken. "
            "That's how a fast adder deals with carries."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("house > house > house > ?"), r"will it reach the last house?"),
                B.Panel(picture("hourglass"), r"wait and see"),
                B.Panel(B.row(B.named(B.pic('megaphone', 1.9), r'start it', '#4CD98A', 54), B.named(B.pic('speech', 1.9), r'pass it on', '#FFD166', 54), B.named(B.crossed(B.pic('speech', 1.9)), r'say nothing', '#FF7A7A', 54), buff=1.1), r"ask every house at once"),
                B.Panel(picture("light_bulb"), r"the answer, before a word is said"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"Carries in parallel", r"Can every carry be known at once?", lit=(1960, 1973), part=PART, said="Chapter four. Carries in parallel.")

    # ------------------------------------------------------------------
    def gpk(self):
        a, b = "10110110", "01100011"
        def column(a, b, out, color, w=1.5):
            # one column of an addition: two bits, and what it does with a carry coming from the right
            g = VGroup(*[VGroup(Square(1.0, stroke_width=4, stroke_color=GREY_B), MathTex(t, font_size=64, color=DATA)).move_to([0, y, 0]) for t, y in ((a, 0.55), (b, -0.55))])
            return g.add(MathTex(out, font_size=110, color=color).move_to([0, -1.85, 0]))
        with self.voiceover(
            
            "To break the chain, look at what one column does with a carry, before the carry arrives. <bookmark "
            "mark='a'/> If both its bits are one, it sends a carry out whatever happens. It starts the rumour: we "
            "say it generates. If just one bit is one, it passes on whatever comes in: it propagates. If both are "
            "zero, it says nothing: it kills. <bookmark mark='b'/> That depends only on the column's own two "
            "bits. So every column knows its letter after one gate delay, all at the same time. <bookmark "
            "mark='c'/> In symbols, g is a and b, and p is a exclusive-or b. A carry goes out if g, or if p and a "
            "carry came in. All that's left is to work out every carry from these letters, quickly."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[column(a, b, "?", HEAD) for a, b in (("1", "1"), ("0", "1"), ("0", "0"))], buff=1.3), r"what will this column do with a carry?", HEAD),
                B.Panel(B.row(*[B.named(column(a, b, t, c), w, c, 48) for a, b, t, c, w in (("1", "1", "G", YES, r"generates"), ("0", "1", "P", HEAD, r"propagates"), ("0", "0", "K", NO, r"kills"))], buff=1.0), r"send one, pass it on, or stop it", GREY_A),
                B.Panel(pix.over(pix.mono("10110110", DATA, 84), pix.mono("01100011", DATA, 84), VGroup(*[pix.mono(ch, {"G": YES, "P": HEAD, "K": NO}[ch], 84) for ch in "PPGPKPGP"]).arrange(RIGHT, buff=0.075), buff=0.25), r"every column knows its letter at once", YES),
                B.Panel(pix.math(r"c_{i+1} = g_i + p_i\, c_i", CODE, 170), r"what is left: every carry, quickly", CODE),
            ])
        self.clear_scene()


    # ------------------------------------------------------------------
    def operator(self):
        head = label(r"A block is a function of its carry-in", font_size=36).to_edge(UP, buff=0.35)
        fns = VGroup()
        for name, mapping, col in (("K", (0, 0), NO), ("P", (0, 1), HEAD), ("G", (1, 1), YES)):
            pts_in = [np.array([0, 0.35 - 0.7 * v, 0]) for v in (0, 1)]
            g = VGroup(MathTex(name, font_size=40, color=col))
            box = VGroup(*[MathTex(str(v), font_size=28, color=GREY_A).move_to(np.array([-0.6, 0.35 - 0.7 * v, 0]))
                           for v in (0, 1)],
                         *[MathTex(str(v), font_size=28, color=GREY_A).move_to(np.array([0.6, 0.35 - 0.7 * v, 0]))
                           for v in (0, 1)])
            arrows = VGroup(*[Arrow(np.array([-0.45, 0.35 - 0.7 * v, 0]), np.array([0.45, 0.35 - 0.7 * m, 0]), buff=0.05,
                                    stroke_width=3, color=col, max_tip_length_to_length_ratio=0.25)
                              for v, m in zip((0, 1), mapping)])
            g.add(VGroup(box, arrows))
            g.arrange(DOWN, buff=0.25)
            fns.add(g)
        fns.arrange(RIGHT, buff=1.2).move_to(LEFT * 3.2 + UP * 1.0)
        cap = label(r"carry-in $\mapsto$ carry-out: \ $c \mapsto g + p\,c$", font_size=26, color=GREY_A).next_to(
            fns, DOWN, buff=0.35)
        op = MathTex(r"(g, p) \circ (g', p') = (g + p\,g',\ \ p\,p')", font_size=40, color=CODE).move_to(
            RIGHT * 3.2 + UP * 1.6)
        opl = label(r"the high block after the low one: \ function composition", font_size=24, color=GREY_A).next_to(
            op, DOWN, buff=0.25)
        assoc = MathTex(r"\big((g,p) \circ (g',p')\big) \circ (g'',p'') = (g,p) \circ \big((g',p') \circ (g'',p'')\big)",
                        font_size=30, color=YES).move_to(DOWN * 1.2)
        both = MathTex(r"= (g + p\,g' + p\,p'\,g'',\ \ p\,p'\,p'')", font_size=30, color=YES).next_to(assoc, DOWN,
                                                                                                    buff=0.25)
        so = label(r"associative: \ group the positions any way you like", font_size=28, color=HEAD).to_edge(DOWN,
                                                                                                     buff=0.45)
        with self.voiceover(
            
            "Here is why that can be quick. <bookmark mark='a'/> Take a column, or a whole block of columns. A "
            "carry comes in on one side, and a carry may go out on the other. There are only three things a block "
            "can do with it: stop it, pass it on, or start one. So two bits, g and p, describe any block, however "
            "long. <bookmark mark='b'/> Put two blocks next to each other, and you get one bigger block. This "
            "formula gives its g and its p. <bookmark mark='c'/> And if you join three blocks, it doesn't matter "
            "which two you join first. That property is called being associative. <bookmark mark='d'/> It's the "
            "key to everything. It means we needn't go along the street house by house. We can join neighbours in "
            "pairs, then pairs of pairs, like a tree, and the number of steps grows only like the logarithm."
        ) as vo:
            self.play(FadeIn(head), FadeIn(fns))
            vo.wait_until("a")
            self.play(Indicate(fns, scale_factor=1.03), FadeIn(cap))
            vo.wait_until("b")
            self.play(Write(op), FadeIn(opl))
            vo.wait_until("c")
            self.play(FadeIn(assoc), FadeIn(both))
            vo.wait_until("d")
            self.play(FadeIn(so))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def net_parts(self, kind, title_tex):
        d = load("prefix")[kind]
        head = label(title_tex, font_size=34).to_edge(UP, buff=0.3)
        rails, tops, per_level, outs = network(d["levels"], color=KIND_COLOR[kind])
        stats = label(rf"{d['nodes']} combines, \ depth {d['depth']}, \ fan-out {d['fanout']}", font_size=26,
                      color=KIND_COLOR[kind]).to_edge(DOWN, buff=0.25)
        return head, rails, tops, per_level, outs, stats

    def play_net(self, vo, parts):
        head, rails, tops, per_level, outs, stats = parts
        self.play(FadeIn(head), FadeIn(rails), FadeIn(tops), FadeIn(per_level[0]))
        vo.wait_until("a")
        self.play(Indicate(per_level[0], scale_factor=1.02))
        for g in per_level[1:]:
            self.play(LaggedStart(*[Create(m) for m in g], lag_ratio=0.02), run_time=0.6)
        self.play(FadeIn(outs))
        vo.wait_until("b")
        self.play(FadeIn(stats))

    def networks(self):
        parts = self.net_parts("ripple", r"The ripple adder, \ as a prefix network: \ a chain")
        with self.voiceover(
            "Draw the sixteen positions as columns, bit zero on the right, and draw a dot wherever two blocks are "
            "combined. <bookmark mark='a'/> The ripple adder is a chain: position one absorbs position zero, then two "
            "absorbs that, and so on, one combine per level, fifteen levels deep. <bookmark mark='b'/> Fifteen "
            "combines, the fewest possible, and the slowest."
        ) as vo:
            self.play_net(vo, parts)
        self.wait(0.3)
        self.clear_scene()
        parts = self.net_parts("kogge-stone", r"Kogge--Stone (1973): \ double the reach every level")
        with self.voiceover(
            "In 1973 Peter Kogge and Harold Stone published the fastest arrangement. <bookmark mark='a'/> At the first "
            "level every position combines with its neighbour one to the right; at the second, with the position two "
            "to the right; then four, then eight. After four levels every position holds the combination of everything "
            "below it: all sixteen carries, in log two of n levels. <bookmark mark='b'/> The price is size, forty-nine "
            "combines, and wiring: the long diagonal wires are what make real Kogge-Stone adders hard to lay out."
        ) as vo:
            self.play_net(vo, parts)
        self.wait(0.3)
        self.clear_scene()
        parts = self.net_parts("brent-kung", r"Brent--Kung (1982): \ a tree up, \ and a tree down")
        with self.voiceover(
            "Richard Brent and H. T. Kung found the frugal arrangement in 1982. <bookmark mark='a'/> Build a binary "
            "tree upwards, combining pairs, then pairs of pairs, until the top position holds the whole sum; then send "
            "the partial results back down the tree to fill in the positions between. <bookmark mark='b'/> Twenty-six "
            "combines, fewer than twice the ripple's, in seven levels: about two log n. The same up-and-down sweep is "
            "the parallel scan of Part 10, which sums, sorts and allocates on graphics processors."
        ) as vo:
            self.play_net(vo, parts)
        self.wait(0.3)
        self.clear_scene()
        parts = self.net_parts("sklansky", r"Sklansky (1960): \ divide and conquer")
        with self.voiceover(
            "The oldest is Jack Sklansky's, from 1960, and it is divide and conquer. <bookmark mark='a'/> Solve the low "
            "half and the high half separately, then let the top result of the low half fan out to every position in "
            "the high half, and do the same inside each half. Four levels, as fast as Kogge-Stone, with thirty-two "
            "combines. <bookmark mark='b'/> But one value must feed eight gates as well as its own output, and "
            "fan-out costs time. Every real adder is a compromise between these three."
        ) as vo:
            self.play_net(vo, parts)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def compare(self):
        self.ask(r"The Kogge--Stone adder for 16 bits. \\ How many levels deep?", [r"15", r"4", r"1"], 1,
                 say="The ripple chain for sixteen bits is fifteen levels deep. How deep is Kogge and Stone's tree?",
                 reveal="Four: log base two of sixteen, at the price of many more combining cells.")
        d = load("prefix")
        head = label(r"Three ways to compute every carry", font_size=36).to_edge(UP, buff=0.4)
        rows = VGroup()
        hdr = VGroup(*[label(t, font_size=24, color=GREY_B) for t in (r"network", r"combines", r"depth", r"fan-out",
                                                                      r"wiring")])
        rows.add(hdr)
        info = {"ripple": r"short", "kogge-stone": r"long, \ many", "brent-kung": r"few", "sklansky": r"long"}
        for kind in ("ripple", "brent-kung", "sklansky", "kogge-stone"):
            r = d[kind]
            rows.add(VGroup(label(kind.replace("-", "--").title().replace("Kogge--Stone", r"Kogge--Stone"),
                                  font_size=26, color=KIND_COLOR[kind]),
                            MathTex(str(r["nodes"]), font_size=30, color=GREY_A),
                            MathTex(str(r["depth"]), font_size=30, color=GREY_A),
                            MathTex(str(r["fanout"]), font_size=30, color=GREY_A),
                            label(info[kind], font_size=24, color=GREY_A)))
        for i, r in enumerate(rows):
            for j, m in enumerate(r):
                m.move_to([-4.6 + [0, 2.8, 4.4, 6.0, 7.8][j], 1.6 - 0.6 * i, 0])
        n16 = note(r"for $n = 16$; \ in general: \ ripple $n - 1$ and $n - 1$; \ Kogge--Stone about $n \log_2 n$ and "
                   r"$\log_2 n$; \ Brent--Kung $2n$ and $2 \log_2 n$", font_size=22).next_to(rows, DOWN, buff=0.5)
        bound = label(r"no prefix network is both as small as ripple and as shallow as Kogge--Stone: \\ size $+$ depth "
                      r"$\ge 2n - 2$ \ (Snir, 1986)", font_size=26, color=HEAD).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Side by side, for sixteen positions. <bookmark mark='a'/> The ripple chain is smallest and deepest. "
            "Kogge-Stone is shallowest and biggest, with fan-out two but a forest of long wires. Brent-Kung is nearly "
            "as small as the ripple at twice Kogge-Stone's depth. Sklansky is shallow and small, but with a fan-out of "
            "nine. <bookmark mark='b'/> And there is a theorem saying you cannot have everything: Marc Snir proved in "
            "1986 that for any prefix network, the size plus the depth is at least two n minus two. Designers of real "
            "chips use hybrids, Han-Carlson, Ladner-Fischer and others, tuned to the wires and gates of each process."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rows[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in rows[1:]], lag_ratio=0.3), FadeIn(n16),
                      run_time=2.4)
            vo.wait_until("b")
            self.play(FadeIn(bound))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why does every computer use two's complement?", r"One adder serves both signed and unsigned numbers"),
             (r"Why is a ripple adder slow?", r"The carry has to pass through every bit")],
            narration="Checkpoint. Why does every computer store negative numbers in two's complement? And why is the ripple "
                      "adder slow?",
            answers_narration="Because one adder then works for signed and unsigned numbers alike. And because the carry has "
                              "to pass through every bit, one after another.")
