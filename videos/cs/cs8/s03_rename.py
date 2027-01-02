from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, box, fmt, load, mono)

DEP_COLOR = {"RAW": YES, "WAR": CTRL, "WAW": NO}


class Rename(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.kinds()
        self.renaming()

    def way_in(self):
        with self.voiceover(
            "There's one whiteboard in the office. You're copying down the phone number on it. <bookmark "
            "mark='a'/> Somebody is standing behind you with a cloth and a number of their own. They have to wait "
            "for you. <bookmark mark='b'/> But you don't need anything from each other. You're only sharing the "
            "board. <bookmark mark='c'/> So buy a second board. How many of the waits inside a processor are just "
            "like that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.box(r'555 0134', '#5AC8FA', 64, w=4.2, h=2.2), D.person(2.3), buff=0.7), r"one whiteboard"),
                B.Panel(B.row(pix.box(r'555 0134', '#5AC8FA', 64, w=4.2, h=2.2), D.person(2.0), D.person(2.0, '#FF7A7A'), B.pic('hourglass', 1.8), buff=0.5), r"someone wants to wipe it"),
                B.Panel(B.row(D.person(2.3), pix.cross(1.0), D.person(2.3, '#FF7A7A'), buff=0.8), r"they don't need each other"),
                B.Panel(B.row(pix.box(r'555 0134', '#5AC8FA', 60, w=3.9, h=2.0), pix.box(r'555 0199', '#FF7A7A', 60, w=3.9, h=2.0), buff=0.7), r"so get a second board"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"False dependences, \ and renaming", r"Which orderings are real?", lit=(1967, 1975), extra=((1967, r"Tomasulo renames registers"), (1975, r"Keller's look-ahead processors")), part=PART, said="Chapter two. False dependences, and renaming.")

    # ------------------------------------------------------------------
    def listing(self, lines, y=1.0):
        code = VGroup(*[mono(s, 24) for s in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        code.move_to([-2.2, y, 0])
        nums = VGroup(*[label(str(i + 1), font_size=20, color=GREY_C).next_to(c, LEFT, buff=0.35)
                        for i, c in enumerate(code)])
        return code, nums

    def arc(self, code, i, j, kind, side):
        a = code[i].get_right() if side > 0 else code[i].get_left()
        b = code[j].get_right() if side > 0 else code[j].get_left()
        x = max(c.get_right()[0] for c in code) + 0.25 if side > 0 else min(c.get_left()[0] for c in code) - 0.75
        p0, p1 = np.array([x, a[1], 0]), np.array([x, b[1], 0])
        ang = -PI * 0.55 * side * (1 + 0.25 * (j - i - 1))
        return CurvedArrow(p0, p1, angle=ang, color=DEP_COLOR[kind], stroke_width=3, tip_length=0.15)

    def kinds(self):
        d = load("rename")
        head = label(r"Three kinds of dependence", font_size=36).to_edge(UP, buff=0.3)
        code, nums = self.listing(d["example"])
        arcs = {}
        side = {"RAW": 1, "WAR": -1, "WAW": -1}
        for i, j, k, r in d["deps"]:
            arcs.setdefault(k, VGroup()).add(self.arc(code, i, j, k, side[k]))
        keys = VGroup(
            label(r"read after write: \ a value flows \ \textit{(true)}", font_size=24, color=YES),
            label(r"write after read: \ a name is reused \ \textit{(anti)}", font_size=24, color=CTRL),
            label(r"write after write: \ a name is reused \ \textit{(output)}", font_size=24, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_corner(DR, buff=0.4)
        punch = label(r"only the green arrows carry data", font_size=28, color=HEAD).to_edge(DOWN, buff=0.35)
        punch.align_to(keys, RIGHT).shift(UP * 1.9)
        with self.voiceover(
            
            "Look at these five instructions. Who really has to wait for whom? <bookmark mark='a'/> The first "
            "load fetches a number, and the add uses it. That's real. The add can't start without it. <bookmark "
            "mark='b'/> The second load wants to put a new number in a0. It mustn't wipe out the old one before "
            "the add has read it. <bookmark mark='c'/> And both loads write to the same place, so the last one "
            "has to win. <bookmark mark='d'/> But in those two cases nothing is handed over. They only share a "
            "name. Give each new number a place of its own, and both problems are gone. Only the real one is "
            "left."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(VGroup(n, c)) for n, c in zip(nums, code)], lag_ratio=0.15))
            vo.wait_until("a")
            self.play(Create(arcs["RAW"]), FadeIn(keys[0]))
            vo.wait_until("b")
            self.play(Create(arcs["WAR"]), FadeIn(keys[1]))
            vo.wait_until("c")
            self.play(Create(arcs["WAW"]), FadeIn(keys[2]))
            vo.wait_until("d")
            self.play(FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def renaming(self):
        self.ask(r"Two instructions write the same register, \\ but share no data. \\ Must the second one wait?",
                 [r"yes, always", r"no, once the register is renamed"], 1,
                 say="Two instructions write the same register, but no value passes between them. Must the second one wait?",
                 reveal="No. Give each write its own physical register, and the false dependence disappears.")
        d = load("rename")
        head = label(r"Renaming: \ a new register for every new value", font_size=34).to_edge(UP, buff=0.3)
        code, nums = self.listing(d["example"], y=0.9)
        code.shift(LEFT * 1.6)
        nums.shift(LEFT * 1.6)
        renamed = VGroup()
        for i, r in enumerate(d["renamed"]):
            srcs = ", ".join(r["srcs"]) if r["op"] != "lw" else f"0({r['srcs'][0]})"
            txt = f"{r['op']:<4} {r['dst']}, {srcs}"
            renamed.add(mono(txt, 24, color=HEAD).move_to([2.2, code[i].get_y(), 0], aligned_edge=LEFT))
        renamed.align_to(np.array([1.0, 0, 0]), LEFT)
        arrows = VGroup(*[Arrow(code[i].get_right() + RIGHT * 0.1, renamed[i].get_left() + LEFT * 0.1, buff=0.05,
                                stroke_width=2, color=GREY_C, max_tip_length_to_length_ratio=0.15)
                          for i in range(len(code))])
        # the register alias table
        names = ["a0", "a1", "a2"]
        rat_title = label(r"register alias table", font_size=22, color=GREY_B)
        cells = VGroup()
        for nm in names:
            cells.add(VGroup(Text(nm, font="DejaVu Sans Mono", font_size=20, color=CODE),
                             Rectangle(width=1.0, height=0.42, stroke_color=GREY_C, stroke_width=1.5)).arrange(
                RIGHT, buff=0.2))
        cells.arrange(DOWN, buff=0.08)
        rat = VGroup(rat_title, cells).arrange(DOWN, buff=0.15).to_corner(DR, buff=0.35)
        vals = {nm: VectorizedPoint(cells[k][1].get_center()) for k, nm in enumerate(names)}
        self.add(*vals.values())
        after = label("distinct live versions; \\ physical names are safely recycled later", font_size=26,
                      color=YES).to_edge(DOWN, buff=0.35)
        chains = VGroup(SurroundingRectangle(VGroup(renamed[0], renamed[1]), color=FUNC, buff=0.08),
                        SurroundingRectangle(VGroup(renamed[2], renamed[3]), color=INF, buff=0.08))
        with self.voiceover(
            
            "So give every new number a fresh register. <bookmark mark='a'/> A small table remembers who is who. "
            "It says where the newest a0 lives right now. <bookmark mark='b'/> Take the instructions in order. "
            "Look up what each one reads, hand it a fresh register to write to, and update the table. The first "
            "load writes p twenty. The add reads p twenty, and writes p twenty-one. <bookmark mark='c'/> The "
            "second load gets p twenty-two. It can't disturb the first one any more. <bookmark mark='d'/> Now the "
            "two chains can run side by side. And when nobody needs an old register any longer, it's used again."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(nums, code)))
            vo.wait_until("a")
            self.play(FadeIn(rat))
            for i, r in enumerate(d["renamed"]):
                if i == 0:
                    vo.wait_until("b")
                if i == 2:
                    vo.wait_until("c")
                d_arch = d["example"][i].split()[1].rstrip(",")
                k = names.index(d_arch)
                new = Text(r["dst"], font="DejaVu Sans Mono", font_size=20, color=HEAD).move_to(cells[k][1])
                self.play(GrowArrow(arrows[i]), FadeIn(renamed[i]), Transform(vals[d_arch], new), run_time=0.9)
            vo.wait_until("d")
            self.play(Create(chains), FadeIn(after))
        self.wait(0.3)
        self.clear_scene()
