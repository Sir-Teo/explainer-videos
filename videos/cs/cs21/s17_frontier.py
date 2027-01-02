from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.repetitive()
        self.rindex()
        self.lower()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "You have a thousand versions of one document. In each of them, somebody moved a comma. <bookmark "
            "mark='a'/> That fills a thousand files. <bookmark mark='b'/> But how much is really there? One "
            "document, and a thousand commas. <bookmark mark='c'/> So could you keep it all in the space of one, "
            "and still find any word in any version?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("code_page > repeat"), r"a thousand versions"),
                B.Panel(picture("folder*20"), r"a thousand files"),
                B.Panel(B.row(B.pic('code_page', 2.4), B.say_('+', '#FFFFFF', 110), B.say_(r', , , , ,', '#FFD166', 130), buff=0.6), r"one document, and some commas"),
                B.Panel(picture("code_page + magnifier > ?"), r"one file's space, and searchable?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ indexes as small as the information", r"How small can a searchable "
                            r"text be?", lit=(2018, 2020), extra=((2018, r"the r-index"), (2020, r"$r = O(z \log^2 n)$")), part=PART, said="Chapter sixteen. Frontier: indexes as small as the information.")

    def repetitive(self):
        self.ask(r"Many versions of one document, concatenated. \\ BWT runs $r$, against length $n$?",
                 [r"$r \approx n$", r"$r \ll n$"], 1,
                 say="Concatenate many versions of one document. How many runs does the transform have, against the length?",
                 reveal="Far fewer: repetition becomes long runs, and indexes can shrink to match.")
        d = load("period")
        head = label(r"When texts repeat themselves", font_size=34).to_edge(UP, buff=0.35)
        rows = [
            [rf"novels: first {(d['vers_n']-1)/1e6:.1f} MB + end marker", words(d["vers_n"]), words(d["novel_runs"]),
             f"{d['vers_n'] / d['novel_runs']:.1f}"],
            [rf"{d['versions']} versions of this course's syllabus", words(d["vers_n"]), words(d["vers_runs"]),
             f"{d['vers_n'] / d['vers_runs']:.0f}"],
        ]
        tab = grid_table([r"text", r"$n$", r"BWT runs $r$", r"$n / r$"], rows, widths=[5.6, 2.4, 2.6, 1.6], row_h=0.5,
                         font_size=21, mono_cols=(), colors=[[GREY_A, GREY_A, DATA, DATA], [YES, YES, YES, YES]])
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        notes = VGroup(
            label(rf"\texttt{{xz}} squeezes {d['versions']} versions to {d['vers_xz'] / 1000:.0f} KB: \ "
                  rf"{d['vers_n'] / d['vers_xz']:.0f}$\times$", font_size=22, color=HEAD),
            label(r"collections like this are everywhere: \ versioned documents, \ source histories, \ and above all "
                  r"genomes", font_size=22, color=WHITE),
            label(r"a pangenome: \ thousands of human genomes, \ each 99.9\% like the others", font_size=22, color=LAM),
            label('fixed-order statistical entropy may miss long-range repetition; \\ run count measures something else',
                  font_size=22, color=NO),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.4)
        pal = [DATA, LAM, YES, HEAD, CTRL, GREY_B]

        def strip(runs):
            tot = sum(n_ for _, n_ in runs)
            g = VGroup(*[Rectangle(width=12.0 * n_ / tot, height=0.34, stroke_width=0, fill_color=pal[c % len(pal)],
                                   fill_opacity=0.9) for c, n_ in runs]).arrange(RIGHT, buff=0)
            return g
        s1, s2 = strip(d["novel_strip"]), strip(d["vers_strip"])
        l1 = label(rf"480 characters of the novels' transform: \ {len(d['novel_strip'])} runs", font_size=18,
                   color=GREY_A)
        l2 = label(rf"480 characters of the syllabus versions' transform: \ {len(d['vers_strip'])} runs",
                   font_size=18, color=YES)
        VGroup(l1, s1, l2, s2).arrange(DOWN, buff=0.1).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            f"What if the text repeats itself, over and over? <bookmark mark='a'/> We took "
            f"{d['versions']} saved versions of our own plan, one after another. They're nearly all "
            f"the same. Beside them we put a piece of the novels of exactly the same size. Now look "
            f"at how many runs each one has after the transform. <bookmark mark='b'/> And look how "
            f"small the saved versions get when they're squeezed. <bookmark mark='c'/> A lot of the "
            f"world's text is like this: every old version of every program, and every edition of "
            f"every encyclopedia page. <bookmark mark='d'/> So are our genes. Two people's are nearly "
            f"the same, though we haven't measured any here. <bookmark mark='e'/> Counting how common "
            f"each letter is will never notice that. You need a measure that sees the copying itself. "
            f"The number of runs is one. The number of pieces in chapter ten's compressor is another."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.5))
            self.play(FadeIn(l1), Create(s1), run_time=1.5)
            self.play(FadeIn(l2), Create(s2), run_time=1.0)
            for mk, n_ in zip("bcde", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def rindex(self):
        with self.voiceover(
            
            "If the transform is mostly long runs, store only the runs. Call their number r. <bookmark mark='a'/> "
            "To count, add up the whole runs before your row, and the part of the run you're in. <bookmark "
            "mark='b'/> But finding the places is harder. Our noted places were spread over the whole text, and "
            "now that's far too many. <bookmark mark='c'/> In 2018 Gagie, Navarro and Prezza found a way to note "
            "them only at the ends of runs. So the whole index needs space in proportion to r, and each place "
            "still comes out fast. <bookmark mark='d'/> Later work made the steps themselves as quick as they can "
            "be. We haven't built these. <bookmark mark='e'/> And in 2020 Kempa and Kociumaka showed that if "
            "Lempel and Ziv can pack a text well, it never has too many runs. <bookmark mark='f'/> There are "
            "several ways to measure how repetitive a text is. Most of them line up in order, but runs and "
            "Lempel–Ziv don't: either can be the smaller."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.mono("aaaabbbbbbaa", GREY_B, 72), B.arrow(), pix.cells((r"$a^4$", r"$b^6$", r"$a^2$"), colors=[DATA, LAM, DATA], side=1.4, size=60), buff=0.6), r"the r-index: store runs, not letters", HEAD),
                B.Panel(pix.cells((r"$a^4$", r"$b^6$", r"$a^2$"), colors=[YES, HEAD, GREY_C], side=2.0, size=80), r"count: whole runs, and part of one", WHITE),
                B.Panel(B.row(D.magnifier(1.0), pix.math(r"\frac{n}{s}", NO, 170), buff=1.0), r"but \emph{where}? The samples were too many", NO),
                B.Panel(B.row(pix.math(r"O(r)", YES, 170), B.named(pix.math(r"\log\log n", YES, 110), r"for each match", GREY_A, 50), buff=1.2), r"2018: sample only at the ends of runs", YES),
                B.Panel(B.row(pix.box("", LAM, 40, w=1.4, h=1.0), B.arrow(2.0, LAM), pix.box("", LAM, 40, w=1.4, h=1.0), pix.math(r"O(1)", LAM, 130), buff=0.6), r"later: each step in constant time", LAM),
                B.Panel(pix.math(r"r = O(z \log^2 n)", HEAD, 170), r"few runs, whenever Lempel--Ziv does well", HEAD),
                B.Panel(B.row(pix.math(r"\delta \le \gamma \le b \le z", GREY_A, 110), pix.math(r"r \;?\; z", NO, 130), buff=1.2), r"but neither $r$ nor $z$ always wins", GREY_A),
            ])
        self.clear_scene()

    def lower(self):
        with self.voiceover(
            
            "And what about comparing two texts? <bookmark mark='a'/> In 2015 Backurs and Indyk gave strong "
            "evidence that the exact edit distance can't be found much faster than n squared in the worst case. "
            "It rests on a guess about logic puzzles. It doesn't cover every kind of text or score. <bookmark "
            "mark='b'/> Texts that pack well can go faster. <bookmark mark='c'/> If a rough answer is enough, "
            "there's a lot to gain. In 2020 Andoni and Nosatzki came as close to n as you like. The closer you "
            "come, the rougher the answer. <bookmark mark='d'/> And our own method, from Myers, is fast when the "
            "two are nearly the same. It counts only added and deleted lines, and edit distance also allows a "
            "change, so they're different questions."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.grid([[1] * 8] * 8, on=NO, side=0.4), pix.math(r"n^2", NO, 180), buff=1.1), r"the quadratic wall", HEAD),
                B.Panel(B.row(pix.math(r"n^{2-\varepsilon}", GREY_B, 150), pix.cross(1.0), buff=0.8), r"exact distance, worst case: 2015, under SETH", NO),
                B.Panel(B.row(pix.mono("aaaaabbbb", GREY_A, 80), B.arrow(), B.pic("clock", 2.0), buff=0.8), r"text that compresses can go faster", WHITE),
                B.Panel(B.row(pix.math(r"\approx", YES, 170), pix.math(r"n^{1+\eta}", YES, 170), buff=0.8), r"2020: roughly right, in almost linear time", YES),
                B.Panel(B.row(pix.grid([[1 if abs(i - j) <= 1 else 0 for j in range(8)] for i in range(8)], on=LAM, side=0.38), pix.math(r"N(D+1)", LAM, 140), buff=1.1), r"Myers: quick when little has changed", LAM),
            ])
        self.clear_scene()

    def open_(self):
        with self.voiceover(
            
            "Want to try some research? It starts with a clear question. <bookmark mark='a'/> Take a few kinds of "
            "text, and compare indexes: their size, the time to build them, and then counting and finding, one by "
            "one. <bookmark mark='b'/> If an answer is only rough, say how rough, how fast, and how sure. "
            "<bookmark mark='c'/> And say what you're counting. A size in bits, in words or in bytes can look "
            "very different. <bookmark mark='d'/> The starred problem in the notes is a study like this. Before "
            "you call a question open, look for newer papers. This film has a date on it too."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), pix.math("?", HEAD, 180), buff=0.7), r"research begins with a precise question", HEAD),
                B.Panel(B.row(*[B.named(B.pic(n, 1.7), t, GREY_A, 46) for n, t in (("disc", r"space"), ("hourglass", r"building"), ("bars_two", r"counting"), ("map_dots", r"locating"))], buff=0.9), r"measure each cost by itself", GREY_A),
                B.Panel(B.row(*[B.named(pix.math(t, HEAD, 110), w, GREY_A, 46) for t, w in ((r"c", r"factor"), (r"n^{1+\eta}", r"time"), (r"1-\delta", r"certainty"))], buff=1.5), r"an approximation has three numbers", GREY_A),
                B.Panel(B.row(pix.math(r"10^6", GREY_A, 130), pix.over(*[label(t, font_size=56, color=c) for t, c in ((r"bits?", DATA), (r"words?", LAM), (r"bytes?", YES))], buff=0.25, align=LEFT), buff=0.9), r"and say which units", GREY_A),
                B.Panel(B.row(B.pic("clipboard", 2.6), D.book(1.9, DATA), buff=1.1), r"reproduce a tradeoff, and check newer work", HEAD),
            ])
        self.clear_scene()
