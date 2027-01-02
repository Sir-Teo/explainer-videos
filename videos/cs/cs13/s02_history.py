from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import CODE, COST, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, load, region


class History(WatchScene):
    def construct(self):
        self.card()
        self.fortran()
        self.shape()
        self.ours()

    def card(self):
        self.chapter(1, r"FORTRAN, and the shape of a compiler", r"Can a program write code as good as ours?", lit=(1952, 1957), part=PART, said="Chapter one. FORTRAN, and the shape of a compiler.")

    def fortran(self):
        with self.voiceover(
            "At first, programs were written by hand, in the machine's own code. <bookmark mark='a'/> In 1952 "
            "Grace Hopper had a system called A-0. You gave it a list of numbers, and it stitched together "
            "ready-made routines from a library. She called it a compiler, because it compiled a program out of "
            "pieces. <bookmark mark='b'/> Most programmers were sure that automatic code would be far too slow. "
            "Computer time cost more than people's time, and the experts were very good. <bookmark mark='c'/> "
            "John Backus's team at IBM set out to prove them wrong. Their FORTRAN compiler arrived in April 1957, "
            "after about eighteen person-years of work, and most of that work went into speed. It even simulated "
            "a run of the program, to guess which loops would be busiest, and gave those the machine's three "
            "index registers. <bookmark mark='d'/> Twenty years later, Backus explained why. If FORTRAN's "
            "programs had been only half as fast as hand-written ones, nobody would have used it. The language "
            "was the easy part. The hard part was the promise: nearly as good as an expert. That promise is our "
            "subject.") as vo:
            B.storyboard(self, vo, ["a", "b", "John Backus's", "It even simulated", "d", "The language was"], [
                B.Panel(B.pair(pix.bits("01101001"), B.pic("hand"), h=2.6, w=3.6, buff=0.7), r"programs, by hand"),
                B.Panel(B.then(B.pair(D.book(1.8)), B.pair(B.pic("two_docs"))), r"1952: Hopper stitches a library together"),
                B.Panel(B.pair(B.say_(r"?", "#4CD98A"), B.pic("hourglass"), h=2.6, w=3.6, buff=0.7), r"but surely slower than a person's?"),
                B.Panel(B.then(B.named(B.pair(B.say_(r"18", "#B79CFF")), r"person-years", size=40), B.pair(pix.box("FORTRAN", "#5BC98C", 60))), r"1957: IBM sets out to prove them wrong"),
                B.Panel(B.pair(B.pic("dice"), pix.ring(5), h=2.6, w=3.6, buff=0.7), r"it guessed which loops ran most"),
                B.Panel(B.pair(B.crossed(B.pic("hourglass")), pix.box("half as fast", "#F25F5C", 56), h=2.6, w=3.6, buff=0.7), r"slow code, and nobody would have used it"),
                B.Panel(B.pair(B.pic("code_page"), B.say_(r"$\approx$", "#FF7AC6"), B.pic("hand"), h=2.2, w=3.0, buff=0.6), r"as good as an expert's"),
            ])
        self.clear_scene()

    def shape(self):
        self.ask(r"Five languages, four machines, \\ one shared intermediate representation. \\ How many translators?",
                 [r"20", r"9", r"1"], 1,
                 say="Five languages and four machines. With one shared intermediate form in the middle, how many translators "
                     "must you write?",
                 reveal="Nine: five front ends and four back ends, instead of twenty direct translators.")
        head = label("A common compiler architecture", font_size=36).to_edge(UP, buff=0.35)
        spec = [
            (r"front end", DATA, [r"lexing and parsing \ (Part 12)", r"names, \ scopes, \ types",
                                 r"lowering to an IR"], r"knows the language"),
            (r"middle end", YES, [r"the control-flow graph", r"SSA, \ dataflow", r"optimizations"],
             "shared analyses"),
            (r"back end", FUNC, [r"instruction selection", r"register allocation", r"scheduling, \ emission"],
             r"knows the machine"),
        ]
        cols = VGroup()
        for name, c, items, who in spec:
            box = region(3.6, 0.8, name, c, font_size=26)
            its = VGroup(*[label(t, font_size=20, color=GREY_A) for t in items]).arrange(DOWN, buff=0.15)
            its.next_to(box, DOWN, buff=0.3)
            w = label(who, font_size=20, color=c).next_to(its, DOWN, buff=0.35)
            cols.add(VGroup(box, its, w))
        cols.arrange(RIGHT, buff=0.55).move_to(UP * 0.2)
        arrows = VGroup(*[Arrow(cols[k][0].get_right(), cols[k + 1][0].get_left(), buff=0.06, color=GREY_B)
                          for k in range(2)])
        src = label(r"source text", font_size=20, color=CODE).next_to(cols[0][0], UP, buff=0.35)
        out = label(r"machine code", font_size=20, color=CODE).next_to(cols[2][0], UP, buff=0.35)
        ir_l = label(r"the IR: \ intermediate representation", font_size=20, color=YES).next_to(cols[1][0], UP,
                                                                                               buff=0.35)
        foot = label(r"each stage is a function from one representation of the program to another", font_size=22,
                     color=HEAD).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "Most compilers have three parts. <bookmark mark='a'/> The front end understands your language. It "
            "reads the text, checks the names and types, and translates it into simple steps called an "
            "intermediate representation, or IR. <bookmark mark='b'/> The middle end improves those steps. The "
            "same improvements can often serve many languages and many machines. <bookmark mark='c'/> The back "
            "end knows one machine. It picks the instructions, decides which values live in registers, chooses an "
            "order, and writes the result. Real compilers sometimes mix these stages, or use several kinds of IR. "
            "<bookmark mark='d'/> So a compiler is a chain of translations. Each one has to keep the meaning of "
            "the one before.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(src), FadeIn(cols[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(GrowArrow(arrows[0]), FadeIn(ir_l), FadeIn(cols[1]))
            vo.wait_until('c')
            self.play(GrowArrow(arrows[1]), FadeIn(out), FadeIn(cols[2]))
            vo.wait_until('d')
            self.play(FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()


    def ours(self):
        p = load("pipeline")
        head = label(r"Our compiler, \ and the Job through it", font_size=36).to_edge(UP, buff=0.3)
        stages = [
            (r"source", f"{p['chars']:,}", r"characters", CODE, None),
            (r"lexer", f"{p['tokens']}", r"tokens", DATA, r"Part 12"),
            (r"parser", f"{p['nodes']}", r"tree nodes", DATA, r"Part 12"),
            (r"checker", r"5", r"functions typed", DATA, r"check.py"),
            (r"lowering", f"{p['ir']}", rf"IR instructions, \ {p['blocks']} blocks", YES, r"lower.py"),
            (r"SSA", f"{p['phis']}", r"$\phi$ functions", YES, r"ssa.py"),
            (r"optimizer", f"{p['ir_optimized']}", r"IR instructions", YES, r"opt.py"),
            (r"back end", f"{p['asm']}", rf"machine instructions, \ {p['bytes']:,} bytes", FUNC, r"codegen.py"),
        ]
        rows = VGroup()
        for name, num, what, c, where in stages:
            r = VGroup(label(name, font_size=26, color=c), label(num, font_size=28, color=WHITE),
                       label(what, font_size=24, color=GREY_A),
                       label(where or "", font_size=20, color=GREY_B) if where else VGroup())
            r[0].move_to([-5.2, 0, 0], aligned_edge=LEFT)
            r[1].move_to([-1.7, 0, 0], aligned_edge=RIGHT)
            r[2].move_to([-1.3, 0, 0], aligned_edge=LEFT)
            if where:
                r[3].move_to([4.4, 0, 0], aligned_edge=LEFT)
            rows.add(r)
        rows.arrange(DOWN, buff=0.34).next_to(head, DOWN, buff=0.5)
        for r, (_, _, _, _, where) in zip(rows, stages):
            r[0].align_to([-5.2, 0, 0], LEFT)
            r[1].align_to([-1.7, 0, 0], RIGHT)
            r[2].align_to([-1.3, 0, 0], LEFT)
            if where:
                r[3].align_to([4.4, 0, 0], LEFT)
        spine = Arrow(rows[0].get_left() + LEFT * 0.35 + UP * 0.1, rows[-1].get_left() + LEFT * 0.35 + DOWN * 0.1,
                      buff=0, color=GREY_D, stroke_width=2, max_tip_length_to_length_ratio=0.04)
        spine.set_x(-5.55)
        foot = label("reproducible compiler demonstrations; historical and research claims have cited sources",
                     font_size=24, color=HEAD).to_edge(DOWN, buff=0.4)
        with self.voiceover(f"Here is the linked-list Job passing through our compiler. <bookmark mark='a'/> Its {p['chars']:,} source characters become {p['tokens']} tokens and {p['nodes']} syntax-tree nodes. <bookmark mark='b'/> After checking names and types, lowering produces {p['ir']} intermediate instructions in {p['blocks']} blocks. SSA construction inserts {p['phis']} phis. <bookmark mark='c'/> The final recorded optimizer configuration leaves {p['ir_optimized']} intermediate instructions. Inlining, loop tests and other transformations can increase static size while trying to improve execution; smaller source or IR is not the sole objective. <bookmark mark='d'/> The backend emits {p['asm']} machine instructions occupying {p['bytes']:,} bytes in this recorded count. The instructions execute repeatedly, so static code size differs from dynamic work. <bookmark mark='e'/> These demonstrations are reproducible computations. Historical events and general mathematical results require their cited sources and assumptions as well.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r) for r in rows[:3]], lag_ratio=0.4), GrowArrow(spine), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(LaggedStart(*[FadeIn(r) for r in rows[3:6]], lag_ratio=0.5), run_time=3)
            vo.wait_until('c')
            self.play(FadeIn(rows[6]))
            vo.wait_until('d')
            self.play(FadeIn(rows[7]))
            vo.wait_until('e')
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()
