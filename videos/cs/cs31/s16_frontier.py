from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs31.common import (BG, DATA, HEAD, KERN, LAM, NO, PART, YES, curve, fit_right, grid_table, load)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.verified()
        self.tail()
        self.ebpf()

    def way_in(self):
        with self.voiceover(
            "You can test a bridge by driving lorries over it. <bookmark mark='a'/> After a thousand lorries, you "
            "know that a thousand lorries got across. <bookmark mark='b'/> You don't know about the next one. "
            "<bookmark mark='c'/> So engineers calculate. Every other program rests on the kernel. Could you do "
            "the same there, and prove it instead of testing it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("truck > bridge"), r"will it hold?"),
                B.Panel(picture("truck*9 > seal"), r"a thousand got across"),
                B.Panel(picture("truck > ?"), r"and the next one?"),
                B.Panel(picture("calculator > bridge"), r"don't test it: prove it"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ verified kernels and microsecond scheduling", r"What is still unsolved inside the kernel?", lit=(2009, 2019, 2020), extra=((2009, r"seL4 verified"), (2019, r"Shinjuku; \ Shenango"),
                                   (2020, r"Caladan; \ Jitterbug")), part=PART, said="Chapter fifteen. The frontier: verified kernels, and scheduling in microseconds.")

    def verified(self):
        self.ask(r"seL4: $8{,}700$ lines of C, proved correct. \\ The proof is...", [r"about as long",
                 r"about $200{,}000$ lines"], 1,
                 say="seL4 is eight thousand seven hundred lines of C, proved correct. How long is the proof?",
                 reveal="About two hundred thousand lines, and many person-years.")
        head = label(r"Kernels with proofs", font_size=36).to_edge(UP, buff=0.3)
        tab = grid_table([r"system", r"year", r"what was proved"], [
            [r"seL4", r"2009", r"8{,}700 lines of C implement their specification: \ no crashes, \ no overflows"],
            [r"seL4, \ later", r"2011--14", r"down to the binary; \ integrity and confidentiality"],
            [r"CertiKOS", r"2016", r"a \textbf{concurrent} kernel, \ on several cores"],
            [r"Hyperkernel", r"2017", r"push-button: \ an SMT solver checks each call \ (Part 26's SAT, \ grown up)"],
        ], widths=[2.6, 1.6, 8.0], row_h=0.55, font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.45)
        lines = VGroup(
            label(r"seL4's proof: \ about 200{,}000 lines of Isabelle, \ some twenty person-years \ (Klein et al., "
                  r"2009)", font_size=21, color=WHITE),
            label(r"it has flown an autonomous helicopter \ (DARPA's HACMS); \ Part 54 builds the method", font_size=21,
                  color=YES),
            label(r"open: \ a verified kernel with Linux's speed and features, \ and proof effort that scales",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.16).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "The kernel is where a proof pays most. <bookmark mark='a'/> In 2009 a team in Sydney proved that "
            "seL4, a microkernel of eight thousand seven hundred lines of C, does exactly what its formal "
            "specification says. It cannot crash, overflow a buffer or follow a bad pointer. Later work carried "
            "the proof down to the machine code, and proved that seL4 keeps each process's data intact and "
            "secret. <bookmark mark='b'/> In 2016, CertiKOS did this for a kernel that runs on several cores at "
            "once. In 2017, Hyperkernel made it push-button, with a solver checking each system call "
            "automatically. <bookmark mark='c'/> The obstacle is the cost. seL4's proof is about two hundred "
            "thousand lines, some twenty person-years of work. <bookmark mark='d'/> Still, it has flown an "
            "autonomous helicopter, in a DARPA programme where professional attackers failed to break in. "
            "<bookmark mark='e'/> Nobody has yet verified a kernel with the speed and features of Linux. The open "
            "problem is to do it with a proof that doesn't grow faster than the code."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[1])), FadeIn(VGroup(*tab.cells[2])))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[3])), FadeIn(VGroup(*tab.cells[4])))
            for mk, ln in zip("cde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()

    def tail(self):
        d = load("frontier")
        head = label(r"Scheduling in microseconds", font_size=36).to_edge(UP, buff=0.3)
        rows = d["rows"]
        ax = Axes(x_range=[0.1, 0.8, 0.1], y_range=[-0.5, 4.0, 1], x_length=6.2, y_length=3.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=1.1).shift(DOWN * 0.3)
        xt = VGroup(*[label(f"{x:.1f}", font_size=15, color=GREY_A).next_to(ax.c2p(x, -0.5), DOWN, buff=0.08)
                      for x in (0.2, 0.4, 0.6, 0.8)])
        yt = VGroup(*[MathTex(rf"10^{{{k}}}", font_size=18, color=GREY_B).next_to(ax.c2p(0.1, k), LEFT, buff=0.08)
                      for k in range(0, 4)])
        xl = label(r"load, \ 16 cores", font_size=17, color=GREY_A).next_to(xt, DOWN, buff=0.1)
        yl = label(r"p99.9 of the \textbf{short} requests, \ $\mu$s", font_size=17, color=GREY_A).next_to(
            ax, UP, buff=0.1).align_to(ax, LEFT)
        cols = {"dfcfs": NO, "cfcfs": HEAD, "ps": YES}
        cvs = VGroup(*[curve(ax, [r["load"] for r in rows], [math.log10(max(r[k], 0.4)) for r in rows], c)
                       for k, c in cols.items()])
        r7 = next(r for r in rows if abs(r["load"] - 0.7) < 1e-9)
        notes = VGroup(
            flush(r"requests: \ 99.5\% take 0.5 $\mu$s, \ 0.5\% take 500 $\mu$s \\ (a key-value store's gets and "
                  r"scans)", font_size=20, color=WHITE),
            flush(rf"a queue per core, \ like receive-side scaling: \\ {r7['dfcfs']:,.0f} $\mu$s at 0.7".replace(",",
                                                                                                         "{,}"),
                  font_size=20, color=NO),
            flush(rf"one shared queue: \ {r7['cfcfs']:.0f} $\mu$s: \\ shorts still wait when 16 scans hold every core",
                  font_size=20, color=HEAD),
            label(rf"preempt every 5 $\mu$s \ (1 $\mu$s lost each time): \ {r7['ps']:.0f} $\mu$s", font_size=20,
                  color=YES),
            flush(r"Shinjuku \ (2019) \ preempts at 5 $\mu$s; \\ Linux's timer ticks every 1--4 \textbf{milli}seconds",
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.5).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "The second frontier is speed. In a data centre, a service may answer in half a microsecond, and what "
            "hurts is the slowest answer in a thousand. <bookmark mark='a'/> We simulated sixteen cores with a "
            "mix like a key-value store's: nearly all requests take half a microsecond, and one in two hundred is "
            "a scan of five hundred. <bookmark mark='b'/> Give each core its own queue, and a short request can "
            "land behind a scan. At seventy percent load, one in a thousand waits four thousand microseconds or "
            "more. <bookmark mark='c'/> One shared queue is much better. But when all sixteen cores are busy with "
            "scans, the short requests still wait. <bookmark mark='d'/> So cut in every five microseconds. Even "
            "losing one microsecond each time, that brings it down to ten. <bookmark mark='e'/> The Shinjuku "
            "system did this in 2019, with tricks from virtualisation hardware. Linux's timer, by comparison, "
            "ticks every one to four milliseconds."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(notes[0]))
            vo.wait_until("a")
            self.wait(0.1)
            for mk, c, n_ in zip("bcd", cvs, notes[1:4]):
                vo.wait_until(mk)
                self.play(Create(c), FadeIn(n_), run_time=1.2)
            vo.wait_until("e")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()


    def ebpf(self):
        with self.voiceover(
            "The third frontier changes what a kernel is. eBPF lets an ordinary user load small programs into the "
            "running Linux kernel. <bookmark mark='a'/> Count system calls, filter network packets, enforce a "
            "security policy. <bookmark mark='b'/> Before running anything, the kernel's verifier checks that every "
            "path through the program ends, and that every memory access stays in bounds: the halting problem of "
            "Part 25, avoided by allowing only programs simple enough to check. <bookmark mark='c'/> Then a "
            "just-in-time compiler turns it into machine code, and the kernel runs it whenever its event occurs. "
            "<bookmark mark='d'/> It now traces production systems and routes packets for large websites. <bookmark "
            "mark='e'/> But the verifier and the compilers are themselves complicated code, and their bugs have "
            "become ways to take over the kernel. <bookmark mark='f'/> So researchers are verifying the verifier: "
            "with abstract interpretation in PREVAIL, with proofs of the just-in-time compilers in Jitterbug, and "
            "by machine-checking the verifier's arithmetic on ranges in Agni."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.then(B.pair(B.pic("code_page")), B.pair(pix.box("kernel", "#5BA8FF", 60))), r"your code, inside the kernel"),
                B.Panel(B.pair(D.calculator(1.8), B.pic("funnel"), B.pic("lock"), h=2.2, w=3.0, buff=0.6), r"count, filter, guard"),
                B.Panel(B.pair(D.magnifier(), B.pic("code_page"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"first a check: it ends, and stays in bounds"),
                B.Panel(B.then(B.pair(pix.box("bytecode", "#B79CFF", 48)), B.pair(D.chip(1.6))), r"then real machine code"),
                B.Panel(B.pair(B.pic("world"), D.server_rack(2.4), h=2.6, w=3.6, buff=0.7), r"large websites run on it"),
                B.Panel(B.pair(D.magnifier(), B.pic("chain_break"), h=2.6, w=3.6, buff=0.7), r"but the checker has bugs too"),
                B.Panel(B.then(B.pair(D.magnifier()), B.pair(D.magnifier())), r"so now they check the checker"),
            ])
        self.clear_scene()
