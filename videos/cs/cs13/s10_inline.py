from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import (CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, load, mono, region)


class Inline(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.inline()
        self.alias()

    def way_in(self):
        with self.voiceover(
            "Every time a customer asks the price of a stamp, the clerk rings head office. <bookmark mark='a'/> "
            "The answer takes one second. The phone call takes a minute. <bookmark mark='b'/> So somebody writes "
            "the price on a card and sticks it to the desk. <bookmark mark='c'/> It costs a bit of room. But what "
            "else might you notice, once the answer is right in front of you?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("desk_phone > office_tower"), r"ring head office, every time"),
                B.Panel(B.row(B.say_(r'1 second', '#4CD98A', 90), B.say_(r'$<$', '#FFFFFF', 110), B.say_(r'1 minute', '#FF7A7A', 110), buff=0.6), r"short answer, long call"),
                B.Panel(picture("price_tag + clipboard"), r"stick it on the desk"),
                B.Panel(picture("eye > bulb"), r"and then you notice more"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Inlining and aliasing", r"What can one function know about another?", lit=(1953,), extra=((1953, r"Rice's theorem"),), part=PART, said="Chapter nine. Inlining and aliasing.")

    def inline(self):
        self.ask(r"Inline a small function. \\ Besides the call itself, what do you gain?", [r"nothing",
                 r"the optimizer can see both sides at once"], 1,
                 say="Inline a small function into its caller. Apart from saving the call, what do you gain?",
                 reveal="The optimizer sees caller and callee together, and can simplify across the old boundary.")
        p = load("passes")
        head = label(r"Inlining: \ copy the callee into the caller", font_size=34).to_edge(UP, buff=0.3)
        caller = code(["while p != null {", "    if p.length == n &&", "       same(p.letters, w, n) {",
                       "        return p;", "    }", "    p = p.next;", "}"], size=16)
        callee = code(["fn same(a: *char, b: *char, n: int) -> int {", "    var i: int = 0;", "    while i < n {",
                       "        if a[i] != b[i] { return 0; }", "        i = i + 1;", "    }", "    return 1;", "}"],
                      size=16, color=FUNC)
        VGroup(caller, callee).arrange(RIGHT, buff=1.0, aligned_edge=UP).next_to(head, DOWN, buff=0.5)
        call = SurroundingRectangle(caller[2], color=FUNC, buff=0.05)
        arr = CurvedArrow(callee.get_left() + DOWN * 0.3, caller[2].get_right() + RIGHT * 0.1, angle=-0.6,
                          color=FUNC, stroke_width=2, tip_length=0.14)
        gains = VGroup(
            label(r"no call: \ no argument moves, \ no saved registers, \ no jump and return", font_size=20,
                  color=GREY_A),
            label(r"and the body now sees the caller's context: \ its constants, \ its loop", font_size=20,
                  color=GREY_A),
            label(r"the price: \ code size. \ Ours copies only small, non-recursive functions \ (under 40 IR "
                  r"instructions)", font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(VGroup(caller, callee), DOWN, buff=0.5)
        r = p["rows"]
        meas = label(rf"list Job: \ {r[7]['list']:,} $\to$ {r[8]['list']:,} \ "
                     rf"({100 * (r[8]['list'] - r[7]['list']) / r[7]['list']:+.1f}\%); \ array Job: \ no small "
                     r"function to inline, \ no change", font_size=20, color=YES).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "So far, every trick has worked inside one function. A call is a wall. You can't see what's behind "
            "it. <bookmark mark='a'/> In the list version of the Job, a function called lookup calls a small one, "
            "same, for every entry of the right length, to compare the letters. <bookmark mark='b'/> Inlining "
            "copies the body of same into lookup, where the call used to be. <bookmark mark='c'/> That saves the "
            "call itself: moving the arguments, saving registers, jumping there and back. Better still, the body "
            "now sits inside the loop, where all our other tricks can reach it. <bookmark mark='d'/> The price is "
            "longer code. So our compiler does this only for small functions that don't call themselves. Clang "
            "weighs the cost of each call against a limit. <bookmark mark='e'/> On the list version this saves "
            "four per cent. The array version has no small function in its busy loop, so nothing changes."
        ) as vo:
            self.play(FadeIn(head), FadeIn(caller))
            vo.wait_until("a")
            self.play(Create(call))
            vo.wait_until("b")
            self.play(FadeIn(callee), Create(arr))
            vo.wait_until("c")
            self.play(FadeIn(gains[:2]))
            vo.wait_until("d")
            self.play(FadeIn(gains[2]))
            vo.wait_until("e")
            self.play(FadeIn(meas))
        self.wait(0.3)
        self.clear_scene()


    def alias(self):
        head = label(r"Aliasing: \ can two names mean the same memory?", font_size=34).to_edge(UP, buff=0.3)
        ex = code(["*p = 1;", "*q = 2;", "x = *p;     // 1?"], size=22).next_to(head, DOWN, buff=0.5).to_edge(LEFT,
                                                                                                         buff=1.0)
        ans = VGroup(label(r"only if $p$ and $q$ cannot point to the same place", font_size=21, color=GREY_A),
                     label(r"if they may: \ reload, \ every time", font_size=21, color=NO)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12).next_to(ex, RIGHT, buff=0.8)
        kinds = VGroup(
            label("\\textbf{overlap}: different widths may alias; C character accesses can inspect object bytes",
                  font_size=20, color=GREY_A),
            label(r"\textbf{by address taken}: \ a local whose address is never taken has no alias at all",
                  font_size=20, color=GREY_A),
            label(r"\textbf{points-to analysis}: \ the set of objects each pointer may hold \ (Andersen 1994, "
                  r"\ Steensgaard 1996)", font_size=20, color=GREY_A),
            label("\\textbf{contracts}: C \\texttt{restrict}; Rust reference rules and unsafe obligations", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(ex, DOWN, buff=0.6).to_edge(LEFT, buff=1.0)
        with self.voiceover(
            "There's one question that stops a compiler more often than any other. Could these two names mean the "
            "same place? <bookmark mark='a'/> Store one through p. Store two through q. Now read through p. Is it "
            "still one? Only if p and q point to different places. If the compiler can't be sure, it has to read "
            "again. <bookmark mark='b'/> So it gathers clues. Were the two things created separately? Was this "
            "address ever given to anybody? In C, you can make a promise with the word restrict, and then you "
            "have to keep it. Rust's rules for references make such promises all the time. Without good evidence, "
            "the compiler must do it the slow way. Slow is allowed. Wrong isn't.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(ex), run_time=0.6)
            vo.wait_until('a')
            self.play(FadeIn(ans))
            vo.wait_until('b')
            self.play(LaggedStart(*[FadeIn(k) for k in kinds], lag_ratio=0.6), run_time=6)
        self.wait(0.3)
        self.clear_scene()
