from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import (CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load, mono, region)


class Correct(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.stakes()
        self.csmith()
        self.ours()

    def way_in(self):
        with self.voiceover(
            "A label on a bottle says: take once a day. The reader knows only Spanish. <bookmark mark='a'/> "
            "Spanish has a word spelt just the same: once. It means eleven. <bookmark mark='b'/> The label is "
            "right. The reader is careful. The harm was done in between. <bookmark mark='c'/> A compiler stands "
            "in that same place, between what you wrote and what gets done. How far can you trust it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("pill_bottle"), r"take once a day"),
                B.Panel(B.row(B.named(B.say_(r'once', '#4CD98A', 130), r'English: 1', '#CCCCCC', 56), B.say_(r'$\neq$', '#FFFFFF', 130), B.named(B.say_(r'once', '#FF7A7A', 130), r'Spanish: 11', '#CCCCCC', 56), buff=0.7), r"same letters, another meaning"),
                B.Panel(B.row(D.person(2.2), B.say_(r'?', '#FF7A7A', 150), D.person(2.2), buff=0.9), r"the harm is in between"),
                B.Panel(picture("code_page > ? > chip"), r"how far can you trust it?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Is the compiler right?", r"How would we know if it were not?", lit=(2011,), extra=((2011, r"Csmith"),), part=PART, said="Chapter fourteen. Is the compiler right?")

    def stakes(self):
        with self.voiceover(
            "What if the compiler itself is wrong? <bookmark mark='a'/> Your program is right. The machine code "
            "does something else. Perhaps it crashes. Or perhaps you just get a wrong number that looks fine, and "
            "you search your own code for a week. <bookmark mark='b'/> So every single step has to keep the "
            "meaning, <bookmark mark='c'/> even for strange programs that no person would write, but that macros "
            "and earlier steps produce. <bookmark mark='d'/> There's one limit to the promise. If your C program "
            "has already done something undefined, the compiler owes you nothing. But it must never turn a good "
            "program into a bad one. Keep that in mind, because we're about to catch ourselves doing just that.") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("code_page", 2.2), B.arrow(), D.gear(1.0, color=NO), B.arrow(), pix.math("?", NO, 170), buff=0.6), r"what if the compiler is wrong?", HEAD),
                B.Panel(B.row(B.named(pix.math("42", YES, 160), r"the program says", GREY_A, 52), pix.math(r"\neq", NO, 140), B.named(pix.math("41", NO, 160), r"the machine says", GREY_A, 52), buff=0.9), r"right source, wrong answer, and no warning", NO),
                B.Panel(B.row(*[x for k in range(4) for x in (pix.box(r"meaning", YES, 46), B.arrow(0.7))][:-1], buff=0.2), r"every pass must keep the meaning", HEAD),
                B.Panel(B.row(D.person(1.9, DATA), pix.math("+", GREY_A, 110), B.pic("robot_head", 2.0), B.arrow(), B.pic("code_page", 2.0), buff=0.6), r"even of code no person would write", NO),
                B.Panel(B.row(B.named(pix.box(r"already undefined", GREY_B, 56), r"no promise to keep", GREY_A, 50), B.named(pix.box(r"well defined", YES, 56), r"must stay so", YES, 50), buff=1.2), r"where the promise ends", GREY_A),
            ])
        self.clear_scene()

    def csmith(self):
        self.ask(r"Random C programs fed to GCC and LLVM (Csmith, 2011). \\ Wrong-code bugs found?", [r"none",
                 r"hundreds"], 1,
                 say="Feed random C programs to GCC and LLVM and compare their answers. How many compiler bugs turn up?",
                 reveal="Hundreds, in compilers used by everyone.")
        head = label(r"Csmith: \ random programs, \ many compilers", font_size=34).to_edge(UP, buff=0.3)
        gen = VGroup(region(3.0, 1.2, r"random C program", DATA, font_size=22),
                     label(r"no undefined behaviour", font_size=18, color=GREY_A))
        gen[1].next_to(gen[0], DOWN, buff=0.12)
        gen.move_to(LEFT * 4.6 + UP * 0.6)
        comps = VGroup(*[region(2.4, 0.6, t, CTRL, font_size=18) for t in (r"gcc \texttt{-O0}", r"gcc \texttt{-O3}",
                                                                           r"clang \texttt{-O2}", r"CompCert")]
                       ).arrange(DOWN, buff=0.25).move_to(LEFT * 0.8 + UP * 0.6)
        outs = VGroup(*[mono(t, 18, c) for t, c in (("checksum 7a1f", YES), ("checksum 7a1f", YES),
                                                     ("checksum 03c2", NO), ("checksum 7a1f", YES))])
        for o, c in zip(outs, comps):
            o.next_to(c, RIGHT, buff=0.6)
        arrs = VGroup(*[Arrow(gen.get_right(), c.get_left(), buff=0.08, color=GREY_D, stroke_width=1.5,
                              tip_length=0.12) for c in comps])
        vote = label(r"disagree? \ one of them is wrong", font_size=21, color=NO).next_to(outs, RIGHT, buff=0.4)
        facts = VGroup(
            label("2011 Csmith study: over 325 compiler bugs reported over three years", font_size=21,
                  color=GREY_A),
            label(r"every compiler they tested could be made to crash \ or to emit wrong code", font_size=21,
                  color=GREY_A),
            label(r"except the proved parts of CompCert: \ no wrong-code bug found there", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "How do you find such bugs? Write programs at random. A tool called Csmith does that. <bookmark "
            "mark='a'/> It takes great care to write only programs that have one right answer. <bookmark "
            "mark='b'/> Then you give the same program to several compilers, and compare what comes out. The "
            "numbers here are only an illustration. <bookmark mark='c'/> If they disagree, something is wrong "
            "somewhere, and now you have something to look into. <bookmark mark='d'/> In 2011 Yang, Chen, Eide "
            "and Regehr reported that in three years they'd found more than three hundred and twenty-five bugs "
            "nobody knew about. They found them in every compiler they tried. In CompCert, a compiler with a "
            "mathematical proof, they found none that gave wrong code in the parts that had been proved.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(gen), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.2), FadeIn(comps))
            self.play(LaggedStart(*[FadeIn(o) for o in outs], lag_ratio=0.3))
            vo.wait_until('c')
            self.play(Indicate(outs[2], color=NO), FadeIn(vote))
            vo.wait_until('d')
            self.play(LaggedStart(*[FadeIn(f) for f in facts], lag_ratio=0.5), run_time=3)
        self.wait(0.3)
        self.clear_scene()

    def ours(self):
        fz = load("fuzz")
        head = label(r"Our own fuzzer", font_size=34).to_edge(UP, buff=0.3)
        lines = [l if len(l) <= 58 else l[:56] + " …" for l in fz["sample"][7:27]]
        sample = code(lines, size=12, color=CODE).to_edge(LEFT, buff=0.4).shift(DOWN * 0.35)
        sl = label(r"one random Pebble program \ (an excerpt)", font_size=17, color=GREY_B).next_to(sample, UP,
                                                                                                buff=0.1)
        sl.align_to(sample, LEFT)
        total = fz["ran"] + fz["stuck"]
        pts = VGroup(
            label("range-normalized indices, nonzero divisors; loops may hit step limits", font_size=19, color=GREY_A),
            label(r"the reference: \ the IR interpreter, \ no optimizer", font_size=19, color=GREY_A),
            label(rf"{total} programs, \ about {fz['lines']:.0f} lines each; \ {fz['stuck']} reference executions excluded",
                  font_size=19, color=GREY_A),
            label(rf"{fz['ran']} programs $\times$ 4 levels: \ {len(fz['mismatches'])} mismatches", font_size=22,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.4).shift(UP * 1.0)
        bugs = VGroup(
            label(r"directed semantic regressions, separate from the random sample:", font_size=19, color=NO),
            label(r"guarded null load before repair: $0 \to \mathrm{trap}$", font_size=18, color=NO),
            label(r"overlapping byte/word access before repair: $1 \to 0$", font_size=18, color=NO),
            label(r"repaired results: $0 \to 0$ and $1 \to 1$", font_size=18, color=YES),
            label(r"preserve control guards and account for every possible overlapping store", font_size=17, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        if bugs.width > 6.2:
            bugs.scale_to_fit_width(6.2)
        bugs.next_to(pts, DOWN, buff=0.45).align_to(pts, LEFT)
        with self.voiceover(
            f"How do you test a compiler? Let a machine write the tests. <bookmark mark='a'/> Ours "
            f"invents programs at random, with loops, arrays and pointers. It takes care that they "
            f"never read outside an array and never divide by zero. But some of them run for ever. "
            f"<bookmark mark='b'/> Then it needs to know the right answer. For that we have a slow, "
            f"simple interpreter, which takes the program one step at a time. <bookmark mark='c'/> "
            f"This time it wrote {total} programs of about {fz['lines']:.0f} lines each. "
            f"{fz['stuck']} of them never finished, and we set those aside. <bookmark mark='d'/> The "
            f"other {fz['ran']} we compiled at all four levels and ran. Mismatches: "
            f"{len(fz['mismatches'])}. Does that mean there are no bugs? <bookmark mark='e'/> No. "
            f"Testing by hand, we found two that the random programs never hit. Both came from moving "
            f"a read out of a loop: one made a program crash that shouldn't, and the other read a "
            f"value that was out of date. We've fixed them. A test can show you a bug. It can't show "
            f"you that there aren't any."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sample), FadeIn(sl))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
            vo.wait_until("e")
            self.play(FadeIn(bugs))
        self.wait(0.3)
        self.clear_scene()
