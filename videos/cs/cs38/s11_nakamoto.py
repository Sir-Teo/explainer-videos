from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs38.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, axes, grid_table, load, trace)


class Nakamoto(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.chain()
        self.double_spend()
        self.selfish()
        self.stake()

    def way_in(self):
        with self.voiceover(
            "A website lets the public vote on a name for a ship. <bookmark mark='a'/> One person opens a "
            "thousand accounts, and wins. <bookmark mark='b'/> On the open internet, you can't see who is behind "
            "the screen. <bookmark mark='c'/> So make every vote cost an hour of hard sums. Then a thousand votes "
            "cost a thousand hours, whatever names you give. What could you build on votes like that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("ship > ballot"), r"name the ship"),
                B.Panel(picture("p1 > ballot*12"), r"one person, a thousand votes"),
                B.Panel(picture("!passport"), r"nobody can check who you are"),
                B.Panel(picture("calculator + billing_clock > ballot"), r"make every vote cost work"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Nakamoto consensus", r"Can strangers agree, if anyone can join?", lit=(2008, 2014), extra=((2008, r"Nakamoto: \ Bitcoin"), (2014, r"Eyal and Sirer: \ selfish mining")), part=PART, said="Chapter ten. Nakamoto consensus.")

    def chain(self):
        head = label(r"Votes by computation", font_size=36).to_edge(UP, buff=0.3)
        blocks = VGroup(*[VGroup(RoundedRectangle(width=1.5, height=1.0, corner_radius=0.1, stroke_color=YES,
                                                  stroke_width=2), label(rf"block {i}", font_size=17, color=YES))
                          for i in range(5)]).arrange(RIGHT, buff=0.5).next_to(head, DOWN, buff=0.6)
        links = VGroup(*[Arrow(blocks[i + 1].get_left(), blocks[i].get_right(), buff=0.05, color=GREY_B,
                               stroke_width=2) for i in range(4)])
        fork = VGroup(RoundedRectangle(width=1.5, height=1.0, corner_radius=0.1, stroke_color=NO, stroke_width=2),
                      label(r"block 4$'$", font_size=17, color=NO)).next_to(blocks[4], DOWN, buff=0.4)
        fl = Arrow(fork.get_left(), blocks[3].get_right(), buff=0.05, color=NO, stroke_width=2)
        lines = VGroup(
            wrapped_label(r"BFT needs a list of who is voting; \ with open membership, \ one attacker can be a "
                          r"million voters \ (a \textbf{Sybil} attack)", 12.4, font_size=21, color=WHITE),
            wrapped_label(r"\textbf{proof of work}: \ a block counts only if its hash is below a target, \ found by "
                          r"trying nonces: \ votes are weighted by computing power, \ not identities \ (the hashes "
                          r"of Part 29)", 12.4, font_size=21, color=HEAD),
            wrapped_label(r"\textbf{longest chain}: \ everyone extends the chain with the most work; \ forks resolve "
                          r"as one side pulls ahead; \ a block is trusted once $z$ blocks are built on it", 12.4,
                          font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Every protocol so far assumes we know who the participants are. Byzantine agreement needs at least "
            "three f plus one of them, which presumes counting. <bookmark mark='a'/> On an open network, where "
            "anyone can join, one attacker can pretend to be a million participants. In 2008 the pseudonymous "
            "Satoshi Nakamoto replaced identities with computation. <bookmark mark='b'/> A block of transactions "
            "counts only if its hash, Part 29's SHA-256, falls below a target, which takes on average a fixed "
            "amount of guessing to find. Votes are weighted by computing power, which cannot be faked. "
            "<bookmark mark='c'/> Every block names its predecessor, and everyone extends the chain with the most "
            "work behind it. Two miners may find blocks at once and fork the chain, but one side soon pulls ahead. "
            "A merchant trusts a payment once z blocks are built on top of it."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(b) for b in blocks], lag_ratio=0.15), Create(links))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(fork), GrowArrow(fl), FadeIn(lines[2]))
        self.wait(0.4)
        self.clear_scene()

    def double_spend(self):
        self.ask(r"An attacker with $10\%$ of the mining power, \\ six confirmations. Chance to reverse a payment:",
                 [r"about $10\%$", r"under a tenth of a percent"], 1,
                 say="An attacker has a tenth of the mining power. You wait for six confirmations. What's the chance it reverses your payment?",
                 reveal="Under a tenth of a percent, falling exponentially with each block.")
        n = load("nakamoto")
        head = label(r"How many confirmations?", font_size=36).to_edge(UP, buff=0.3)
        rows = [[f"{r['q']:g}", f"{r['z']}", f"{r['nakamoto'] * 100:.4g}\\%", f"{r['exact'] * 100:.4g}\\%",
                 f"{r['simulated'] * 100:.4g}\\%"] for r in n["rows"]]
        tab = grid_table([r"attacker share $q$", r"confirmations $z$", r"Nakamoto 2008", r"exact",
                          r"simulated"], rows, widths=[2.4, 2.4, 2.4, 2.0, 2.0], row_h=0.36, font_size=18,
                         mono_cols=())
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        for k in range(1, len(rows) + 1):
            tab.cells[k][2].set_color(KERN)
            tab.cells[k][3].set_color(YES)
            tab.cells[k][4].set_color(YES)
        need = n["need_0.1pct"]
        lines = VGroup(
            wrapped_label(r"the attacker mines a rival chain in secret, \ then races to overtake: \ a random walk "
                          r"biased against it, \ caught up from $k$ behind with probability $(q/p)^k$", 12.4,
                          font_size=20, color=WHITE),
            wrapped_label(r"Nakamoto approximated the attacker's progress as Poisson; \ the exact count is "
                          r"negative-binomial \ (Rosenfeld, 2014), \ and 200{,}000 simulated races agree with it: \ "
                          r"the paper's numbers are optimistic by up to a factor of six", 12.4, font_size=20,
                          color=KERN),
            wrapped_label(rf"for a 0.1\% risk: \ {need['0.1']} blocks against a 10\% attacker, \ {need['0.3']} "
                          rf"against 30\%, \ {need['0.4']} against 40\%", 12.4, font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            
            "How safe is a payment with z blocks on top of it? <bookmark mark='a'/> An attacker mines a rival "
            "chain in secret, one that leaves the payment out, and then races to overtake. With a share q of the "
            "computing power, each new block is theirs with probability q. The odds are against them at every "
            "step, and from k blocks behind they catch up with probability q over p to the k. <bookmark "
            "mark='b'/> Nakamoto's paper used an approximation here. In 2014 Meni Rosenfeld worked out the exact "
            "answer, and our two hundred thousand simulated races agree with Rosenfeld. For a ten percent "
            "attacker and six blocks, the risk is not two hundredths of a percent but six hundredths. <bookmark "
            "mark='c'/> To get the risk down to one in a thousand you need six blocks against ten percent of the "
            "power, thirty-two against thirty, and a hundred and thirty-three against forty. You are never "
            "certain, but every block you wait makes you much safer."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, l in zip("abc", lines):
                vo.wait_until(mk)
                self.play(FadeIn(l))
        self.wait(0.4)
        self.clear_scene()

    def selfish(self):
        n = load("nakamoto")
        head = label(r"Selfish mining", font_size=36).to_edge(UP, buff=0.3)
        g = axes([0, 0.5, 0.1], [0, 0.7, 0.1], x_length=6.4, y_length=4.0, x_label=r"pool's share of hash "
                 r"power $\alpha$", y_label=r"pool's share of blocks", xticks=(0.1, 0.2, 0.3, 0.4, 0.5),
                 yticks=(0.2, 0.4, 0.6), fx=lambda v: f"{v:.1f}", fy=lambda v: f"{v:.1f}").move_to([-2.8, -0.5, 0])
        ax = g.ax
        fair = DashedLine(ax.c2p(0, 0), ax.c2p(0.5, 0.5), color=GREY_B, dash_length=0.1)
        curves = VGroup()
        for gam, c in ((0.0, NO), (0.5, KERN)):
            pts = [(s["alpha"], s["formula"]) for s in n["selfish"] if s["gamma"] == gam]
            dots = VGroup(*[Dot(ax.c2p(s["alpha"], s["simulated"]), radius=0.05, color=c) for s in n["selfish"]
                            if s["gamma"] == gam])
            curves.add(VGroup(trace(ax, pts, c, width=2.6), dots))
        notes = VGroup(
            wrapped_label(r"withhold found blocks; \ publish them only to override the honest chain, \ wasting "
                          r"the honest miners' work", 5.4, font_size=19, color=WHITE),
            wrapped_label(r"lines: \ Eyal and Sirer's formula; \ dots: \ 200{,}000 simulated blocks", 5.4,
                          font_size=18, color=GREY_A),
            wrapped_label(r"profitable above $\alpha = 1/3$ \ (red, \ ties lost), \ and above $1/4$ if half the "
                          r"honest miners build on the pool's block in a tie \ (orange)", 5.4, font_size=19,
                          color=NO),
            wrapped_label(r"so ``honest majority'' is not enough: \ incentives are part of the protocol", 5.4,
                          font_size=19, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.6, -0.4, 0])
        with self.voiceover(
            "Bitcoin's security argument assumed that a miner's best strategy is to follow the rules. In 2014 "
            "Ittay Eyal and Emin Gün Sirer showed otherwise. <bookmark mark='a'/> A selfish pool keeps the blocks "
            "it finds secret, and publishes them only to override blocks the honest miners find, so the honest "
            "work is wasted. <bookmark mark='b'/> We simulated two hundred thousand blocks at each pool size, and "
            "the results lie on their formula. <bookmark mark='c'/> On the dashed line, revenue equals hash power, "
            "the fair share. The selfish pool rises above it once it has a third of the power, or a quarter if half "
            "the honest miners side with its blocks in a tie. <bookmark mark='d'/> An honest majority is not "
            "enough. In open systems, the incentives are part of the protocol."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g), Create(fair))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(curves[0]), Create(curves[1]), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.4)
        self.clear_scene()

    def stake(self):
        with self.voiceover(
            "Open membership has a price. <bookmark mark='a'/> Bitcoin settles about seven transactions a second, "
            "one block every ten minutes, and its miners consume electricity on the scale of a mid-sized country: "
            "the cost of voting by computation. <bookmark mark='b'/> Proof of stake weights votes instead by "
            "currency deposited, which a validator caught signing conflicting blocks forfeits. Ethereum switched "
            "in 2022 and cut its energy use by more than ninety-nine point nine percent. "
            "<bookmark mark='c'/> Underneath, proof-of-stake chains run a Byzantine agreement protocol among their "
            "validators, and the bound of three f plus one returns, counted in coins rather than machines. "
            "<bookmark mark='d'/> The difference that remains is finality: Nakamoto's chain is only ever probably "
            "final, more so the longer you wait; a BFT decision is final the moment a quorum signs it."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.coin_stack(8, 0.7), label("?", font_size=160, color=HEAD), buff=1.0), r"open membership has a price", HEAD),
                B.Panel(B.row(B.named(B.say_("7", NO, 200), r"payments a second", GREY_A, 50), D.pylon(3.0), B.named(B.many(lambda k: D.house(0.8, HEAD), 8, 4, 0.15), r"a country's electricity", GREY_A, 50), buff=0.9), r"Bitcoin: voting by computation", NO),
                B.Panel(B.row(D.coin_stack(7, 0.55), B.arrow(), pix.box(r"vote", YES, 64), label(r"$-99.9\%$", font_size=100, color=YES), buff=0.7), r"proof of stake: deposits vote (Ethereum, 2022)", YES),
                B.Panel(B.row(pix.math(r"n \ge 3f + 1", HEAD, 130), D.coin_stack(7, 0.55), buff=1.1), r"the same bound, counted in coins", HEAD),
                B.Panel(B.row(B.plot((lambda x: 1 - 0.75 ** (12 * x), LAM), w=4.6, h=2.6), B.plot((lambda x: 0.02 if x < 0.4 else 0.98, YES), w=4.6, h=2.6), buff=1.0), r"final: more likely as you wait, or at a stroke", LAM),
            ])
        self.clear_scene()


_ = (DATA, math)
