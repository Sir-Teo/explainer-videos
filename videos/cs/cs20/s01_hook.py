from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (COST, CTRL, DATA, HEAD, LAM, NO, PART, YES, big, grid_table, load, mono, words)


class Hook(WatchScene):
    def construct(self):
        self.kilobytes()
        self.coins()
        self.title(PART)

    def kilobytes(self):
        d = load("job")
        head = label(r"The top words of thirty novels, \ twice", font_size=36).to_edge(UP, buff=0.35)
        rep = d["report"][:8]
        rows = [[w, words(c), words(c)] for w, c in rep]
        tab = grid_table([r"word", r"Part 17: \ every word kept", r"this part: \ a sketch"], rows,
                         widths=[1.8, 3.8, 3.8], row_h=0.38, font_size=20, mono_cols=(0,),
                         colors=[[DATA, GREY_A, YES]] * len(rows)).next_to(head, DOWN, buff=0.4)
        tab.set_x(0)
        dots = label(r"\dots \ all twenty words, \ all twenty counts, \ identical", font_size=20, color=GREY_A
                     ).next_to(tab, DOWN, buff=0.2)
        mem = VGroup(
            label(rf"{d['v2_bytes'] / 1e6:.1f} MB", font_size=34, color=NO),
            label(r"against", font_size=22, color=GREY_A),
            label(rf"{d['v3_bytes'] / 1000:.1f} KB", font_size=34, color=YES),
        ).arrange(RIGHT, buff=0.5).next_to(dots, DOWN, buff=0.45)
        how = label('a sketch and 32 candidate words; the whole vocabulary is not retained', font_size=24, color=HEAD
                    ).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            (
            "Here are the most common words in the thirty novels, counted twice. <bookmark mark='a'/> On the left, "
            "Part 17's exact hash-table program. On the right, this part's sketch with thirty-two retained word "
            'candidates. For this corpus and fixed hash seed, all twenty words and counts agree. <bookmark '
            "mark='b'/> The modeled data structures shrink from almost two megabytes to about eighteen and a half "
            "decimal kilobytes. These are program data, not total process memory. <bookmark mark='c'/> The sketch "
            'does not keep the whole vocabulary. Hash collisions can change its answer. By the end we will measure '
            'how often the complete answer survives a sweep of twenty hash seeds.'
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2), FadeIn(dots))
            vo.wait_until("b")
            self.play(FadeIn(mem))
            vo.wait_until("c")
            self.play(FadeIn(how))
        self.wait(0.3)
        self.clear_scene()

    def coins(self):
        k = load("karger")
        def cut():
            at = {"a": (0, 0.9), "b": (0, -0.9), "c": (1.5, 0), "d": (4.3, 0), "e": (5.8, 0.9), "f": (5.8, -0.9)}
            return pix.graph(at, ["ab", "ac", "bc", "cd", "de", "df", "ef"], names={k: "" for k in at}, hot=["cd"], hue=NO, colors={"d": YES, "e": YES, "f": YES}, r=0.34)
        with self.voiceover(
            (
            "That is the theme of this part: a coin flip can stand in for cleverness. <bookmark mark='a'/> With "
            'exact arithmetic we can check a claimed matrix product with a quadratic number of arithmetic '
            "operations. <bookmark mark='b'/> We can find a network's minimum cut by contracting random edges. "
            "<bookmark mark='c'/> We can rapidly reject composite three-hundred-digit numbers and generate probable "
            "primes, useful for the RSA construction in Part 30. <bookmark mark='d'/> And we can estimate stream "
            'statistics using much less storage. The mathematical guarantees depend on the stated randomness model; '
            'the fixed hash implementations also need empirical checks.'
        )
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.coin(1.5), label("=", font_size=130), B.pic("light_bulb", 2.8), buff=0.9), r"a coin flip can stand in for cleverness", HEAD),
                B.Panel(B.row(pix.math(r"A \cdot B \stackrel{?}{=} C", DATA, 170), pix.math(r"n^2", YES, 150), buff=1.2), r"check a product without redoing it", DATA),
                B.Panel(cut(), r"find a network's weakest point", LAM),
                B.Panel(B.row(pix.mono("29384...70237", CTRL, 70), B.arrow(), pix.box(r"prime?", YES, 64), buff=0.6), r"primes with three hundred digits", YES),
                B.Panel(B.row(B.pic("stream", 2.6), B.arrow(), pix.cells([""] * 4, color=HEAD, side=0.9), buff=0.8), r"a whole stream, in a few counters", HEAD),
            ])
        self.clear_scene()

