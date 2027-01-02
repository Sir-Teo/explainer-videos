from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs31.common import (BG, DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load, mono)


class Protection(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.danger()
        self.hardware()
        self.experiment()

    def way_in(self):
        with self.voiceover(
            "Four friends share a flat. <bookmark mark='a'/> One leaves the gas on, and nobody can use the "
            "kitchen. <bookmark mark='b'/> One eats whatever is in the fridge, whoever it belongs to. <bookmark "
            "mark='c'/> And one gets into the shower and never comes out. <bookmark mark='d'/> What would have to "
            "be built into the flat to stop them?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("house + p1*4"), r"one flat, four friends"),
                B.Panel(picture("flame"), r"one stops everything"),
                B.Panel(picture("burger"), r"one takes what isn't theirs"),
                B.Panel(picture("drop + hourglass"), r"one never lets go"),
                B.Panel(picture("lock + door"), r"build the rules into the walls"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Protection: \ the mode bit", r"What stops one program from wrecking another?", lit=(1961, 1964), extra=((1961, r"CTSS"), (1964, r"System/360: \ supervisor state")), part=PART, said="Chapter two. Protection, and the mode bit.")

    def danger(self):
        with self.voiceover(
            
            "When a computer ran one program at a time, that program owned the machine. Run several together, and "
            "any one of them can ruin everybody's day. <bookmark mark='a'/> It can execute a bad instruction: "
            "halt the machine, or reprogram a device. <bookmark mark='b'/> It can write over somebody else's "
            "memory, or the kernel's. <bookmark mark='c'/> And it can loop, and never give the processor back. "
            "<bookmark mark='d'/> On the Pebble we've built so far, one halt in any program stops everything. "
            "<bookmark mark='e'/> So the hardware must take three things away from ordinary programs: some "
            "instructions, most of memory, and control of time. <bookmark mark='f'/> And there must be exactly "
            "one way to ask for them back, through the kernel."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(B.pic("code_page"), D.laptop(2.4), h=2.6, w=3.6, buff=0.7), r"one program, alone, can do anything"),
                B.Panel(pix.mono("halt", "#FF7A7A", 80), r"one: a bad instruction"),
                B.Panel(B.pair(pix.cells(["K", "K", "", "A"], lit=(0,), hue="#F25F5C", side=1.2, size=56), B.pic("hand"), h=2.6, w=3.6, buff=0.7), r"two: another's memory"),
                B.Panel(B.pair(B.pic("repeat"), B.pic("hourglass"), h=2.6, w=3.6, buff=0.7), r"three: never giving the machine back"),
                B.Panel(B.then(B.pair(pix.mono("halt", "#FF7A7A", 80)), B.pair(B.crossed(D.laptop(2.4)))), r"on our Pebble, one halt stops everyone"),
                B.Panel(B.pair(B.pic("lock"), pix.box("instructions", "#5AC8FA", 40), pix.box("memory", "#4CD98A", 40), pix.box("time", "#FF9F43", 40), h=1.9, w=2.4), r"so the hardware takes three things away"),
                B.Panel(B.pair(B.door(), pix.box("kernel", "#5BA8FF", 60), h=2.6, w=3.6, buff=0.7), r"and leaves one door"),
            ])
        self.clear_scene()

    def hardware(self):
        head = label(r"Pebble gains a kernel mode", font_size=36).to_edge(UP, buff=0.3)
        tab = grid_table([r"instruction", r"opcode", r"what it does"], [
            [r"\texttt{ecall}", r"48", r"trap into the kernel: \ the one door"],
            [r"\texttt{eret}", r"49", r"return from a trap, \ to the saved mode and pc"],
            [r"\texttt{csrr rd, csr}", r"50", r"read a control register"],
            [r"\texttt{csrw csr, rs}", r"51", r"write a control register"],
        ], widths=[2.9, 1.3, 6.2], row_h=0.5, font_size=21, mono_cols=())
        tab.next_to(head, DOWN, buff=0.4)
        regs = VGroup(*[VGroup(RoundedRectangle(width=1.38, height=0.5, corner_radius=0.08, stroke_color=c,
                                                stroke_width=2, fill_color=BG, fill_opacity=1),
                               mono(n, 17, c)) for n, c in
                        (("status", YES), ("epc", HEAD), ("cause", HEAD), ("tval", HEAD), ("tvec", KERN),
                         ("scratch", GREY_B), ("timer", LAM), ("lo", DATA), ("hi", DATA))])
        for r in regs:
            r[1].move_to(r[0])
        regs.arrange(RIGHT, buff=0.1).next_to(tab, DOWN, buff=0.45)
        rl = label(r"control registers, \ kernel only", font_size=18, color=GREY_B).next_to(regs, DOWN, buff=0.1)
        lines = VGroup(
            label(r"a \textbf{mode bit}: \ the machine starts in kernel mode; \ \texttt{eret} drops to user mode",
                  font_size=21, color=YES),
            label(r"in user mode: \ \texttt{csrr}, \ \texttt{csrw}, \ \texttt{eret}, \ \texttt{halt} are "
                  r"\textbf{illegal}; \ addresses outside [\texttt{lo}, \texttt{hi}) \ and the devices \textbf{fault}",
                  font_size=21, color=NO),
            label(r"\texttt{timer} counts down each instruction; \ at zero, \ an \textbf{interrupt}: \ time comes "
                  r"back to the kernel", font_size=21, color=LAM),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "So let's add that door to Pebble. It takes under two hundred lines of the emulator. <bookmark "
            "mark='a'/> There are four new instructions. E-call is the door: it takes a program into the kernel. "
            "E-ret comes back. The other two read and write a set of private notes, called control registers. "
            "<bookmark mark='b'/> Those notes say why we entered the kernel and where to go back to, how long "
            "until the timer rings, and which memory the running program may touch. <bookmark mark='c'/> One bit "
            "matters most: the mode. The machine starts in kernel mode, and the only way down to user mode is "
            "e-ret. <bookmark mark='d'/> In user mode, the powerful instructions are illegal, and so is any "
            "address outside your own memory. Try one, and the hardware stops you. <bookmark mark='e'/> The timer "
            "counts instructions down. At zero it interrupts whatever is running, and the kernel has the "
            "processor back. IBM's System/360 had the same two modes in 1964."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*row)) for row in tab.cells[1:]], lag_ratio=0.3))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r) for r in regs], lag_ratio=0.1), FadeIn(rl))
            for mk, ln in zip("cde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()

    def experiment(self):
        self.ask(r"A hostile process runs an infinite loop. \\ What takes the processor back?",
                 [r"nothing", r"the timer interrupt"], 1,
                 say="One process just loops forever and never asks the kernel for anything. What takes the processor back?",
                 reveal="The timer. When it reaches zero, the hardware jumps into the kernel.")
        p = load("protect")
        head = label(r"Four processes, \ three of them hostile", font_size=34).to_edge(UP, buff=0.3)
        procs = {q["name"]: q for q in p["procs"]}
        fate = {
            "good": rf"printed its {len(p['output'])} letters, \ exit 0",
            "halter": rf"killed: \ illegal instruction \ (exit {procs['halter']['exit']})",
            "scribbler": rf"killed: \ store fault at \texttt{{0x100}} \ (exit {procs['scribbler']['exit']})",
            "hog": rf"preempted {procs['hog']['ticks']} times by the timer; \ finished",
        }
        what = {"good": r"prints A, \ twelve times", "halter": r"executes \texttt{halt}",
                "scribbler": r"stores into the kernel", "hog": r"loops 60{,}000 times, \ no system calls"}
        tab = grid_table([r"process", r"what it does", r"what happened"],
                         [[n, what[n], fate[n]] for n in ("good", "halter", "scribbler", "hog")],
                         widths=[2.0, 4.2, 6.0], row_h=0.58, font_size=21, mono_cols=(0,))
        tab.next_to(head, DOWN, buff=0.5)
        for r, c in zip((1, 2, 3, 4), (YES, NO, NO, LAM)):
            tab.cells[r][2].set_color(c)
        lines = VGroup(
            label(r"each fault is a \textbf{trap}: \ the hardware stops the instruction and jumps to the kernel, "
                  r"\ which kills only the offender", font_size=21, color=WHITE),
            label(rf"the hog is interrupted every 2{{,}}000 instructions; \ the others run between its slices",
                  font_size=21, color=LAM),
            label(r"protection costs nothing while programs behave: \ a comparison in hardware on each access",
                  font_size=21, color=YES),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Now the test. PebbleOS starts four processes, three of them hostile. <bookmark mark='a'/> One prints the "
            "letter A twelve times. One executes halt. One stores a zero into the kernel's memory. And one loops "
            "sixty thousand times without ever calling the kernel. <bookmark mark='b'/> The halt is an illegal "
            "instruction in user mode: the hardware refuses it and traps, and the kernel kills that process. The "
            "store is outside the process's bounds: another trap, another kill. <bookmark mark='c'/> The hog is "
            "interrupted by the timer a hundred and twenty-one times, and the other processes run in between. The "
            "good process prints all twelve letters. <bookmark mark='d'/> In every case the offending instruction "
            "never completes. The hardware stops it and jumps into the kernel, which decides what to do. <bookmark "
            "mark='e'/> And protection is nearly free while programs behave: a comparison the hardware makes on "
            "every access, in parallel with the access itself."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*tab.cells[r][:2])) for r in range(1, 5)], lag_ratio=0.25))
            vo.wait_until("b")
            self.play(FadeIn(tab.cells[2][2]), FadeIn(tab.cells[3][2]))
            vo.wait_until("c")
            self.play(FadeIn(tab.cells[4][2]), FadeIn(tab.cells[1][2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[0]), FadeIn(lines[1]))
            vo.wait_until("e")
            self.play(FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()
