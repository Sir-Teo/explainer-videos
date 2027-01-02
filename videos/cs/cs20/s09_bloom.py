from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)

M = 32


def bit_array(y=0.6, w=0.36):
    cells = VGroup()
    for i in range(M):
        sq = Square(side_length=w, stroke_color=GREY_C, stroke_width=1.2, fill_color=GREY_E, fill_opacity=0.6)
        cells.add(VGroup(sq, mono("0", 14, GREY_B).move_to(sq)))
    cells.arrange(RIGHT, buff=0.02).move_to([0, y, 0])
    idx = VGroup(*[mono(str(i), 10, GREY_D).next_to(c, DOWN, buff=0.06) for i, c in enumerate(cells)])
    return cells, idx


class Bloom(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tiny()
        self.derive()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "You pick a new name for a game with millions of players. Is it taken? <bookmark mark='a'/> Looking "
            "it up in a huge list far away takes time. <bookmark mark='b'/> So there's a little note by the door. "
            "It says one of two things: certainly free, or probably taken. <bookmark mark='c'/> The first is "
            "never wrong. And for that it doesn't keep a single name."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("controller > ?"), r"is this name taken?"),
                B.Panel(picture("warehouse + clock"), r"the full list is far away"),
                B.Panel(B.row(pix.box('certainly free', color='#4CD98A', size=52), pix.box('probably taken', color='#FFD166', size=52), buff=0.7), r"a note with two answers"),
                B.Panel(picture("!bookshelf > seal"), r"no names kept, and never wrong"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Bloom filters", r"Can a set forget its members and still answer?", lit=(1970,), extra=((1970, r"Bloom's filter"),), part=PART, said='Chapter eight. Bloom filters.')

    def tiny(self):
        d = load("bloom")
        head = label(r"32 bits, \ 3 hash functions", font_size=34).to_edge(UP, buff=0.35)
        cells, idx = bit_array()
        on = set()
        with self.voiceover(
            (
            'In 1970 Burton Bloom asked how to test membership in a set using far less memory than the set itself, '
            "if we accept an occasional wrong yes. <bookmark mark='a'/> Take an array of bits, all zero, and three "
            "hash functions. <bookmark mark='b'/> To add a word, hash it three times and set those three bits. Here "
            "go six words from Moby-Dick. <bookmark mark='c'/> The words themselves are not stored anywhere. Only "
            'bits remain.'
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(cells), FadeIn(idx))
            vo.wait_until("b")
            insertion_scale = min(1.0, max(0.05, (vo.until("c", minimum=0) - 1.0) / (1.3*len(d["tiny_idx"]))))
            for w, ix in d["tiny_idx"].items():
                tag = label(rf"\texttt{{{w}}}", font_size=24, color=DATA).move_to(UP * 2.2)
                arrows = VGroup(*[Arrow(tag.get_bottom(), cells[i].get_top(), buff=0.08, stroke_width=2,
                                        color=DATA, max_tip_length_to_length_ratio=0.06) for i in ix])
                self.play(FadeIn(tag), *[GrowArrow(a) for a in arrows], run_time=0.6*insertion_scale)
                anims = []
                for i in ix:
                    on.add(i)
                    anims.append(cells[i][0].animate.set_fill(DATA, 0.85))
                    anims.append(Transform(cells[i][1], mono("1", 14, WHITE).move_to(cells[i][0])))
                self.play(*anims, run_time=0.4*insertion_scale)
                self.play(FadeOut(tag), FadeOut(arrows), run_time=0.3*insertion_scale)
            vo.wait_until("c")
            fill = label(rf"{len(on)} of 32 bits set", font_size=22, color=GREY_A).to_edge(DOWN, buff=1.6)
            self.play(FadeIn(fill))
        self.wait(0.3)
        q = d["tiny_queries"]
        order = ["dog", "boat", "ocean", "deck"]
        res = VGroup()
        with self.voiceover(
            (
            "To ask whether a word is in the set, check its three bits. <bookmark mark='a'/> Dog: one of its bits is"
            " zero, so dog was certainly never added. <bookmark mark='b'/> Boat: also a zero, certainly not. "
            "<bookmark mark='c'/> Ocean: all three of its bits are set, by whale, so the filter says yes, wrongly. A"
            " false positive. <bookmark mark='d'/> Deck: also yes, its bits set by harpoon and Queequeg. A Bloom "
            "filter never says no to a word that is in the set, but it sometimes says yes to one that isn't. How "
            'often?'
        )
        ) as vo:
            self.play(FadeOut(fill))
            for mk, w in zip("abcd", order):
                vo.wait_until(mk)
                ix, ans = q[w]
                tag = label(rf"\texttt{{{w}}}?", font_size=24, color=HEAD).move_to(UP * 2.2)
                arrows = VGroup(*[Arrow(tag.get_bottom(), cells[i].get_top(), buff=0.08, stroke_width=2,
                                        color=HEAD, max_tip_length_to_length_ratio=0.06) for i in ix])
                self.play(FadeIn(tag), *[GrowArrow(a) for a in arrows], run_time=0.6)
                zero = [i for i in ix if i not in on]
                if zero:
                    self.play(*[Indicate(cells[i], color=NO) for i in zero])
                    txt = label(rf"\texttt{{{w}}}: \ a 0, \ so \textbf{{no}}", font_size=22, color=YES)
                else:
                    self.play(*[Indicate(cells[i], color=HEAD) for i in ix])
                    txt = label(rf"\texttt{{{w}}}: \ all 1, \ so \textbf{{yes}} \ (wrong)", font_size=22, color=NO)
                res.add(txt)
                res.arrange(RIGHT, buff=0.6).to_edge(DOWN, buff=1.0)
                self.play(FadeIn(txt), FadeOut(tag), FadeOut(arrows))
        self.wait(0.3)
        self.clear_scene()

    def derive(self):
        self.ask(r"A Bloom filter with 10 bits per word, \\ the best number of hashes. False positives?",
                 [r"about 10\%", r"about 1\%", r"about 0.1\%"], 1,
                 say="Ten bits per word, and the best number of hash functions. How often does a Bloom filter say yes wrongly?",
                 reveal="About one percent.")
        head = label(r"The false-positive rate", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"$n$ words, \ $m$ bits, \ $k$ hashes \ (ideal independent uniform hash placements)", font_size=22,
                  color=WHITE),
            MathTex(r"\Pr[\text{a given bit is still } 0] = \left(1 - \frac1m\right)^{kn} \approx e^{-kn/m}",
                    font_size=34, color=LAM),
            MathTex(r"\Pr[\text{false positive}] \approx \left(1 - e^{-kn/m}\right)^{k}", font_size=38, color=YES),
            label(r"few hashes: \ too few probes; \ many hashes: \ the array fills up", font_size=21,
                  color=GREY_A),
            MathTex(r"\text{best } k = \frac{m}{n} \ln 2 \quad\Longrightarrow\quad \text{modeled occupancy is one half;}"
                    r"\quad \Pr \approx 0.6185^{\,m/n}", font_size=32, color=HEAD),
            label(r"each extra bit per word cuts the error by about a factor of $1.6$; \ ten bits per word: \ about "
                  r"1\%", font_size=21, color=WHITE),
        ).arrange(DOWN, buff=0.32).next_to(head, DOWN, buff=0.45)
        with self.voiceover(
            (
            
            "How often will it say yes by mistake? Say we have n words, m bits, and k hashes for each word. "
            "<bookmark mark='a'/> The chance that one bit is missed by all of them is about e to the minus k n "
            "over m. <bookmark mark='b'/> A stranger gets through only if all k of its bits happen to be on. So "
            "take one minus that number, to the power k. <bookmark mark='c'/> There's a balance. With too few "
            "hashes, you hardly check anything. With too many, the board fills up with ones. <bookmark mark='d'/> "
            "The best k is m over n, times the natural log of two. Then about half the bits are on, and the error "
            "is 0.6185 to the power m over n. <bookmark mark='e'/> Every extra bit per word makes mistakes about "
            "1.6 times rarer. Ten bits per word give about one percent. This assumes perfectly random hashes. "
            "Ours aren't, so we'll measure."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            for mk, ln in zip("abcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("bloom")
        head = label(rf"The novels' {words(d['n'])} distinct words, \ {words(d['probes'])} non-words asked",
                     font_size=30).to_edge(UP, buff=0.35)
        ten = [r for r in d["rows"] if r["bits_per_word"] == 10 and r["k"] >= 2]
        ax = Axes(x_range=[0, 13, 2], y_range=[0, 0.035, 0.01], x_length=6.0, y_length=3.4,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=1.0).shift(DOWN * 0.4)
        curve = ax.plot(lambda k: (1 - math.exp(-k / 10)) ** k, x_range=[2.0, 13], color=LAM)
        dots = VGroup(*[Dot(ax.c2p(r["k"], r["measured"]), radius=0.07, color=YES) for r in ten])
        xl = VGroup(*[label(str(x), font_size=16, color=GREY_B).next_to(ax.c2p(x, 0), DOWN, buff=0.1)
                      for x in (2, 4, 6, 8, 10, 12)])
        yl = VGroup(*[label(rf"{y}\%", font_size=16, color=GREY_B).next_to(ax.c2p(0, y / 100), LEFT, buff=0.1)
                      for y in (1, 2, 3)])
        xt = label(r"hash functions $k$ \ (10 bits per word)", font_size=18, color=GREY_A).next_to(xl, DOWN, buff=0.15)
        leg = VGroup(label(r"ideal approximation $(1 - e^{-k/10})^k$", font_size=18, color=LAM),
                     label(r"measured", font_size=18, color=YES)).arrange(RIGHT, buff=0.5).next_to(ax, UP, buff=0.1)
        best = next(r for r in ten if r["k"] == 7)
        sixteen = next(r for r in d["rows"] if r["bits_per_word"] == 16 and r["k"] == 11)
        side = VGroup(
            label(rf"$k = 7$: \ {best['measured'] * 100:.3f}\% \ against {best['theory'] * 100:.3f}\%",
                  font_size=20, color=YES),
            label(rf"bits set: \ {best['fill'] * 100:.1f}\%", font_size=20, color=GREY_A),
            label(rf"16 bits per word, \ $k = 11$: \ {sixteen['measured'] * 100:.3f}\%", font_size=20, color=YES),
            label(rf"packed bit array: \ {d['kb_10']:.0f} KiB, \ against {d['vocab_bytes'] / 1024:.0f} KiB of letters", font_size=20,
                  color=HEAD),
            label(r"no word in the set was ever missed", font_size=20, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.5).shift(UP * 0.2)
        var = label(r"variants: \ counting filters (deletions); \ cuckoo filters (Fan et al., 2014); \ "
                    r"in practice: \ every LSM-tree database, \ Part 34", font_size=19, color=GREY_A
                    ).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            f'Now a real one: all '
            f"{words(d['n'])}"
            f' distinct words of the novels, ten bits per word, queried with a hundred thousand random strings that '
            f"are not words of the novels. <bookmark mark='a'/> The purple curve is the formula, and the green dots "
            f"are what we measured for each number of hash functions. <bookmark mark='b'/> At the best k, seven, "
            f"{best['measured'] * 100:.2f}"
            f' percent of the non-words slipped through, against a predicted '
            f"{best['theory'] * 100:.2f}"
            f", and almost exactly half the bits were set. <bookmark mark='c'/> With sixteen bits per word the rate "
            f"falls to one in two thousand. <bookmark mark='d'/> The packed filter takes about seventy-one kibibytes, while just the "
            f'letters of the words take about four hundred and forty-two kibibytes. Every inserted word was checked; none was missed. <bookmark '
            f"mark='e'/> Counting filters allow deletions, cuckoo filters do better at low error rates, and nearly "
            f'every log-structured database keeps a Bloom filter per file to skip disk reads, as Part 34 will show.'
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt))
            vo.wait_until("a")
            self.play(Create(curve), FadeIn(leg))
            self.play(LaggedStart(*[GrowFromCenter(x) for x in dots], lag_ratio=0.2))
            vo.wait_until("b")
            self.play(FadeIn(side[0]), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), FadeIn(side[4]))
            vo.wait_until("e")
            self.play(FadeIn(var))
        self.wait(0.3)
        self.clear_scene()
