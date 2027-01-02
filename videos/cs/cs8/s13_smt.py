from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, bar_chart, box, fmt,
                                  load, mono)


def slots(counts, width=4, cw=0.42, ch=0.42, colors=(DATA,)):
    """Issue slots, cycles across and slots up: ``counts[c]`` is the number used in cycle c (or a list, one count per
    thread, stacked)."""
    g = VGroup()
    g.frame, g.used = VGroup(), VGroup()
    for c, n in enumerate(counts):
        ns = n if isinstance(n, list) else [n]
        k = 0
        for t, m in enumerate(ns):
            for _ in range(min(m, width - k)):
                g.used.add(Rectangle(width=cw * 0.88, height=ch * 0.84, stroke_width=0, fill_color=colors[t],
                                     fill_opacity=0.8).move_to([c * cw, k * ch, 0]))
                k += 1
        for w in range(width):
            g.frame.add(Rectangle(width=cw, height=ch, stroke_color=GREY_D, stroke_width=1).move_to([c * cw, w * ch, 0]))
    g.add(g.frame, g.used)
    return g


class Smt(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.empty()
        self.share()
        self.numbers()

    def way_in(self):
        with self.voiceover(
            "A hairdresser has just put the colour in, and now it has to soak for half an hour. <bookmark "
            "mark='a'/> She could sit down and wait. Or she could cut somebody else's hair. <bookmark mark='b'/> "
            "One pair of hands, one pair of scissors, two customers. Nobody gets served any faster. But more "
            "people go home with new hair. <bookmark mark='c'/> A processor has empty moments like that too. Who "
            "should it let in?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.3, '#FF7A7A'), B.pic('hourglass', 2.2), B.say_(r'30 min', '#FFD166', 110), buff=0.8), r"the colour has to soak"),
                B.Panel(B.row(B.pic('snip', 2.2), B.arrow(), D.person(2.3, '#5AC8FA'), buff=0.8), r"so cut someone else's hair"),
                B.Panel(B.row(D.person(2.1, '#FF7A7A'), B.pic('hand', 1.8), B.pic('snip', 1.8), D.person(2.1, '#5AC8FA'), buff=0.6), r"one pair of hands, two customers"),
                B.Panel(B.row(D.chip(2.3), pix.cells((1, '', 1, '', ''), side=1.0, size=60, lit=(0, 2)), buff=0.8), r"a processor has gaps too"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Simultaneous multithreading", r"Who uses the empty slots?", lit=(1995, 2002), extra=((1995, r"Tullsen, \ Eggers, \ Levy"), (2002, r"Hyper-Threading")), part=PART, said="Chapter twelve. Simultaneous multithreading.")

    # ------------------------------------------------------------------
    def empty(self):
        d = load("smt")
        h = load("hook")
        head = label("Trace scheduler: one program, four start slots", font_size=36).to_edge(UP, buff=0.35)
        g = slots(d["slots_alone"], colors=(DATA,)).move_to(UP * 0.6)
        lab = note("oracle start slots: \\ 4 per cycle, \\ 24-cycle sample", font_size=20).next_to(g, UP, buff=0.2)
        used = sum(min(x, 4) for x in d["slots_alone"])
        facts = VGroup(
            label(rf"here {used} of {4 * len(d['slots_alone'])} slots are used", font_size=24, color=DATA),
            label(rf"functional core: retired IPC {h['ooo']['ipc']:.2f}; \ issue utilization is a different metric",
                  font_size=24, color=NO),
            label("sharing can improve aggregate throughput; \\ this is an oracle study", font_size=26, color=HEAD),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "Each column here is a cycle, and each one has four places to start an instruction. This comes from "
            "our ideal scheduler, not from the real core. <bookmark mark='a'/> Of ninety-six places, fifty-eight "
            "are used. The rest stay empty. <bookmark mark='b'/> Our real core finishes about one point nine "
            "instructions per cycle. That's a different count, because some of what it starts gets thrown away. "
            "<bookmark mark='c'/> So here's the question. Could somebody else use the empty places?"
        ) as vo:
            self.play(FadeIn(head), FadeIn(g.frame), FadeIn(lab))
            self.play(LaggedStart(*[FadeIn(u) for u in g.used], lag_ratio=0.02), run_time=2.0)
            vo.wait_until("a")
            self.play(FadeIn(facts[0]))
            vo.wait_until("b")
            self.play(FadeIn(facts[1]))
            vo.wait_until("c")
            self.play(FadeIn(facts[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def share(self):
        self.ask(r"Two threads share one core's execution units. \\ Combined throughput, against one thread alone?",
                 [r"the same", r"higher", r"half"], 1,
                 say="Let two threads share one core. Compared with one thread alone, is the combined throughput the same, "
                     "higher, or half?",
                 reveal="Higher: one thread's stalls leave slots the other can fill.")
        d = load("smt")
        head = label(r"Two programs, \ one core", font_size=36).to_edge(UP, buff=0.35)
        g = slots(d["slots_both"], colors=(DATA, CTRL)).move_to(UP * 0.9)
        leg = VGroup(label(r"thread 1: \ the Job on \textit{Pride and Prejudice}", font_size=20, color=DATA),
                     label(r"thread 2: \ the Job on \textit{Moby-Dick}", font_size=20, color=CTRL)).arrange(
            RIGHT, buff=0.6).next_to(g, UP, buff=0.25)
        per = VGroup(
            label("real SMT needs per-thread architectural, retirement and recovery state", font_size=23,
                  color=GREY_A),
            label("queue ownership, resource sharing and partitioning are design choices", font_size=23,
                  color=GREY_A),
            label("this scheduler gives each thread independent control barriers", font_size=23, color=YES),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "Let two programs share one core. It's called simultaneous multithreading, and Dean Tullsen and his "
            "colleagues made the case for it in 1995. <bookmark mark='a'/> Here the Job reads two novels at once, "
            "in our ideal scheduler. They share the same four places, and each has its own branches to worry "
            "about. <bookmark mark='b'/> A real chip needs more: two sets of registers, two places to go back to "
            "when something fails, and labels to say who owns what. <bookmark mark='c'/> Look at the colours. "
            "Where one has nothing to do, the other often does. Whether the sharing is fair, and whether it's "
            "safe, is another question."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g.frame), FadeIn(leg))
            self.play(LaggedStart(*[FadeIn(u) for u in g.used], lag_ratio=0.015), run_time=2.0)
            vo.wait_until("a")
            for mk, p in zip("bc", (VGroup(per[0], per[1]), per[2])):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def numbers(self):
        d = load("smt")["configs"]
        head = label(r"Throughput, \ in the limit study", font_size=36).to_edge(UP, buff=0.35)
        groups = VGroup()
        for key, title in (("4/128", r"4 wide, \ window 128"), ("8/256", r"8 wide, \ window 256")):
            r = d[key]
            ch = bar_chart([r["one_a"], r["two"]], [r"one thread", r"two threads"], [DATA, YES], height=2.8,
                           bar_w=1.0, gap=0.9, font_size=22, vmax=6.5)
            t = label(title, font_size=24, color=GREY_A).next_to(ch, UP, buff=0.6)
            gain = label(rf"$+{r['two'] / r['one_a'] - 1:.0%}$".replace("%", r"\%"), font_size=28, color=HEAD).next_to(
                ch.bars[1], RIGHT, buff=0.25)
            groups.add(VGroup(t, ch, gain))
        groups.arrange(RIGHT, buff=1.6).move_to(DOWN * 0.1)
        yl = note(r"instructions per cycle, \ both threads together", font_size=20).next_to(groups, UP, buff=0.2)
        real = VGroup(
            label(r"Intel's Hyper-Threading (2002), \ IBM POWER5 (2004): \ two threads; \ POWER8 (2014): \ eight",
                  font_size=22, color=HIST),
            label("evaluate per-thread latency, fairness, energy and isolation separately",
                  font_size=22, color=NO),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "What does it bring? These are again numbers from the ideal scheduler. <bookmark mark='a'/> With four "
            "places, one program gets about two point seven instructions per cycle. Two together get about three "
            "point seven. <bookmark mark='b'/> With eight places, the gain is bigger still, for these two "
            "programs. <bookmark mark='c'/> So more gets done in total. But each of them may run slower than it "
            "would alone. And two programs that share a core can sometimes feel each other's timing. After "
            "Spectre, you know why that matters."
        ) as vo:
            self.play(FadeIn(head), FadeIn(yl))
            for mk, gr in zip("ab", groups):
                if mk != "a":
                    vo.wait_until(mk)
                self.play(FadeIn(gr[0]), FadeIn(gr[1][0]), GrowFromEdge(gr[1].bars[0], DOWN),
                          GrowFromEdge(gr[1].bars[1], DOWN), FadeIn(gr[1].vals), FadeIn(gr[1].names))
                self.play(FadeIn(gr[2]))
                if mk == "a":
                    vo.wait_until(mk)
            vo.wait_until("c")
            self.play(FadeIn(real))
        self.wait(0.3)
        self.clear_scene()
