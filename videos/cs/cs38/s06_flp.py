from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs38.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, axes, grid_table, load)


class Flp(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.valency()
        self.explored()
        self.proof()
        self.around()
        self.benor()

    def way_in(self):
        with self.voiceover(
            "Three friends vote by post: the sea, or the mountains? <bookmark mark='a'/> You've sent off your "
            "vote, and one of the others has come. It's one each. <bookmark mark='b'/> The third is late. Decide "
            "without it, and a friend who did get it may decide the other way. <bookmark mark='c'/> Wait, and it "
            "may never come. Surely some clever rule gets you out of this?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'sea', '#5AC8FA', 130), B.say_(r'or', '#9AA4B2', 80), B.say_(r'mountains?', '#4CD98A', 130), buff=0.6), r"three friends, three letters"),
                B.Panel(B.row(B.pic('envelope', 1.9), B.say_(r'1 : 1', '#FFD166', 170), B.pic('envelope', 1.9), buff=0.9), r"one vote each so far"),
                B.Panel(picture("p1 vs p1"), r"decide now, and disagree?"),
                B.Panel(picture("hourglass > envelope > ?"), r"or wait for ever?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"FLP", r"Why can't asynchronous machines guarantee agreement?", lit=(1983, 1985), extra=((1983, r"Ben-Or: \ randomized consensus"),
                                   (1985, r"Fischer, Lynch and Paterson")), part=PART, said="Chapter five. FLP.")

    def valency(self):
        self.ask(r"Asynchronous messages, deterministic processes, \\ one may crash. Can consensus always finish?",
                 [r"yes", r"no"], 1,
                 say="Messages take any time, processes are deterministic, and one of them may crash. Can a consensus protocol always finish?",
                 reveal="No. That's the theorem of Fischer, Lynch and Paterson.")
        head = label(r"Valency", font_size=36).to_edge(UP, buff=0.3)
        defs = VGroup(
            wrapped_label(r"a \textbf{configuration}: \ every process's state, \ and every message in flight", 12.4,
                          font_size=22, color=WHITE),
            wrapped_label(r"it is \textbf{0-valent} if every continuation decides 0; \ \textbf{1-valent} if every "
                          r"one decides 1; \ \textbf{bivalent} if both are still reachable", 12.4, font_size=22,
                          color=HEAD),
            wrapped_label(r"a protocol decides when it moves from bivalent to univalent; \ FLP shows an adversary "
                          r"scheduler can keep it bivalent for ever", 12.4, font_size=22, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(head, DOWN, buff=0.5)
        tree = VGroup()
        root = Circle(radius=0.32, color=HEAD, fill_color=HEAD, fill_opacity=0.3).move_to([0, -1.2, 0])
        l = Circle(radius=0.28, color=DATA, fill_color=DATA, fill_opacity=0.3).move_to([-2.2, -2.6, 0])
        r = Circle(radius=0.28, color=YES, fill_color=YES, fill_opacity=0.3).move_to([2.2, -2.6, 0])
        tree.add(root, l, r, Line(root.get_bottom(), l.get_top(), color=GREY_B),
                 Line(root.get_bottom(), r.get_top(), color=GREY_B),
                 label(r"bivalent", font_size=18, color=HEAD).next_to(root, RIGHT, buff=0.15),
                 label(r"0-valent", font_size=18, color=DATA).next_to(l, LEFT, buff=0.15),
                 label(r"1-valent", font_size=18, color=YES).next_to(r, RIGHT, buff=0.15))
        with self.voiceover(
            
            "The proof rests on one idea. <bookmark mark='a'/> Freeze everything at one moment: what every "
            "process knows, and every message still on its way. That's called a configuration. <bookmark "
            "mark='b'/> From there, perhaps every possible future ends in zero. Or every future ends in one. Or "
            "both are still possible, and then the configuration is called bivalent: still undecided. <bookmark "
            "mark='c'/> A protocol that works must at some step go from undecided to decided. The theorem "
            "imagines an opponent who controls only the order in which messages arrive, and may crash one "
            "process. It shows that this opponent can always dodge that step."
        ) as vo:
            self.play(FadeIn(head), FadeIn(defs[0]))
            vo.wait_until("b")
            self.play(FadeIn(defs[1]), FadeIn(tree))
            vo.wait_until("c")
            self.play(FadeIn(defs[2]))
        self.wait(0.4)
        self.clear_scene()

    def explored(self):
        f = load("flp")
        head = label(r"Two tiny protocols, \ every schedule", font_size=36).to_edge(UP, buff=0.3)

        def rows(p):
            out = []
            for r in f[p]:
                v = r["valency"]
                val = r"bivalent" if len(v) > 1 else f"{v[0]}-valent"
                out.append(["".join(map(str, r["inputs"])), val, r"\textbf{yes}" if r["can_disagree"] else r"no",
                            r"\textbf{yes}" if r["can_block"] else r"no"])
            return out
        t1 = grid_table([r"inputs", r"valency", r"disagree?", r"block?"], rows("wait-n-f"),
                        widths=[1.2, 1.6, 1.5, 1.3], row_h=0.34, font_size=17, mono_cols=())
        t2 = grid_table([r"inputs", r"valency", r"disagree?", r"block?"], rows("wait-all"),
                        widths=[1.2, 1.6, 1.5, 1.3], row_h=0.34, font_size=17, mono_cols=())
        t1.move_to([-3.4, -0.6, 0])
        t2.move_to([3.4, -0.6, 0])
        for t, p in ((t1, "wait-n-f"), (t2, "wait-all")):
            for k, r in enumerate(f[p], start=1):
                if r["can_disagree"]:
                    t.cells[k][2].set_color(NO)
                if r["can_block"]:
                    t.cells[k][3].set_color(NO)
                if len(r["valency"]) > 1:
                    t.cells[k][1].set_color(HEAD)
        h1 = wrapped_label(r"wait for $n - f = 2$ values, \ decide the majority \ (ties to 0)", 5.8, font_size=19,
                           color=DATA).next_to(t1, UP, buff=0.2)
        h2 = wrapped_label(r"wait for all $n = 3$ values, \ decide the majority", 5.8, font_size=19,
                           color=LAM).next_to(t2, UP, buff=0.2)
        foot = label(r"three processes, \ one may crash: \ every interleaving of deliveries and crashes explored",
                     font_size=19, color=GREY_A).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "We can watch the dilemma on tiny protocols. Three processes, each with a bit; one may crash. Each "
            "sends its bit to the others, and our explorer tries every order of delivery and every crash. "
            "<bookmark mark='a'/> The first protocol waits for two values, since it cannot wait for a process that "
            "may have crashed, and decides the majority, breaking ties toward zero. Three input patterns are "
            "bivalent, and in each of them some schedule makes two processes decide differently: one hears zero "
            "and one, the other hears one and one. <bookmark mark='b'/> The second waits for all three values. "
            "It never disagrees, but if one process crashes, the others wait for ever. "
            "<bookmark mark='c'/> Wait too little and you can be wrong; wait for everyone and you can be stuck. "
            "FLP says every deterministic protocol, however clever, falls into one of these two holes."
        ) as vo:
            self.play(FadeIn(head), FadeIn(foot))
            vo.wait_until("a")
            self.play(FadeIn(h1), FadeIn(t1))
            vo.wait_until("b")
            self.play(FadeIn(h2), FadeIn(t2))
        self.wait(0.4)
        self.clear_scene()

    def proof(self):
        with self.voiceover(
            
            "The proof has two steps. <bookmark mark='a'/> First: some starting point is undecided. Line up the "
            "inputs, from all zeros to all ones, changing one process at a time. The first must end in zero and "
            "the last in one, so somewhere two neighbours differ. But they differ in one process's input only. "
            "Crash that process at the very start, and nobody can tell the two apart. So at least one of them was "
            "undecided after all. We saw three of those in our table. <bookmark mark='b'/> Second: from an "
            "undecided point, whichever message is waiting, the opponent can deliver it and still be somewhere "
            "undecided. If not, there would be one critical step. But steps on different processes can be swapped "
            "without changing the result, and a step on one process can be hidden by crashing it. <bookmark "
            "mark='c'/> So start undecided, and keep delivering the oldest message. Every message arrives. Nobody "
            "is silenced. And nobody ever decides."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.box("0", DATA, 90, w=1.7, h=1.7), B.arrow().rotate(PI), pix.box("?", HEAD, 90, w=1.7, h=1.7), B.arrow(), pix.box("1", NO, 90, w=1.7, h=1.7), buff=0.5), r"bivalent: either decision is still possible", HEAD),
                B.Panel(pix.over(B.row(pix.mono("000", DATA, 84), pix.mono("001", DATA, 84), pix.mono("011", NO, 84), pix.mono("111", NO, 84), buff=0.9), label(r"0-valent \hspace{4.2cm} 1-valent", font_size=52, color=GREY_A), buff=0.6), r"neighbours differ in one input: crash that one", HEAD),
                B.Panel(pix.graph({"a": (0, 0), "b": (2.4, 1.3), "c": (2.4, 0), "d": (2.4, -1.3)}, ["ab", "ac", "ad"], directed=True, names={"a": "?", "b": "0", "c": "?", "d": "1"}, colors={"a": HEAD, "b": DATA, "c": HEAD, "d": NO}, hot=["ac"], r=0.55, size=60), r"whatever arrives, one move stays undecided", KERN),
                B.Panel(B.row(*[x for k in range(5) for x in (pix.box("?", HEAD, 70, w=1.2, h=1.2), B.arrow(0.8))], label(r"$\cdots$", font_size=110), buff=0.2), r"every message arrives, and nobody ever decides", NO),
            ])
        self.clear_scene()

    def around(self):
        with self.voiceover(
            "FLP is about guarantees, and there are three ways to weaken what is guaranteed. "
            "<bookmark mark='a'/> Give up determinism: flip coins. The adversary controls the schedule but cannot "
            "predict the coins, and Michael Ben-Or's protocol of 1983 terminates with probability one. "
            "<bookmark mark='b'/> Give up pure asynchrony: assume the network eventually behaves, for long enough. "
            "Dwork, Lynch and Stockmeyer showed that protocols can then be always safe, and live whenever that "
            "happens. <bookmark mark='c'/> Or add an oracle: a failure detector, which in practice is a timeout "
            "that is sometimes wrong. <bookmark mark='d'/> What nobody can have is a deterministic protocol that is "
            "always safe and always live. Paxos and Raft choose: safety always, liveness only while the network "
            "is good. That is what the five Pebbles gave up."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[B.pic(n, 2.0) for n in ("dice", "clock", "eye")], buff=1.6), r"three ways to weaken the guarantee", HEAD),
                B.Panel(B.row(B.pic("dice", 2.8), pix.math(r"P = 1", YES, 150), buff=1.1), r"flip coins: Ben-Or, 1983", YES),
                B.Panel(B.row(D.storm(2.2), B.arrow(1.4), D.sun(0.9), B.arrow(1.4), pix.box(r"decide", HEAD, 60), buff=0.6), r"assume the network behaves, eventually", HEAD),
                B.Panel(B.row(B.pic("eye", 2.4), B.arrow(), B.pic("clock", 2.0), label(r"$\approx$", font_size=110, color=GREY_B), pix.box(r"is it dead?", LAM, 56), buff=0.5), r"an oracle: in practice, a timeout", LAM),
                B.Panel(B.row(B.named(pix.tick(1.7), r"always safe", YES, 56), B.named(pix.switch(False, 1.3), r"live only in calm", NO, 56), buff=2.0), r"Paxos and Raft: safety first", NO),
            ])
        self.clear_scene()

    def benor(self):
        b = load("benor")
        head = label(r"Ben-Or: \ consensus by coin flips", font_size=36).to_edge(UP, buff=0.3)
        hist = b["random"]["hist"][:15]
        mx = max(c for _, c in hist)
        g = axes([0, 16, 1], [0, mx * 1.1, 200], x_length=7.0, y_length=3.6, x_label=r"rounds to decide",
                 y_label=r"runs \ (of 2{,}000)", xticks=range(1, 16, 2), yticks=range(200, int(mx * 1.1), 200),
                 fx=lambda v: f"{int(v)}", fy=lambda v: f"{int(v)}").move_to([-2.6, -0.6, 0])
        ax = g.ax
        bars = VGroup(*[Rectangle(width=0.32, height=max(0.02, ax.c2p(0, c)[1] - ax.c2p(0, 0)[1]), stroke_width=0,
                                  fill_color=YES, fill_opacity=0.8).move_to(ax.c2p(r, c / 2)) for r, c in hist])
        rule = VGroup(
            wrapped_label(r"each phase: \ report your value; \ if a majority report $v$, \ propose $v$; \ if more "
                          r"than $f$ propose $v$, \ \textbf{decide} it; \ if any do, adopt it; \ otherwise \textbf{flip "
                          r"a coin}", 5.2, font_size=19, color=WHITE),
            wrapped_label(rf"5 processes, \ 2 crashed, \ random delays: \ mean {b['random']['mean']:.1f} rounds, \ "
                          rf"{b['random']['p_le_5'] * 100:.0f}\% within 5, \ longest {b['random']['max']}", 5.2,
                          font_size=19, color=YES),
            wrapped_label(r"agreement in every run; \ termination with probability 1, \ but not by any fixed "
                          r"round", 5.2, font_size=19, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.8, -0.3, 0])
        with self.voiceover(
            
            "Here is Ben-Or's protocol at work. <bookmark mark='a'/> In each phase, every process says which "
            "value it has. If a majority say the same one, that value is proposed. If more than f processes "
            "propose it, it's decided. If you see even one proposal, you switch to it. And if you see none, you "
            "toss a coin. Once enough coins happen to agree, the next phase decides. <bookmark mark='b'/> We ran "
            "it two thousand times, with five processes, two of them crashed, and random delays. On average it "
            "took four rounds. Three quarters of the runs were done within five, and the longest took "
            "twenty-seven. <bookmark mark='c'/> It never disagreed, and it always finished. But nobody can name a "
            "number of rounds that is always enough, exactly as FLP says."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            vo.wait_until("a")
            self.play(FadeIn(rule[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[GrowFromEdge(br, DOWN) for br in bars], lag_ratio=0.05), FadeIn(rule[1]))
            vo.wait_until("c")
            self.play(FadeIn(rule[2]))
        self.wait(0.4)
        self.clear_scene()


_ = (DATA, YES)
