from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, mono)


class Rice(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.theorem()
        self.consequences()

    def way_in(self):
        with self.voiceover(
            "You want to try a free game. But will it ever send your photos to a stranger? <bookmark mark='a'/> "
            "You can weigh the program, count its lines, and search it for a word. <bookmark mark='b'/> What you "
            "really want is a scanner. In goes any program, and out comes yes or no. <bookmark mark='c'/> Could "
            "anyone build it, even for one single question?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("phone > envelope"), r"will it send your photos?"),
                B.Panel(picture("code_page + ruler"), r"how it looks is easy to check"),
                B.Panel(picture("code_page > scanner > ?"), r"what will it do?"),
                B.Panel(picture("gear > scanner"), r"could anyone build it?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Rice's theorem", r"Which questions about programs can be answered?", lit=(1953,), extra=((1953, r"Rice"),), part=PART, said="Chapter three. Rice's theorem.")

    def theorem(self):
        self.ask(r"Can a program decide, for any program, \\ whether it ever prints ``hello''?", [r"yes", r"no"], 1,
                 say="Could a program decide, for any program at all, whether it ever prints hello?",
                 reveal="No. That's a property of what the program does, and Rice's theorem rules out every such decider.")
        head = label('Rice: nontrivial extensional properties of partial computable functions', font_size=32).to_edge(UP, buff=0.35)
        lines = VGroup(
            label('\\textbf{extensional}: equal partial input-output functions agree; faults and divergence are undefined', font_size=22, color=WHITE),
            label(r"\textbf{non-trivial}: \ some programs have it and some don't", font_size=22, color=WHITE),
            label('examples: defined on 0; total; computes sorting; equals a fixed partial computable function', font_size=21, color=GREY_A),
            label(r"\textbf{proof} \ (Rice, 1953): \ say the empty function lacks $P$, \ and a program $Y$ has it",
                  font_size=22, color=HEAD),
            label(r"given $M, w$, \ build $M'$: \ on input $x$, \ first run $M$ on $w$; \ then run $Y$ on $x$",
                  font_size=22, color=DATA),
            label(r"$M$ halts on $w$ $\Rightarrow$ $M'$ computes what $Y$ does: \ has $P$; \ otherwise $M'$ never "
                  r"answers: \ lacks $P$", font_size=22, color=DATA),
            label(r"so a decider for $P$ would decide halting. \ (If the empty function has $P$, \ use the "
                  r"complement.)", font_size=22, color=NO),
        ).arrange(DOWN, buff=0.27).next_to(head, DOWN, buff=0.45)
        with self.voiceover(
            
            "Henry Rice answered that in 1953. Nobody can build it. <bookmark mark='a'/> We mean questions about "
            "what a program does. If two programs always behave alike, the answer must be the same for both. "
            "<bookmark mark='b'/> And it's a yes for some programs and a no for others. <bookmark mark='c'/> Does "
            "it ever answer on zero? Does it always answer? Does it sort? <bookmark mark='d'/> Here's the proof. "
            "A program that never answers anything gets, say, a no. Another, Y, gets a yes. <bookmark mark='e'/> "
            "Now build a mixture. It runs M on w, and only if that stops does it behave like Y. <bookmark "
            "mark='f'/> So if M stops, the mixture gets a yes. If it doesn't, the mixture never answers, and gets "
            "a no. <bookmark mark='g'/> A scanner for this one question would tell us whether M stops, and "
            "nothing can. If the silent program gets a yes, turn the question round."
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdefg", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def consequences(self):
        with self.voiceover(
            
            "So what does this mean for the tools you use? <bookmark mark='a'/> No virus scanner can recognize "
            "every program that does one particular bad thing. <bookmark mark='b'/> No compiler can find every "
            "line that will never run. <bookmark mark='c'/> No checker can catch every case without ever raising "
            "a false alarm, and always finish. <bookmark mark='d'/> So real tools are allowed to say maybe. They "
            "warn too often, or they miss something. <bookmark mark='e'/> Or we write in a simpler language, "
            "where some of these questions can be settled. <bookmark mark='f'/> And questions about how a program "
            "looks are always easy. Does it contain a loop? Just read it."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("code_page", 2.4), D.magnifier(0.9), pix.math("?", HEAD, 170), buff=0.8), r"what can no tool decide?", HEAD),
                B.Panel(B.row(B.pic("trojan", 2.4), D.magnifier(0.9), pix.cross(1.1), buff=0.8), r"a perfect detector of malicious behaviour", NO),
                B.Panel(B.row(pix.code("if halts(p):", "    never_run()", color=GREY_A, size=52), pix.cross(1.1), buff=0.8), r"a finder of all dead code", NO),
                B.Panel(B.row(pix.box(r"no misses", GREY_B, 60), label(r"and", font_size=56, color=GREY_B), pix.box(r"no false alarms", GREY_B, 60), pix.cross(1.1), buff=0.5), r"never both at once, for every program", NO),
                B.Panel(B.row(pix.box(r"safe", YES, 60), pix.box(r"maybe", HEAD, 60), pix.box(r"unsafe", NO, 60), buff=0.4), r"the escape: a tool that may say ``maybe''", YES),
                B.Panel(B.row(pix.ring(8, 1.2, chords=[(0, 3), (0, 5), (1, 4), (1, 6), (2, 5), (2, 7), (3, 6), (4, 7)], color=GREY_B), B.arrow(), pix.box(r"a simpler language", YES, 56), pix.tick(1.0), buff=0.6), r"or ask about fewer programs", YES),
                B.Panel(B.row(pix.code("while x:", "    x -= 1", color=GREY_A, size=52), pix.box(r"has a loop", YES, 60), pix.tick(1.0), buff=0.6), r"how a program \emph{looks} is always decidable", GREY_A),
            ])
        self.clear_scene()
