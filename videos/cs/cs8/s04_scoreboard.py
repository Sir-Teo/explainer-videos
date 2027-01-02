from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, box, fmt,
                                  grid_table, load, mono)

STAGE_NAMES = [r"issue", r"read operands", r"execute done", r"write result"]


class Scoreboard(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.history()
        self.stages()
        self.table()
        self.limits()

    def way_in(self):
        with self.voiceover(
            "Ten builders are working on one house. The electrician can't start until the wall is up. <bookmark "
            "mark='a'/> The plasterer mustn't cover the wall until the electrician has finished. And two of them "
            "want the same ladder. <bookmark mark='b'/> So somebody stands in the yard with a clipboard. Who's "
            "busy? Who's waiting, and for whom? <bookmark mark='c'/> In 1964 a computer was given a clipboard of "
            "its own."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(picture('house'), B.people(10, '#5AC8FA', h=0.9, cols=5), buff=0.9), r"ten builders, one house"),
                B.Panel(B.row(pix.box(r'wall', '#8E9AAD', 60), B.arrow(), B.pic('plug', 1.9), B.arrow(), pix.box(r'plaster', '#FFD166', 60), buff=0.4), r"one job waits for another"),
                B.Panel(B.row(D.person(2.3), B.pic('clipboard', 2.5), buff=0.7), r"who's waiting for whom?"),
                B.Panel(B.row(D.server_rack(2.6), B.pic('clipboard', 2.4), B.say_(r'1964', '#FFD166', 120), buff=0.8), r"a computer with a clipboard"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"The scoreboard", "How does dynamic scheduling keep track?", lit=(1964,), extra=((1964, r"CDC 6600: \ Thornton and Cray"),), part=PART, said="Chapter three. The scoreboard.")

    # ------------------------------------------------------------------
    def history(self):
        head = label(r"Control Data 6600, \ 1964", font_size=40).to_edge(UP, buff=0.35)
        units = ["add", "multiply", "multiply", "divide", "long add", "shift", "boolean", "branch", "increment",
                 "increment"]
        boxes = VGroup(*[box(1.35, 0.6, rf"\text{{{u}}}", FUNC if i < 5 else DATA, 18) for i, u in enumerate(units)])
        boxes.arrange_in_grid(rows=2, cols=5, buff=(0.18, 0.25)).move_to(UP * 0.9)
        sb = box(5.0, 0.7, r"\text{the scoreboard}", HEAD, 26).next_to(boxes, DOWN, buff=0.5)
        lines = VGroup(*[Line(sb.get_top(), b.get_bottom(), color=GREY_D, stroke_width=1.5) for b in boxes])
        facts = VGroup(
            label("ten functional units; \\ 100 ns clock; \\ overlap subject to constraints", font_size=24,
                  color=GREY_A),
            label(r"designed by Seymour Cray, \ with James Thornton, \ in a lab in Chippewa Falls", font_size=24,
                  color=GREY_A),
            label("a landmark in dynamic instruction scheduling", font_size=24, color=HIST),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "The Control Data 6600 was delivered in 1964. It was designed by Seymour Cray, with James Thornton. "
            "<bookmark mark='a'/> It had ten separate units for doing the work, and they could all be busy at "
            "once. <bookmark mark='b'/> In the middle sat the scoreboard. It knew which units were busy, who was "
            "about to write which register, and whose numbers were ready. So instructions could run out of order "
            "without spoiling each other's results. <bookmark mark='c'/> Its clock ticked every hundred "
            "nanoseconds, which is slow today. But the question it answered is still the same one: how do many "
            "units work together, and still get the program right?"
        ) as vo:
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.08))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(sb), Create(lines))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(f) for f in facts], lag_ratio=0.4))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def stages(self):
        head = label(r"Four steps, \ and a hazard checked at each", font_size=36).to_edge(UP, buff=0.35)
        steps = VGroup(*[box(2.6, 0.9, rf"\text{{{t}}}", c, 24) for t, c in zip(
            ("issue", "read operands", "execute", "write result"), (CTRL, DATA, FUNC, YES))]).arrange(RIGHT, buff=0.45)
        steps.move_to(UP * 1.2)
        arrows = VGroup(*[Arrow(steps[k].get_right(), steps[k + 1].get_left(), buff=0.05, color=GREY_C,
                                stroke_width=3) for k in range(3)])
        checks = VGroup(
            label(r"in order: \ a free unit, \ and no one else \\ about to write my destination \ (WAW)",
                  font_size=20, color=CTRL),
            label(r"wait until every source \\ has been written \ (RAW)", font_size=20, color=DATA),
            label(r"the unit works \\ for its latency", font_size=20, color=FUNC),
            label(r"wait until no earlier instruction \\ still has to read the old value \ (WAR)", font_size=20,
                  color=YES),
        )
        for c, s in zip(checks, steps):
            c.next_to(s, DOWN, buff=0.35)
        note_ = label(r"operands are read from the registers: \ a result reaches its user by being written",
                      font_size=24, color=HEAD).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "Each instruction passes through four steps, and the scoreboard checks one kind of hazard at each. "
            "<bookmark mark='a'/> Issue happens in program order. An instruction issues when its kind of unit is "
            "free, and when no instruction already in flight is going to write the same register; that is the write "
            "after write hazard, and the 6600 simply refuses to have two writers of one name. <bookmark mark='b'/> "
            "Next, read operands. The instruction waits at its unit until every register it reads has been written "
            "by whoever was producing it: the true dependence. <bookmark mark='c'/> Then it executes, taking as many "
            "cycles as its unit needs. <bookmark mark='d'/> Last, write result. Before overwriting its destination, it "
            "waits until every earlier instruction that still needs the old value has read it: the write after read "
            "hazard. <bookmark mark='e'/> Notice that values travel only through the registers. Every hazard is a "
            "wait; nothing is renamed."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.2), Create(arrows))
            for mk, c in zip("abcd", checks):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
            vo.wait_until("e")
            self.play(FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def table(self):
        self.ask(r"Hennessy and Patterson's example, on the CDC 6600's scoreboard. \\ Why can't the second load even issue?",
                 [r"it needs the first load's value", r"the only load unit is busy", r"a branch is pending"], 1,
                 say="In this classic example the second load can't even issue. Why?",
                 reveal="A structural hazard: there is only one load unit, and the first load is still using it.")
        d = load("scoreboard")
        lat = d["latency"]
        head = label(r"The textbook example, \ cycle by cycle", font_size=34).to_edge(UP, buff=0.3)
        sub = note(rf"latencies: \ load {lat['lw']}, \ add {lat['add']}, \ multiply {lat['mul']}, \ divide "
                   rf"{lat['div']} \quad (Hennessy and Patterson's)", font_size=20).next_to(head, DOWN, buff=0.12)
        sb = d["scoreboard"]
        rows = [[p, "", "", "", ""] for p in d["program"]]
        t = grid_table([r"instruction", *STAGE_NAMES], rows, [3.4, 1.4, 2.2, 2.2, 2.2], row_h=0.55, font_size=22)
        t.move_to(DOWN * 0.15)
        keys = ("issue", "read", "exec", "write")
        events = []
        for i, s in enumerate(sb):
            for k, key in enumerate(keys):
                events.append((s[key], i, k))
        events.sort()
        nums = {}
        for c, i, k in events:
            cell = t.cells[i + 1][k + 1]
            m = label(str(c), font_size=24, color=WHITE).move_to(cell)
            nums[(i, k)] = m
        clock = label(r"cycle 0", font_size=26, color=HEAD).to_corner(UR, buff=0.4).shift(DOWN * 0.6)
        notes = VGroup(
            label(r"the second load waits for the one integer unit", font_size=22, color=INF),
            label(r"the divide waits at its unit until the multiply writes \ (RAW)", font_size=22, color=DATA),
            label(r"the add is done at 16, \ but may not write \texttt{a1} until the divide has read it \ (WAR)",
                  font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(DOWN, buff=0.25)

        def cyc(n):
            return label(rf"cycle {n}", font_size=26, color=HEAD).move_to(clock)

        with self.voiceover(
            "Here is the standard example from Hennessy and Patterson's textbook, written in Pebble's registers, "
            "with their latencies: a load takes one cycle, an add two, a multiply ten, a divide forty. <bookmark "
            "mark='a'/> Watch the scoreboard fill in the cycle at which each instruction completes each step. The "
            "first load issues in cycle one, reads in two, executes in three, writes in four. <bookmark mark='b'/> "
            "The second load cannot even issue until cycle five: there is only one integer unit, and the first load "
            "holds it until its result is written. <bookmark mark='c'/> The multiply and the subtract both wait for "
            "the second load, then read their operands together in cycle nine. The divide needs the multiply's "
            "result, so it waits at its unit until cycle twenty-one. <bookmark mark='d'/> And the last add. It issues "
            "in thirteen, when the adder is free, and its result is ready by sixteen. But it writes a1, and the "
            "divide, an earlier instruction, has not yet read the old a1. So the add sits on its finished result "
            "until cycle twenty-two. <bookmark mark='e'/> The whole thing takes sixty-two cycles."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sub), FadeIn(t), FadeIn(clock))
            done = set()
            vo.wait_until("a")
            for c, i, k in events:
                if c > 4 and "b" not in done:
                    vo.wait_until("b")
                    done.add("b")
                    self.play(FadeIn(notes[0]))
                if c > 9 and "c" not in done:
                    vo.wait_until("c")
                    done.add("c")
                    self.play(FadeIn(notes[1]))
                if c > 12 and "d" not in done:
                    vo.wait_until("d")
                    done.add("d")
                if c == 22:
                    self.play(FadeIn(notes[2]))
                self.play(FadeIn(nums[(i, k)], scale=1.3), Transform(clock, cyc(c)), run_time=0.3)
            vo.wait_until("e")
            self.play(Indicate(nums[(5, 3)], color=NO), Indicate(nums[(4, 1)], color=NO))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def limits(self):
        with self.voiceover(
            
            "The scoreboard has one answer to every problem: wait. <bookmark mark='a'/> If two instructions write "
            "the same register, the second one waits. <bookmark mark='b'/> Numbers only travel through the "
            "registers, so you wait for them to be written there. <bookmark mark='c'/> And if the next "
            "instruction can't get the unit it needs, everybody behind it is stuck too. <bookmark mark='d'/> The "
            "next machine does better. It names the value, not the register, and sends it straight to whoever is "
            "waiting. It still takes instructions in order, though, and it still stops when it runs out of places "
            "to wait."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.over(*[pix.box(t, INF, 44, w=3) for t in (r"in order", r"checked", r"or waiting")], buff=0.2), B.pic("hourglass", 2.2), buff=1.0), r"a scoreboard handles hazards by waiting", HEAD),
                B.Panel(B.row(pix.over(pix.mono("r1 = a * b", GREY_B, 52), pix.mono("r1 = c + d", NO, 52), buff=0.4), B.pic("hourglass", 2.0), buff=0.9), r"the same register twice: the second must wait", NO),
                B.Panel(B.row(D.gear(0.9, color=CTRL), B.arrow(), pix.box(r"register", CTRL, 56), B.arrow(), D.gear(0.9, color=CTRL), buff=0.5), r"values travel through the registers", CTRL),
                B.Panel(B.row(*[pix.box(str(k), NO if k == 1 else GREY_C, 60, w=1.4, h=1.4) for k in (4, 3, 2, 1)], pix.cross(1.0), buff=0.3), r"one stuck instruction holds up the queue", INF),
                B.Panel(B.row(pix.box(r"tag", HEAD, 64), B.arrow(), *[pix.box(r"waiting", DATA, 46) for _ in range(3)], buff=0.4), r"next: name the value, not the register", HEAD),
            ])
        self.clear_scene()
