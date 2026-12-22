from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs17.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, big, load, mono, words)


class Hook(WatchScene):
    def construct(self):
        self.ledger()
        self.dictionary()
        self.preview()
        self.title(PART)

    def ledger(self):
        d = load("hook")
        led = d["ledger"]
        head = label(r"Row 7 projection: \ sort, \ then count", font_size=36).to_edge(UP, buff=0.35)
        rows = led + [{"part": 17, "label": r"a hash table"}]
        tab = ledger_table(rows, shown=len(led), highlight=(len(led) - 1,), font_size=29, row_h=0.5, bar_width=5.0,
                           label_width=5.4).move_to(DOWN * 0.1)
        cap = label(rf"{human_time(d['v1_seconds'])} \ projected on one core: \ {big(d['v1_cmp'])} comparisons of words",
                    font_size=32, color=COST).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "How do you find one word among fifty-eight thousand, without looking through the others? <bookmark "
            "mark='a'/> Part 16 sorted the words first and then counted them, and brought the Job to about five "
            "seconds on one core. That's a projection, from full-corpus counts and a fitted model of the machine. "
            "<bookmark mark='b'/> It still cost just under a hundred million comparisons of words. But the Job "
            "never needed the words in order. It only needed to find each word's count."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.axis), FadeIn(tab.rows))
            vo.wait_until("a")
            self.play(Indicate(tab.rows[len(led) - 1], color=COST))
            vo.wait_until("b")
            self.play(FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()

    def dictionary(self):
        d = load("hook")
        head = label(r"What the Job really needs", font_size=36).to_edge(UP, buff=0.35)
        ops = VGroup(
            VGroup(mono("insert(word)", 26, CODE), label(r"a new word, \ with count 1", font_size=22, color=GREY_A)),
            VGroup(mono("find(word)", 26, CODE), label(r"is it there? \ where is its count?", font_size=22,
                                                        color=GREY_A)),
            VGroup(mono("count += 1", 26, CODE), label(r"once per word of the text", font_size=22, color=GREY_A)),
        )
        for o in ops:
            o.arrange(RIGHT, buff=0.6)
        ops.arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(head, DOWN, buff=0.6)
        nums = VGroup(
            label(rf"{words(d['words'])} lookup-or-insert attempts, \ {words(d['distinct'])} inserts", font_size=24, color=DATA),
            label(r"a \textbf{dictionary}: \ the most used abstract data type in computing", font_size=24,
                  color=HEAD),
            label(r"can each operation take constant time, \ whatever the size?", font_size=26, color=YES),
        ).arrange(DOWN, buff=0.3).next_to(ops, DOWN, buff=0.7)
        with self.voiceover(
            "Strip the Job to its operations. <bookmark mark='a'/> For each word, look for an entry; "
            "create it if absent, otherwise increment its count. <bookmark mark='b'/> This corpus has "
            "four million six hundred and nine thousand nine hundred and fifty-four word occurrences and "
            "fifty-seven thousand eight hundred and ninety-five distinct words. They give one "
            "lookup-or-insert attempt per occurrence, not that many successful finds plus separate "
            "inserts. <bookmark mark='c'/> A dictionary supports those keyed operations. <bookmark "
            "mark='d'/> We ask whether the table work can be constant under appropriate assumptions, "
            "while still paying to read and hash the characters."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(o, shift=RIGHT * 0.1) for o in ops], lag_ratio=0.4), run_time=2)
            for mk, n in zip("bcd", nums):
                vo.wait_until(mk)
                self.play(FadeIn(n))
        self.wait(0.3)
        self.clear_scene()

    def preview(self):
        with self.voiceover(
            "Here is where we are going. <bookmark mark='a'/> Hashing, which makes insert and find "
            "constant time on average, and the attack that breaks a careless hash function. <bookmark "
            "mark='b'/> Donald Knuth's first analysis of an algorithm, linear probing, checked against "
            "measurement. <bookmark mark='c'/> Balanced trees, which trade expectations for guarantees. "
            "<bookmark mark='d'/> Structures that are fast only on average over a sequence: splay trees, "
            "Fibonacci heaps and union–find. <bookmark mark='e'/> And the Job with a hash table: ledger "
            "row eight."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.magnifier(1.1), D.bookshelf(2.8), buff=0.9), r"how do you find one thing among millions?", HEAD),
                B.Panel(B.row(pix.mono("whale", DATA, 84), B.arrow(), pix.math("h", HEAD, 140), B.arrow(), pix.cells([""] * 6, color=DATA, lit=(4,), side=0.8), buff=0.4), r"hashing: jump straight to it", DATA),
                B.Panel(B.row(B.named(label(r"Knuth", font_size=84, color=CTRL), r"1963", GREY_A, 56), pix.cells([""] * 8, color=CTRL, lit=(2, 3, 4, 5), side=0.85), buff=0.9), r"linear probing, and the first analysis", CTRL),
                B.Panel(B.row(pix.tree(("8", ("4", "2", "6"), ("12", "10", "14")), dx=1.4, dy=1.15, color=LAM, r=0.42, size=44), B.pic("shield_check", 2.0), buff=0.9), r"balanced trees: a guarantee", LAM),
                B.Panel(B.bars([(1, "", "", YES), (1, "", "", YES), (4, "", "", NO), (1, "", "", YES), (1, "", "", YES), (1, "", "", YES)], 0.8, 0.3), r"cheap over a whole sequence", YES),
                B.Panel(B.row(D.bookshelf(2.6), B.arrow(), pix.cells([""] * 6, color=COST, lit=(1, 4), side=0.85), buff=0.7), r"and the Job, with a hash table", COST),
            ])
        self.clear_scene()

