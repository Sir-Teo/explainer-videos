from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs15.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, grid_table,
                                   load, mono, words)


def box_(text, color, w=2.2, h=0.55, fs=17):
    r = Rectangle(width=w, height=h, color=color, stroke_width=2).set_fill(color, 0.1)
    return VGroup(r, label(text, font_size=fs, color=color).move_to(r))


class Dispatch(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.vtables()
        self.beyond()
        self.exceptions()

    def way_in(self):
        with self.voiceover(
            "The doctor says: everybody, breathe out. A swimmer does it one way, a baby another, and a trumpet "
            "player a third. <bookmark mark='a'/> The words are the same. What happens depends on who hears them. "
            "<bookmark mark='b'/> The doctor needn't know how. <bookmark mark='c'/> When a program says one word "
            "to many kinds of things, somebody has to find the right way, every time. How long does that take?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("speech > family"), r"one word, for everybody"),
                B.Panel(B.row(B.say_(r'who?', '#FFD166', 130), B.arrow(), B.say_(r'how', '#4CD98A', 130), buff=0.6), r"it depends on who hears it"),
                B.Panel(picture("stethoscope"), r"the doctor needn't know how"),
                B.Panel(B.row(pix.mono('x.area()', '#5AC8FA', 76), B.arrow(), B.pic('clock', 2.1), buff=0.6), r"finding the right one takes time"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Dynamic dispatch and exceptions", r"Which code runs, \ and how does it get out?", lit=(1967,), extra=((1967, r"Simula 67: \ virtual procedures"),), part=PART, said="Chapter twelve. Dynamic dispatch and exceptions.")

    def vtables(self):
        self.ask(r"A C++ virtual call. \\ Extra memory loads before the jump?", [r"0", r"2", r"10"], 1,
                 say="A virtual call in C++. How many extra memory loads before the jump?",
                 reveal="Two: the object's table pointer, then the method's address in the table.")
        d = load("dispatch")
        head = label(r"Virtual calls and vtables", font_size=34).to_edge(UP, buff=0.3)
        src = code(["struct Shape { virtual uint64_t area(uint64_t x) const = 0; };",
                    "struct Sq  : Shape { uint64_t area(uint64_t x) const override { return x * x; } };",
                    "struct Tri : Shape { uint64_t area(uint64_t x) const override { return x * x / 2; } };",
                    "s->area(i);      // which area?"], size=15, color=CODE).next_to(head, DOWN, buff=0.35)
        obj_sq = box_("Sq object: vptr", DATA, w=2.6)
        obj_tr = box_("Tri object: vptr", DATA, w=2.6)
        vt_sq = box_("Sq vtable: area", FUNC, w=2.8)
        vt_tr = box_("Tri vtable: area", FUNC, w=2.8)
        f_sq = box_("Sq::area", YES, w=2.0)
        f_tr = box_("Tri::area", YES, w=2.0)
        col1 = VGroup(obj_sq, obj_tr).arrange(DOWN, buff=0.5)
        col2 = VGroup(vt_sq, vt_tr).arrange(DOWN, buff=0.5)
        col3 = VGroup(f_sq, f_tr).arrange(DOWN, buff=0.5)
        diag = VGroup(col1, col2, col3).arrange(RIGHT, buff=0.9).next_to(src, DOWN, buff=0.45)
        ars = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.05, color=GREY_B, stroke_width=2, tip_length=0.12)
                       for a, b in ((obj_sq, vt_sq), (obj_tr, vt_tr), (vt_sq, f_sq), (vt_tr, f_tr))])
        tab = grid_table([r"one call, \ on this machine \ (g++ \texttt{-O2})", r"ns"], [
            [r"a direct call", f"{d['direct_ns']:.2f}"],
            [r"a virtual call, \ always the same class", f"{d['virtual_mono_ns']:.2f}"],
            [r"a virtual call, \ alternating classes", f"{d['virtual_poly_ns']:.2f}"],
        ], widths=[6.2, 1.6], row_h=0.46, font_size=19, mono_cols=(),
            colors=[[WHITE, YES], [WHITE, DATA], [WHITE, NO]]).next_to(diag, DOWN, buff=0.4)
        protocol=label('devirtualization disabled; best of three; checked uint64 arithmetic',font_size=17,color=GREY_B).next_to(tab,DOWN,buff=.16)
        with self.voiceover(
            (
            
            "So how does a program find the right way? <bookmark mark='a'/> In C plus plus, each object usually "
            "carries a hidden pointer to a table, and the table says where its own version of each function is. "
            "So the circle's table has the circle's area. <bookmark mark='b'/> A call reads the table and goes "
            "where it points. If the compiler can work out the kind beforehand, it skips all that. <bookmark "
            "mark='c'/> We timed it, and made sure that the compiler couldn't cheat. The table has the best of "
            "three runs. The differences are small, and they depend a good deal on how well the processor can "
            "guess where you're going."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(src))
            vo.wait_until("a")
            self.play(FadeIn(col1), FadeIn(col2), Create(ars[:2]))
            vo.wait_until("b")
            self.play(FadeIn(col3), Create(ars[2:]))
            vo.wait_until("c")
            self.play(FadeIn(tab),FadeIn(protocol))
        self.wait(0.3)
        self.clear_scene()

    def beyond(self):
        with self.voiceover(
            (
            
            "There's more than one way to choose. <bookmark mark='a'/> Most languages look at one thing: whose "
            "function is it? <bookmark mark='b'/> With interfaces, a file, a socket and a buffer may all know how "
            "to read, though they have nothing else in common. <bookmark mark='c'/> Java looks up the right one "
            "and remembers it. Go carries the answer around with the value. <bookmark mark='d'/> In Julia the "
            "choice can depend on every argument. <bookmark mark='e'/> And sometimes the compiler knows "
            "everything beforehand, and then there's nothing to look up. Rust lets you choose: a copy for every "
            "type, or one that decides while it runs."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.mono("x.draw()", CODE, 84), B.arrow(), pix.math("?", HEAD, 170), buff=0.8), r"which code should run?", HEAD),
                B.Panel(B.row(pix.box(r"Circle", DATA, 60), pix.mono(".draw()", CODE, 72), buff=0.3), r"single dispatch: ask the object", GREY_A),
                B.Panel(B.row(pix.over(*[pix.box(t, DATA, 50, w=2.8) for t in (r"File", r"Socket", r"Buffer")], buff=0.2), B.arrow(), pix.mono("read()", CODE, 76), buff=0.8), r"interfaces: unrelated types, one promise", GREY_A),
                B.Panel(B.row(pix.cells((r"type", r"code"), colors=[HEAD, DATA], side=2.0, size=56), B.pic("clipboard", 2.0), buff=1.0), r"look it up once, and remember", GREY_A),
                B.Panel(B.row(pix.mono("collide(", CODE, 72), pix.box(r"rock", DATA, 56), pix.box(r"ship", LAM, 56), pix.mono(")", CODE, 72), buff=0.2), r"multiple dispatch: ask every argument", DATA),
                B.Panel(B.row(B.named(pix.box(r"known early", YES, 60), r"no lookup", YES, 50), B.named(pix.box(r"known late", HEAD, 60), r"still a lookup", HEAD, 50), buff=1.2), r"types alone do not make it free", YES),
            ])
        self.clear_scene()

    def exceptions(self):
        d = load("dispatch")
        head = label('Table-driven exception costs', font_size=34).to_edge(UP, buff=0.3)
        tab = grid_table([r"g++ \texttt{-O2}, \ on this machine", r"per call"], [
            [r"a plain call", f"{d['plain_ns']:.2f} ns"],
            [r"the same call inside \texttt{try \{ \} catch}, \ nothing thrown", f"{d['try_ns']:.2f} ns"],
            [r"\texttt{setjmp} before each call \ (C's way)", f"{d['setjmp_ns']:.2f} ns"],
            [r"a \texttt{throw}, \ caught one frame up", f"{d['throw_ns']:.0f} ns"],
        ], widths=[7.2, 2.2], row_h=0.5, font_size=20, mono_cols=(),
            colors=[[WHITE, WHITE], [WHITE, YES], [WHITE, DATA], [WHITE, NO]]).next_to(head, DOWN, buff=0.5)
        pts = VGroup(
            label(r"\textbf{zero-cost} exceptions: \ the compiler writes tables, \ beside the code, \ from each "
                  r"range of instructions to its handler", font_size=20, color=GREY_A),
            label(r"nothing runs on entry to a \texttt{try}; \ a \texttt{throw} searches the tables and unwinds the "
                  r"stack frame by frame", font_size=20, color=GREY_A),
            label(r"\texttt{setjmp} pays on every entry instead, \ to make the jump cheap", font_size=20,
                  color=GREY_A),
            label('zero-cost fast path does not mean zero metadata or optimization cost',
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.4)
        ratio = d["throw_ns"] / d["plain_ns"]
        with self.voiceover(
            (
            
            "What does it cost to be ready for trouble? <bookmark mark='a'/> The table compares a plain call with "
            "one that could throw an exception. <bookmark mark='b'/> On this machine, getting ready costs next to "
            "nothing. The compiler has written a table of what to do, and put it aside. Only when something is "
            "thrown does anybody open it. People call these zero-cost exceptions, though the table takes up room. "
            "<bookmark mark='c'/> The old way, setjmp, writes down where you are every time you go in. So you pay "
            "even on a good day. <bookmark mark='d'/> And a real throw is expensive, as you can see here. So use "
            "it for real trouble, and not for everyday choices."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.rule), *[FadeIn(c) for c in tab.cells[0]],
                      FadeIn(VGroup(*tab.cells[1])))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[2])))
            vo.wait_until("b")
            self.play(FadeIn(pts[:2]))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[3])), FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(VGroup(*tab.cells[4])), FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()
