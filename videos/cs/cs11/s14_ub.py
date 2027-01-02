from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs11.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load, region)


class Undefined(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.what()
        self.overflow()
        self.nullcheck()
        self.sanitizers()
        self.shadow()

    def way_in(self):
        with self.voiceover(
            "You ask a friend to look after your flat. Don't worry, you say, nobody else has a key. <bookmark "
            "mark='a'/> That night your friend hears footsteps in the kitchen, and goes back to sleep. It can't "
            "be anybody. You said so. <bookmark mark='b'/> Your friend took you at your word. <bookmark "
            "mark='c'/> A compiler takes you at your word too, even when you didn't know you'd given it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("house + key"), r"nobody else has a key"),
                B.Panel(picture("bed + ear"), r"so it can't be anybody"),
                B.Panel(picture("seal"), r"a promise, taken seriously"),
                B.Panel(picture("code_page > gear"), r"compilers do this too"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Undefined behaviour", r"What may a compiler assume about your program?", part=PART, said="Chapter thirteen. Undefined behaviour.")

    def what(self):
        self.wrong_idea(r"Undefined behaviour gives you \\ whatever the machine naturally does",
                        r"It gives you anything: \\ the optimizer assumes it never happens",
                        narration="Many programmers think undefined behaviour just means: you get whatever the hardware does, "
                                  "say, wraparound on overflow.",
                        right_narration="It means much more. The compiler may assume it never happens, and optimize on that "
                                        "assumption.")
        self.clear_scene()
        with self.voiceover(
            "C leaves some operations undefined. <bookmark mark='a'/> Overflowing a signed integer, reading past "
            "the end of an array, dereferencing a null pointer, using memory after freeing it. <bookmark mark='b'/> "
            "For these the standard does not say the program crashes, or gives a wrong answer. It says nothing at "
            "all: any behaviour is allowed. <bookmark mark='c'/> There were reasons. Machines handled overflow "
            "differently, and checking every array access costs time. <bookmark mark='d'/> But modern optimizers "
            "draw a sharper conclusion: since a correct program never does these things, the compiler may assume "
            "they never happen, and optimize on that assumption. We measured what that does on this computer."
        ) as vo:
            B.storyboard(self, vo, ["a", "b", "There were reasons", "d"], [
                B.Panel(B.pair(B.pic("code_page"), B.say_(r"?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"C leaves holes"),
                B.Panel(B.pair(B.pic("counter_wrap"), pix.cells("abc?", lit=(3,), hue="#F25F5C"), B.crossed(B.say_(r"0", "#FF7A7A")), h=2.2, w=3.0, buff=0.6), r"overflow, past the end, null"),
                B.Panel(B.pair(B.pic("dice"), B.say_(r"?", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"anything may happen"),
                B.Panel(B.pair(D.chip(1.6), D.chip(1.6, "#F2A65A"), B.pic("clock"), h=2.2, w=3.0, buff=0.6), r"machines differed; checks cost time"),
                B.Panel(B.pair(B.pic("robot_head"), B.bubble(r"never!", "#FF9F43", 60), h=2.6, w=3.6, buff=0.7), r"the compiler assumes it never happens"),
            ])
        self.clear_scene()

    def overflow(self):
        u = load("ub")
        head = label(r"Signed overflow, \ measured", font_size=34).to_edge(UP, buff=0.3)
        src = code(["int bigger(int x) { return x + 1 > x; }", "bigger(INT_MAX)",
                    "for (int i = 1; i > 0; i += 1000000000) n++;"], size=19, color=YES).next_to(head, DOWN, buff=0.4)
        rows = [[k, str(v["bigger"]), str(v["loop"])] for k, v in u.items()]
        t = grid_table([r"gcc", r"\texttt{bigger(INT\_MAX)}", r"loop trips"], rows, [3.0, 3.6, 2.4], row_h=0.55,
                       font_size=22, colors=[[CODE, NO, CTRL]] * len(rows), mono_cols=(0,)).next_to(src, DOWN,
                                                                                                buff=0.5)
        pts = VGroup(
            label(r"$x + 1 > x$ \ is ``always true'' \ if overflow cannot happen: \ the compiler answers 1 without "
                  r"looking", font_size=20, color=GREY_A),
            label(r"the loop: \ the same source, \ different trip counts at different optimization levels",
                  font_size=20, color=NO),
            label("\\texttt{-fwrapv}: gcc wrapping semantics for these signed operations", font_size=20,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "First, a number that gets too big. <bookmark mark='a'/> The largest int, plus one. In C, that's "
            "undefined. <bookmark mark='b'/> The chip itself would simply wrap round to a negative number. But "
            "the compiler needn't use the chip that way. Ask gcc whether x plus one is greater than x, and it can "
            "answer yes without adding anything: if overflow never happens, it's always true. <bookmark "
            "mark='c'/> The same goes for loops. This one runs a different number of times at different "
            "optimization levels. Neither is wrong, because the language makes no promise here. <bookmark "
            "mark='d'/> There's a switch called fwrapv that tells gcc to let numbers wrap. It settles this one "
            "question. It doesn't make the other mistakes safe."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(src))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*t.cells[0])), FadeIn(t.rule))
            vo.wait_until("b")
            self.play(*[FadeIn(VGroup(*t.cells[r][:2])) for r in range(1, len(t.cells))], FadeIn(pts[0]))
            vo.wait_until("c")
            self.play(*[FadeIn(t.cells[r][2]) for r in range(1, len(t.cells))], FadeIn(pts[1]))
            vo.wait_until("d")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def nullcheck(self):
        self.ask(r"Read through \texttt{p}, then test \texttt{p == NULL}. \\ Can the compiler delete the test?",
                 [r"no", r"yes"], 1,
                 say="A function reads through a pointer, and only then checks whether it was null. May the compiler delete "
                     "the check?",
                 reveal="Yes. If p were null the read was already undefined, so the compiler assumes it isn't.")
        u = load("ub")
        head = label(r"A null check, \ deleted", font_size=34).to_edge(UP, buff=0.3)
        src = code(["int deref(int *p) {", "    int v = *p;          // use it", "    if (!p) return -1;   // then check it",
                    "    return v;", "}"], size=19, color=YES).to_edge(LEFT, buff=0.6).shift(UP * 0.7)
        o0 = VGroup(label(r"\texttt{-O0}", font_size=20, color=GREY_A),
                    code([l.replace("\t", " ") for l in u["O0"]["deref_asm"]], size=14)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12)
        o2 = VGroup(label(r"\texttt{-O2}", font_size=20, color=NO),
                    code([l.replace("\t", " ") for l in u["O2"]["deref_asm"]], size=16)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12)
        VGroup(o0, o2).arrange(RIGHT, buff=0.8, aligned_edge=UP).to_edge(RIGHT, buff=0.6).shift(UP * 0.5)
        why = VGroup(
            label(r"\texttt{*p} came first, \ so $p \neq$ NULL \ ``must'' hold: \ the check is dead code", font_size=21,
                  color=GREY_A),
            label(r"2009: \ exactly this pattern removed a null check in the Linux kernel's TUN driver, \ and made it "
                  r"exploitable", font_size=21, color=NO),
            label(r"Linux now builds with \texttt{-fno-delete-null-pointer-checks}", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Second, a check that disappears. <bookmark mark='a'/> This function reads through a pointer, and "
            "only afterwards asks whether the pointer was null. <bookmark mark='b'/> Without optimization, gcc "
            "keeps everything: the read, the question, the early exit. <bookmark mark='c'/> With it, the question "
            "is gone. The compiler reasons like this: you've already read through p, and reading through null is "
            "never allowed, so p can't be null. <bookmark mark='d'/> This really happened. In 2009 it removed a "
            "check in the Linux kernel, and attackers could use the gap. Linux has been built with a flag against "
            "it ever since. What you meant and what you wrote can differ, and the compiler goes by what you "
            "wrote.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(src), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(o0))
            vo.wait_until('c')
            self.play(FadeIn(o2), FadeIn(why[0]))
            vo.wait_until('d')
            self.play(FadeIn(why[1]), FadeIn(why[2]))
        self.wait(0.3)
        self.clear_scene()

    def sanitizers(self):
        def cellsw(n, at, own, color):
            # n cells the program owns, and the one it touches
            k = max(n, at + 1)
            return pix.cells([""] * k, colors=[own if i < n and i != at else NO if i == at else GREY_D for i in range(k)], lit=(at,), hue=NO, side=1.0)
        with self.voiceover("The practical defence is to catch undefined behaviour as it happens. <bookmark mark='a'/> Compile with the undefined-behaviour sanitizer, and our overflowing addition stops to report it: the largest int plus one cannot be represented in type int. <bookmark mark='b'/> AddressSanitizer catches memory errors: a write just past the end of a sixty-four-byte block from malloc, <bookmark mark='c'/> a read from a block already freed, <bookmark mark='d'/> and a write past an array on the stack, the very bug of the next chapter. Each report gives the address, the line of source, and for the heap, where the block was allocated.") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.magnifier(1.1), pix.mono("-fsanitize", FUNC, 90), buff=0.7), r"catch it as it happens", HEAD),
                B.Panel(B.row(pix.mono("2147483647 + 1", DATA, 80), pix.cross(1.1), buff=0.7), r"one more than an int can hold", DATA),
                B.Panel(B.row(cellsw(6, 6, YES, NO), B.arrow(1.2, NO).rotate(PI), buff=0.3), r"one step past the block", NO),
                B.Panel(B.row(B.crossed(pix.cells([""] * 4, color=GREY_B, side=1.1)), B.arrow(1.2, CTRL).rotate(PI), pix.mono("p", CTRL, 110), buff=0.4), r"reading what was already freed", CTRL),
                B.Panel(B.row(pix.over(pix.box(r"return address", NO, 50, w=4.6, h=0.9), pix.box(r"array", FUNC, 50, w=4.6, h=1.6), buff=0.05), Arrow([0, -1.3, 0], [0, 1.0, 0], buff=0, stroke_width=12, color=NO), buff=0.5), r"past an array on the stack: next chapter's bug", FUNC),
            ])
        self.clear_scene()

    def shadow(self):
        b = load("sanitize")["bench"]
        w, m = b["words"]["slowdown"], b["malloc"]["slowdown"]
        head = label(r"How AddressSanitizer knows", font_size=34).to_edge(UP, buff=0.3)
        parts = [(r"red zone", 2, NO, 0.35, "fa"), (r"a 64-byte block", 8, YES, 0.25, "00"),
                 (r"red zone", 2, NO, 0.35, "fa"), (r"freed: \ in quarantine", 4, CTRL, 0.25, "fd"),
                 (r"red zone", 2, NO, 0.35, "fa")]
        U = 0.55
        mem, shadow = VGroup(), VGroup()
        for name, n8, c, fill, sh in parts:
            mem.add(region(n8 * U, 0.75, name, c, font_size=16, fill=fill))
            shadow.add(VGroup(*[region(U, 0.42, rf"\texttt{{{sh}}}", c, font_size=13, fill=0.12) for _ in range(n8)]
                              ).arrange(RIGHT, buff=0))
        mem.arrange(RIGHT, buff=0).move_to(UP * 1.5)
        shadow.arrange(RIGHT, buff=0).next_to(mem, DOWN, buff=1.0)
        ml = label(r"the program's heap", font_size=17, color=GREY_B).next_to(mem, UP, buff=0.12).align_to(mem, LEFT)
        sl = label(r"shadow memory: \ one byte for every 8", font_size=17, color=GREY_B).next_to(shadow, DOWN,
                                                                                                buff=0.12)
        sl.align_to(shadow, LEFT)
        maps = VGroup(*[Line(mem[1].get_bottom() + RIGHT * (k - 3.5) * U, shadow[1][k].get_top(), color=GREY_D,
                             stroke_width=1) for k in range(8)])
        chk = code(["schematic check: access stays within one 8-byte shadow group", "mov  (%rdi), %eax        # the program's load", "     ...preceded by:",
                    "s = shadow(addr >> 3)", "last = (addr & 7) + size - 1", "if (s != 0 && (s < 0 || last >= s)) report"], size=13)
        chk.to_edge(LEFT, buff=0.7).to_edge(DOWN, buff=1.25)
        cost = VGroup(label(rf"word count of \textit{{Pride and Prejudice}}: \ {w:.1f}$\times$ the time", font_size=20,
                            color=HEAD),
                      label(rf"nothing but \texttt{{malloc}} and \texttt{{free}}: \ {m:.0f}$\times$", font_size=20,
                            color=NO),
                      flush("ASan: testing-oriented runtime; \\\\ assess overhead and security limitations", font_size=20, color=YES)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(RIGHT, buff=0.6).to_edge(DOWN, buff=0.9)
        with self.voiceover(f"A typical AddressSanitizer implementation tracks addressability with shadow memory. <bookmark mark='a'/> It poisons allocation red zones and can quarantine freed blocks, delaying reuse. Detection still depends on instrumentation and what executes. <bookmark mark='b'/> In the usual one-to-eight mapping, zero means all eight bytes are addressable; positive values describe partially addressable groups, and negative poison codes describe inaccessible regions. <bookmark mark='c'/> The compiler instruments eligible accesses with checks of their shadow state and access size. <bookmark mark='d'/> Here the compiled word-count experiment takes {w:.1f} times the plain time, and the allocation-only loop {m:.0f} times. Those workload-specific launch-inclusive measurements are not universal slowdowns. Sanitizers are especially useful in testing and fuzzing. Clang describes the standard ASan runtime as a testing tool that is not hardened for production security. Other instrumentation choices have different tradeoffs. Passing a run does not prove memory safety.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(mem), FadeIn(ml), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(Create(maps), FadeIn(shadow), FadeIn(sl))
            vo.wait_until('c')
            self.play(FadeIn(chk))
            vo.wait_until('d')
            self.play(LaggedStart(*[FadeIn(c) for c in cost], lag_ratio=0.4), run_time=2)
        self.wait(0.3)
        self.clear_scene()
