from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs55.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load, mono


class Safety(WatchScene):
    def construct(self):
        self.card()
        self.statistic()
        self.affine()
        self.borrow()
        self.proof()

    def card(self):
        self.chapter(3, r"Memory safety", r"Can the language rule the bug out?", lit=(2015, 2018), extra=((2015, r"Rust 1.0"), (2018, r"RustBelt")), part=PART, said="Chapter three. Memory safety.")

    def statistic(self):
        self.ask(r"In large C and C++ code bases, the share of \\ serious security bugs that are memory-safety bugs:",
                 [r"about $10\%$", r"about $70\%$"], 1,
                 say="In big C and C plus plus code bases, what share of serious security bugs are memory-safety bugs?",
                 reveal="About seventy percent, in both Microsoft's and Chrome's counts.")
        head = label(r"Why this is worth the trouble", font_size=36).to_edge(UP, buff=0.3)
        bar = Rectangle(width=8.0, height=1.0, stroke_color=GREY_B, stroke_width=1.5, fill_color=BG, fill_opacity=1)
        bar.move_to([0, 1.1, 0])
        unsafe = Rectangle(width=8.0 * 0.70, height=1.0, stroke_width=0, fill_color=NO,
                           fill_opacity=0.8).align_to(bar, LEFT).set_y(1.1)
        safe = Rectangle(width=8.0 * 0.30, height=1.0, stroke_width=0, fill_color=YES,
                         fill_opacity=0.6).next_to(unsafe, RIGHT, buff=0).set_y(1.1)
        lu = label(r"memory-safety bugs \ ($\approx 70\%$)", font_size=20, color=WHITE).move_to(unsafe)
        ls = label(r"the rest", font_size=18, color=WHITE).move_to(safe)
        kinds = VGroup(
            label(r"buffer overflow \ \textbullet\ \ use-after-free", font_size=20, color=NO),
            label(r"double free \ \textbullet\ \ out-of-bounds read \ \textbullet\ \ uninitialised memory",
                  font_size=20, color=NO),
        ).arrange(DOWN, buff=0.2).next_to(bar, DOWN, buff=0.7)
        src = label(r"Microsoft \ (2019) \ and the Chromium project each reported \ $\approx 70\%$ \ of their serious "
                    r"security bugs were memory-safety bugs", font_size=18, color=GREY_A).next_to(kinds, DOWN,
                                                                                                  buff=0.5)
        with self.voiceover(
            "Canaries, W, xor, X and control-flow integrity all fight the overflow after it is written. The question "
            "of this chapter is whether we can stop writing it at all, and the reason the question matters is a "
            "single number. <bookmark mark='a'/> Around 2019 both Microsoft and the Chromium project reported the "
            "same thing: roughly seventy per cent of their serious security bugs were memory-safety bugs. "
            "<bookmark mark='b'/> Buffer overflows, use-after-free, double frees, reads past the end of an array, "
            "uninitialised memory. Not clever cryptographic breaks, but the same handful of mistakes, made over and "
            "over, in languages that let you make them. <bookmark mark='c'/> If a language could forbid that whole "
            "category, it would remove most of the vulnerabilities people actually ship."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(bar), FadeIn(unsafe), FadeIn(safe), FadeIn(lu), FadeIn(ls))
            vo.wait_until("b")
            self.play(FadeIn(kinds))
            vo.wait_until("c")
            self.play(FadeIn(src))
        self.wait(0.4)
        self.clear_scene()

    def affine(self):
        head = label(r"Ownership is an affine type \ (Part 14)", font_size=36).to_edge(UP, buff=0.3)
        r1 = MathTex(r"\dfrac{\Gamma, x\!:\!A,\ x\!:\!A \ \vdash\ e}{\Gamma, x\!:\!A \ \vdash\ e}",
                     font_size=40).move_to([-3.4, 0.9, 0])
        t1 = label(r"ordinary types: \ \textbf{contraction} \ --- \ use $x$ as often as you like", font_size=19,
                   color=GREY_A).next_to(r1, DOWN, buff=0.4)
        r2 = MathTex(r"\Gamma, x\!:\!A \ \vdash\ e \quad\Longrightarrow\quad x \text{ used at most once}",
                     font_size=36).move_to([-3.4, 0.9, 0])
        t2 = label(r"affine types: \ drop contraction \ --- \ each value has \textbf{one owner}", font_size=19,
                   color=HEAD).next_to(r2, DOWN, buff=0.4)
        # the value's life as a small state machine
        states = {}
        pos = {"owned": [3.6, 1.9], "shared": [1.9, 0.3], "mut": [5.3, 0.3], "moved": [3.6, -1.6]}
        cols = {"owned": YES, "shared": DATA, "mut": LAM, "moved": NO}
        txt = {"owned": r"owned", "shared": r"shared\\borrow (\&)", "mut": r"unique\\borrow (\&mut)",
               "moved": r"moved\\(gone)"}
        for k, p in pos.items():
            c = Circle(radius=0.55, color=cols[k], fill_color=BG, fill_opacity=1, stroke_width=2).move_to([*p, 0])
            lab = label(txt[k], font_size=15, color=cols[k]).move_to(c)
            states[k] = VGroup(c, lab)
        edges = VGroup(
            Arrow(states["owned"][0].get_left(), states["shared"][0].get_top(), buff=0.1, stroke_width=2,
                  color=GREY_B, max_tip_length_to_length_ratio=0.1),
            Arrow(states["owned"][0].get_right(), states["mut"][0].get_top(), buff=0.1, stroke_width=2,
                  color=GREY_B, max_tip_length_to_length_ratio=0.1),
            Arrow(states["shared"][0].get_top(), states["owned"][0].get_left(), buff=0.1, stroke_width=2,
                  color=GREY_D, max_tip_length_to_length_ratio=0.1),
            Arrow(states["mut"][0].get_top(), states["owned"][0].get_right(), buff=0.1, stroke_width=2,
                  color=GREY_D, max_tip_length_to_length_ratio=0.1),
            Arrow(states["owned"][0].get_bottom(), states["moved"][0].get_top(), buff=0.1, stroke_width=2.5,
                  color=NO, max_tip_length_to_length_ratio=0.1),
        )
        sm = VGroup(*states.values(), edges)
        smnote = label(r"borrows return; \ a move is final", font_size=16, color=GREY_A).next_to(
            states["moved"], DOWN, buff=0.2)
        with self.voiceover(
            "Rust's answer reaches back to Part 14 and the typed lambda calculus. <bookmark mark='a'/> In an "
            "ordinary type system there is a rule called contraction: if a variable is in scope you may use it as "
            "many times as you wish. <bookmark mark='b'/> Drop that rule and you get an affine type, where a value "
            "may be used at most once. Rust builds its whole discipline on this: every value has exactly one owner, "
            "and assigning it to someone else moves it, so the old name is no longer usable. "
            "<bookmark mark='c'/> You can lend a value out instead of moving it. A shared borrow gives many readers "
            "and no writer; a unique mutable borrow gives one writer and no one else. Every borrow ends, returning "
            "the value to its owner; but a move is final, and using what you moved is a compile error, not a "
            "crash."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Write(r1), FadeIn(t1))
            vo.wait_until("b")
            self.play(TransformMatchingTex(r1, r2), FadeOut(t1), FadeIn(t2))
            vo.wait_until("c")
            self.play(FadeIn(sm), FadeIn(smnote))
        self.wait(0.4)
        self.clear_scene()

    def borrow(self):
        rows = load("borrow")["rows"]
        head = label(r"A tiny borrow checker, \ run on ten programs", font_size=36).to_edge(UP, buff=0.3)
        table, colors = [], []
        for r in rows:
            verdict = (r"accepted", YES) if r["accepted"] else (r"rejected", NO)
            reason = r["reason"].replace("&", r"\&") if r["reason"] else r"well-formed"
            table.append([r["name"], verdict[0], reason])
            colors.append([WHITE, verdict[1], GREY_A])
        g = grid_table([r"program", r"verdict", r"why"], table, widths=[4.6, 2.0, 6.0], row_h=0.44, font_size=16,
                       mono_cols=())
        for r, cr in zip(g.cells[1:], colors):
            for c, col in zip(r, cr):
                c.set_color(col)
        g.next_to(head, DOWN, buff=0.4).set_x(-0.6)
        chk = label(r"all ten verdicts match what Rust would say", font_size=19, color=HEAD).next_to(
            g, DOWN, buff=0.4)
        with self.voiceover(
            "To see what the rule buys, we built a toy borrow checker and ran it on ten small programs. "
            "<bookmark mark='a'/> It enforces four things, each the cause of a real class of bug. No use after a "
            "move, which would be a dangling reference. No two mutable borrows at once, which would be a data race. "
            "No shared and mutable borrow together, so no one reads a value while another is changing it. And no "
            "reference outliving the value it points at, which is use-after-free by another name. "
            "<bookmark mark='b'/> Each rejected program is rejected with a reason, at compile time, and each sound "
            "one is accepted; moving a value and then using the destination is fine, lending it within its lifetime "
            "is fine. <bookmark mark='c'/> This is the borrow checker in miniature: it turns the whole seventy per "
            "cent into errors the compiler catches before the program ever runs."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(VGroup(*g.cells[0])), FadeIn(g.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*g.cells[i])) for i in range(1, len(rows) + 1)],
                                  lag_ratio=0.15), run_time=3.5)
            vo.wait_until("b")
            self.play(*[Indicate(g.cells[i][1], color=g.cells[i][1].get_color(), scale_factor=1.2)
                        for i in range(1, len(rows) + 1)])
            vo.wait_until("c")
            self.play(FadeIn(chk))
        self.wait(0.4)
        self.clear_scene()

    def proof(self):
        with self.voiceover(
            "What exactly has been proved? <bookmark mark='a'/> A program the borrow checker accepts has, by "
            "construction, no use-after-free, no double free, no data race and no dangling pointer. The absence is "
            "guaranteed, not merely tested. <bookmark mark='b'/> But some things genuinely need raw pointers, so "
            "Rust keeps an escape hatch, marked unsafe, and you use it to build the safe data structures everyone "
            "else relies on. The danger is not removed; it is penned into small blocks a human can audit. "
            "<bookmark mark='c'/> And here the series closes a loop. In 2018 the RustBelt project gave a "
            "machine-checked proof that the type system stays sound even accounting for that unsafe code inside the "
            "standard library, exactly the Part 54 idea of shrinking the trusted base and then verifying it. "
            "<bookmark mark='d'/> It is not a cure-all. Logic errors remain, the unsafe core must still be right, and "
            "the world's existing C and C plus plus will not rewrite itself, which is a problem we leave for the "
            "frontier."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("seal", 2.4), pix.math("?", HEAD, 190), buff=0.8), r"what exactly has been proved?", HEAD),
                B.Panel(B.row(pix.over(*[pix.box(t, GREY_B, 50) for t in (r"use after free", r"double free", r"data race", r"dangling pointer")], buff=0.18), pix.cross(1.4), buff=0.9), r"none of these, by construction", YES),
                B.Panel(VGroup(b := pix.box("", YES, 40, w=8.0, h=3.2), pix.mono("unsafe", NO, 60).move_to(b).shift(RIGHT * 2.0 + DOWN * 0.6), Rectangle(width=3.8, height=1.3, stroke_width=6, color=NO).move_to(b).shift(RIGHT * 2.0 + DOWN * 0.6), label(r"checked", font_size=60, color=YES).move_to(b).shift(LEFT * 2.2 + UP * 0.6)), r"the danger, penned into small blocks", NO),
                B.Panel(B.row(B.pic("shield_check", 2.6), B.named(label(r"RustBelt", font_size=90, color=HEAD), r"2018", GREY_A, 56), buff=1.0), r"and those blocks proved too", HEAD),
                B.Panel(B.row(B.named(pix.box(r"logic errors", GREY_B, 56), r"remain", NO, 50), B.named(B.row(*[B.pic("code_page", 1.5) for _ in range(3)], buff=0.2), r"old C and C++", NO, 50), buff=1.3), r"not a cure for everything", WHITE),
            ])
        self.clear_scene()


_ = (BG, DATA, HEAD, KERN, LAM, NO, YES, PART, mono)
