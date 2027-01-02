from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs17.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, bar_chart, big, code,
                                   grid_table, load, mono, words)


class Job(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.program()
        self.counts()
        self.ledger()
        self.verdict()

    def way_in(self):
        with self.voiceover(
            "Thirty novels are on the table, with one chore: how often does each word appear? <bookmark "
            "mark='a'/> A patient clerk could look down a list for every single word. Or sort them all first, and "
            "count afterwards. <bookmark mark='b'/> Now give the clerk a wall of numbered hooks, and a rule that "
            "says which hook each word belongs on. <bookmark mark='c'/> Same books, same chore. How much sooner "
            "can the clerk go home?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bookshelf > ?"), r"how often does each word appear?"),
                B.Panel(picture("p1 > two_docs > hourglass"), r"down a list, every time"),
                B.Panel(B.row(B.say_(r'whale', '#5AC8FA', 90), B.arrow(), B.say_(r'17', '#FFD166', 120), B.arrow(), B.pic('hash', 1.9), buff=0.6), r"a rule says which hook"),
                B.Panel(picture("p1 > house"), r"how much sooner?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"The Job, \ hashed", r"How fast is constant time?", lit=(1953,), extra=((1953, r"Luhn's hash table"),), part=PART, said="Chapter fifteen. The Job, hashed.")

    def program(self):
        self.ask(r"The Job, version 2, with a hash table. \\ Against version 1's sort?", [r"slower", r"faster"], 1,
                 say="Version two of the Job uses a hash table. Faster or slower than sorting?",
                 reveal="Faster: expected constant time per word instead of n log n overall.")
        d = load("job")
        src = d["source"]
        k = next(i for i, l in enumerate(src) if l.startswith("fn count"))
        head = label(r"The Job v2, \ in the Pebble language", font_size=34).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(r"1. \ hash each word as its letters arrive: \ $h = (33h + c) \bmod 16{,}777{,}213$", font_size=21,
                  color=GREY_A),
            label(r"2. \ probe a table of entry numbers linearly from $h \bmod \mathit{cap}$; \ compare hash, \ "
                  r"length, \ then letters", font_size=21, color=DATA),
            label(r"3. \ a new word gets an entry; \ past half full, \ the table doubles and re-inserts by stored "
                  r"hash", font_size=21, color=LAM),
            label(r"4. \ entries are in first-occurrence order: \ the report is v0's, \ exactly", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).next_to(head, DOWN, buff=0.4)
        if steps.width > 12.8:
            steps.scale_to_fit_width(12.8)
        snippet = code(src[k:k + 12], size=15, color=CODE)
        if snippet.width > 12.0:
            snippet.scale_to_fit_width(12.0)
        snippet.next_to(steps, DOWN, buff=0.35)
        note_ = label(r"no bitwise operators in the Pebble language: \ a prime modulus instead of a mask; \ "
                      r"compiled by Part 13's compiler, \ checked on 48 passages", font_size=18,
                      color=GREY_B).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "Here is the Job rewritten around a hash table. <bookmark mark='a'/> As each letter arrives "
            "it is mixed into a hash: thirty-three times the hash so far, plus the letter, modulo a "
            "prime. The Pebble language has no bitwise operators, so a prime modulus does the mixing. "
            "<bookmark mark='b'/> At the end of a word, the table is probed linearly from the hash modulo"
            " its size. Each occupied slot names an entry; the stored hash is compared first, then the "
            "length, and only then the letters. <bookmark mark='c'/> A new word gets an entry, and when "
            "the table would pass half full it doubles and re-inserts every entry by its stored hash, "
            "Part 16's amortized doubling. <bookmark mark='d'/> Entries are created in order of first "
            "appearance, so the report, the twenty largest counts with ties to the earliest word, is "
            "exactly the output of version zero."
        ) as vo:
            self.play(FadeIn(head), FadeIn(snippet))
            for mk, s in zip("abcd", steps):
                vo.wait_until(mk)
                self.play(FadeIn(s))
            self.play(FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()

    def counts(self):
        d = load("job")
        f = d["features"]
        led = d["ledger"]
        head = label(r"Corpus events observed; \ instructions projected", font_size=34).to_edge(UP, buff=0.3)
        slots_per = (f["probes"] + f["new"]) / f["words"]
        tab = grid_table([r"on all thirty novels", r"the Job v1 \ (sort)", r"the Job v2 \ (hash)"], [
            [r"words", words(f["words"]), words(f["words"])],
            [r"word comparisons", big(load("hook")["v1_cmp"]), big(f["len_eq"])],
            [r"slots examined per word", r"---", f"{slots_per:.3f}"],
            [r"Pebble instructions (fitted)", big(led[7]["instructions"]), big(d["instructions"])],
        ], widths=[4.6, 3.2, 3.2], row_h=0.55, font_size=21, mono_cols=(),
            colors=[[WHITE, GREY_A, GREY_A], [WHITE, NO, YES], [WHITE, GREY_A, YES], [WHITE, NO, YES]]).next_to(
            head, DOWN, buff=0.55)
        cap = 64 * 2 ** f["grows"]
        pts = VGroup(
            label(rf"the table ends at {words(cap)} slots, \ {100 * f['new'] / cap:.0f}\% full: \ Knuth predicts 1.4 "
                  rf"probes for a random key, \ yet we see {slots_per:.2f}", font_size=20, color=GREY_A),
            label(r"fixed hash + frequency-weighted stream; \ not a random-key guarantee", font_size=20, color=YES),
            label(rf"instructions: \ a least-squares model in {d['n_features']} counted events, \ fitted on "
                  rf"{d['n_train']} passages, \ within {100 * d['held_err']:.3f}\% on {d['n_held']} more", font_size=19,
                  color=GREY_B),
        ).arrange(DOWN, buff=0.18).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "How much work is left? <bookmark mark='a'/> We ran this method on all thirty novels, and its report "
            "matches the original exactly. The table shows how many words were read and compared, and how many "
            "slots were looked at. <bookmark mark='b'/> It looks at fewer slots per word than Knuth's formula "
            "suggests. That's a fact about these books and this hash, and it isn't a promise for random keys. "
            "<bookmark mark='c'/> The bottom row is an estimate. We ran thirty-six passages on our own machine, "
            "fitted a formula for the number of instructions, and tested it on twelve more. The errors are on "
            "screen. Then we stretched the formula to the whole corpus, which is much longer than any passage it "
            "learned from."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(pts[:2]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()


    def ledger(self):
        d = load("job")
        led = d["ledger"]
        head = label(r"Ledger row 8: \ unexecuted corpus projection", font_size=36).to_edge(UP, buff=0.35)
        tab = ledger_table(led, shown=len(led), highlight=(len(led) - 1,), font_size=21, row_h=0.42,
                           label_width=4.8).move_to(DOWN * 0.2)
        cap = VGroup(
            label(rf"a hash table: \ {human_time(d['seconds'])} \ projected on one core", font_size=24, color=COST),
            label(rf"{d['speedup_vs_row7']:.1f}$\times$ the sort; \ {d['speedup_vs_row5']:.0f}$\times$ the same core "
                  rf"searching a list; \ {d['speedup_vs_row4']:.0f}$\times$ four cores", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "So here is the new row in the ledger. <bookmark mark='a'/> Its time is an estimate. It's pieced "
            "together from the counts on all thirty novels, the fitted instructions, the speed of three passages "
            "on our processor, and a partial trace of its caches. The full job was never run there. <bookmark "
            "mark='b'/> These ratios compare it with the earlier rows, which are estimates too. They show what a "
            "better algorithm could be worth, with the uncertainty that comes with that."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.axis), FadeIn(tab.rows[:-1]))
            vo.wait_until("a")
            self.play(FadeIn(tab.rows[-1]), FadeIn(cap[0]))
            vo.wait_until("b")
            self.play(FadeIn(cap[1]))
        self.wait(0.3)
        self.clear_scene()

    def verdict(self):
        d = load("job")
        led = d["ledger"]
        head = label(r"Silicon against thinking", font_size=36).to_edge(UP, buff=0.35)
        hw = d["hardware_gain"]
        alg = d["algorithm_gain"]
        ch = bar_chart([hw, alg], [r"rows 0 $\to$ 4: \ hardware \ (Parts 6--10)",
                                   r"rows 5 $\to$ 8: \ algorithms \ (Parts 16--17)"], [GREY_A, YES], height=3.4,
                       bar_w=1.6, gap=2.4, fmt_=lambda v: rf"{v:.0f}$\times$", font_size=22).move_to(DOWN * 0.2)
        pts = VGroup(
            label(r"the same corpus, \ the same answer; \ the hardware rows built a new machine each time, \ the last "
                  r"with four cores",
                  font_size=21, color=GREY_A),
            label(r"algorithm and hardware bars use different baselines; \ model uncertainty carries forward", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Which helped more, better machines or better ideas? <bookmark mark='a'/> The first bar is what "
            "several generations of hardware gained on this job. <bookmark mark='b'/> The second is what two "
            "better algorithms gained, on a single core. They start from different places, so don't multiply "
            "them. <bookmark mark='c'/> The lesson is in the kind of work. Searching a list for every word is an "
            "enormous amount of looking, and a dictionary makes nearly all of it disappear."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ch[0]), FadeIn(ch.names))
            vo.wait_until("a")
            self.play(GrowFromEdge(ch.bars[0], DOWN), FadeIn(ch.vals[0]))
            vo.wait_until("b")
            self.play(GrowFromEdge(ch.bars[1], DOWN), FadeIn(ch.vals[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts))
        self.wait(0.3)
        self.clear_scene()
