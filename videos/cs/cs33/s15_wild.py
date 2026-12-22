from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs33.common import (HEAD, LAM, NO, PART, YES, load, mono, num)


class Wild(WatchScene):
    def construct(self):
        self.card()
        self.cases()
        self.detectors()

    def card(self):
        self.chapter(14, r"Concurrency bugs in the wild", r"What happens when a race escapes?", lit=(1985, 2003), extra=((1985, r"Therac-25"), (2003, r"the Northeast blackout")), part=PART, said="Chapter fourteen. Concurrency bugs in the wild.")

    def cases(self):
        with self.voiceover(
            "Races are not just lost increments. <bookmark mark='a'/> The Therac-25 radiation therapy machine, in the "
            "mid nineteen-eighties: an operator who edited the treatment settings quickly could race the software task "
            "that configured the beam, and the machine delivered massive overdoses. Six patients were harmed, and "
            "Nancy Leveson's investigation became required reading for engineers. <bookmark mark='b'/> Mars "
            "Pathfinder, which Part 31 met: priority inversion through a shared lock, and a rover that kept "
            "resetting itself. <bookmark mark='c'/> And in 2003, a race in the alarm software of an Ohio power "
            "company silenced its alarms; operators did not see the failures spreading, and fifty million people lost "
            "power. <bookmark mark='d'/> What these share: schedules too rare to show up in testing, and certain to "
            "occur in years of operation."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("threads", 2.6), B.pic("explosion", 2.2), buff=1.0), r"three races that escaped", HEAD),
                B.Panel(B.row(D.person(2.2, WHITE), B.pic("shock", 2.2), B.named(B.say_("6", NO, 180), r"people harmed", GREY_A, 54), buff=0.8), r"Therac-25: type too fast, and the beam is wrong", NO),
                B.Panel(B.row(B.pic("robot_head", 2.2), B.pic("repeat", 2.2), buff=1.0), r"Mars Pathfinder: resetting itself, again and again", HEAD),
                B.Panel(B.row(B.pic("power_cut", 2.4), B.named(B.say_("50", NO, 180), r"million without power", GREY_A, 54), buff=1.0), r"2003: the alarm that stayed silent", NO),
                B.Panel(B.row(B.named(B.pic("clipboard", 2.0), r"never in testing", GREY_A, 52), B.named(B.pic("hourglass", 2.0), r"certain, in years", NO, 52), buff=1.6), r"what they share", LAM),
            ])
        self.clear_scene()

    def detectors(self):
        self.ask(r"ThreadSanitizer on the counter program. \\ It reports the race...",
                 [r"only when an update is lost", r"on a run where the count is right"], 1,
                 say="Run the counter program under ThreadSanitizer. Must an update actually be lost for it to report the race?",
                 reveal="No. It tracks happens-before, and reports two unordered accesses, whatever the result.")
        d = load("tsan")
        head = label(r"Race detectors", font_size=36).to_edge(UP, buff=0.3)
        rep = VGroup(*[mono(t, 16, NO if "WARNING" in t else WHITE) for t in d["racy"]["lines"][:6]]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06)
        box = SurroundingRectangle(rep, color=GREY_D, buff=0.15, corner_radius=0.08)
        rl = label(r"ThreadSanitizer on the hook's program, \ on this machine:", font_size=19,
                   color=GREY_A).next_to(box, UP, buff=0.1).align_to(box, LEFT)
        rg = VGroup(rl, box, rep).next_to(head, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        aw = d["atomic_rw"]
        ai = d["atomic_inc"]
        notes = VGroup(
            label(r"how: \ a \textbf{vector clock} per thread and per variable \\ tracks happens-before \ (Part 38); "
                  r"\\ two accesses not ordered by it: \ a race", font_size=19, color=WHITE),
            label(rf"make \texttt{{count}} atomic but keep \\ \texttt{{count = count + 1}}: \ no warning, \\ yet it "
                  rf"printed {num(int(aw['printed']))} of 2{{,}}000{{,}}000", font_size=19, color=NO),
            label(rf"\texttt{{count += 1}} on the atomic: \\ {num(int(ai['printed']))}: \ correct", font_size=19,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(rg, RIGHT, buff=0.5).align_to(rg, UP)
        lines = VGroup(
            label(r"a detector finds \textbf{data races}, \ not every \textbf{race}: \ atomic steps can still be "
                  r"combined wrongly", font_size=20, color=HEAD),
            label(r"Eraser \ (1997, \ locksets); \ FastTrack and ThreadSanitizer \ (2009); \ Go's \texttt{-race}; "
                  r"\ Rust rejects data races at compile time", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Tools now catch many of these. <bookmark mark='a'/> Here is ThreadSanitizer, built into the C compiler, "
            "run on the hook's program on this machine. It reports a data race on count, on line four, between a "
            "read in one thread and a write in another. <bookmark mark='b'/> It works by keeping a vector clock for "
            "every thread and every variable, Lamport's happens-before relation made concrete, which Part 38 builds. "
            "Two accesses that the clocks do not order are a race. <bookmark mark='c'/> But notice what happens if we "
            "make count an atomic variable and keep the same code. ThreadSanitizer is silent, because every load and "
            "every store is now atomic. And the program still loses updates: it printed one point two million, "
            "out of two million. <bookmark mark='d'/> Using the atomic increment, plus-equals, gives exactly two "
            "million. <bookmark mark='e'/> So a detector finds data races, not every race: atomic steps can still be "
            "combined wrongly, and only reasoning, or a model checker, finds that. <bookmark mark='f'/> Detectors go "
            "back to Eraser in 1997. Go has one built in, and Rust's type system rejects data races before the "
            "program even runs."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(rl), Create(box), LaggedStart(*[FadeIn(r) for r in rep], lag_ratio=0.15))
            for mk, n_ in zip("bcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
            for mk, ln in zip("ef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()
