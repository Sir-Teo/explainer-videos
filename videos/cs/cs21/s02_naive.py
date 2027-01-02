from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)

CW = 0.42


def cells(s, color=GREY_B, y=0.0, x0=None, font=22):
    g = VGroup()
    for i, ch in enumerate(s):
        sq = Square(side_length=CW, stroke_color=color, stroke_width=1.2)
        g.add(VGroup(sq, mono(ch, font, WHITE).move_to(sq)))
    g.arrange(RIGHT, buff=0)
    if x0 is not None:
        g.move_to([x0 + g.width / 2, y, 0])
    else:
        g.move_to([0, y, 0])
    return g


class Naive(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.slide()
        self.why()
        self.worst()

    def way_in(self):
        with self.voiceover(
            "There's a long list of names on the wall, and you run your finger down it, looking for Anna. "
            "<bookmark mark='a'/> It goes fast. Nearly every name is wrong from its very first letter. <bookmark "
            "mark='b'/> Now suppose that everybody on the list is called Annabel, Annette or Annika. <bookmark "
            "mark='c'/> How slow can it get?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("clipboard > hand"), r"looking for Anna"),
                B.Panel(B.row(B.say_(r'Bob', '#FF7A7A', 90), B.say_(r'Tom', '#FF7A7A', 90), B.say_(r'Eve', '#FF7A7A', 90), B.say_(r'Anna', '#4CD98A', 90), buff=0.7), r"wrong from the first letter"),
                B.Panel(B.row(B.say_(r'Annabel', '#FFD166', 90), B.say_(r'Annette', '#FFD166', 90), B.say_(r'Annika', '#FFD166', 90), buff=0.7), r"and if they're all like this?"),
                B.Panel(picture("hourglass > ?"), r"how slow can it get?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Matching, \ the obvious way", r"How much work is it to find a word?", part=PART, said="Chapter one. Matching, the obvious way.")

    def slide(self):
        d = load("naive")
        head = label(r"Slide the pattern along the text", font_size=34).to_edge(UP, buff=0.35)
        text = "abracadabracabra"
        pat = "abrac"
        T = cells(text, GREY_B, y=1.6)
        x0 = T[0].get_left()[0]
        P = cells(pat, DATA, y=0.9, x0=x0)
        cnt = label(r"comparisons: \ 0", font_size=24, color=HEAD).next_to(T, UP, buff=0.35)
        total = 0
        with self.voiceover(
            
            "Put the word under the text, at the very start, and compare letter by letter until one differs. Then "
            "slide one place along, and begin again. <bookmark mark='a'/> Most of the time the first letter is "
            "already wrong. So the work is close to one comparison for each letter of text. When the word does "
            "match, as it does at zero and seven here, you pay for its whole length."
        ) as vo:
            self.play(FadeIn(head), FadeIn(T), FadeIn(P), FadeIn(cnt))
            for i in range(len(text) - len(pat) + 1):
                if i:
                    self.play(P.animate.shift(RIGHT * CW), run_time=0.18)
                j = 0
                marks = []
                while j < len(pat):
                    total += 1
                    ok = text[i + j] == pat[j]
                    marks.append(T[i + j][0].copy().set_fill(YES if ok else NO, 0.45).set_stroke(width=0))
                    if not ok:
                        break
                    j += 1
                new = label(rf"comparisons: \ {total}", font_size=24, color=HEAD).move_to(cnt)
                self.play(*[FadeIn(m) for m in marks], Transform(cnt, new), run_time=0.22)
                self.remove(*marks)
                if i == 1:
                    vo.wait_until("a")
        rows = [[r["pattern"], str(r["m"]), words(r["hits"]), f"{r['per_char']:.3f}"] for r in d["rows"]]
        tab = grid_table([r"pattern", r"$m$", r"found", r"comparisons per character"], rows,
                         widths=[4.4, 0.9, 1.6, 4.2], row_h=0.42, font_size=20, mono_cols=(0,),
                         colors=[[DATA, GREY_A, YES, HEAD]] * len(rows)).to_edge(DOWN, buff=0.4)
        tab.set_x(0)
        with self.voiceover(
            f"On the whole corpus, {words(d['n'])} characters, the naive method costs very little more than one "
            "comparison per character for every pattern we tried. English text is kind to it: most positions fail "
            "at once, and even common words like the cost under one point one."
        ):
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.25))
        self.wait(0.3)
        self.clear_scene()

    def why(self):
        d = load("naive")
        head = label(r"Why English is kind to the naive method", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"an alignment compares character $j + 1$ only if the first $j$ matched", font_size=22, color=WHITE),
            MathTex('C=\\sum_{j=0}^{m-1}\\#\\{0\\le i<A:\\ t[i:i+j]=p[:j]\\},\\quad A=\\max(0,n-m+1)', font_size=32, color=LAM),
            label('count overlapping prefixes, \\ restricted to the $A$ complete alignments; \\ the $j=0$ term is $A$', font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.45)
        if lines[1].width > 12.4:
            lines[1].width = 12.4
        rows = [[r["pattern"], f"{r['predicted']:.4f}", f"{r['per_char']:.4f}"] for r in d["rows"]]
        tab = grid_table([r"pattern", r"predicted from frequencies", r"measured"], rows, widths=[4.4, 4.2, 2.4],
                         row_h=0.42, font_size=20, mono_cols=(0,), colors=[[DATA, LAM, YES]] * len(rows))
        tab.next_to(lines, DOWN, buff=0.45).set_x(0)
        foot = label('check the boundary case: \\ \\texttt{aaaa} / \\texttt{aa}: \\ $3+3=6$ comparisons', font_size=20, color=HEAD).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Why is English so easy on this method? <bookmark mark='a'/> You only look at a second letter if the "
            "first one matched. You only look at a third if the first two did. <bookmark mark='b'/> So count how "
            "often the start of the word turns up: the first letter, the first two, and so on. Add one for every "
            "place you try. That's the exact number of comparisons. <bookmark mark='c'/> Divide by the length of "
            "the text, and you have the table. Two separate programs agree on it. <bookmark mark='d'/> Here's a "
            "case small enough to count by hand. Look for a a in four a's. There are three places to try, and two "
            "comparisons at each: six."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(lines[1]), FadeIn(lines[2]))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.25))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()

    def worst(self):
        self.ask(r"Search for \texttt{aaaa\ldots ab} in a text of nothing but a's. \\ The naive comparisons?",
                 [r"about $n$", r"about $n \cdot m$"], 1,
                 say="Search for a run of a's ending in b, in a text of nothing but a's. How many comparisons for the naive "
                     "method?",
                 reveal="About n times m: every position matches almost the whole pattern before failing.")
        d = load("naive")
        head = label(r"But not every text is English", font_size=34).to_edge(UP, buff=0.35)
        T = cells("aaaaaaaaaaaaaa", GREY_B, y=1.4)
        P = cells("aaaab", NO, y=0.7, x0=T[0].get_left()[0])
        rows = [[words(r["n"]), words(r["m"]), words(r["cmp"]), words(r["nm"])] for r in d["worst"]]
        tab = grid_table([r"text $a^n$, \ $n$", r"pattern $a^{m-1}b$, \ $m$", r"comparisons", r"$(n - m + 1)\,m$"],
                         rows, widths=[2.8, 3.4, 2.6, 2.6], row_h=0.42, font_size=20, mono_cols=(),
                         colors=[[GREY_A, GREY_A, NO, HEAD]] * len(rows)).next_to(P, DOWN, buff=0.6)
        tab.set_x(0)
        note_ = label(r"each alignment matches $m - 1$ characters before failing: \ $\Theta((n-m+1)m)$; \ DNA, \ binary "
                      r"files and adversaries find this case", font_size=21, color=WHITE).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "It's easy to build a bad case. <bookmark mark='a'/> Take a text of nothing but a's, and look for a "
            "long row of a's with a b at the end. Every time, everything matches except the last letter. "
            "<bookmark mark='b'/> A hundred thousand letters of text, and a pattern of a thousand: that's "
            "ninety-nine million comparisons. <bookmark mark='c'/> It can really happen. DNA has only four "
            "letters, and somebody who wants to slow your server down can send exactly this. The next methods are "
            "about getting rid of it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(T), FadeIn(P))
            vo.wait_until("a")
            for _ in range(3):
                self.play(P.animate.shift(RIGHT * CW), run_time=0.3)
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.25))
            vo.wait_until("c")
            self.play(FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()
