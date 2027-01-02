from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, OooChart, bar_chart,
                                  box, fmt, load, mono, phase_legend)


class Speculate(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.idea()
        self.recorded()
        self.numbers()

    def way_in(self):
        with self.voiceover(
            "On election night in 1948 the Chicago Tribune had to go to press before the votes were counted. So "
            "it printed a guess: Dewey Defeats Truman. <bookmark mark='a'/> Truman won. Two days later he held up "
            "that front page, with a very big grin. <bookmark mark='b'/> The guess wasn't the mistake. Sending it "
            "out was. <bookmark mark='c'/> Could you guess early, work on, and let nobody see until you're sure?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.newspaper(2.8), B.say_(r'1948', '#FFD166', 130), buff=0.9), r"``Dewey Defeats Truman''"),
                B.Panel(B.row(D.person(2.5), D.newspaper(2.2), pix.cross(1.2), buff=0.5), r"Truman won"),
                B.Panel(B.row(B.pic('dice', 2.0), pix.tick(1.0), D.newspaper(2.0), B.arrow(), B.people(4, '#8E9AAD', h=1.0, cols=2), pix.cross(1.0), buff=0.4), r"guessing is fine. publishing isn't"),
                B.Panel(B.row(B.pic('dice', 2.0), B.arrow(), B.pic('safe', 2.5), B.say_(r'?', '#FFD166', 130), buff=0.7), r"keep it in until you're sure"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Speculation", r"How does a machine run ahead of what it knows?", lit=(1995,), extra=((1995, r"Pentium Pro: \ 40 in flight"),), part=PART, said="Chapter seven. Speculation.")

    # ------------------------------------------------------------------
    def idea(self):
        def lanes(rows, w=0.62, h=0.42):
            # instructions as bars in time: each row is (start, length, colour)
            n = max(a + b for a, b, _ in rows)
            return VGroup(*[Rectangle(width=w * b, height=h, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([w * (a + b / 2 - n / 2), -0.58 * k, 0]) for k, (a, b, c) in enumerate(rows)])
        with self.voiceover(
            
            "Now put guessing and the ring together. <bookmark mark='a'/> At a branch, the machine guesses which "
            "way to go and keeps fetching. <bookmark mark='b'/> The instructions after it get registers, and they "
            "run as soon as their numbers are ready. <bookmark mark='c'/> But they can't leave the ring until the "
            "branch is settled. So nothing official happens on a guess. <bookmark mark='d'/> If the guess was "
            "wrong, throw the younger work away, put the register table back as it was, and fetch from the right "
            "place. Our simulator works the table out again from what's left. Real chips often keep a snapshot, "
            "and how long it takes depends on the chip."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("two_paths", 2.8), label("?", font_size=170, color=HEAD), buff=0.8), r"guess, run ahead, keep the receipts", HEAD),
                B.Panel(B.row(B.pic("dice", 2.0), B.arrow(), pix.box(r"taken", DATA, 66), B.arrow(), pix.over(*[pix.box("", DATA, 20, w=2.2, h=0.45) for _ in range(4)], buff=0.12), buff=0.5), r"follow the predicted path", DATA),
                B.Panel(lanes([(0, 7, HEAD), (1, 2, FUNC), (2, 3, FUNC), (3, 2, FUNC)]), r"younger work runs while the branch decides", FUNC),
                B.Panel(B.row(pix.cells((r"done", r"branch", r"done", r"done"), colors=[YES, HEAD, GREY_C, GREY_C], side=1.7, size=44), B.pic("lock", 2.0), buff=0.8), r"but nothing commits past it", YES),
                B.Panel(B.row(pix.cells((r"done", r"branch", r"", r""), colors=[YES, NO, GREY_D, GREY_D], side=1.7, size=44), B.pic("repeat", 1.9), buff=0.8), r"wrong: throw it away, and go back", NO),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def recorded(self):
        tl = load("rob")["scan"][:20]
        head = label(r"A wrong guess, \ recorded", font_size=36).to_edge(UP, buff=0.3)
        ch = OooChart(tl, cw=0.42, ch=0.29, label_width=2.6, label_size=13, show_fetch=True).move_to(DOWN * 0.15)
        leg = phase_legend(font_size=17, show_fetch=True).to_edge(DOWN, buff=0.15)
        bne = ch.rows[2]
        wrong = VGroup(*[ch.rows[i] for i, u in enumerate(tl) if u["squashed"]])
        k_res = tl[2]["t"][3]
        line = ch.column_line(k_res + 1, NO)
        notes = VGroup(
            flush(r"predicted: \ same length, \\ compare the letters", font_size=21, color=NO),
            flush(r"resolved: \ different length; \\ 11 displayed entries squashed", font_size=21, color=NO),
            label(r"refetched from \texttt{next}", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_corner(UR, buff=0.3).shift(DOWN * 1.4)
        pen = tl[13]["t"][1] - tl[2]["t"][1] if len(tl) > 13 else 0
        with self.voiceover(
            
            "Here's a wrong guess, recorded as it happened in our core. Grey is fetching. The other colours show "
            "waiting, running, done and made official. <bookmark mark='a'/> The machine guesses that the lengths "
            "match, and goes off to compare the letters. <bookmark mark='b'/> These eleven instructions are on "
            "the wrong path. Some ran. Some only waited. <bookmark mark='c'/> Then the branch is settled. The "
            "lengths are different. All eleven are thrown out, and not one of them ever counted. <bookmark "
            "mark='d'/> From the branch coming in to the right path coming in takes about eight cycles. That's "
            "this branch, on this core. Others cost more, or less."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ch.heads), FadeIn(leg), LaggedStart(*[FadeIn(r) for r in ch.rows[:3]]),
                      *[FadeIn(VGroup(ch.bars[i], ch.commits[i])) for i in range(2)])
            vo.wait_until("a")
            self.play(FadeIn(VGroup(ch.bars[2], ch.commits[2])), Indicate(bne, color=NO), FadeIn(notes[0]))
            vo.wait_until("b")
            idx = [i for i, u in enumerate(tl) if u["squashed"]]
            self.play(LaggedStart(*[FadeIn(VGroup(ch.rows[i], ch.bars[i])) for i in idx], lag_ratio=0.1))
            vo.wait_until("c")
            self.play(Create(line), FadeIn(notes[1]))
            vo.wait_until("d")
            rest = [i for i in range(len(tl)) if not tl[i]["squashed"] and i > 2]
            self.play(LaggedStart(*[FadeIn(VGroup(ch.rows[i], ch.bars[i], ch.commits[i])) for i in rest],
                                  lag_ratio=0.15), FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def numbers(self):
        self.ask(r"Branch prediction improves from 90\% to 99\%. \\ The cycles lost to mispredictions fall by about...",
                 [r"10\%", r"90\%"], 1,
                 say="Prediction improves from ninety to ninety-nine percent right. How much do mispredictions cost now?",
                 reveal="Ninety percent less: one miss in a hundred instead of ten. That's why the last few percent matter.")
        d = load("speculate")["rows"]
        head = label(r"The Job's first chapter, \ with four predictors", font_size=34).to_edge(UP, buff=0.3)
        keys = ["always taken", "2-bit", "tournament", "perfect"]
        vals = [d[k]["ipc"] for k in keys]
        ch = bar_chart(vals, [r"always taken", r"2-bit", r"tournament", r"oracle-assisted"], [NO, CTRL, DATA, YES],
                       height=3.0, bar_w=1.05, gap=0.9, font_size=22).move_to(LEFT * 2.1 + DOWN * 0.1)
        yl = note(r"instructions per cycle", font_size=20).next_to(ch, UP, buff=0.3).align_to(ch, LEFT)
        t = d["tournament"]
        n = t["committed"]
        stats = VGroup(
            label(rf"tournament: \ {t['stats']['mispredicts']:,} branch redirects", font_size=22, color=DATA),
            label(rf"{t['stats']['squashed']:,} renamed entries squashed", font_size=22, color=NO),
            label(rf"= {100 * (t['stats']['squashed'] / n):.0f}\% of retired count; \ not executed work", font_size=22, color=NO),
            label(rf"{t['stats']['wrong_path_loads']:,} loads on wrong paths", font_size=22, color=INF),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.5).shift(UP * 0.3)
        with self.voiceover(
            
            "How much does a good guess matter? Here is one chapter on four versions of our core. <bookmark "
            "mark='a'/> Always guess taken, and it finishes about zero point six nine instructions per cycle. "
            "<bookmark mark='b'/> With two-bit counters it's about one point eight seven. With a tournament, one "
            "point eight nine. <bookmark mark='c'/> Tell it the answers in advance, and it gets to about three "
            "point one six. Even then it had to go back three times. <bookmark mark='d'/> The tournament version "
            "guessed wrong twenty-two thousand two hundred and ninety-six times. It threw away about a quarter of "
            "a million instructions, or thirty-one for every hundred that counted. Many of those never ran. But "
            "nearly twenty-nine thousand loads did, on the wrong path. Remember those."
        ) as vo:
            self.play(FadeIn(head), FadeIn(yl), FadeIn(ch[0]))
            for mk, ks in (("a", [0]), ("b", [1, 2]), ("c", [3])):
                if mk != "a":
                    vo.wait_until(mk)
                self.play(*[GrowFromEdge(ch.bars[k], DOWN) for k in ks], *[FadeIn(ch.vals[k]) for k in ks],
                          *[FadeIn(ch.names[k]) for k in ks])
                if mk == "a":
                    vo.wait_until(mk)
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(s) for s in stats], lag_ratio=0.4))
        self.wait(0.3)
        self.clear_scene()
