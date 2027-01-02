from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs36.common import (DATA, ETH, HEAD, KERN, LAM, NO, PART, YES, graph, load, num)

POS = {1: [-4.6, 1.6, 0], 2: [-2.4, 1.6, 0], 3: [-4.6, -0.4, 0], 4: [-2.4, -0.4, 0], 5: [-3.5, -1.8, 0]}


class Bridges(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.storm()
        self.stp()
        self.learning()

    def way_in(self):
        with self.voiceover(
            "A message arrives: send this to five friends. <bookmark mark='a'/> You do. Each of them sends it to "
            "five more. <bookmark mark='b'/> By the tenth round, that's nearly ten million messages, and some are "
            "coming back to you. <bookmark mark='c'/> Nobody meant any harm. Now suppose the senders were "
            "machines that never get bored."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("phone > p1*5"), r"send it to five friends"),
                B.Panel(picture("p1*5 > p10"), r"and each of them does too"),
                B.Panel(B.row(B.say_('9,765,625', '#FF7A7A', 140)), r"the tenth round"),
                B.Panel(picture("server_rack + repeat"), r"machines never get bored"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Bridges and switches", r"How do you join links without loops killing you?", lit=(1985,), extra=((1985, r"Perlman: \ the spanning tree"),), part=PART, said="Chapter six. Bridges and switches.")

    def storm(self):
        self.ask(r"Bridges wired in a loop. One broadcast frame. \\ What happens?", [r"it dies out",
                 r"it multiplies forever"], 1,
                 say="Bridges joined in a loop, and one broadcast frame. What happens to it?",
                 reveal="It multiplies forever: Ethernet frames have no time to live.")
        b = load("bridges")
        head = label(r"A loop, \ and one broadcast", font_size=36).to_edge(UP, buff=0.3)
        g = graph(POS, [(l["a"], l["b"]) for l in b["links"]], node_color=ETH)
        counts = b["storm"]
        ax = Axes(x_range=[0, len(counts), 2], y_range=[0, 6, 1], x_length=6.0, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).move_to([3.2, 0.0, 0])
        bars = VGroup()
        import math
        for k, c in enumerate(counts):
            h = ax.c2p(0, math.log10(max(c, 1)))[1] - ax.c2p(0, 0)[1]
            r = Rectangle(width=0.22, height=max(h, 0.02), stroke_width=0, fill_color=NO, fill_opacity=0.85)
            r.move_to(ax.c2p(k + 0.5, 0), aligned_edge=DOWN)
            bars.add(r)
        yt = VGroup(*[MathTex(rf"10^{{{y}}}", font_size=17, color=GREY_B).next_to(ax.c2p(0, y), LEFT, buff=0.1)
                      for y in range(0, 7, 2)])
        xl = label(r"hop", font_size=17, color=GREY_A).next_to(ax, DOWN, buff=0.1)
        yl = label(r"copies in flight", font_size=17, color=GREY_A).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        lines = VGroup(
            label(r"a bridge forwards a broadcast out of every port but the one it came in on", font_size=20,
                  color=WHITE),
            label(rf"with loops, \ copies multiply: \ {num(b['storm_sent'])} frames sent within 20 hops, \ and it "
                  r"never stops: \ Ethernet frames have no hop limit", font_size=20, color=NO),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Ethernets grew by joining segments with bridges, now called switches. Connect them with spare links for "
            "redundancy, and the network has loops. <bookmark mark='a'/> A bridge that does not know where a "
            "destination is sends the frame out of every port except the one it arrived on, and a broadcast always "
            "goes everywhere. <bookmark mark='b'/> In a loop, each copy comes back around and is copied again. In our "
            "five-bridge network one broadcast becomes more than a million frames within twenty hops, and nothing "
            "stops it: unlike IP packets, Ethernet frames carry no hop count. This is a broadcast storm, and it "
            "brings a network down in seconds."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]), *[Indicate(e, color=NO) for e in g.edges.values()])
            vo.wait_until("b")
            self.play(Create(ax), FadeIn(yt), FadeIn(xl), FadeIn(yl))
            self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in bars], lag_ratio=0.1), FadeIn(lines[1]),
                      run_time=2.0)
        self.wait(0.3)
        self.clear_scene()

    def stp(self):
        b = load("bridges")
        head = label(r"Perlman's spanning tree", font_size=36).to_edge(UP, buff=0.3)
        g = graph(POS, [(l["a"], l["b"]) for l in b["links"]], node_color=ETH)
        crown = label(r"root", font_size=17, color=YES).next_to(g.nodes[b["root"]], UP, buff=0.08)
        poem = VGroup(*[label(t, font_size=19, color=GREY_A, ) for t in (
            r"\textit{I think that I shall never see}", r"\textit{a graph more lovely than a tree.}",
            r"\textit{A tree whose crucial property}", r"\textit{is loop-free connectivity.}",
            r"\ \ --- Radia Perlman, \ \textit{Algorhyme}")]).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        poem.move_to([3.4, 1.6, 0])
        lines = VGroup(
            label(r"each bridge believes: \ (root, \ cost to it, \ via whom); \ it hears its neighbours, \ and keeps "
                  r"the best offer", font_size=20, color=WHITE),
            label(rf"the lowest ID wins the root; \ each bridge keeps one port towards it; \ "
                  rf"{sum(not l['active'] for l in b['links'])} links blocked \ (converged in {b['rounds']} rounds)", font_size=20, color=HEAD),
            label(r"now the broadcast reaches each host exactly once, \ in 8 frames, \ and ends", font_size=20,
                  color=YES),
            label(r"when a link fails, \ the tree is recomputed: \ seconds in 1985, \ under one in RSTP; \ VLANs run "
                  r"several logical LANs on one", font_size=20, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.4)
        for ln in lines:
            if ln.width > 12.8:
                ln.width = 12.8
        with self.voiceover(
            "Radia Perlman, at Digital Equipment in 1985, found the cure, and wrote it up as a poem. "
            "<bookmark mark='a'/> Each bridge keeps a belief: which bridge is the root, how far away it is, and "
            "through which neighbour. Bridges tell their neighbours their beliefs, and each adopts the best offer "
            "it hears: the lowest root, then the shortest distance. <bookmark mark='b'/> The bridge with the lowest "
            "identifier becomes the root; every other bridge keeps one port towards it, and ports on any other "
            "loop-forming link are blocked. The links that stay active form a spanning tree. "
            "<bookmark mark='c'/> Now the broadcast crosses each tree link once, reaches each host once, and stops. "
            "<bookmark mark='d'/> When a link fails, the bridges recompute the tree, and a blocked port wakes up."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g), FadeIn(poem))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            anims = [FadeIn(crown)]
            for l in b["links"]:
                e = g.edges[tuple(sorted((l["a"], l["b"])))]
                anims.append(e.animate.set_color(YES if l["active"] else NO).set_stroke(width=4 if l["active"] else 1.5,
                                                                                         opacity=1 if l["active"] else 0.5))
            self.play(*anims, FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def learning(self):
        b = load("bridges")
        def switchbox(lit=(), src=None, names=("Ana", "Ben", "Cy", "Di")):
            # a switch with four hosts; the ports that carry the frame are lit
            c = RoundedRectangle(width=1.7, height=1.0, corner_radius=0.12, stroke_width=5, stroke_color=HEAD, fill_color=HEAD, fill_opacity=0.15)
            at = [(-3, 1.2), (3, 1.2), (3, -1.2), (-3, -1.2)]
            g = VGroup()
            for k, (x, y) in enumerate(at):
                on = k in lit or k == src
                a, b = np.array([x * 0.72, y * 0.72, 0]), np.array([0.6 * np.sign(x), 0.35 * np.sign(y), 0])
                g.add(Arrow(*((a, b) if k == src else (b, a)), buff=0.05, stroke_width=9, color=YES) if on else Line(a, b, stroke_width=4, color=GREY_C), label(names[k], font_size=52, color=YES if on else GREY_B).move_to([x * 0.95, y, 0]))
            return g.add(c, label(r"switch", font_size=40, color=HEAD).move_to(c))
        with self.voiceover(
            "Bridges also learn. <bookmark mark='a'/> Each one notes the source address of every frame it sees and "
            "the port it arrived on. <bookmark mark='b'/> A frame for an address it has never seen is flooded along the "
            "tree; a frame for an address it has learned goes out of one port only. <bookmark mark='c'/> The first "
            "frame from Ana to Ben costs seven copies. Ben's reply costs three, and after that, so does every frame "
            "between them, and the rest of the network never sees them. <bookmark mark='d'/> None of this needs "
            "configuring. Plug in a switch and it works, which is a large part of why Ethernet won."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(switchbox(), r"who is where? A switch works it out", HEAD),
                B.Panel(B.row(switchbox(src=0), pix.cells((r"Ana", r"port 1"), color=HEAD, side=1.9, size=46), buff=0.8), r"it notes who sent, and from which port", WHITE),
                B.Panel(B.row(switchbox(lit=(1, 2, 3), src=0), pix.math(r"\text{or}", GREY_B, 60), switchbox(lit=(0,), src=1), buff=0.5), r"unknown: send it everywhere. Known: one port", HEAD),
                B.Panel(B.bars([(max(b['copies']), str(max(b['copies'])), r"first frame", NO), (b['copies'][1], str(b['copies'][1]), r"every one after", YES)], 2.2, 2.0), r"copies of each frame between Ana and Ben", YES),
                B.Panel(B.row(pix.box(r"no setup", LAM, 76), pix.tick(1.3), buff=0.9), r"plug it in, and it works", LAM),
            ])
        self.clear_scene()


_ = (KERN,)
