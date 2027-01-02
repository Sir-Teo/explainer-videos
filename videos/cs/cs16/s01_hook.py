from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, big, load, mono, words)


class Hook(WatchScene):
    def construct(self):
        self.phonebook()
        self.ledger()
        self.title(PART)

    def phonebook(self):
        with self.voiceover(
            "Look for one name in a phone book with a million names. <bookmark mark='a'/> Start on page one and "
            "read every name. On average you will read half a million of them. <bookmark mark='b'/> Or open the "
            "book in the middle, see which half the name must be in, and throw the other half away. Do that "
            "again, and again. Twenty looks, and you have it. <bookmark mark='c'/> Now give the first reader a "
            "brain a thousand times faster. Five hundred thousand names feel like five hundred. Twenty looks "
            "still wins. <bookmark mark='d'/> A better idea can beat a better machine. How far does that go?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("book > magnifier"), r"one name among a million"),
                B.Panel(B.row(D.book(2.2), B.arrow(), B.say_(r'500{,}000', '#FF7A7A', 130), buff=0.7), r"read from page one"),
                B.Panel(B.row(D.book(2.2), B.arrow(), B.say_(r'20', '#4CD98A', 170), buff=0.7), r"halve it, and halve it again"),
                B.Panel(B.row(B.say_(r'500', '#FF7A7A', 130), B.say_(r'$>$'), B.say_(r'20', '#4CD98A', 170), buff=0.7), r"even at a thousand times the speed"),
                B.Panel(picture("bulb vs rocket"), r"a better idea, or a better machine?"),
            ])
        self.clear_scene()

    def ledger(self):
        d = load("hook")
        led = d["ledger"]
        head = label(r"Seven rows of better machines", font_size=36).to_edge(UP, buff=0.35)
        rows = led + [{"part": 16, "label": r"sort, then count"}, {"part": 17, "label": r"a hash table"}]
        tab = ledger_table(rows, shown=len(led), font_size=29, row_h=0.5, bar_width=5.0, label_width=5.4).move_to(DOWN * 0.1)
        best = min(r["seconds"] for r in led)
        cap = label(rf"the best so far: \ {human_time(best)} \ (four cores, \ Part 10)", font_size=32,
                    color=COST).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            "Count every word in thirty novels. <bookmark mark='a'/> For nine parts we've made the machine faster "
            "at it: a pipeline, out-of-order execution, caches and four cores; then a compiler, a type system and "
            "a runtime. These rows combine small measured runs with projections to all thirty novels. <bookmark "
            "mark='b'/> The best so far is about twelve seconds, on four cores. And all that time, the way we "
            "search for a word hasn't changed. What if we changed that instead?"
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.axis),
                      LaggedStart(*[FadeIn(r) for r in tab.rows], lag_ratio=0.10), run_time=1.6)
            vo.wait_until("a")
            self.play(Indicate(tab.rows[-1], color=COST))
            vo.wait_until("b")
            self.play(FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()
