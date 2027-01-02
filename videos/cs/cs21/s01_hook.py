from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (COST, CTRL, DATA, HEAD, LAM, NO, PART, YES, big, grid_table, load, mono, words)


class Hook(WatchScene):
    def construct(self):
        self.find()
        self.search()
        self.title(PART)

    def find(self):
        with self.voiceover(
            "You press two keys, type a word, and your computer finds it in a whole library of books. It takes a "
            "blink. <bookmark mark='a'/> Did it read every letter? <bookmark mark='b'/> It didn't. It skipped "
            "most of them, and it can still promise that it missed nothing. <bookmark mark='c'/> And that is the "
            "slow way. With a little work in advance, it can find the word by looking at hardly anything. How can "
            "you be sure about pages you never read?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("magnifier > bookshelf"), r"one word, in a whole library"),
                B.Panel(picture("eye > ?"), r"did it read every letter?"),
                B.Panel(picture("!eye"), r"it skipped most of them"),
                B.Panel(picture("bookshelf > folder"), r"and there is a faster way still"),
            ])
        self.clear_scene()

    def search(self):
        d = load("hook")
        head = label(rf"Find \texttt{{{d['pattern']}}} \ in 25 MB of novels", font_size=36).to_edge(UP, buff=0.35)
        rows = [
            [r"compare at every position", words(d["naive_cmp"]), r"chapter 1"],
            [r"Knuth--Morris--Pratt: \ never look back", words(d["kmp_cmp"]), r"chapter 3"],
            [r"Boyer--Moore: \ skip ahead", words(d["bm_cmp"]), r"chapter 4"],
            [r"FM-index: \ search the transformed text", rf"{d['fm_ranks']} \ (rank queries)", r"chapter 9"],
        ]
        tab = grid_table([r"method", 'query work', r""], rows, widths=[6.0, 3.6, 1.8], row_h=0.6, font_size=22,
                         mono_cols=(), colors=[[NO] * 3, [DATA] * 3, [LAM] * 3, [YES] * 3]).next_to(head, DOWN, buff=0.5)
        tab.set_x(0)
        res = label(rf"{d['hits']} occurrences; \ the index answers in {d['t_fm'] * 1000:.2f} ms, \ after building it once",
                    font_size=22, color=HEAD).to_edge(DOWN, buff=0.7)
        with self.voiceover(
            f"Queequeg, the harpooner of Moby-Dick. Where does his name appear in the thirty novels, twenty-five megabytes of text? <bookmark mark='a'/> The obvious method compares the name against the text at every position: about twenty-five million character comparisons, roughly one per character. <bookmark mark='b'/> Knuth, Morris and Pratt's algorithm guarantees it never needs more than two per character, and never looks back. <bookmark mark='c'/> Boyer and Moore's algorithm looks at the end of the name first and skips ahead: three and a half million comparisons, seven times fewer. <bookmark mark='d'/> And an index built from a strange permutation of the text, the Burrows–Wheeler transform, counts with sixteen rank requests. A rank request can do more work than one character comparison; the index build and locating all positions are separate costs. <bookmark mark='e'/> All four agree on the count: {d['hits']} occurrences."
        ) as vo:
            B.meanwhile(self, vo, "a", B.pair(D.bookshelf(), B.pic("whale"), B.say_("?", HEAD), h=2.6, w=3.6),
                        r"where, in twenty-five megabytes?", HEAD, also=(FadeIn(head),))
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), run_time=0.4)
            for mk, r in zip("abcd", tab.cells[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(VGroup(*r), shift=RIGHT * 0.1))
            vo.wait_until("e")
            self.play(FadeIn(res))
        self.wait(0.3)
        self.clear_scene()
