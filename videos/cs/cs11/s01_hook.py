from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs11.common import (BG, CODE, COST, CTRL, DATA, FILE_COLORS, FUNC, HEAD, NO, PART, YES, code, load,
                                   region)


class Hook(WatchScene):
    def construct(self):
        self.worm()
        self.attack()
        self.title(PART)

    def worm(self):
        with self.voiceover(
            "On the second of November 1988, computers all over the young internet slowed to a crawl. <bookmark "
            "mark='a'/> A graduate student had let loose a program that copied itself from one machine to the "
            "next. <bookmark mark='b'/> One of its ways in was a small service that answered a simple question: "
            "who is this user? It had put aside room for five hundred and twelve characters, and it never checked "
            "how long the question was. <bookmark mark='c'/> The program sent a longer one. What didn't fit "
            "landed on top of the service's own notes about what to do next. <bookmark mark='d'/> And the machine "
            "did what the new notes said."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("laptop > hourglass"), r"2 November 1988"),
                B.Panel(picture("laptop > bug > laptop"), r"a program that copies itself"),
                B.Panel(B.row(B.pic('envelope', 2.2), B.arrow(), B.named(pix.cells(['']*8, color=DATA, side=0.8), r'room for 512', size=40), buff=0.6), r"nobody checked the length"),
                B.Panel(picture("stack_smash"), r"the question was too long"),
                B.Panel(picture("trojan > laptop"), r"and the machine obeyed"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def attack(self):
        sm = load("smash")
        head = label(r"And a program that does what its author never wrote", font_size=32).to_edge(UP, buff=0.35)
        prog = code(["greet: ask for a name, say hello", "  char buffer[64];", "  gets(buffer);      // no bound",
                     "  print(\"hello, \", buffer);"], size=20).shift(UP * 0.9)
        ok = VGroup(label(r"input \texttt{Ada}:", font_size=22, color=GREY_A),
                    Text("hello, Ada", font="DejaVu Sans Mono", font_size=22, color=YES)).arrange(RIGHT, buff=0.3)
        bad = VGroup(label(rf"an input of {len(sm['payload'])} carefully chosen bytes:", font_size=22, color=GREY_A),
                     Text("hello, ....pwned", font="DejaVu Sans Mono", font_size=22, color=NO)).arrange(RIGHT,
                                                                                               buff=0.3)
        VGroup(ok, bad).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(prog, DOWN, buff=0.6)
        why = label(r"the input overwrote the return address on the stack, \ and the processor jumped into it",
                    font_size=22, color=HEAD).to_edge(DOWN, buff=0.4)
        with self.voiceover("And here is a program that does something its author never wrote. <bookmark mark='a'/> It asks for a name and says hello, copying the name into a buffer of sixty-four bytes. <bookmark mark='b'/> Give it a name, and it greets you. <bookmark mark='c'/> Give it eighty-one carefully chosen bytes, and it prints pwned, a word that appears nowhere in the program. <bookmark mark='d'/> The input ran past the end of the buffer, overwrote the address the function was going to return to, and the processor returned into the input itself. To see how, and how to stop it, we need to know how a running program is laid out in memory.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(prog), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(ok))
            vo.wait_until('c')
            self.play(FadeIn(bad))
            vo.wait_until('d')
            self.play(FadeIn(why))
        self.wait(0.3)
        self.clear_scene()
