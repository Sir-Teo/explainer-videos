from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, mono)


class Rice(WatchScene):
    def construct(self):
        self.card()
        self.theorem()
        self.consequences()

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
            "Rice's theorem concerns partial computable input-output functions in an effective universal programming system. <bookmark mark='a'/> A property is extensional if equal partial functions always agree on it. Faults and divergence both count as undefined under this convention. <bookmark mark='b'/> Nontrivial means that some computed functions have the property and some lack it. <bookmark mark='c'/> Defined on zero, total, computes sorting, or equals a fixed partial computable function are examples. Never dividing by zero is not an extensional example under these observations. <bookmark mark='d'/> Suppose the nowhere-defined function lacks P and some program Y has it. <bookmark mark='e'/> Construct M prime to simulate M on w, then run Y on its own input if the simulation halts. <bookmark mark='f'/> If M halts, M prime computes Y's function; otherwise it computes the nowhere-defined function. <bookmark mark='g'/> A decider for P would decide halting. If the nowhere-defined function has P, apply the argument to its complement."
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdefg", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def consequences(self):
        with self.voiceover(
            "These limits guide software design under unbounded semantics. <bookmark mark='a'/> Exact detection of a specified nontrivial extensional malicious behaviour is undecidable. The behaviour and observation model must be stated. <bookmark mark='b'/> Detecting all dead code is impossible in general; optimization impossibility claims likewise require a particular objective and model. <bookmark mark='c'/> No terminating analyzer decides every instance of such an undecidable property both without missed cases and without false alarms. <bookmark mark='d'/> Practical tools use conservative approximations or incomplete searches. <bookmark mark='e'/> Restrictions can make particular questions decidable. Totality alone does not make all semantic questions decidable: even equality of total primitive recursive programs is problematic. <bookmark mark='f'/> Syntactic questions about a finite program description remain decidable by inspection."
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
