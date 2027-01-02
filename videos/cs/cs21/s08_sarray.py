from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, big, grid_table, load, mono, words)


class SuffixArray(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.sorted_()
        self.build()
        self.measured()
        self.repeats()
        self.repeat_witness()

    def way_in(self):
        with self.voiceover(
            "In an old phone book, everybody called Smith stands together. You find them with a few flips, "
            "because the names are in order. <bookmark mark='a'/> A novel isn't in order, and it had better not "
            "be. <bookmark mark='b'/> But you could make a list of every place in the novel, and sort that, by "
            "the words that come next. <bookmark mark='c'/> Would it work like a phone book?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.desk_phone(2.2), D.book(2.3), buff=0.9), r"every Smith, side by side"),
                B.Panel(B.row(D.book(2.3), pix.cross(1.2), buff=0.8), r"a novel can't be sorted"),
                B.Panel(picture("map_dots > ab"), r"but a list of its places can"),
                B.Panel(picture("magnifier > ?"), r"will it work like a phone book?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Suffix arrays", r"What if we just sort the suffixes?", lit=(1990,), extra=((1990, r"Manber--Myers"),), part=PART, said="Chapter seven. Suffix arrays.")

    def sorted_(self):
        d = load("sa")
        head = label(r"Sort the suffixes, \ keep only their starts", font_size=34).to_edge(UP, buff=0.3)
        sa = d["small_sa"]
        suf = d["small_suffixes"]
        rows = VGroup()
        for k in range(len(sa)):
            r = VGroup(mono(f"{sa[k]:>2}", 16, YES), mono(suf[k].replace(" ", "␣"), 16, WHITE)).arrange(RIGHT,
                                                                                                         buff=0.3)
            rows.add(r)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.04)
        if rows.height > 6.2:
            rows.scale_to_fit_height(6.2)
        rows.to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        hl = VGroup(*[SurroundingRectangle(rows[k], color=HEAD, buff=0.03, stroke_width=1.5)
                      for k in range(len(sa)) if suf[k].startswith("t")])
        side = VGroup(
            label(rf"\texttt{{{d['small'].replace('$', chr(92) + '$')}}}: \ {len(sa)} suffixes, \ sorted", font_size=21,
                  color=WHITE),
            label(r"the suffix array is just the green column: \ $n$ integers", font_size=21, color=YES),
            label(r"all occurrences of a pattern are \textbf{adjacent}: \ every suffix starting with \texttt{t}",
                  font_size=21, color=HEAD),
            label(r"so: \ two binary searches, \ $O(m \log n)$ character comparisons", font_size=21, color=DATA),
            label(r"Manber and Myers (1990); \ Gonnet, Baeza-Yates and Snider (1992)", font_size=19, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.5)
        if side.width > 6.4:
            side.width = 6.4
            side.to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            "Udi Manber and Gene Myers kept the suffix tree's power with far less memory. <bookmark mark='a'/> Take "
            "every suffix of the text and sort them, in dictionary order. <bookmark mark='b'/> Then throw the "
            "suffixes away and keep only where each one starts: an array of n integers, the suffix array. "
            "<bookmark mark='c'/> Every occurrence of a pattern is the beginning of some suffix, and suffixes "
            "beginning with the same pattern are next to each other in sorted order. Here, the four suffixes that "
            "start with t. <bookmark mark='d'/> So two binary searches find the block, with m times log n "
            "character comparisons at most, and the block's size is the number of occurrences."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r[1]) for r in rows], lag_ratio=0.05), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r[0]) for r in rows], lag_ratio=0.05), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Create(hl), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()

    def repeats(self):
        r = load("repeats")
        d = load("sa")
        head = label(r"The longest repeat in thirty novels", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"the longest repeated substring: \ the largest value in the LCP array", font_size=22, color=WHITE),
            label('extend every adjacent pair through its first mismatch; \\ verify the maximum independently',
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.2).next_to(head, DOWN, buff=0.4)
        txt = r["text"].replace("\n", " / ")[:150]
        box = VGroup(label(rf"{r['length']} characters:", font_size=22, color=HEAD),
                     mono(txt[:75], 16, YES), mono(txt[75:150] + " ...", 16, YES)).arrange(DOWN, aligned_edge=LEFT,
                                                                                         buff=0.12)
        box.next_to(lines, DOWN, buff=0.45)
        notes = VGroup(
            label('a table of contents repeats: \\ two copies of the chapter-number headings', font_size=20, color=WHITE),
            label(rf"in \textit{{Moby-Dick}} alone: \ {d['md_repeat_len']} characters, \ a chapter title printed twice",
                  font_size=20, color=GREY_A),
            label('this maximum concerns exact contiguous bytes; \\ near-duplicate passages are a different query', font_size=20, color=LAM),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            f"What's the longest stretch of text that appears twice? If the endings are sorted, twins "
            f"stand side by side, so we only have to compare neighbours. <bookmark mark='a'/> We did "
            f"that for all thirty novels, every neighbouring pair, letter by letter, to the first "
            f"difference. <bookmark mark='b'/> The winner is {r['length']} characters long, and it "
            f"isn't a beautiful sentence. It's a table of contents: Chapter one, Chapter two, Chapter "
            f"three, printed twice, a few hundred characters apart. <bookmark mark='c'/> In Moby-Dick "
            f"alone, it's the title of a chapter, which also appears twice. So nobody copied any "
            f"prose. But the computer doesn't know what prose is. It only knows what's the same."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(FadeIn(lines[1]))
            vo.wait_until("b")
            self.play(FadeIn(box), FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(notes[1]), FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def build(self):
        self.ask(r"The suffix array of 25 million characters. \\ How many entries?", [r"25 million",
                 r"about $3 \times 10^{14}$"], 0,
                 say="The suffix array of twenty-five million characters. How many entries?",
                 reveal="Twenty-five million: one integer per suffix, not the suffixes themselves.")
        head = label(r"Building it: \ prefix doubling", font_size=34).to_edge(UP, buff=0.35)
        w = "banana$"
        n = len(w)
        r = [0 if c == "$" else ord(c) for c in w]
        r = _dense(r)
        ranks = [r]
        k = 1
        while len(set(r)) < n:
            r = _dense([(r[i], r[i + k] if i + k < n else -1) for i in range(n)])
            ranks.append(r)
            k *= 2
        hdr = [r"$i$", r"suffix"] + [rf"rank$_{{{2 ** j}}}$" for j in range(len(ranks))]
        rows = [[str(i), w[i:]] + [str(rk[i]) for rk in ranks] for i in range(n)]
        tab = grid_table(hdr, rows, widths=[0.6, 1.8] + [1.15] * len(ranks), row_h=0.42, font_size=20,
                         mono_cols=(0, 1), colors=[[GREY_B, DATA] + [LAM, YES, HEAD, HEAD][:len(ranks)]] * n)
        tab.to_edge(LEFT, buff=0.5).shift(DOWN * 0.3)
        colv = [VGroup(*[tab.cells[r_][c] for r_ in range(n + 1)]) for c in range(len(hdr))]
        lines = VGroup(
            label(r"rank every suffix by its first character", font_size=21, color=WHITE),
            flush(r"rank by the first $2k$ characters \ = \\ sort the pairs $(\text{rank}_k(i),\ \text{rank}_k(i + k))$",
                  font_size=21, color=LAM),
            flush(r"$k = 1, 2, 4, 8, \dots$ \ until every rank is different: \\ $O(n \log n)$ with radix sort",
                  font_size=21, color=WHITE),
            flush(r"SA-IS \ (Nong, \ Zhang and Chan, \ 2009): \ linear time, \\ by sorting a sample of suffixes "
                  r"recursively", font_size=21, color=HEAD),
            flush(r"the \textbf{LCP array}: \ common prefix of each sorted \\ neighbour pair, \ in linear time \ "
                  r"(Kasai et al., 2001)", font_size=21, color=YES),
            flush('SA + LCP + auxiliary structures: \\\\ many suffix-tree queries; \\ representation-dependent space', font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        lines.width = min(lines.width, 6.6)
        lines.to_edge(RIGHT, buff=0.35).shift(DOWN * 0.2)
        with self.voiceover(
            
            "How do you sort twenty-five million endings, when each may be millions of letters long? <bookmark "
            "mark='a'/> Sort them by their first letter only. <bookmark mark='b'/> Now a neat trick. Once you "
            "know the order by the first k letters, you can get the order by two k. The next k letters are just "
            "the start of another ending, and you've already ranked that one. <bookmark mark='c'/> So double, and "
            "double again. About log n rounds, and everything is in order. <bookmark mark='d'/> There are even "
            "faster ways. SA-IS, from 2009, sorts a few and works out the rest, and good libraries use it. "
            "<bookmark mark='e'/> It also helps to note how many letters each ending shares with its neighbour. "
            "Kasai and his colleagues showed how to do that quickly. <bookmark mark='f'/> With both lists, you "
            "can do most of what the tree did, in far less memory."
        ) as vo:
            self.play(FadeIn(head), FadeIn(colv[0]), FadeIn(colv[1]), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(FadeIn(lines[0], shift=UP * 0.1), FadeIn(colv[2]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1], shift=UP * 0.1), FadeIn(colv[3]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2], shift=UP * 0.1), *[FadeIn(c) for c in colv[4:]])
            for mk, ln in zip("def", lines[3:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("sa")
        head = label(r"The suffix array of the novels", font_size=34).to_edge(UP, buff=0.35)
        stats = VGroup(
            label(rf"{words(d['n'])} suffixes, \ sorted by prefix doubling in numpy: \ {d['t_sa']:.0f} s", font_size=22,
                  color=WHITE),
            label(rf"cache array: {d['bytes_sa'] / 1e6:.0f} MB; \ 4-byte entries; \ text and build temporaries excluded", font_size=22, color=LAM),
        ).arrange(DOWN, buff=0.2).next_to(head, DOWN, buff=0.4)
        rows = [[s["pattern"], words(s["count"]), words(s["cmp"]), f"{s['bound']:.0f}"] for s in d["searches"]]
        tab = grid_table([r"pattern", r"occurrences", r"character comparisons", r"$2m \log_2 n$"], rows,
                         widths=[3.6, 2.4, 3.6, 2.2], row_h=0.46, font_size=21, mono_cols=(0,),
                         colors=[[DATA, YES, HEAD, GREY_A]] * len(rows)).next_to(stats, DOWN, buff=0.5)
        tab.set_x(0)
        lcp = label(rf"\textit{{Moby-Dick}}'s LCP array: \ {d['t_lcp']:.1f} s in Python; \ neighbours share "
                    rf"{d['md_mean_lcp']:.1f} characters on average", font_size=21, color=YES).next_to(tab, DOWN,
                                                                                                     buff=0.5)
        with self.voiceover(
            f"We built the suffix array for all {words(d['n'])} characters of the novels, and you can see how long it took. <bookmark mark='a'/> The finished list fills about a hundred megabytes, at four bytes a place. Building it takes more than that. <bookmark mark='b'/> Now look for Queequeg. Two binary searches find all two hundred and fifty-three places, and compare only a hundred and sixty-seven characters. Reading through would take twenty-five million. <bookmark mark='c'/> Why so few? In Moby-Dick, neighbours on the list share only about eight characters on average, so each step is settled quickly."
        ) as vo:
            self.play(FadeIn(head), FadeIn(stats[0]))
            vo.wait_until("a")
            self.play(FadeIn(stats[1]))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3))
            vo.wait_until("c")
            self.play(FadeIn(lcp))
        self.wait(0.3)
        self.clear_scene()


    def repeat_witness(self):
        d = load("repeats")
        a, b = d["at"]
        length = d["length"]
        from videos.cs.cs21.compute import _full_text
        text = _full_text()
        assert text[a:a+length] == text[b:b+length]
        head = label(r"A maximum needs a witness and a complete search", font_size=32).to_edge(UP,buff=0.4)
        ranges = VGroup()
        for row, start in enumerate((a,b)):
            bar = Rectangle(width=9.0,height=0.5,stroke_color=YES,fill_color=YES,fill_opacity=0.22)
            index = mono(f"[{start:,}, {start+length:,})",20,WHITE).next_to(bar,UP,buff=0.12)
            stop = Square(side_length=0.5,stroke_color=NO,fill_color=NO,fill_opacity=0.2).next_to(bar,RIGHT,buff=0.08)
            byte = mono(f"{text[start+length]}",20,NO).move_to(stop)
            ranges.add(VGroup(bar,index,stop,byte))
        ranges.arrange(DOWN,buff=0.8).move_to(UP*0.3)
        equal = label(rf"{length} identical bytes in both intervals; \ the next bytes differ",font_size=24,color=YES).next_to(ranges,DOWN,buff=0.45)
        certificate = label(r"all adjacent suffix pairs checked; \ independent native Kasai scan agrees",font_size=22,color=LAM).to_edge(DOWN,buff=0.5)
        with self.voiceover(
            "Here are the two copies, one above the other. <bookmark mark='a'/> Four hundred and "
            "twenty-eight characters, all the same. <bookmark mark='b'/> Then the very next one "
            "differs, so the match ends there. <bookmark mark='c'/> But how do we know there isn't a "
            "longer one somewhere? Seeing two twins doesn't prove that. We compared every pair of "
            "neighbours, and a second program, written separately, came to the same answer.") as vo:
            self.play(FadeIn(head),FadeIn(ranges[0]))
            vo.wait_until("a")
            self.play(FadeIn(ranges[1]),FadeIn(equal))
            vo.wait_until("b")
            self.play(Indicate(ranges[0][2],color=NO),Indicate(ranges[1][2],color=NO))
            vo.wait_until("c")
            self.play(FadeIn(certificate))
        self.clear_scene()


def _dense(keys):
    order = sorted(set(keys))
    at = {k: j for j, k in enumerate(order)}
    return [at[k] for k in keys]
