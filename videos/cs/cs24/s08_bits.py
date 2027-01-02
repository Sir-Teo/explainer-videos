from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Bits(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tricks()
        self.submasks()
        self.russians()

    def way_in(self):
        with self.voiceover(
            "Picture collections were once indexed on cards with holes in them. One card for birds, one for blue "
            "things, and a numbered place for each picture. <bookmark mark='a'/> Which pictures show a blue bird? "
            "You could check the numbers one at a time. <bookmark mark='b'/> Or you lay one card on the other and "
            "hold them up to the light. <bookmark mark='c'/> Wherever light comes through, both are true."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.cells(tuple('0110'), color='#5AC8FA', side=0.9, size=50), pix.cells(tuple('1010'), color='#FFD166', side=0.9, size=50), buff=1.0), r"two cards, full of holes"),
                B.Panel(picture("eye > hourglass"), r"one number at a time?"),
                B.Panel(picture("light_bulb > two_docs"), r"or hold both up to the light"),
                B.Panel(pix.cells(tuple('0010'), color='#4CD98A', lit=(2,), side=1.2, size=64), r"light shows where both are true"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Bits and the Four Russians", r"How many operations does one machine word do?", lit=(1970,), extra=((1970, r"Arlazarov, Dinic, Kronrod, Faradzev"),), part=PART, said="Chapter seven. Bits, and the Four Russians.")

    def tricks(self):
        d = load("bits")
        head = label(r"A word is a set of 64 small things", font_size=32).to_edge(UP, buff=0.3)
        rows = [[str(r["i"]), r["bin"], str(r["pop"]), str(r["low"]), r["gray"]] for r in d["table"]]
        tab = grid_table([r"$i$", r"binary", r"popcount", r"$i \mathbin{\&} -i$", r"Gray code"], rows,
                         widths=[0.8, 1.4, 1.5, 1.6, 1.6], row_h=0.27, font_size=17, mono_cols=(1, 4),
                         colors=[[WHITE, DATA, YES, LAM, HEAD]] * len(rows))
        tab.next_to(head, DOWN, buff=0.35).to_edge(LEFT, buff=0.5)
        notes = VGroup(
            flush('\\textbf{popcount}: hardware support depends on the target ISA; \\\\ $x\\mathbin{\\&}(x-1)$ clears the lowest set bit', font_size=21, color=YES),
            label(r"\textbf{lowest set bit}: \ $x \mathbin{\&} -x$ \ (chapter 2's Fenwick tree)", font_size=21,
                  color=LAM),
            flush(r"\textbf{Gray code}: \ $i \oplus (i \gg 1)$; \\ neighbours differ in one bit \ (rotary encoders, \ Karnaugh maps)",
                  font_size=21, color=HEAD),
            flush(r"sets as words: \ union $|$, \ intersection $\&$, \\ membership by one shift", font_size=21,
                  color=DATA),
            label(r"Warren's \textit{Hacker's Delight}: \ the catalogue", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).next_to(tab, RIGHT, buff=0.5).align_to(tab, UP)
        room = 7.0 - notes.get_left()[0]
        if notes.width > room:
            notes.width = room
        with self.voiceover(
            
            "One machine word has sixty-four bits, so it can say yes or no about sixty-four things at once. "
            "<bookmark mark='a'/> How many are in the set? Many processors count the ones in a single "
            "instruction. And one small subtraction clears the lowest one, so you can visit the members in turn. "
            "<bookmark mark='b'/> Picking out that lowest one is what drove the Fenwick tree. <bookmark "
            "mark='c'/> Combine a number with itself shifted by one place, and you get a Gray code, where "
            "neighbours differ in a single bit. <bookmark mark='d'/> The union of two sets is one operation, and "
            "so is what they have in common. <bookmark mark='e'/> A book called Hacker's Delight collects tricks "
            "like these."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.05))
            for mk, n_ in zip("abcde", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def submasks(self):
        self.ask(r"Visit every submask of every mask of $n$ bits. \\ Total steps?", [r"$4^n$", r"$3^n$", r"$2^n$"], 1,
                 say="Visit every subset of every subset of n bits. How many steps in total?",
                 reveal="Three to the n: each bit is outside, inside the mask only, or in both.")
        d = load("bits")
        head = label(r"Enumerating submasks: \ $3^n$, \ not $4^n$", font_size=32).to_edge(UP, buff=0.35)
        code_ = VGroup(*[mono(t, 22, c) for t, c in (("for (s = m; ; s = (s - 1) & m) {", DATA),
                                                      ("    visit(s);", WHITE),
                                                      ("    if (s == 0) break;", WHITE),
                                                      ("}", DATA))]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        code_.next_to(head, DOWN, buff=0.5)
        rows = [[str(r["n"]), words(r["pairs"]), words(r["three"]), words(r["naive"])] for r in d["submasks"]]
        tab = grid_table([r"$n$", r"(mask, submask) pairs visited", r"$3^n$", r"all pairs, \ $4^n$"], rows,
                         widths=[0.8, 4.4, 2.0, 2.4], row_h=0.38, font_size=20, mono_cols=(),
                         colors=[[WHITE, YES, YES, NO]] * len(rows))
        tab.next_to(code_, DOWN, buff=0.4).set_x(0)
        notes = VGroup(
            label(r"subtracting one, \ then masking, \ steps to the next smaller submask: \ every one, \ in order",
                  font_size=21, color=WHITE),
            label(r"over all masks: \ each element is out, \ in the mask only, \ or in both: \ $3^n$ pairs", font_size=21,
                  color=YES),
            label(r"the engine of DP over subsets: \ set partitions, \ scheduling, \ Steiner trees", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.2).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            
            "Sometimes you need every subset of every subset. <bookmark mark='a'/> These lines visit every subset "
            "of m, from m itself down to nothing. Subtract one, then wipe out whatever wasn't in m. <bookmark "
            "mark='b'/> How many visits in all? Each element is either outside the big set, in the big set only, "
            "or in both. Three choices each, so three to the n. We counted, and it's exact. <bookmark mark='c'/> "
            "Problems about splitting people into teams or jobs into shifts often have this loop at their heart."
        ) as vo:
            self.play(FadeIn(head), FadeIn(code_))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def russians(self):
        d = load("bits")
        head = label(r"Word-level parallelism: \ the Four Russians", font_size=32).to_edge(UP, buff=0.35)
        rows = []
        for r in d["rows"]:
            rows.append([rf"closure, \ $n = {words(r['n'])}$", f"{r['closure_plain'] * 1000:.1f} ms",
                         f"{r['closure_bits'] * 1000:.1f} ms", f"{r['closure_plain'] / r['closure_bits']:.0f}$\\times$"])
        for r in d["rows"]:
            rows.append([rf"LCS, \ two strings of {words(r['m'])}", f"{r['lcs_dp'] * 1000:.0f} ms",
                         f"{r['lcs_bits'] * 1000:.1f} ms", f"{r['lcs_dp'] / r['lcs_bits']:.0f}$\\times$"])
        tab = grid_table([r"", r"one element at a time", r"64 per word", r"speedup"], rows,
                         widths=[4.6, 3.2, 2.4, 1.6], row_h=0.44, font_size=21, mono_cols=(),
                         colors=[[WHITE, NO, YES, HEAD]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label(r"Arlazarov, \ Dinic, \ Kronrod and Faradzev (1970): \ process $\log n$ bits at once, \ by table or "
                  r"by word: \ $O(n^3 / \log n)$", font_size=21, color=WHITE),
            label(r"closure: \ Warshall's loop with each row a bitset; \ reachability for every pair \ (the answers "
                  r"agree)", font_size=21, color=LAM),
            label(r"LCS: \ one DP row per word operation, \ $V \leftarrow (V + (V \mathbin{\&} M)) \mid (V "
                  r"\mathbin{\&} \lnot M)$ \ (Allison and Dix; \ Hyyr\"o)", font_size=21, color=YES),
            label(r"the same trick powers \texttt{diff}, \ DNA aligners, \ and the bit-parallel matcher inside "
                  r"\texttt{agrep}", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "Put those sixty-four answers in one word to work, and big jobs shrink. The idea goes back to a 1970 "
            "paper, known as the method of the Four Russians. <bookmark mark='a'/> They cut a problem into tiny "
            "pieces and looked the answers up in a table. We do something simpler, and let the processor handle "
            "sixty-four bits at a time. <bookmark mark='b'/> Which cities can reach which others? Packed "
            "sixty-four to a word, the answers come much faster, and separate searches confirm every one. "
            "<bookmark mark='c'/> What do two long texts have in common? Same story. Both ratios are in the "
            "table. <bookmark mark='d'/> It's still the same amount of work in the end, only packed more tightly. "
            "But a constant factor that large is worth having."
        ) as vo:
            self.play(FadeIn(head), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:3]], lag_ratio=0.3), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[3:5]], lag_ratio=0.3), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
