from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, OooChart, bar_chart,
                                  box, fmt, load, mono, phase_legend)


class Memory(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.problem()
        self.queues()
        self.violation()
        self.job()

    def way_in(self):
        with self.voiceover(
            "Your flatmate rings. They've moved the spare key to... and the line goes dead. <bookmark mark='a'/> "
            "You're standing by the old hiding place. The key may well still be there. <bookmark mark='b'/> You "
            "could wait for them to ring back. Or you could look now, and risk picking up the wrong key. "
            "<bookmark mark='c'/> A program does this to a processor all the time: I'm about to change something, "
            "and I'll tell you later what it was."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.phone(2.4), pix.cross(1.2), B.pic('key', 1.1), buff=0.8), r"the key is now in..."),
                B.Panel(B.row(D.person(2.2), pix.box('', '#FFD166', 50, w=2.0, h=1.4), B.pic('key', 0.9), B.say_(r'?', '#FFD166', 130), buff=0.5), r"is it still in the old place?"),
                B.Panel(B.row(B.pic('hourglass', 2.2), B.say_(r'or', GREY_A, 80), B.pic('hand', 2.2), buff=0.9), r"wait, or take a chance"),
                B.Panel(B.row(pix.mono('sw', '#FF7A7A', 110), B.arrow(), B.say_(r'?', '#FFD166', 160), D.chip(2.0), buff=0.7), r"where? I'll tell you later"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Loads, \ stores, \ and their order", r"When may a load overtake a store?", lit=(1997, 1998), extra=((1997, r"Moshovos: \ dependence prediction"),
                                                     (1998, r"store sets; \ the Alpha 21264")), part=PART, said="Chapter eight. Loads, stores, and their order.")

    # ------------------------------------------------------------------
    def problem(self):
        head = label(r"Registers are renamed early; \ memory addresses are known late", font_size=32).to_edge(
            UP, buff=0.4)
        code = VGroup(mono("sw   a4, 0(a3)     # where? a3 is still being computed", 22),
                      mono("lw   a5, 4(s0)     # s0 is known: the load could go now", 22)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.25).move_to(UP * 1.0)
        q = VGroup(
            label("overlapping byte ranges: \\ preserve the older store value",
                  font_size=24, color=NO),
            label("disjoint byte ranges: \\ this dependency is absent; \\ other rules remain", font_size=24, color=YES),
            label(r"the machine cannot know which \ until the store's address is computed", font_size=24,
                  color=HEAD),
        ).arrange(DOWN, buff=0.25).move_to(DOWN * 0.9)
        with self.voiceover(
            
            "Registers were easy, because the name is written in the instruction. Memory isn't like that. "
            "<bookmark mark='a'/> The first line stores a number. But where? It's still working out the address. "
            "The second line wants to load, and it knows exactly where from. <bookmark mark='b'/> If it's the "
            "same place, the load must get the new number. <bookmark mark='c'/> If it's a different place, the "
            "load needn't have waited. <bookmark mark='d'/> And until the first address is known, nobody can say "
            "which. So the machine can wait. Or it can take a chance, and check later."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(code))
            vo.wait_until("a")
            for mk, x in zip("bcd", q):
                vo.wait_until(mk)
                self.play(FadeIn(x, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def queues(self):
        head = label(r"The load and store queues", font_size=36).to_edge(UP, buff=0.35)
        sq = VGroup(*[Rectangle(width=3.8, height=0.48, stroke_color=INF, stroke_width=1.5) for _ in range(5)]).arrange(
            DOWN, buff=0.04)
        entries = [("sw a4, 0(a3)", "address ?", NO), ("sw t1, 8(t0)", "0x1018 = 5", YES),
                   ("sw a1, 4(s0)", "0x2004 = 9", YES)]
        sq_t = VGroup()
        for k, (ins, st, c) in enumerate(entries):
            sq_t.add(VGroup(Text(ins, font="DejaVu Sans Mono", font_size=14, color=CODE),
                            Text(st, font="DejaVu Sans Mono", font_size=14, color=c)).arrange(RIGHT, buff=0.2).move_to(
                sq[k]))
        sqg = VGroup(label(r"store queue \ (oldest at top)", font_size=20, color=INF).next_to(sq, UP, buff=0.12), sq,
                     sq_t).move_to(LEFT * 3.2 + DOWN * 0.1)
        ld = box(3.0, 0.7, r"\texttt{lw a5, 4(s0)} \ \to \ \texttt{0x2004}", DATA, 20).move_to(RIGHT * 2.8 + UP * 1.4)
        arr = CurvedArrow(ld.get_left(), sq[2].get_right(), angle=0.5, color=YES, stroke_width=3)
        fw = label(r"store-to-load forwarding: \ 9, \ without touching memory", font_size=22, color=YES).next_to(
            ld, DOWN, buff=0.9)
        modes = VGroup(
            label(r"\textit{conservative}: \ wait while any older store's address is unknown", font_size=22,
                  color=GREY_A),
            label(r"\textit{speculative}: \ go anyway; \ check when the store's address arrives", font_size=22,
                  color=GREY_A),
            flush("load-PC wait table: \\ a simplified historical load-wait policy",
                  font_size=22, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "So the core keeps two lists: one of loads, and one of stores, in the order of the program. <bookmark "
            "mark='a'/> A store works out its address and its number early. But it only touches memory when it "
            "leaves the ring. If it's thrown out, memory never knew. <bookmark mark='b'/> A load looks up the "
            "list of stores before it. If one of them has just what it needs, it takes the number straight from "
            "there. <bookmark mark='c'/> And if an older store doesn't know its address yet? The careful way is "
            "to wait. The bold way is to go ahead and check later. Our core can also learn: a load that got it "
            "wrong before is made to wait next time."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(sqg))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(ld), Create(arr), FadeIn(fw))
            vo.wait_until("c")
            self.play(Indicate(sq_t[0], color=NO))
            self.play(LaggedStart(*[FadeIn(m) for m in modes], lag_ratio=0.4))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def violation(self):
        self.ask(r"A load runs before an older store \\ whose address isn't known yet. They turn out to match. Then...",
                 [r"the hardware had waited anyway", r"the load read stale data, and is squashed and replayed"], 1,
                 say="A load runs before an older store whose address isn't known yet. The addresses turn out to be the same. "
                     "What happens?",
                 reveal="The load read stale data. The core catches the conflict, squashes the load, and replays it.")
        d = load("memory")["demo"]
        head = label(r"Caught out: \ a memory-order violation", font_size=34).to_edge(UP, buff=0.25)
        tl = d["speculative"]["timeline"][6:]
        ch = OooChart(tl, cw=0.27, ch=0.38, label_width=2.6, label_size=15, c0=4).move_to(DOWN * 0.2 + LEFT * 0.4)
        leg = phase_legend(font_size=17).to_edge(DOWN, buff=0.15)
        notes = VGroup(
            label(r"the load runs early: \ reads 0 from memory", font_size=21, color=NO),
            label(r"the store's address arrives: \ \texttt{0x804}, \ the very word", font_size=21, color=INF),
            label(r"the load and everything after it: \ squashed, \ refetched", font_size=21, color=NO),
            label(r"run again: \ 77", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_corner(UR, buff=0.3).shift(DOWN * 0.6)
        tot = label(rf"speculative: \ {d['speculative']['cycles']} cycles; \ conservative: \ "
                    rf"{d['conservative']['cycles']}", font_size=22, color=HEAD).next_to(notes, DOWN, buff=0.3).align_to(
            notes, LEFT)
        left, right = max(b.get_right()[0] for b in ch.bars[6:9] if len(b)) + 0.35, ch.bars[9].get_left()[0] - 0.3
        said = VGroup(notes, tot)       # in the hole the squashed instructions leave
        said.scale(min(1.0, (right - left) / said.width)).move_to([left, ch.rows[8].get_center()[1] - 0.25, 0],
                                                                  aligned_edge=LEFT)
        with self.voiceover(
            "This recorded example makes the ordering mistake visible. <bookmark mark='a'/> A younger load executes "
            "before the older store's address is ready and reads zero from memory. <bookmark mark='b'/> The delayed "
            "address resolves to the same word, which the older store must write with seventy-seven. <bookmark "
            "mark='c'/> The model detects the overlapping younger load, squashes it and its dependents, and "
            "refetches. The corrected load obtains seventy-seven after the required older-store ordering is "
            "respected. In this recording the store retires before the replayed load starts; forwarding can satisfy "
            "other valid cases before a store retires. <bookmark mark='d'/> The speculative run takes thirty-five "
            "cycles and the conservative one twenty-nine. Speculation is not always faster: a wrong guess can cost "
            "more than the waiting it avoided."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ch.heads), FadeIn(leg),
                      LaggedStart(*[FadeIn(VGroup(ch.rows[i], ch.bars[i], ch.commits[i])) for i in range(6)],
                                  lag_ratio=0.1))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(ch.rows[6], ch.bars[6], ch.rows[7], ch.bars[7], ch.rows[8], ch.bars[8])),
                      FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Indicate(ch.rows[5], color=INF), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(VGroup(ch.rows[i], ch.bars[i], ch.commits[i])) for i in range(9, ch.n)],
                                  lag_ratio=0.2), FadeIn(notes[3]))
            self.play(FadeIn(tot))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def job(self):
        d = load("memory")
        r = d["rows"]
        with self.voiceover(
            
            "On the Job, it makes no difference at all. <bookmark mark='a'/> Wait, guess, or learn: all three "
            "take four hundred and thirty-seven thousand five hundred and eighty cycles. <bookmark mark='b'/> "
            "This chapter does about a hundred and fifty-five thousand loads, and only about five thousand "
            "stores. There's seldom a store to wait for. Another program could come out quite differently. That's "
            "why you measure."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.row(D.bookshelf(2.8), D.chip(1.9), buff=1.0), r"and on the Job?", HEAD),
                B.Panel(B.bars([(r[k]['cycles'], f"{r[k]['cycles']:,}".replace(",", "{,}"), n, c) for k, n, c in (('conservative', r"wait", GREY_B), ('speculative', r"guess", DATA), ('wait-table', r"learn", YES))], 2.0, 1.5), r"cycles: three policies, one result", GREY_A),
                B.Panel(B.bars([(d['loads'], f"{d['loads']:,}".replace(",", "{,}"), r"loads", INF), (d['stores'], f"{d['stores']:,}".replace(",", "{,}"), r"stores", HEAD)], 2.2, 2.0), r"few stores, and no gain in these runs", HEAD),
            ])
        self.clear_scene()
