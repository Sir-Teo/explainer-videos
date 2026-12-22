from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs31.common import (BG, CTRL, DATA, HEAD, KERN, LAM, NO, PART, YES)


def tile(content, caption, color, TW=3.6, TH=2.3):
    frame = RoundedRectangle(width=TW + 0.3, height=TH + 0.75, corner_radius=0.15, stroke_color=GREY_D,
                             stroke_width=1.5, fill_color=BG, fill_opacity=1)
    if content.width > TW:
        content.scale_to_fit_width(TW)
    if content.height > TH:
        content.scale_to_fit_height(TH)
    content.move_to(frame.get_center() + UP * 0.25)
    cap = label(caption, font_size=22, color=color).move_to(frame.get_bottom() + UP * 0.3)
    return Group(frame, content, cap)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        head = label(rf"Part {PART}: \ The Kernel", font_size=38).to_edge(UP, buff=0.3)
        tiles = Group(
            tile(MathTex(r"\textsf{ecall}\;/\;\textsf{eret}", font_size=48, color=KERN), r"the mode bit; \ traps",
                 KERN),
            tile(MathTex(r"\textsf{ready} \rightleftarrows \textsf{running}", font_size=44, color=YES),
                 r"processes; \ switches", YES),
            tile(MathTex(r"\textsf{fork} + \textsf{exec}", font_size=48, color=DATA), r"the shell; \ pipes", DATA),
            tile(MathTex(r"\textsf{SJF}, \textsf{MLFQ}, \textsf{CFS}", font_size=44, color=HEAD), r"scheduling",
                 HEAD),
            tile(MathTex(r"U \le n(2^{1/n} - 1)", font_size=48, color=LAM), r"real time", LAM),
            tile(MathTex(r"W = \frac{1}{\mu - \lambda}", font_size=52, color=NO), r"queueing", NO),
        ).arrange_in_grid(rows=2, cols=3, buff=(0.35, 0.35)).move_to(DOWN * 0.2)
        with self.voiceover(
            "What we built in this part. Time-sharing, from CTSS to Linux. A mode bit, traps and a timer for Pebble, "
            "and a kernel that uses them. Processes, context switches, and fork, exec and a shell, measured on this "
            "machine. Schedulers from first come first served to MLFQ, lottery, stride and Linux's own, with the "
            "proof that shortest first is optimal. Rate monotonic and earliest deadline first, and a bug on Mars. "
            "And queueing theory: Little's law, the hockey stick, and why variance and order matter."
        ):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.25), run_time=4.0)
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"What is Little's law?", r"$L = \lambda W$"),
             (r"Why does variance hurt a queue?", r"Long jobs block many short ones")],
            narration="Last checkpoint. What is Little's law? And why does variance in service time hurt a queue?",
            answers_narration="Customers in the system equal arrival rate times time in the system. And a few long jobs hold up "
                              "many short ones behind them.")

    def payoffs(self):
        card = payoff_card([
            (r"virtual memory, \ copy-on-write fork, \ hypervisors", [32]),
            (r"preemption makes races: \ locks and the kernel", [33]),
            (r"disk interrupts; \ a file system on PebbleOS", [34]),
            (r"work in progress is a queue: \ Little's law for teams", [40]),
            (r"backpressure and load shedding between services", [43]),
            (r"Erlang C and capacity planning; \ off-CPU time and eBPF", [45, 50]),
        ], font_size=23)
        with self.voiceover(
            "Where this comes back. Part 32 gives every process its own addresses, which makes fork cheap and lets "
            "one machine pretend to be several. Part 33 deals with the races that preemption creates. Part 34 adds a "
            "disk, its interrupts and a file system to PebbleOS. Part 40 applies Little's law to work in progress, "
            "and Part 43 to queues between services. And Parts 45 and 50 plan capacity with queueing theory, and "
            "find where time goes with eBPF."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"observe", r"\texttt{strace -c}, \ \texttt{perf}, \ \texttt{bpftrace}: \ count calls before you optimise"),
            (r"system calls", r"batch them: \ big buffers, \ \texttt{io\_uring}; \ the vDSO for clocks"),
            (r"processes", r"\texttt{posix\_spawn} over fork in big programs; \ pin latency-critical threads"),
            (r"scheduling", r"\texttt{nice} and cgroup weights are CFS shares; \ real-time classes need a budget"),
            (r"capacity", r"keep utilisation near 50--70\%; \ watch the p99, \ not the mean"),
        ])
        with self.voiceover(
            "In practice. Before optimising, count the system calls with strace, perf or bpftrace. Batch them, with "
            "big buffers or Linux's io-uring, and let the vDSO answer the clock. Prefer posix-spawn to fork in large "
            "programs, and pin latency-critical threads to cores. Remember that nice values and control-group "
            "weights are just shares in the fair scheduler. And plan servers to run at fifty to seventy percent, "
            "watching the ninety-ninth percentile, not the mean."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Prove by an exchange argument that SRPT minimises the mean response time for jobs arriving over time, "
            r"on one server.",
            r"Derive Liu and Layland's bound for two tasks, \ $2(\sqrt{2} - 1)$, \ by finding the worst period ratio "
            r"and work split.",
            r"For M/M/1, \ show that the response time is exponential with rate $\mu - \lambda$, \ and find its 99th "
            r"percentile.",
            r"Show that a job that yields just before its quantum ends keeps the top queue under the old MLFQ rule, "
            r"\ and bound its share.",
            r"\textit{Build.} \ Add \texttt{sleep(n)} and a stride scheduler to PebbleOS, \ and show two processes "
            r"sharing 3 to 1.",
            r"$\bigstar$ \textit{Research.} \ For $k$ servers, \ bimodal sizes and preemption overhead $\delta$, "
            r"\ find the quantum that minimises the shorts' p99.9, \ and how it scales with $\delta$ and load.",
        ], font_size=22)
        with self.voiceover(
            "Six problems, with full solutions in the part's notes. Pause on any of them. The fifth is a build "
            "problem: give PebbleOS a sleep call and a stride scheduler. The last, marked with a star, is a research "
            "problem: how short the quantum should be when preemption costs time, which the microsecond schedulers "
            "of the frontier chapter set by trial."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time, Part 32: Virtual Memory. <bookmark mark='a'/> Every process believes it owns a huge, private, contiguous memory, "
            "and none of them does. <bookmark mark='b'/> Page tables, the translation cache that makes them fast, and page faults; <bookmark mark='c'/> which "
            "page to throw out when memory is full, <bookmark mark='d'/> and the surprise that more memory can mean more faults; <bookmark mark='e'/> and the "
            "virtual machines and containers built on top. <bookmark mark='f'/> PebbleOS gains an MMU. Part 32, Virtual Memory."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.chip(2.2), pix.cells([""] * 6, color=DATA, side=0.9), buff=0.9), r"next: memory that is not there", DATA),
                B.Panel(B.row(*[B.named(pix.cells([""] * 5, color=c, lit=range(5), hue=c, side=0.8), t, c, 50) for t, c in ((r"``all mine''", DATA), (r"``all mine''", YES))], buff=1.0), r"every process believes it owns it all", DATA),
                B.Panel(B.row(pix.cells(("0", "1", "2"), color=DATA, side=1.25, size=72), B.arrow(), pix.box(r"page table", YES, 60), B.arrow(), pix.cells(("7", "2", "5"), color=YES, side=1.25, size=72), buff=0.5), r"a table says where each page really is", YES),
                B.Panel(B.row(pix.cells(("4", "8", "1", "6"), color=LAM, lit=(2,), hue=NO, side=1.1), B.arrow(), D.wheelie_bin(2.0), buff=0.7), r"memory is full: which page goes?", LAM),
                B.Panel(B.row(B.named(pix.cells([""] * 3, color=GREY_B, side=0.8), r"9 faults", YES, 56), B.arrow(), B.named(pix.cells([""] * 4, color=GREY_B, side=0.8), r"10 faults", NO, 56), buff=0.8), r"more memory, and more faults", NO),
                B.Panel(VGroup(b := pix.box("", HEAD, 40, w=7.0, h=3.2), B.row(D.laptop(2.2), D.laptop(2.2), buff=0.8).move_to(b)), r"whole machines, inside a machine", HEAD),
                B.Panel(B.row(pix.box("0x1000", DATA, 60), pix.box("0x1000", YES, 60), pix.tick(1.1), buff=0.8), r"PebbleOS: one address, two processes", GREY_A),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Arpaci-Dusseau and Arpaci-Dusseau, \textit{Operating Systems: Three Easy Pieces}; \ Tanenbaum and Bos, "
             r"\textit{Modern Operating Systems}",
             r"Anderson and Dahlin, \textit{Operating Systems: Principles and Practice}; \ Cox, Kaashoek and Morris, "
             r"\textit{xv6}",
             r"Harchol-Balter, \textit{Performance Modeling and Design of Computer Systems}; \ Kleinrock, "
             r"\textit{Queueing Systems}"],
            [r"Corbat\'o, Merwin-Daggett and Daley (1962); \ Ritchie and Thompson (1974); \ Liu and Layland (1973)",
             r"Little (1961); \ Schrage (1968); \ Waldspurger and Weihl (1994); \ Blumofe and Leiserson (1999)",
             r"Sha, Rajkumar and Lehoczky (1990); \ Liedtke (1995); \ Engler et al. (1995); \ Klein et al. (2009)",
             r"Baumann et al. (2019); \ Kaffes et al., Shinjuku (2019); \ Gershuni et al., PREVAIL (2019)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
