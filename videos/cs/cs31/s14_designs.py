from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs31.common import (BG, DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load)


def layer(text, color, w, h=0.42, font=16, fill=0.2):
    r = Rectangle(width=w, height=h, stroke_color=color, stroke_width=1.6, fill_color=color, fill_opacity=fill)
    return VGroup(r, label(text, font_size=font, color=WHITE).move_to(r))


def design(title, user, kernel, color, note):
    W = 2.9
    ub = VGroup(*[layer(t, DATA, (W - 0.1 * (len(user) - 1)) / len(user)) for t in user]).arrange(RIGHT, buff=0.1)
    kb = VGroup(*[layer(t, KERN, W) for t in kernel]).arrange(DOWN, buff=0.06)
    line = DashedLine([-W / 2 - 0.1, 0, 0], [W / 2 + 0.1, 0, 0], color=GREY_B, stroke_width=1.5)
    g = VGroup(ub, line, kb).arrange(DOWN, buff=0.14)
    hw = layer(r"hardware", GREY_B, W, fill=0.1).next_to(g, DOWN, buff=0.08)
    t = label(title, font_size=22, color=color).next_to(g, UP, buff=0.2)
    n = label(note, font_size=16, color=GREY_A).next_to(hw, DOWN, buff=0.18)
    if n.width > W + 0.3:
        n.scale_to_fit_width(W + 0.3)
    return VGroup(t, g, hw, n)


class Designs(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.shapes()
        self.debate()

    def way_in(self):
        with self.voiceover(
            "A company moves into a new building. Who gets a master key? <bookmark mark='a'/> Give one to "
            "everybody, and work is quick. But the first careless person lets a burglar into every room. "
            "<bookmark mark='b'/> Give it only to the porter, and a mistake stays in one room. But now everybody "
            "has to ask. <bookmark mark='c'/> Kernel writers have argued about this for decades."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("office_tower + house_key"), r"who gets the master key?"),
                B.Panel(picture("house_key*9"), r"everyone: quick, but risky"),
                B.Panel(picture("p1 > door"), r"one porter: safe, but slow"),
                B.Panel(picture("speech vs speech"), r"a very long argument"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Kernel designs", r"How much belongs inside the kernel?", lit=(1985, 1992, 1995, 2009), extra=((1985, r"Mach"), (1992, r"Tanenbaum--Torvalds"), (1995, r"L4; \ exokernel"),
                                   (2009, r"seL4, \ verified")), part=PART, said="Chapter thirteen. Kernel designs.")

    def shapes(self):
        self.ask(r"A microkernel keeps in kernel mode...", [r"everything", r"drivers and file systems",
                 r"only IPC, scheduling and address spaces"], 2,
                 say="A microkernel moves most of the operating system out of kernel mode. What stays in?",
                 reveal="Little more than messages, scheduling and address spaces. Drivers and file systems become processes.")
        head = label(r"Four answers", font_size=36).to_edge(UP, buff=0.3)
        ds = VGroup(
            design(r"monolithic", [r"apps"], [r"file systems", r"drivers", r"network", r"memory, \ scheduling"], KERN,
                   r"Unix, \ Linux, \ the BSDs"),
            design(r"microkernel", [r"apps", r"files", r"drivers"], [r"IPC, \ memory, \ scheduling"], YES,
                   r"Mach, \ L4, \ QNX, \ seL4"),
            design(r"exokernel", [r"apps + library OS"], [r"secure multiplexing only"], LAM,
                   r"Engler, \ Kaashoek, \ O'Toole \ (1995)"),
            design(r"unikernel", [r"one app, \ linked with its OS"], [r"a hypervisor"], HEAD,
                   r"MirageOS \ (2013): \ one image per service"),
        ).arrange(RIGHT, buff=0.35, aligned_edge=UP).next_to(head, DOWN, buff=0.45)
        line = label(r"above the dashed line: \ user mode; \ below it: \ kernel mode", font_size=19,
                     color=GREY_B).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "How much of the operating system should run in kernel mode? There are four main answers. <bookmark "
            "mark='a'/> A monolithic kernel, like Unix and Linux, puts everything inside: the file systems, the "
            "drivers, the network stack, memory and scheduling. Calls between them are ordinary function calls, "
            "which is fast, but a bug in any driver can bring down the machine. <bookmark mark='b'/> A microkernel "
            "keeps only the minimum inside, messages between processes, memory and scheduling, and runs file systems "
            "and drivers as ordinary processes. A crashed driver can be restarted, but every request now costs "
            "messages and switches. <bookmark mark='c'/> An exokernel goes further: the kernel only divides the "
            "hardware safely, and each application links its own operating system as a library. <bookmark "
            "mark='d'/> And a unikernel links one application with just the operating-system code it needs into a "
            "single image, run directly on a hypervisor, the subject of Part 32."
        ) as vo:
            self.play(FadeIn(head), FadeIn(line))
            for mk, d_ in zip("abcd", ds):
                vo.wait_until(mk)
                self.play(FadeIn(d_, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def debate(self):
        p = load("pebbleos")
        head = label(r"``LINUX is obsolete''", font_size=36).to_edge(UP, buff=0.3)
        quotes = VGroup(
            label(r"Tanenbaum, \ January 1992: \ a monolithic kernel is ``a giant step back into the 1970s''",
                  font_size=21, color=YES),
            label(r"Torvalds: \ the microkernel is cleaner in theory; \ Linux works, \ and is fast, \ today",
                  font_size=21, color=KERN),
            label(r"the price of messages: \ Mach's IPC was slow; \ Liedtke's L4 \ (1993--95) \ made it an order of "
                  r"magnitude faster", font_size=21, color=WHITE),
        ).arrange(DOWN, buff=0.2).next_to(head, DOWN, buff=0.45)
        tab = grid_table([r"kernel", r"size", r"what it does"], [
            [r"PebbleOS", rf"{p['kernel_words']} instructions", r"traps, \ 5 calls, \ a pipe, \ round robin"],
            [r"seL4", r"$\sim$8{,}700 lines of C", r"a microkernel, \ proved correct \ (2009; \ Part 54)"],
            [r"Linux", r"$>$ 30 million lines", r"everything; \ most of it drivers"],
        ], widths=[2.2, 3.6, 6.4], row_h=0.52, font_size=20, mono_cols=())
        tab.next_to(quotes, DOWN, buff=0.45)
        line = label(r"the winners mix: \ macOS is Mach plus BSD; \ Windows NT is a hybrid; \ QNX runs in cars; \ "
                     r"Linux loads drivers as modules", font_size=20, color=HEAD).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "The argument became a famous quarrel. In January 1992 Andrew Tanenbaum, who wrote the teaching "
            "system MINIX, posted that Linux was obsolete. <bookmark mark='a'/> Putting everything in the kernel, "
            "he wrote, was a giant step back into the nineteen-seventies. <bookmark mark='b'/> Linus Torvalds "
            "replied that a microkernel might be cleaner in theory, but Linux worked, and was fast, now. "
            "<bookmark mark='c'/> The sticking point was the cost of messages. In Mach they were slow. But with "
            "L4, Jochen Liedtke showed that they could be about ten times faster, if the kernel is designed "
            "around them. <bookmark mark='d'/> Look at the sizes. PebbleOS is two hundred and eighty-four "
            "instructions. seL4, from the L4 family, is about eight thousand seven hundred lines of C. In 2009 it "
            "became the first general-purpose kernel with a machine-checked proof that it does what its "
            "specification says. Linux has more than thirty million lines, most of them drivers. <bookmark "
            "mark='e'/> In practice the winners mix. macOS joins the Mach microkernel to BSD Unix, cars run the "
            "QNX microkernel, and Linux loads its drivers as modules."
        ) as vo:
            self.play(FadeIn(head))
            for mk, q in zip("abc", quotes):
                vo.wait_until(mk)
                self.play(FadeIn(q))
            vo.wait_until("d")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.4), run_time=2.5)
            vo.wait_until("e")
            self.play(FadeIn(line))
        self.wait(0.3)
        self.clear_scene()
