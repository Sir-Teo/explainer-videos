from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs10.common import (BG, CORE_COLORS, CTRL, DATA, FUNC, HEAD, NO, PART, STATE_COLOR, STATE_NAME, YES,
                                   CacheLine, core_box, load)


class Coherence(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.problem()
        self.rules()
        self.diagram()

    def way_in(self):
        with self.voiceover(
            "Two flatmates each take a photo of the shopping list on the fridge. <bookmark mark='a'/> One of them "
            "buys the milk, and crosses it off on her own phone. <bookmark mark='b'/> The other looks at his "
            "photo. It still says milk. <bookmark mark='c'/> So they come home with two bottles. Nobody made a "
            "mistake. There were simply two copies, and only one of them changed."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("clipboard > phone + phone"), r"one list, two copies"),
                B.Panel(picture("!bottle"), r"crossed off on one phone"),
                B.Panel(picture("phone > bottle"), r"the other still says milk"),
                B.Panel(picture("bottle + bottle"), r"two copies, two bottles"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Cache coherence", r"What if two caches disagree about one address?", lit=(1984,), extra=((1984, r"Papamarcos and Patel: \ MESI"),), part=PART, said="Chapter three. Cache coherence.")

    # ------------------------------------------------------------------
    def problem(self):
        self.ask(r"Two cores have cached $x = 0$. Core 0 writes $x = 1$. \\ With no coherence, core 1 reads...",
                 [r"1", r"0, from its stale copy"], 1,
                 say="Two cores have x, zero, in their caches. Core zero writes one. Without coherence, what does core one read?",
                 reveal="Zero, from its stale copy. Coherence exists to stop exactly that.")
        head = label(r"Without coherence: \ two stale private copies", font_size=34).to_edge(UP, buff=0.35)
        c0 = core_box(0).move_to(LEFT * 3 + UP * 1.4)
        c1 = core_box(1).move_to(RIGHT * 3 + UP * 1.4)
        mem = VGroup(RoundedRectangle(width=3.2, height=0.7, corner_radius=0.08, stroke_color=GREY_B),
                     Text("memory:  x = 0", font="DejaVu Sans Mono", font_size=20, color=WHITE)).move_to(DOWN * 2.2)
        mem[1].move_to(mem[0])

        def cachebox(core):
            b = RoundedRectangle(width=2.2, height=0.6, corner_radius=0.06, stroke_color=GREY_C).next_to(core, DOWN,
                                                                                                       buff=0.5)
            return b

        b0, b1 = cachebox(c0), cachebox(c1)
        v0 = Text("x = 0", font="DejaVu Sans Mono", font_size=20, color=WHITE).move_to(b0)
        v1 = Text("x = 0", font="DejaVu Sans Mono", font_size=20, color=WHITE).move_to(b1)
        lines = VGroup(Line(b0.get_bottom(), mem[0].get_top() + LEFT * 0.8, color=GREY_D),
                       Line(b1.get_bottom(), mem[0].get_top() + RIGHT * 0.8, color=GREY_D))
        steps = VGroup(
            label(r"1. \ both cores read $x$: \ each cache keeps a copy", font_size=22, color=GREY_A),
            label(r"2. \ core 0 writes $x = 1$: \ into its own cache \ (write-back)", font_size=22, color=DATA),
            label(r"3. \ core 1 reads $x$ again: \ a hit, \ and the old value 0", font_size=22, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(head, DOWN, buff=0.15)
        v0n = Text("x = 1", font="DejaVu Sans Mono", font_size=20, color=DATA).move_to(b0)
        with self.voiceover(
            (
            "First imagine private caches without a working coherence protocol. Two cores, each with a private "
            "cache, and one variable x in memory, holding zero. <bookmark mark='a'/> Both cores read x. Each "
            "cache now keeps its own copy. <bookmark mark='b'/> Core zero writes one to x. With a write-back "
            "cache, the new value goes into core zero's cache, and memory still says zero. <bookmark mark='c'/> "
            "Now core one reads x again. It finds x in its own cache, a hit, and gets zero: a value that was "
            "overwritten some time ago. If x were a flag saying the data is ready, a cached stale copy could "
            "prevent progress. This deliberately broken example does not describe correctly synchronized code on "
            "a coherent machine. Caches made private copies of a shared memory, and the copies have come apart."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(c0), FadeIn(c1), FadeIn(b0), FadeIn(b1), Create(lines), FadeIn(mem))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]), FadeIn(v0, shift=UP * 0.3), FadeIn(v1, shift=UP * 0.3))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]), Transform(v0, v0n), Indicate(b0, color=DATA))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]), Indicate(b1, color=NO), v1.animate.set_color(NO))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def rules(self):
        def cores(states, colors):
            # each core with its copy of the line and what it may do
            return B.row(*[B.named(D.chip(1.7, CORE_COLORS[k]), s, c, 54) for k, (s, c) in enumerate(zip(states, colors))], buff=0.9)
        with self.voiceover(
            (
            "A coherence protocol makes the copies behave as if there were only one. It keeps two promises. "
            "<bookmark mark='a'/> The first: at any moment, for each cache line, either a single cache is allowed "
            "to write it, or any number of caches may read it, but never both. <bookmark mark='b'/> The second: "
            "writes to one address have a coherent order, and reads respect that order and the required "
            "synchronization. Our sequential simulator returns the last completed write. This does not impose a "
            "single order across different addresses. <bookmark mark='c'/> To keep them, every cache must learn "
            "what the others are doing to the lines it holds. On a small chip every cache can watch, or snoop on, "
            "a shared bus that carries every miss. On a big one, a directory keeps track of who holds what."
        )
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[VGroup(D.chip(1.7, c), pix.cells(("7",), color=DATA, side=0.9, size=54)).arrange(DOWN, buff=0.25) for c in CORE_COLORS[:4]], buff=0.8), r"four copies that behave as one", HEAD),
                B.Panel(B.row(cores([r"write", r"wait"], [NO, GREY_B]), pix.math(r"\text{or}", GREY_B, 70), cores([r"read"] * 2, [YES] * 2), buff=0.7), r"one writer, or many readers", DATA),
                B.Panel(B.row(pix.cells(("3", "5", "8"), color=YES, side=1.4, size=70), B.arrow(), *[D.chip(1.4, c) for c in CORE_COLORS[:3]], buff=0.6), r"one address: everyone sees one order", YES),
                B.Panel(B.row(B.named(VGroup(b := B.row(*[D.chip(1.1, c) for c in CORE_COLORS[:4]], buff=0.4), Line(b.get_corner(DL) + DOWN * 0.35, b.get_corner(DR) + DOWN * 0.35, stroke_width=10, color=HEAD)), r"snoop on a shared bus", HEAD, 50), B.named(D.book(1.5, FUNC), r"or keep a directory", FUNC, 50), buff=1.6), r"every cache must hear of the others", GREY_A),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def diagram(self):
        head = label(r"MESI: \ four states for every line in every cache", font_size=32).to_edge(UP, buff=0.3)
        pos = {"I": (-4.0, 0.0), "E": (0.0, 1.7), "S": (0.0, -1.7), "M": (4.0, 0.0)}
        edges = [("I", "E", "read, no one else has it", 0), ("I", "S", "read, others have it", -0.3),
                 ("I", "M", "write", 0), ("E", "M", "write (silently)", 0), ("S", "M", "write: invalidate others", 0.3),
                 ("M", "S", "another core reads", 0.3), ("E", "S", "-", 0),
                 ("S", "I", "another core writes", -0.3)]
        sd = StateDiagram(pos, edges, radius=0.5, font_size=30, edge_font=15).shift(DOWN * 0.3)
        for k, (_, _, text, _) in enumerate(edges):  # translatable labels in place of the verbatim ones
            old = sd.edge[k][1]
            sd.edge[k].remove(old)
            if text != "-":
                sd.edge[k].add(label(text, font_size=19, color=GREY_A).move_to(old))
        for name in pos:
            sd.node[name].circle.set_stroke(STATE_COLOR[name]).set_fill(STATE_COLOR[name], 0.15)
        local = [0, 1, 2, 3, 4]
        snoop = [5, 6, 7]
        for k in snoop:
            for part in sd.edge[k]:
                part.set_color(FUNC)
        for k, (_, _, text, _) in enumerate(edges):     # the words stand clear of the arrows they sit on
            if text != "-":
                word = sd.edge[k][-1]
                back = BackgroundRectangle(word, color=config.background_color, fill_opacity=1, buff=0.04)
                sd.edge[k].remove(word).add(VGroup(back, word).set_z_index(2))
        names = VGroup(*[label(rf"\textbf{{{s}}}{STATE_NAME[s][1:]}", font_size=22, color=GREY_B if s == "I" else STATE_COLOR[s]).next_to(
            sd.node[s], {"I": LEFT, "M": RIGHT, "E": UP, "S": DOWN}[s], buff=0.12) for s in pos])
        mean = VGroup(
            label(r"M: \ dirty, \ the only copy", font_size=19, color=STATE_COLOR["M"]),
            label(r"E: \ clean, \ the only copy", font_size=19, color=STATE_COLOR["E"]),
            label(r"S: \ clean, \ maybe other copies", font_size=19, color=STATE_COLOR["S"]),
            label(r"I: \ not here", font_size=19, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_corner(DL, buff=0.35)
        leg = VGroup(label(r"grey: \ this core's own reads and writes", font_size=18, color=GREY_B),
                     label(r"green: \ what it sees other cores do on the bus", font_size=18, color=FUNC)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.1).to_corner(DR, buff=0.35)
        also = note(r"also: \ E $\to$ S when another core reads; \\ M or E $\to$ I when another core writes",
                    font_size=16).next_to(leg, UP, buff=0.15)
        with self.voiceover(
            "Most multicore chips use some version of a protocol from 1984, called MESI. Each cache marks each "
            "line with one of four letters. <bookmark mark='a'/> M, for Modified: mine is the only copy, and it's "
            "newer than memory. E, for Exclusive: the only copy, and unchanged. S, for Shared: unchanged, and "
            "others may have it too. I, for Invalid: I haven't got it. <bookmark mark='b'/> Now the grey arrows, "
            "for what this core does. If it reads a line nobody else has, the line arrives Exclusive. If others "
            "have it, Shared. To write, it must be the only owner, so every other copy is thrown out first. But "
            "if the line was already Exclusive, it can just write, without asking anyone. Most data is used by "
            "one core only, so that saves a lot of talk. <bookmark mark='c'/> The green arrows are for what other "
            "cores do. If one of them reads my Modified line, I hand over the data, and we both end up Shared. If "
            "one of them writes, my copy is Invalid."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sd.nodes))
            vo.wait_until("a")
            self.play(FadeIn(names), FadeIn(mean))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(sd.edge[k]) for k in local], lag_ratio=0.5), FadeIn(leg[0]), run_time=4)
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(sd.edge[k]) for k in snoop], lag_ratio=0.5), FadeIn(leg[1]),
                      FadeIn(also), run_time=3)
        self.wait(0.3)
        self.clear_scene()
