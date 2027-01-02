from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs import LAYER_COLOR
from videos.cs.cs1.common import CODE, COST, CTRL, DATA, HEAD, LIMIT, PART, YES, live_int, load

ACT_LAYERS = [
    (r"I. \ The Machine", ("physics", "gates", "arith", "isa")),
    (r"II. \ Making It Fast", ("uarch",)),
    (r"III. \ Speaking to the Machine", ("code", "lang")),
    (r"IV. \ Algorithms", ("algo",)),
    (r"V. \ Limits and Secrets", ("limits",)),
    (r"VI. \ One Machine, Many Programs", ("os", "data")),
    (r"VII. \ Many Machines", ("net", "dist")),
    (r"VIII--IX. \ Building Software, \ Systems at Scale", ("cloud", "practice")),
    (r"X. \ Horizons and Trust", ("apps",)),
]


class Series(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.lesson()
        self.pebble()
        self.job()

    def way_in(self):
        with self.voiceover(
            "You tap a photo, and it opens. <bookmark mark='a'/> Under that tap there's an app. Under the app is "
            "a language, under the language a chip, and the chip is made of switches. <bookmark mark='b'/> Most "
            "people who work on one floor of that building have never seen the others. <bookmark mark='c'/> We're "
            "going to walk the whole staircase from the bottom, and build each floor as we go."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.phone(2.6), B.pic('photo', 2.2), buff=0.9), r"you tap a photo"),
                B.Panel(picture("phone > code_page > chip > lever"), r"an app, a language, a chip, switches"),
                B.Panel(B.row(D.person(2.0), B.arrow(), B.tower(1.8), buff=0.9), r"few have seen every floor"),
                B.Panel(picture("steps"), r"we start at the bottom"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"What we will build", r"From Turing's paper machine to a real one", part=PART, layers=tuple(k for k, _ in __import__("explainer.cs", fromlist=["LAYERS"]).LAYERS), said="Chapter fifteen. What we will build.")

    # ------------------------------------------------------------------
    def lesson(self):
        with self.voiceover(
            "Here is what this part found. <bookmark mark='a'/> Computing is following finite rules on symbols, and every "
            "reasonable way of saying that precisely gives the same answer. <bookmark mark='b'/> One machine, given a "
            "description, can do what any machine does. <bookmark mark='c'/> And some questions, including whether a "
            "program halts, no machine can answer."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), buff=0), r"what this part found", HEAD),
                B.Panel(B.row(pix.cells(("1", "0", "1"), color=DATA, lit=(1,), side=1.2, size=64), B.arrow(), pix.box(r"rule", DATA, 64), B.arrow(), pix.cells(("1", "1", "1"), color=DATA, lit=(1,), side=1.2, size=64), buff=0.5), r"computing: finite rules on symbols", DATA),
                B.Panel(B.row(pix.box(r"any machine", GREY_B, 60), B.arrow(), D.laptop(3.0), buff=0.8), r"one machine can be all of them", CODE),
                B.Panel(B.row(pix.box(r"does it halt?", LIMIT, 76), pix.cross(1.3), buff=0.9), r"and some questions no machine can answer", LIMIT),
            ])
        self.clear_scene()


    # ------------------------------------------------------------------
    def pebble(self):
        self.ask(r"Pebble, the computer we will build, runs Euclid \\ on 1071 and 462. It leaves...",
                 [r"7", r"21", r"42"], 1,
                 say="Here is Pebble running Euclid's rule on one thousand and seventy-one and four hundred and sixty-two. "
                     "What does it leave?",
                 reveal="Twenty-one, the same answer the rectangle gave us.")
        d = load("pebble")
        src = d["source"]
        code = code_block(src, font_size=24, color=GREY_A)
        code.to_edge(LEFT, buff=0.9).set_y(0.2)
        for row, ln in zip(code, src):  # dim the comments, colour the labels
            if "#" in ln:
                k = len(ln[:ln.index("#")].replace(" ", ""))
                row[k:].set_color(GREY_C)
            if ":" in ln.split("#")[0]:
                row[:ln.index(":") + 1].set_color(CTRL)
        pc = Triangle(color=HEAD, fill_opacity=1, stroke_width=0).rotate(-PI / 2).scale_to_fit_height(0.2)
        pc.next_to(code[0], LEFT, buff=0.2)
        regs = VGroup()
        vals = {}
        for name, col in (("a0", DATA), ("a1", DATA), ("t0", GREY_A)):
            n = live_int(0, 34, col)
            vals[name] = n
            row = VGroup(Text(name, font="DejaVu Sans Mono", font_size=26, color=GREY_B), n).arrange(RIGHT, buff=0.4)
            n.add_updater(lambda m, row=row: m.next_to(row[0], RIGHT, buff=0.4))
            regs.add(row)
        regs.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 5.3 + UP * 0.8)
        rbox = SurroundingRectangle(regs, buff=0.3, color=GREY_C, corner_radius=0.12)
        rl = label(r"registers", font_size=22, color=GREY_B).next_to(rbox, UP, buff=0.12)
        sc = VGroup(label(r"instructions run:", font_size=24, color=GREY_A), live_int(0, 30, COST)).arrange(RIGHT, buff=0.2)
        sc.next_to(rbox, DOWN, buff=0.4)
        sc[1].add_updater(lambda m: m.next_to(sc[0], RIGHT, buff=0.2))
        head = label(r"Pebble-32, \ the computer of Part 6, \ running Euclid", font_size=32).to_edge(UP, buff=0.35)
        tag = note(r"computed: \ this series' emulator; \ Part 6 builds the same machine from NAND gates",
                   font_size=22).to_edge(DOWN, buff=0.35)
        tr = d["trace"]
        with self.voiceover(
            "The machine we build has a name: Pebble, after the calculi of the opening. Here is a preview. "
            "<bookmark mark='a'/> This is Euclid's algorithm from chapter one, in Pebble's own machine language: load "
            "the two numbers, then subtract, compare and swap, in a loop. <bookmark mark='b'/> The program runs on "
            "this series' Pebble emulator. Watch the registers: a zero and a one hold the two numbers, and t zero is "
            f"scratch. <bookmark mark='c'/> After {d['steps']} instructions, a zero holds {d['result']}: the same twenty-one "
            "the rectangle gave us. In Part 6 we build this exact machine out of NAND gates, and it runs this exact "
            "program."
        ) as vo:
            self.play(FadeIn(head), FadeIn(code))
            vo.wait_until("a")
            self.play(FadeIn(pc), FadeIn(rbox), FadeIn(regs), FadeIn(rl), FadeIn(sc), FadeIn(tag))
            vo.wait_until("b")
            line_of = {}
            for i, s in enumerate(src):
                line_of[i + 2] = i  # the assembler counts the source's leading blank line as line 1
            for k, step in enumerate(tr):
                rt = 0.45 if k < 14 else 0.12
                tgt = code[line_of[step["line"]]]
                anims = [pc.animate(run_time=rt).next_to(tgt, LEFT, buff=0.2),
                         sc[1].tracker.animate(run_time=rt).set_value(k + 1)]
                for r in ("a0", "a1", "t0"):
                    anims.append(vals[r].tracker.animate(run_time=rt).set_value(step[r]))
                self.play(*anims)
            vo.wait_until("c")
            self.play(Indicate(regs[0], color=YES))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def job(self):
        head = label(r"The Job: \ count the words of thirty novels, \ and list the twenty most common", font_size=32)
        head.to_edge(UP, buff=0.35)
        rows = [{"part": p, "label": t} for p, t in (
            (6, r"Pebble at gate level"), (7, r"a pipeline"), (9, r"caches"), (10, r"four cores"),
            (13, r"an optimizing compiler"), (16, r"sort, then count"), (17, r"a hash table"),
            (20, r"a sketch, in kilobytes"), (24, r"engineered"), (35, r"one line of SQL"), (37, r"over our own TCP"),
            (39, r"on a cluster that loses a node"), (45, r"its bill in dollars"), (49, r"a million books a day"))]
        led = ledger_table(rows, shown=0, font_size=23, row_h=0.38, label_width=5.6).move_to(DOWN * 0.4)
        for r in led.rows:  # nothing is measured yet, but the plan should be readable
            r.name.set_color(GREY_A)
        q = label(r"which matters more: \ better hardware, \ or better ideas?", font_size=28, color=HEAD)
        q.to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "And one task will travel with us through every layer. We call it the Job: count the words in thirty "
            "novels, and list the twenty most common. <bookmark mark='a'/> Every time a part makes the Job faster "
            "or cheaper, this ledger gets a new row. First comes Pebble, gate by gate. Then pipelines, caches, "
            "more cores, a compiler, better algorithms, and in the end a cluster and a cloud bill. <bookmark "
            "mark='b'/> The ledger will settle a question with data: which matters more, better hardware or "
            "better ideas?"
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(led.axis), LaggedStart(*[FadeIn(r) for r in led.rows], lag_ratio=0.08), run_time=2.4)
            vo.wait_until("a")
            self.play(LaggedStart(*[Indicate(r.name, color=HEAD, scale_factor=1.06) for r in led.rows], lag_ratio=0.12),
                      run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(q))
        self.wait(0.3)
        self.clear_scene()
