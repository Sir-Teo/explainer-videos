from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs1.common import ADV, CODE, CTRL, DATA, HEAD, HIST, LIMIT, NO, PART, YES


class Reductions(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.idea()
        self.blank()
        self.rice()

    def way_in(self):
        with self.voiceover(
            "Suppose you know for certain that no key in the world opens every door. <bookmark mark='a'/> Then a "
            "salesman offers you a key that opens every green door. <bookmark mark='b'/> But you own a pot of "
            "green paint. <bookmark mark='c'/> With his key and your paint, you could open any door at all. So "
            "his key can't exist either. You proved that without ever looking at it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.crossed(B.pic('key', 1.4)), B.arrow(), *[VGroup(Rectangle(width=1.3, height=2.5, stroke_width=0, fill_color=c, fill_opacity=1), Dot([0.42, 0, 0], radius=0.1, color='#FFD166')) for c in ('#FF7A7A', '#5AC8FA', '#4CD98A')], buff=0.5), r"no key opens every door"),
                B.Panel(B.row(B.pic('key', 2.2), B.arrow(), VGroup(Rectangle(width=1.5, height=2.7, stroke_width=0, fill_color='#4CD98A', fill_opacity=1), Dot([0.5, 0, 0], radius=0.11, color='#FFD166')), buff=0.7), r"but one for every green door?"),
                B.Panel(B.row(D.paint_can(2.4, '#4CD98A'), B.arrow(), VGroup(Rectangle(width=1.5, height=2.7, stroke_width=0, fill_color='#4CD98A', fill_opacity=1), Dot([0.5, 0, 0], radius=0.11, color='#FFD166')), buff=0.8), r"you own green paint"),
                B.Panel(B.crossed(B.pic('key', 2.6)), r"so that key can't exist either"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Reductions", r"If one problem is impossible, which others are?", lit=(1936,), part=PART, said="Chapter twelve. Reductions.")

    # ------------------------------------------------------------------
    def idea(self):
        inst = node_box(r"an instance \\ $\langle M, w \rangle$ \ of HALT", CODE, font_size=26)
        f = node_box(r"transform \\ (a program)", CTRL, font_size=26)
        b = node_box(r"an instance \\ of problem $B$", DATA, font_size=26)
        dec = node_box(r"a decider \\ for $B$?", HEAD, font_size=26)
        ans = node_box(r"the answer \\ for HALT", YES, font_size=26)
        row = VGroup(inst, f, b, dec, ans).arrange(RIGHT, buff=0.55).move_to(UP * 0.6)
        if row.width > 13.4:
            row.width = 13.4
        arr = VGroup(*[Arrow(x.get_right(), y.get_left(), buff=0.08, color=GREY_B) for x, y in zip(row, row[1:])])
        whole = DashedVMobject(SurroundingRectangle(VGroup(f, b, dec), buff=0.25, color=ADV, corner_radius=0.15),
                               num_dashes=60)
        wl = label(r"together: \ a decider for HALT, \ which cannot exist", font_size=28, color=ADV).next_to(whole, DOWN,
                                                                                                          buff=0.3)
        concl = label(r"so $B$ has no decider either: \ HALT \textit{reduces} to $B$", font_size=32, color=LIMIT)
        concl.to_edge(DOWN, buff=0.5)
        head = label(r"Borrowing an impossibility", font_size=40).to_edge(UP, buff=0.4)
        with self.voiceover(
            
            "One impossible problem gives many. Say you want to show that some problem B has no decider. "
            "<bookmark mark='a'/> Find a program that turns any halting question into a question about B, with "
            "the same answer. That's your green paint. <bookmark mark='b'/> If B had a decider, you could chain "
            "the two: transform, then decide. That would decide halting, which is impossible. <bookmark "
            "mark='c'/> So B has no decider either. This is called a reduction, and it's the most used tool in "
            "the whole theory."
        ) as vo:
            self.play(FadeIn(head), FadeIn(inst))
            vo.wait_until("a")
            self.play(GrowArrow(arr[0]), FadeIn(f), GrowArrow(arr[1]), FadeIn(b))
            vo.wait_until("b")
            self.play(GrowArrow(arr[2]), FadeIn(dec), GrowArrow(arr[3]), FadeIn(ans))
            self.play(Create(whole), FadeIn(wl))
            vo.wait_until("c")
            self.play(FadeIn(concl))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def blank(self):
        self.ask(r"Is there a decider for: \\ does $M$ halt when started on a blank tape?",
                 [r"yes: just run it", r"no", r"yes, but only slowly"], 1,
                 say="An easier-looking question: does a machine halt when started on a blank tape? Is there a decider?",
                 reveal="No. Halting reduces to it, so it inherits the impossibility.")
        head = label(r"Does $M$ halt when started on a blank tape?", font_size=38).to_edge(UP, buff=0.4)
        mw = VGroup(node_box(r"write $w$ \\ on the tape", DATA, font_size=28), node_box(r"rewind", GREY_B, font_size=28),
                    node_box(r"run $M$", CODE, font_size=28)).arrange(RIGHT, buff=0.6)
        arr = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=GREY_B) for a, b in zip(mw, mw[1:])])
        frame_ = SurroundingRectangle(VGroup(mw, arr), buff=0.35, color=CTRL, corner_radius=0.2)
        name = label(r"the machine $M_w$", font_size=30, color=CTRL).next_to(frame_, UP, buff=0.15)
        g = VGroup(mw, arr, frame_, name).move_to(UP * 0.4)
        claim = cmath(r"M_w", r"\text{ halts on a blank tape}", r"\iff", r"M", r"\text{ halts on } w", font_size=38,
                      colors={r"M_w": CTRL, r"M": CODE}).next_to(g, DOWN, buff=0.6)
        sub = label(r"$M_w$ is built from $\langle M \rangle$ and $w$ by a simple program: \ $|w|$ new states in front of $M$",
                    font_size=26, color=GREY_A).next_to(claim, DOWN, buff=0.35)
        concl = label(r"so the blank-tape halting problem is undecidable too", font_size=32, color=LIMIT)
        concl.to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "A first example. Is there a decider for the simpler question: does M halt when started on a blank tape? "
            "<bookmark mark='a'/> Given any M and w, build a new machine, M sub w. It writes w on its tape, rewinds, and "
            "then behaves exactly like M. Building it is mechanical: a few new states in front of M's table. "
            "<bookmark mark='b'/> M sub w halts on a blank tape exactly when M halts on w. <bookmark mark='c'/> So a "
            "decider for blank tapes would decide halting. There is none. We will need this one in the next chapter."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(name), Create(frame_), LaggedStart(*[FadeIn(m) for m in mw], lag_ratio=0.3),
                      LaggedStart(*[GrowArrow(a) for a in arr], lag_ratio=0.3), run_time=2.0)
            vo.wait_until("b")
            self.play(Write(claim), FadeIn(sub))
            vo.wait_until("c")
            self.play(FadeIn(concl))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def rice(self):
        thm = theorem_card(r"Rice (1953)", r"Every non-trivial question about the \textit{function} a program computes, \ its "
                           r"behaviour rather than its text, \ is undecidable.", width=11.4, font_size=28)
        thm.to_edge(UP, buff=0.45)
        left = VGroup(label(r"about the text: \ decidable", font_size=30, color=YES),
                      label(r"does it contain a \texttt{while} loop? \\ is it under 100 lines?", font_size=26,
                            color=GREY_A)).arrange(DOWN, buff=0.25)
        right = VGroup(label(r"about the function: \ undecidable", font_size=30, color=LIMIT),
                       label(r"halts on every input? \\ outputs only zero?", font_size=26,
                             color=GREY_A)).arrange(DOWN, buff=0.25)
        left.move_to(LEFT * 3.4 + DOWN * 0.6)
        right.move_to(RIGHT * 3.4 + DOWN * 0.6)
        bar = Line(UP * 0.4, DOWN * 1.8, color=GREY_D)
        foot = note(r"non-trivial: \ true of some programs and false of others; \ proved in Part 25", font_size=22)
        foot.to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "In 1953 Henry Rice proved the general law. <bookmark mark='a'/> Any non-trivial property of the partial "
            "function a program computes is undecidable. Non-trivial means true of some computed functions and false "
            "of others. "
            "<bookmark mark='b'/> Questions about the text are fine: does it contain a while loop, is it under a hundred "
            "lines. <bookmark mark='c'/> Questions about the computed function are different: does it halt on every "
            "input, and does it return zero whenever it halts? We prove Rice's theorem in Part 25."
        ) as vo:
            self.play(FadeIn(thm, shift=DOWN * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(left))
            vo.wait_until("c")
            self.play(Create(bar), FadeIn(right), FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()
