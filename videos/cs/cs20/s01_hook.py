from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (COST, CTRL, DATA, HEAD, LAM, NO, PART, YES, big, grid_table, load, mono, words)


class Hook(WatchScene):
    def construct(self):
        self.notes()
        self.kilobytes()
        self.title(PART)

    def notes(self):
        with self.voiceover(
            "Somebody is going to read you thirty novels, one word at a time, and never repeat a word. At the end "
            "they will ask for the twenty commonest words, and how often each one came. <bookmark mark='a'/> The "
            "catch is that you may keep only a few pages of notes. There isn't room to write down every word you "
            "hear, or even every different one. <bookmark mark='b'/> You have to start forgetting before you know "
            "what matters. <bookmark mark='c'/> It sounds impossible. Big websites do something like it all day."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bookshelf > speech"), r"thirty novels, one word at a time"),
                B.Panel(picture("napkin"), r"a few pages of notes, no more"),
                B.Panel(picture("brain > ?"), r"what is safe to forget?"),
                B.Panel(picture("stream"), r"websites do this all day"),
            ])
        self.clear_scene()

    def kilobytes(self):
        d = load("job")
        head = label(r"The top words of thirty novels, \ twice", font_size=36).to_edge(UP, buff=0.35)
        rep = d["report"][:6]
        rows = [[w, words(c), words(c)] for w, c in rep]
        tab = grid_table([r"word", r"Part 17: \ every word kept", r"this part: \ a sketch"], rows,
                         widths=[2.2, 4.9, 4.9], row_h=0.5, font_size=30, mono_cols=(0,),
                         colors=[[DATA, GREY_A, YES]] * len(rows)).next_to(head, DOWN, buff=0.4)
        tab.set_x(0)
        dots = label(r"\dots \ all twenty words, \ all twenty counts, \ identical", font_size=30, color=GREY_A
                     ).next_to(tab, DOWN, buff=0.25)
        mem = VGroup(
            label(rf"{d['v2_bytes'] / 1e6:.1f} MB", font_size=48, color=NO),
            label(r"against", font_size=30, color=GREY_A),
            label(rf"{d['v3_bytes'] / 1000:.1f} KB", font_size=48, color=YES),
        ).arrange(RIGHT, buff=0.5).next_to(dots, DOWN, buff=0.3)
        how = label('a sketch and 32 candidate words; the rest is forgotten', font_size=32, color=HEAD
                    ).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            "Here are the most common words in thirty novels, counted by two programs. <bookmark mark='a'/> The "
            "one on the left, from Part 17, remembers every word it has seen. The one on the right has forgotten "
            "nearly all of them: it keeps a small sketch, and thirty-two candidate words. For these novels and "
            "this hash seed, all twenty words and all twenty counts agree. <bookmark mark='b'/> The data they "
            "keep shrinks from almost two megabytes to about eighteen and a half kilobytes. <bookmark mark='c'/> "
            "It can go wrong: when words collide in the sketch, the answer can change. By the end we'll measure "
            "how often the complete answer survives a sweep of twenty hash seeds."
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
