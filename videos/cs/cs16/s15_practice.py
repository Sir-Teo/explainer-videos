from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono,
                                   words)


class Practice(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.timsort()
        self.bug()
        self.external()

    def way_in(self):
        with self.voiceover(
            "A bookshelf is in perfect order, except that a visitor has put three books back in the wrong place. "
            "<bookmark mark='a'/> You could take every book down, and sort them all from the beginning. <bookmark "
            "mark='b'/> Or you could look first. Most of the work was done long ago. <bookmark mark='c'/> Real "
            "lists are often like that shelf. Does your method notice?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bookshelf"), r"three books in the wrong place"),
                B.Panel(picture("!bookshelf"), r"start all over?"),
                B.Panel(picture("eye > bookshelf"), r"or look first"),
                B.Panel(B.row(pix.cells(('1', '2', '4', '3', '5'), side=1.2, size=58, lit=(2, 3)), B.say_(r'?', '#FFFFFF', 150), buff=0.6), r"does your method notice?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Sorting in practice", r"What do real libraries do?", lit=(2002,), extra=((2002, r"Peters: \ Timsort"),), part=PART, said="Chapter fourteen. Sorting in practice.")

    def timsort(self):
        self.ask(r"Python's sort, on data that's already sorted. \\ Comparisons?", [r"about $n \log n$", r"about $n$"], 1,
                 say="Python's sort on a list that's already sorted. How many comparisons?",
                 reveal="About n: Timsort finds the existing run and stops.")
        d = load("practice")
        head = label(r"Timsort: \ use the order that is already there", font_size=34).to_edge(UP, buff=0.3)
        rows = [[r["input"].replace("%", r"\%"), words(r["timsort"]), words(r["merge"])] for r in d["rows"]]
        tab = grid_table([rf"$n = {words(d['n'])}$", r"Python's \texttt{sorted}", r"our merge sort"], rows,
                         widths=[3.8, 3.2, 3.0], row_h=0.48, font_size=20, mono_cols=(),
                         colors=[[WHITE, YES, GREY_B]] * len(rows)).next_to(head, DOWN, buff=0.45)
        pts = VGroup(
            label(r"Timsort family, powersort merge policy here: \ find runs, \ extend short ones by "
                  r"insertion sort, \ merge them cleverly", font_size=20, color=GREY_A),
            label(r"sorted or reversed input: \ $n - 1$ comparisons; \ ten runs: \ a few merges", font_size=21,
                  color=YES),
            label(r"measured interpreter: \ " + d["python"].split(" (")[0]+r"; \ comparison wrapper, not elapsed time", font_size=20,
                  color=GREY_B),
            label(r"Rust changed both standard sorts in 1.81 (2024); \ inspected Go source uses a pdqsort variant", font_size=20,
                  color=GREY_B),
        ).arrange(DOWN, buff=0.13).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            
            "Python's sort looks at the shelf first. <bookmark mark='a'/> It finds stretches that are already in "
            "order, and only joins those together. We counted its comparisons. A sorted list takes about one "
            "comparison for each item. One with a thousand random swaps in a hundred thousand items still takes "
            "far fewer than a shuffled list. <bookmark mark='b'/> It's called Timsort, after Tim Peters, who "
            "wrote it in 2002. The way it chooses what to join next has been improved since. <bookmark mark='c'/> "
            "Java uses it too, for objects. Other languages have gone their own way, and they change from time to "
            "time. So look up what yours does today."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(pts[:2]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2:]))
        self.wait(0.3)
        self.clear_scene()

    def bug(self):
        def runs(v, bad=()):
            # the stack of runs, the newest on top
            return VGroup(*[Rectangle(width=0.62 * x, height=0.46, stroke_width=0, fill_color=NO if k in bad else YES, fill_opacity=0.9) for k, x in reversed(list(enumerate(v)))]).arrange(DOWN, buff=0.1)
        with self.voiceover(
            (
            
            
            "Timsort hid a mistake for years. <bookmark mark='a'/> It keeps a pile of stretches waiting to be "
            "joined, and a rule says that the lengths must grow quickly as you go down. Then the pile can never "
            "get high, and a small fixed space is enough. <bookmark mark='b'/> In 2015 Stijn de Gouw and his "
            "colleagues tried to prove that. The proof wouldn't go through. The code mended the rule at the top "
            "of the pile, and it could still be broken further down. From the failed proof they built a list that "
            "crashed Java's sort. <bookmark mark='c'/> It's been mended since. It had been in use for years, and "
            "it took a proof to find it."
        )
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("code_page", 2.6), D.magnifier(0.9), buff=0.9), r"a bug in Timsort, found by proof", HEAD),
                B.Panel(B.row(runs((8, 5, 2.6, 1.4)), pix.math(r"r_{i-2} > r_{i-1} + r_i", YES, 100), buff=1.0), r"the rule: runs shrink fast up the stack", GREY_A),
                B.Panel(B.row(runs((8, 4.2, 4.8, 2.6, 1.4), bad=(1, 2)), B.arrow(), B.pic("explosion", 2.4), buff=0.8), r"broken lower down: one input overflowed the stack", NO),
                B.Panel(B.row(D.wrench(2.0), B.pic("shield_check", 2.4), buff=1.0), r"repaired since; Part 54 returns to proof", HEAD),
            ])
        self.clear_scene()

    def external(self):
        d = load("practice")
        with self.voiceover(
            "Sorting a file larger than memory changes what is expensive. <bookmark mark='a'/> Read as much as "
            "fits, sort it, and write it back as a sorted run. <bookmark mark='b'/> Then merge many runs at once, "
            "keeping one block of each in memory and a heap to pick the smallest head. <bookmark mark='c'/> A "
            "classic trick makes the runs longer than memory. Replacement selection keeps a heap of M records: "
            "output the smallest, read the next record, and if it is still at least the last output, it joins the "
            "current run. Knuth showed that on random input the runs average two M. <bookmark mark='d'/> Ours, "
            "with a thousand records of memory, made runs averaging two thousand. <bookmark mark='e'/> On sorted "
            "input it makes one run: the whole file. <bookmark mark='f'/> Fewer runs means fewer passes over the "
            "disk, which is the cost that matters in the external-memory model, and in every database's sort."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.then(B.pair(D.server_rack(2.2)), B.pair(B.pic("snip"), B.pic("two_docs"))), r"sort what fits, and write it back"),
                B.Panel(B.then(B.pair(B.pic("two_docs"), B.pic("two_docs"), B.pic("two_docs"), h=1.7, w=2.2), B.pair(D.folder(2.2), h=1.7, w=2.2)), r"then merge many at once"),
                B.Panel(B.pair(B.say_(r"2M", "#4CD98A"), B.pic("light_bulb"), h=2.6, w=3.6, buff=0.7), r"a trick makes the runs longer than memory"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"1{,}000", "#B79CFF")), r"in memory", size=40), B.named(B.pair(B.say_(r"2{,}000", "#B79CFF")), r"per run", size=40), buff=0.9), r"ours, measured"),
                B.Panel(B.row(B.pic("steps"), B.named(B.pair(B.say_(r"1", "#FF9F43")), r"run", size=40), buff=0.9), r"already sorted? one run"),
                B.Panel(B.pair(B.crossed(B.pic("disc")), D.rocket(2.6), h=2.6, w=3.6, buff=0.7), r"fewer trips to the disk"),
            ])
        self.clear_scene()
