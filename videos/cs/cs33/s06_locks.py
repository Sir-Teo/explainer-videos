from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs33.common import (BG, COST, HEAD, KERN, LAM, NO, PART, T0C, T1C, YES, curve, fit_right,
                                   grid_table, load, mono)

KC = {"tas": NO, "ttas": COST, "backoff": LAM, "ticket": HEAD, "mcs": YES}


class Locks(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.designs()
        self.mcs()
        self.sim()
        self.machine()

    def way_in(self):
        with self.voiceover(
            "At a campsite, forty people want the one shower. <bookmark mark='a'/> They can all keep rattling the "
            "door. <bookmark mark='b'/> Hand out numbers, and nobody rattles. But every time the door opens, "
            "forty heads look up. <bookmark mark='c'/> Or let each person tap the next one on the shoulder. Then "
            "only two people move. Cores waiting for a lock have the same three choices."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.people(40, h=0.5, cols=10), B.arrow(), B.door(), buff=0.7), r"forty people, one shower"),
                B.Panel(picture("hand*9 > door"), r"everyone rattles the door"),
                B.Panel(picture("ticket*4 > eye"), r"numbers: everyone looks up"),
                B.Panel(picture("p1 > p1"), r"or one tap on the shoulder"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Hardware locks", r"What does a lock cost when many cores want it?", lit=(1990, 1991), extra=((1990, r"Anderson: \ backoff"),
                                                     (1991, r"Mellor-Crummey and Scott: \ MCS")), part=PART, said="Chapter five. Hardware locks.")

    def designs(self):
        with self.voiceover(
            
            "Real locks use one atomic instruction, such as test-and-set. It writes a one and returns the old "
            "value, and nothing can come between. <bookmark mark='a'/> The simplest lock tries that again and "
            "again. Everyone rattles the door. Each try is a write, so the cache line with the lock in it bounces "
            "from core to core. <bookmark mark='b'/> A better one just looks, which a core can do in its own "
            "cache, and tries only when the lock seems free. But at each release, every waiter looks up and "
            "rushes at once. <bookmark mark='c'/> The ticket lock hands out numbers, with an instruction called "
            "fetch-and-add. It's fair. But each release still disturbs everybody's copy. <bookmark mark='d'/> The "
            "MCS lock, from 1991, makes a queue. Each waiter watches a flag of its own, and gets its own tap on "
            "the shoulder. <bookmark mark='e'/> In every case, what you pay for is traffic between the cores."
        ) as vo:
            B.storyboard(self, vo, ["a", "b", "But at each release", "c", "d", "e"], [
                B.Panel(B.row(B.pic("lock"), B.named(B.pair(B.say_(r"1", "#5AC8FA")), r"atomic instruction", size=40), buff=0.9), r"the hardware's help"),
                B.Panel(B.pair(D.chip(1.4), pix.cells(["1"], lit=(0,), side=1.2), D.chip(1.4, "#5BA8FF"), B.pic("repeat"), h=1.9, w=2.4), r"everyone writes: the line bounces"),
                B.Panel(B.pair(B.pic("eye"), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"just look, until it seems free"),
                B.Panel(B.pair(B.pic("explosion"), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"then everyone rushes at once"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"42", "#FF9F43")), r"your number", size=40), B.pic("clock"), buff=0.9), r"take a number, and wait your turn"),
                B.Panel(pix.graph({"1": (0, 0), "2": (2, 0), "3": (4, 0)}, ["12", "23"], directed=True, lit=("1",)), r"stand in line, each with a private bell"),
                B.Panel(B.pair(D.chip(1.6), D.truck(2.6), D.chip(1.6, "#5BA8FF"), h=2.2, w=3.0, buff=0.6), r"the real cost: traffic between cores"),
            ])
        self.clear_scene()

    def mcs(self):
        head = label(r"The MCS lock: \ waiters in a queue", font_size=34).to_edge(UP, buff=0.3)
        nodes = VGroup()
        cols = (YES, T0C, T1C, LAM)
        names = (r"holder", r"waiter 1", r"waiter 2", r"waiter 3")
        for k, (nm, c) in enumerate(zip(names, cols)):
            r = RoundedRectangle(width=2.1, height=1.3, corner_radius=0.1, stroke_color=c, stroke_width=2,
                                 fill_color=BG, fill_opacity=1)
            t = label(nm, font_size=19, color=c).next_to(r.get_top(), DOWN, buff=0.1)
            f = mono("locked = 0" if k == 0 else "locked = 1", 16, WHITE).move_to(r).shift(DOWN * 0.1)
            nx = mono("next ->", 16, GREY_B).next_to(f, DOWN, buff=0.08)
            nodes.add(VGroup(r, t, f, nx))
        nodes.arrange(RIGHT, buff=0.7).move_to([0, 0.8, 0])
        links = VGroup(*[Arrow(nodes[i].get_right(), nodes[i + 1].get_left(), buff=0.05, color=GREY_B,
                               stroke_width=2) for i in range(3)])
        tail = VGroup(mono("tail", 20, HEAD))
        tail.next_to(nodes[3], UP, buff=0.6)
        ta = Arrow(tail.get_bottom(), nodes[3].get_top(), buff=0.05, color=HEAD, stroke_width=2)
        spins = VGroup(*[CurvedArrow(nodes[i].get_bottom() + LEFT * 0.4, nodes[i].get_bottom() + RIGHT * 0.4,
                                     angle=2.5, color=cols[i], stroke_width=2) for i in (1, 2, 3)])
        lines = VGroup(
            label(r"to wait: \ swap yourself into \texttt{tail}, \ link behind the old tail, \ spin on your own "
                  r"\texttt{locked}", font_size=21, color=WHITE),
            label(r"to release: \ write \texttt{locked = 0} in your successor's node: \ one line, \ one cache",
                  font_size=21, color=YES),
            label(r"used in Linux's queued spinlocks \ (qspinlock, \ 2015) \ and Java's locks", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Here is the MCS queue. <bookmark mark='a'/> Each thread brings its own little node, with a locked flag and "
            "a next pointer. To wait, it swaps its node into the shared tail pointer, with one atomic exchange, and "
            "links itself behind the thread that was the tail. <bookmark mark='b'/> Then it spins on its own flag, "
            "which lives in its own cache line, so the spinning makes no traffic at all. <bookmark mark='c'/> To "
            "release, the holder writes zero into its successor's flag: one line, moved to one cache. The waiters are "
            "served in order. <bookmark mark='d'/> Linux's queued spinlocks, since 2015, are built on this idea."
        ) as vo:
            self.play(FadeIn(head), FadeIn(nodes[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(n) for n in nodes[1:]], lag_ratio=0.3), Create(links), FadeIn(tail),
                      GrowArrow(ta), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(Create(spins))
            vo.wait_until("c")
            self.play(nodes[1][2].animate.become(mono("locked = 0", 16, YES).move_to(nodes[1][2])), FadeIn(lines[1]))
            vo.wait_until("d")
            self.play(FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()

    def sim(self):
        self.ask(r"A test-and-set spinlock. Bus traffic per handoff \\ as more threads wait:",
                 [r"stays the same", r"grows with the waiters"], 1,
                 say="Threads spin on a test-and-set lock. As more of them wait, what happens to bus traffic per handoff?",
                 reveal="It grows with every waiter. A queue lock keeps it constant.")
        d = load("lockssim")
        head = label(r"Coherence traffic per handoff, \ simulated", font_size=34).to_edge(UP, buff=0.3)
        rows = d["rows"]
        cores = sorted({r["cores"] for r in rows})
        ax = Axes(x_range=[1, 5.2, 1], y_range=[0, 2.0, 0.5], x_length=6.2, y_length=3.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=1.1).shift(DOWN * 0.3)
        xt = VGroup(*[label(str(c), font_size=16, color=GREY_A).next_to(ax.c2p(math.log2(c), 0), DOWN, buff=0.08)
                      for c in cores])
        yt = VGroup(*[label(str(v), font_size=15, color=GREY_A).next_to(ax.c2p(1, math.log10(v)), LEFT, buff=0.08)
                      for v in (1, 3, 10, 30, 100)])
        xl = label(r"cores", font_size=17, color=GREY_A).next_to(xt, DOWN, buff=0.1)
        yl = label(r"bus transactions per acquisition \ (log)", font_size=17, color=GREY_A).next_to(
            ax, UP, buff=0.1).align_to(ax, LEFT)
        cvs = VGroup()
        keys = VGroup()
        for kind in ("tas", "ttas", "ticket", "mcs"):
            rr = [r for r in rows if r["kind"] == kind]
            cvs.add(curve(ax, [math.log2(r["cores"]) for r in rr], [math.log10(r["bus_per_acq"]) for r in rr],
                          KC[kind]))
            keys.add(label(kind.upper() if kind != "ticket" else r"ticket", font_size=17, color=KC[kind]).next_to(
                ax.c2p(math.log2(rr[-1]["cores"]), math.log10(rr[-1]["bus_per_acq"])), RIGHT, buff=0.1))
        at32 = {r["kind"]: r for r in rows if r["cores"] == 32}
        notes = VGroup(
            flush(r"Part 10's MESI caches; \ one bus, \\ 8 cycles per transaction", font_size=19, color=WHITE),
            flush(rf"32 cores: \ TAS {at32['tas']['bus_per_acq']:.0f}, \ TTAS {at32['ttas']['bus_per_acq']:.0f}, \\ "
                  rf"ticket {at32['ticket']['bus_per_acq']:.0f}, \ MCS {at32['mcs']['bus_per_acq']:.0f} \ "
                  rf"transactions", font_size=19, color=HEAD),
            flush(rf"time per handoff: \ TAS {at32['tas']['cycles_per_acq']:.0f} cycles, \\ MCS "
                  rf"{at32['mcs']['cycles_per_acq']:.0f}", font_size=19, color=YES),
            flush(rf"fairness \ (least / most served): \\ TAS {at32['tas']['fair']:.2f}, \ MCS "
                  rf"{at32['mcs']['fair']:.2f}", font_size=19, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(ax, RIGHT, buff=0.8).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            "We put these locks on Part 10's simulated caches, with a single bus that each transaction occupies for "
            "eight cycles, and counted. <bookmark mark='a'/> With test-and-set, the traffic per handoff grows with the "
            "number of cores, about two transactions per waiting core. <bookmark mark='b'/> Test and test-and-set is "
            "a little better, and the ticket lock better again, but both still grow linearly. <bookmark mark='c'/> The "
            "MCS lock stays flat at about seven, whatever the number of cores. <bookmark mark='d'/> With thirty-two "
            "cores, a test-and-set handoff takes over five hundred cycles, and MCS under sixty. And MCS serves the "
            "waiters in order, while test-and-set lets some cores win far more often than others."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(Create(cvs[0]), FadeIn(keys[0]))
            vo.wait_until("b")
            self.play(Create(cvs[1]), FadeIn(keys[1]), Create(cvs[2]), FadeIn(keys[2]), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(Create(cvs[3]), FadeIn(keys[3]))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]), FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def machine(self):
        d = load("locksc")
        head = label(rf"On this machine: \ {d['cores']} cores", font_size=36).to_edge(UP, buff=0.3)
        by = {(r["kind"], r["threads"]): r for r in d["rows"]}
        rows = []
        for kind, nm in (("tas", r"test-and-set"), ("ttas", r"test and test-and-set"), ("ticket", r"ticket"),
                         ("mcs", r"MCS"), ("mutex", r"\texttt{pthread\_mutex}")):
            rows.append([nm] + [f"{by[(kind, t)]['ns']:.0f}" for t in (1, 2, 4)] + [f"{by[(kind, 4)]['fair']:.2f}"])
        tab = grid_table([r"lock", r"1 thread", r"2 threads", r"4 threads", r"fairness, \ 4"], rows,
                         widths=[4.0, 1.8, 1.8, 1.8, 2.2], row_h=0.5, font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.45)
        sub = label(r"nanoseconds per acquisition, \ a one-line critical section, \ best of three half-second runs",
                    font_size=18, color=GREY_A).next_to(tab, UP, buff=0.12)
        lines = VGroup(
            label(r"alone, \ the simplest lock is fastest: \ 7 ns; \ MCS pays for its queue", font_size=21,
                  color=WHITE),
            label(r"contended, \ every lock is 10 to 30 times slower: \ the line must move between cores", font_size=21,
                  color=NO),
            label(r"\texttt{pthread\_mutex} spins briefly, \ then sleeps in the kernel \ (a futex): \ the best here "
                  r"at 4", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.15).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            "And on this machine, which has four cores. <bookmark mark='a'/> Uncontended, the simplest lock is the "
            "fastest, seven nanoseconds, and MCS pays for its queue. <bookmark mark='b'/> With two or four threads "
            "fighting over one lock, everything is ten to thirty times slower, because the lock's cache line has to "
            "travel between cores on every handoff. With only four cores, MCS's advantage cannot show. <bookmark "
            "mark='c'/> The library mutex does best under contention here: it spins briefly, and then asks the kernel "
            "to put the thread to sleep, using Linux's fast user-space mutex, the futex."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sub), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2))
            for mk, ln in zip("abc", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()
