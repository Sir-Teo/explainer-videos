from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono,
                                   value_bars, words)


class Linear(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.counting()
        self.radix()
        self.timed()

    def way_in(self):
        with self.voiceover(
            "How does a post office sort a million letters? <bookmark mark='a'/> Read the first digit of the "
            "code, and drop the letter into one of ten boxes. Then the next digit. <bookmark mark='b'/> No letter "
            "is ever held up against another. <bookmark mark='c'/> We've just proved how fast sorting by "
            "comparing can be. But who said you have to compare?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("envelope*6"), r"a million letters"),
                B.Panel(B.row(B.pic('envelope', 2.0), B.arrow(), pix.cells(('0', '1', '2', '3', '4', '5'), side=0.95, size=48, lit=(3,)), buff=0.5), r"read a digit, pick a box"),
                B.Panel(B.row(B.pic('envelope', 1.9), B.crossed(B.say_(r'$<$', '#FFFFFF', 150)), B.pic('envelope', 1.9), buff=0.7), r"never one against another"),
                B.Panel(picture("bulb"), r"who said you must compare?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Beating $n \log n$", r"What if we do more than compare?", lit=(1890,), extra=((1890, r"Hollerith: \ punched-card tabulation"),), part=PART, said="Chapter ten. Beating n log n.")

    def counting(self):
        self.ask(r"Sort a million keys of 8 bits each. \\ Can you beat $n \log n$?", [r"no: that's the lower bound",
                 r"yes, in linear time"], 1,
                 say="A million keys, each only eight bits. Can you sort them faster than n log n?",
                 reveal="Yes: count the keys in two hundred and fifty-six bins. The lower bound only binds comparisons.")
        head = label(r"Sorting without comparing", font_size=34).to_edge(UP, buff=0.3)
        pts = VGroup(
            label(r"the lower bound is about \textit{comparisons}: \ an algorithm that reads the keys can escape it",
                  font_size=22, color=GREY_A),
            label(r"\textbf{counting sort}: \ keys in $0..k-1$: \ count each value, \ then write them out: \ $O(n + k)$",
                  font_size=22, color=YES),
            label(r"\textbf{radix sort}: \ counting sort on one digit at a time, \ least significant first, \ "
                  r"each pass stable", font_size=22, color=DATA),
            label(r"32-bit keys, \ 8-bit digits: \ 4 passes, \ $O(n)$ for fixed-width keys", font_size=22,
                  color=DATA),
            label(r"digit-by-digit organization was a physical operation in punched-card equipment",
                  font_size=20, color=GREY_B),
            label(r"on the word-RAM, \ $n$ integers sort in $O(n \sqrt{\log \log n})$ expected time \ (Han and "
                  r"Thorup, \ 2002); \ linear bounds require word-width/model conditions", font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.22).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            (
            
            "The limit we proved is about comparing. So don't compare. <bookmark mark='a'/> If the keys are whole "
            "numbers, you can read them, and use them as addresses. <bookmark mark='b'/> Say they all lie below "
            "k. Count how many there are of each, and write them out in order. That takes about n plus k steps. "
            "<bookmark mark='c'/> If k is huge, go digit by digit, starting with the last one. When two are "
            "equal, they keep the order they already had. That's the secret. <bookmark mark='d'/> A "
            "thirty-two-bit number has four digits of eight bits, so four passes are enough, however long the "
            "list. <bookmark mark='e'/> Machines did this with punched cards, long before there were computers. "
            "<bookmark mark='f'/> But what if the numbers get longer as the list does? Then it's a much harder "
            "question, and it comes back at the end."
        )
        ) as vo:
            self.play(FadeIn(head))
            for mk, p in zip("abcdef", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()

    def radix(self):
        head = label(r"Radix sort, \ one digit at a time", font_size=34).to_edge(UP, buff=0.3)
        vals = [329, 457, 657, 839, 436, 720, 355]
        passes = [vals]
        for d in range(3):
            cur = passes[-1]
            passes.append(sorted(cur, key=lambda v: (v // 10 ** d) % 10))
        cols = VGroup()
        for k, ps in enumerate(passes):
            col = VGroup()
            for v in ps:
                t = MathTex(*list(str(v)), font_size=34)
                if k > 0:
                    t[3 - k].set_color(YES)
                col.add(t)
            col.arrange(DOWN, buff=0.18)
            cols.add(col)
        cols.arrange(RIGHT, buff=1.4).next_to(head, DOWN, buff=0.5)
        caps = VGroup(*[label(t, font_size=19, color=GREY_B).next_to(c, DOWN, buff=0.25) for t, c in zip(
            (r"input", r"by the units", r"by the tens", r"by the hundreds"), cols)])
        ars = VGroup(*[Arrow(cols[k].get_right(), cols[k + 1].get_left(), buff=0.15, color=GREY_B, stroke_width=2,
                             tip_length=0.14) for k in range(3)])
        note = label(r"each pass is a stable counting sort on one digit: \ ties keep the order of the previous pass",
                     font_size=21, color=HEAD).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            (
            "Watch seven three-digit keys pass through a textbook radix sort. <bookmark mark='a'/> The first "
            "stable pass orders the units. <bookmark mark='b'/> The second orders the tens, preserving units "
            "order among equal tens. <bookmark mark='c'/> The third orders the hundreds while preserving the "
            "lower two digits' order among ties. <bookmark mark='d'/> The final order is sorted. The invariant "
            "after each pass is order by the suffix of digits processed so far. That stability condition is "
            "essential; an arbitrary unstable digit sort would not establish it."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(cols[0]), FadeIn(caps[0]))
            for mk, k in zip("abc", range(1, 4)):
                vo.wait_until(mk)
                self.play(GrowArrow(ars[k - 1]), FadeIn(cols[k]), FadeIn(caps[k]))
            vo.wait_until("d")
            self.play(FadeIn(note))
        self.wait(0.3)
        self.clear_scene()

    def timed(self):
        d = load("linear")
        head = label(r"Timed on this machine", font_size=34).to_edge(UP, buff=0.3)
        rows = []
        for r in d["rows"]:
            rows.append([words(r["n"]), human_time(r["qsort"]), human_time(r["std_sort"]), human_time(r["radix"]),
                         human_time(r["counting"])])
        tab = grid_table([r"$n$ random 32-bit keys", r"C \texttt{qsort}", r"C++ \texttt{std::sort}",
                          r"radix, \ 4 passes", r"counting \ (16-bit keys)"], rows, widths=[3.2, 2.2, 2.6, 2.4, 2.8],
                         row_h=0.5, font_size=20,
                         colors=[[WHITE, NO, CTRL, YES, YES]] * len(rows)).next_to(head, DOWN, buff=0.5)
        protocol = VGroup(label(r"three runs per size, minimum shown; every result checked against a full sorted reference",font_size=18,color=GREY_B),
                          label(r"counting uses a separate 16-bit domain; input copies/checks excluded; counter allocation included",font_size=18,color=GREY_B),
                          label(d["gcc"]+r"; \ "+d["gxx"],font_size=16,color=GREY_B)).arrange(DOWN,buff=0.08).to_edge(DOWN,buff=0.32)
        if protocol.width>12.7:protocol.scale_to_fit_width(12.7)
        big = d["rows"][-1]
        pts = VGroup(
            label(rf"ten million keys: \ radix sort is {big['std_sort'] / big['radix']:.1f}$\times$ faster than "
                  rf"\texttt{{std::sort}}, \ and {big['qsort'] / big['radix']:.1f}$\times$ faster than "
                  r"\texttt{qsort}", font_size=21, color=YES),
            label(r"\texttt{qsort} pays a function call per comparison; \ \texttt{std::sort} inlines it", font_size=20,
                  color=GREY_A),
            label(r"this four-pass radix sort uses 32-bit keys and an extra array; \ compare general objects with a consistent ordering",
                  font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.14).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            (
            
            
            "Does it pay in real life? <bookmark mark='a'/> We gave the same list of random numbers to C's qsort, "
            "to C plus plus's sort, and to our own radix sort, and checked every result. The counting sort has "
            "its own column, because it only got short numbers, and that's an easier job. <bookmark mark='b'/> "
            "Each time is the best of three. <bookmark mark='c'/> Another computer, or longer keys, could change "
            "the picture. And for things you can only compare, such as names in some special order, you'll still "
            "want a comparison sort."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab), FadeIn(protocol))
            vo.wait_until("b")
            self.play(FadeIn(pts[:2]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()
