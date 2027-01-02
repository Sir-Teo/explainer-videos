from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs36.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, graph, grid_table, load)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.verify()
        self.innetwork()
        self.gadget()
        self.open_problems()

    def way_in(self):
        with self.voiceover(
            "A museum puts up arrows to the fire exits. How do you know they're right? <bookmark mark='a'/> You "
            "could follow them from the café, and from ten more rooms. <bookmark mark='b'/> Or you could take the "
            "floor plan and check every arrow. Do they always lead out, and never round in a circle? <bookmark "
            "mark='c'/> A walk can find mistakes. Only the plan can tell you that there are none."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(Arrow(LEFT, RIGHT, color='#4CD98A', stroke_width=14, max_tip_length_to_length_ratio=0.4), B.door(), buff=0.8), r"do the arrows lead out?"),
                B.Panel(picture("p1 > door > door"), r"walk it, from one room"),
                B.Panel(picture("magnifier > blueprint"), r"or check the whole plan"),
                B.Panel(picture("seal + blueprint"), r"only the plan can say: none"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ programmable, \ verified, \ convergent", r"What is still unsolved?", lit=(2002, 2012, 2015), extra=((2002, r"Griffin et al.: \ the stable paths problem"),
                                                           (2012, r"header space analysis"), (2015, r"Batfish")), part=PART, said="Chapter fifteen. Frontier: programmable, verified, convergent.")

    def verify(self):
        f = load("frontier")
        head = label(r"Verifying the data plane", font_size=36).to_edge(UP, buff=0.3)
        vm, va = f["verify_mid"], f["verify_after"]
        rows = [[r"mid-update \ (Amsterdam and Frankfurt new, \ London and Paris old)", str(vm["checked"]),
                 str(len(vm["loops"])), str(vm["black_holes"])],
                [r"after convergence", str(va["checked"]), str(va["loops"]), str(va["black_holes"])]]
        tab = grid_table([r"our internet's tables", r"(prefix, router) pairs", r"loops", r"black holes"], rows,
                         widths=[6.2, 2.6, 1.2, 1.8], row_h=0.48, font_size=19, mono_cols=())
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        tab.cells[1][2].set_color(NO)
        tab.cells[2][2].set_color(YES)
        arrow = r" $\leftrightarrow$ "
        found = label(r"found, \ without sending a packet: \ " + r"; \ ".join(
            rf"\texttt{{{p}}} loops {arrow.join(c)}" for p, c in vm["loops"]), font_size=19,
            color=NO).next_to(tab, DOWN, buff=0.3)
        lines = VGroup(
            label(r"testing sends some packets; \ \textbf{verification} reasons about \textit{all} of them, \ from "
                  r"the forwarding tables themselves", font_size=20, color=WHITE),
            label(r"header space analysis \ (Kazemian et al., 2012): \ treat a packet's header bits as a space, \ "
                  r"and each rule as a function on it", font_size=20, color=HEAD),
            label(r"Batfish \ (2015) \ and its successors check whole configurations before they are deployed; \ "
                  r"clouds now verify every change", font_size=20, color=YES),
            label(r"in the worst case exponential in the header's bits; \ equivalence classes of headers make it fast "
                  r"in practice", font_size=20, color=KERN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.35)
        for ln in lines:
            if ln.width > 12.8:
                ln.width = 12.8
        with self.voiceover(
            
            
            "The first frontier is knowing that a network is right. <bookmark mark='a'/> Testing walks the "
            "corridors: it sends packets and sees what happens. Verification reads the plan. It reasons about "
            "every possible packet, straight from the forwarding tables. <bookmark mark='b'/> Our verifier "
            "follows every prefix from every router. On a snapshot taken halfway through chapter thirteen's "
            "repair, it finds the London-Amsterdam loop, for two prefixes, without sending a packet. After "
            "convergence, it finds nothing. <bookmark mark='c'/> In 2012 header space analysis made this general: "
            "a header is a point in a space of bits, and every rule a function on that space. <bookmark "
            "mark='d'/> Tools like Batfish now check entire configurations before they're deployed, and large "
            "clouds verify every change. <bookmark mark='e'/> The worst case is exponential in the number of "
            "header bits. Why it's fast in practice, and how to verify networks whose rules change every second, "
            "are open."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(tab), FadeIn(found))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
            vo.wait_until("d")
            self.play(FadeIn(lines[2]))
            vo.wait_until("e")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def innetwork(self):
        with self.voiceover(
            "Once switches are programmable, they can do more than forward. <bookmark mark='a'/> In-band telemetry "
            "has every switch append its queue depth and a timestamp to passing packets, so the receiver sees, hop "
            "by hop, where congestion is. <bookmark mark='b'/> NetCache put a small key-value cache inside the switch, "
            "answering the hottest keys at billions of queries a second before they reach a server. "
            "<bookmark mark='c'/> And switches can sum the gradients of distributed machine learning as they pass "
            "through. <bookmark mark='d'/> What a pipeline with a few megabytes of memory and a fixed number of "
            "stages can compute, and how to verify it, are open."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.server_rack(2.6), D.chip(2.2), buff=0.9), r"a switch that computes", HEAD),
                B.Panel(B.row(D.parcel(1.6), B.arrow(), *[x for t in (r"3", r"17", r"2") for x in (pix.box(t, NO if t == "17" else YES, 64, w=1.3, h=1.3), B.arrow(0.8))][:-1], buff=0.3), r"each hop writes its queue on the packet", WHITE),
                B.Panel(B.row(D.person(2.2, DATA), B.arrow(), pix.box(r"switch", HEAD, 60, h=1.6), VGroup(a := B.arrow(1.4, GREY_D), pix.cross(0.6).move_to(a)), D.server_rack(2.6), buff=0.5), r"NetCache: answered before it reaches a server", HEAD),
                B.Panel(pix.graph({"a": (-2.4, 1.2), "b": (-2.4, 0), "c": (-2.4, -1.2), "s": (0, 0), "o": (2.6, 0)}, ["as", "bs", "cs", "so"], directed=True, names={"a": "1", "b": "4", "c": "2", "s": "$+$", "o": "7"}, lit=("s",), hue=YES, r=0.52), r"or it adds up the gradients on the way", YES),
                B.Panel(B.row(pix.cells([""] * 4, color=KERN, side=1.1), pix.math("?", HEAD, 180), buff=0.8), r"how much fits in a few stages?", KERN),
            ])
        self.clear_scene()

    def gadget(self):
        self.ask(r"Each network follows its own preferences. \\ Can BGP oscillate forever?", [r"no", r"yes"], 1,
                 say="Each network chooses routes by its own policy. Can BGP oscillate forever?",
                 reveal="Yes. Three networks can chase each other indefinitely.")
        f = load("frontier")
        head = label(r"Policies that never settle", font_size=36).to_edge(UP, buff=0.3)
        pos = {0: [-3.6, -0.4, 0], 1: [-3.6, 2.2, 0], 2: [-1.2, 0.8, 0], 3: [-6.0, 0.8, 0]}
        g = graph(pos, [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)], node_color=HEAD, r=0.32)
        prefs = VGroup(*[label(t, font_size=18, color=GREY_A) for t in (
            r"1 prefers \ 1 2 0 \ over \ 1 0", r"2 prefers \ 2 3 0 \ over \ 2 0", r"3 prefers \ 3 1 0 \ over \ 3 0")])
        prefs.arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(g, DOWN, buff=0.25)
        hist = f["bad"]
        rows = []
        for k, h in enumerate(hist[:7]):
            rows.append([str(k)] + [(" ".join(map(str, h[str(v)])) if h[str(v)] else "--") for v in (1, 2, 3)])
        tab = grid_table([r"round", r"node 1", r"node 2", r"node 3"], rows, widths=[1.2, 1.6, 1.6, 1.6], row_h=0.38,
                         font_size=18, mono_cols=(1, 2, 3))
        tab.move_to([3.4, 0.8, 0])
        lines = VGroup(
            label(r"\textbf{BAD GADGET} \ (Griffin, \ Shepherd and Wilfong, \ 2002): \ each AS prefers the route "
                  r"through its neighbour", font_size=19, color=WHITE),
            label(r"every choice makes another's choice impossible: \ the routes oscillate for ever", font_size=19,
                  color=NO),
            label(r"deciding whether a set of policies has a stable solution is NP-complete; \ Gao--Rexford's "
                  r"economics is a sufficient condition, \ not a necessary one", font_size=19, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).to_edge(DOWN, buff=0.35)
        for ln in lines:
            if ln.width > 12.8:
                ln.width = 12.8
        with self.voiceover(
            "The second frontier is convergence. <bookmark mark='a'/> Here are three systems around a destination. "
            "Each would rather reach it through its clockwise neighbour than directly. <bookmark mark='b'/> Start "
            "with everyone going direct. Each then sees its preferred route available and switches to it; but now "
            "each neighbour's route is indirect, so the preferred routes no longer exist, and all switch back. "
            "Our simulation cycles for ever. <bookmark mark='c'/> Timothy Griffin, Bruce Shepherd and Gordon Wilfong "
            "called this BAD GADGET, and proved that deciding whether arbitrary policies have any stable solution is "
            "NP-complete. The Gao-Rexford rules avoid it, but real policies are messier, and the guarantee is open."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            vo.wait_until("a")
            self.play(FadeIn(prefs), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(tab), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()

    def open_problems(self):
        with self.voiceover(
            "Six problems at the frontier. <bookmark mark='a'/> Verifying networks whose rules change thousands of "
            "times a second. <bookmark mark='b'/> Updating every router's table in an order that never loops or "
            "drops traffic, and as quickly as possible. <bookmark mark='c'/> Securing BGP's paths, not only their "
            "origins, in a way that helps even when only some networks adopt it. <bookmark mark='d'/> Routing between "
            "networks with convergence guaranteed under the policies networks actually use. <bookmark mark='e'/> "
            "Programmable switches that are verified as well as fast. <bookmark mark='f'/> And radio that comes "
            "closer to its limits in crowded, moving channels. The research problem at the end of this part asks "
            "for the second in its simplest form: after one link fails, in what order should routers change their "
            "tables so that no packet ever loops?"
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"six problems", HEAD),
                B.Panel(B.row(B.pic("shield_check", 2.4), B.pic("repeat", 2.2), buff=1.1), r"prove a network right while its rules keep changing", WHITE),
                B.Panel(pix.graph({"a": (-1.6, 0.9), "b": (1.6, 0.9), "c": (0, -1.2)}, ["ab", "bc", "ca"], directed=True, hot=("ab", "bc", "ca"), hue=NO, r=0.5), r"update the tables, and never make a loop", WHITE),
                B.Panel(B.row(B.pic("lock", 2.0), pix.graph({"a": (-2.4, 0), "b": (0, 0), "c": (2.4, 0)}, ["ab", "bc"], directed=True, hot=("ab", "bc"), hue=YES, r=0.5), buff=0.9), r"secure the whole path, not just its end", WHITE),
                B.Panel(B.row(*[B.pic(n, 2.0) for n in ("hubs", "graph", "ring")], pix.tick(1.1), buff=0.7), r"networks with their own rules, and still agreement", WHITE),
                B.Panel(B.row(D.chip(2.2), B.pic("shield_check", 2.4), buff=1.0), r"programmable switches, fast and proved", WHITE),
                B.Panel(B.row(B.pic("wave", 2.2), B.people(8, DATA, h=1.0, cols=4), buff=0.9), r"radio near its limit, in a moving crowd", WHITE),
            ])
        self.clear_scene()


_ = (DATA, LAM, YES)
