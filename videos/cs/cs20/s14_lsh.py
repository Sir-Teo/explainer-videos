from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as SB
from explainer.cs import pics as pix

import random

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Lsh(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.jaccard()
        self.minhash()
        self.bands()
        self.novels()

    def way_in(self):
        with self.voiceover(
            "A teacher is reading essays, and something feels familiar. Hasn't this one been in the pile before, "
            "with a few words changed? <bookmark mark='a'/> With thirty essays, you can go back and look. "
            "<bookmark mark='b'/> With a million, comparing each one with all the others would never end. "
            "<bookmark mark='c'/> The trick is to make copies fall into the same tray by themselves."
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(picture("two_docs > ?"), r"haven't I read this before?"),
                SB.Panel(picture("folder > magnifier"), r"thirty essays: go back and look"),
                SB.Panel(picture("folder*16 > hourglass"), r"a million: never finished"),
                SB.Panel(SB.row(SB.pic('two_docs', 2.6), SB.arrow(), pix.cells(['','2',''], lit=(1,), side=1.3), buff=0.7), r"let copies find each other"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Near-duplicates: \ MinHash and LSH", r"Which of 600 million pairs are alike?", lit=(1997, 1998), extra=((1997, r"Broder's MinHash"), (1998, r"Indyk--Motwani LSH")), part=PART, said='Chapter thirteen. Near-duplicates: MinHash and locality-sensitive hashing.')

    def jaccard(self):
        def shingles():
            w = pix.cells(("the", "king's", "attorney", "is", "informed", "by", "a"), color=GREY_B, side=1.5, size=50)
            lines = VGroup(*[Line([w[k].get_left()[0] + 0.1, -0.95 - 0.32 * k, 0], [w[k + 4].get_right()[0] - 0.1, -0.95 - 0.32 * k, 0], stroke_width=12, color=c) for k, c in enumerate((DATA, LAM, YES))])
            return VGroup(w, lines)
        
        
        def venn():
            a, b = Circle(radius=1.6, stroke_width=6, color=DATA, fill_opacity=0.15).shift(LEFT * 1.0), Circle(radius=1.6, stroke_width=6, color=LAM, fill_opacity=0.15).shift(RIGHT * 1.0)
            m = Intersection(a, b, color=YES, fill_opacity=0.6, stroke_width=0)
            return VGroup(a, b, m, MathTex(r"J = \frac{|A \cap B|}{|A \cup B|}", font_size=80, color=YES).move_to(RIGHT * 5.2))
        with self.voiceover(
            (
            'Search engines, plagiarism detectors and the people who clean training data for language models all '
            "need to find documents that are nearly the same. <bookmark mark='a'/> Represent a passage by its "
            "shingles, every run of five consecutive words. <bookmark mark='b'/> Two passages are as alike as the "
            'share of shingles they have in common: the Jaccard similarity, the size of the intersection over the '
            "size of the union. <bookmark mark='c'/> These two lines, from two versions of the same letter in The "
            'Count of Monte Cristo, share four of their ten distinct shingles, because changing one word breaks '
            "every shingle that contains it. <bookmark mark='d'/> The novels have thirty-four thousand paragraphs of"
            ' forty words or more. Comparing every pair means almost six hundred million comparisons of sets.'
        )
        ) as vo:
            SB.storyboard(self, vo, "abcd", [
                SB.Panel(SB.row(SB.pic("two_docs", 3.0), buff=0), r"how alike are two paragraphs?", HEAD),
                SB.Panel(shingles(), r"shingles: every run of five words", WHITE),
                SB.Panel(venn(), r"alike: what they share, out of all they have", YES),
                SB.Panel(SB.row(pix.over(SB.row(label(r"a friend", font_size=60, color=DATA), label(r"to", font_size=76, color=NO), label(r"the throne", font_size=60, color=DATA), buff=0.25), SB.row(label(r"a friend", font_size=60, color=LAM), label(r"of", font_size=76, color=NO), label(r"the throne", font_size=60, color=LAM), buff=0.25), buff=0.5), label(r"$J = \frac{4}{10}$", font_size=120, color=HEAD), buff=1.0), r"one changed word breaks every shingle it is in", HEAD),
                SB.Panel(SB.row(SB.named(SB.say_("34,525", GREY_A, 110), r"paragraphs", GREY_A, 48), SB.arrow(), SB.named(SB.say_(r"596 million", NO, 110), r"pairs", GREY_A, 48), buff=0.8), r"too many to compare one by one", NO),
            ])
        self.clear_scene()

    def minhash(self):
        self.ask(r"Two sets with Jaccard similarity 0.6. \\ The chance their MinHashes agree?", [r"0.36", r"0.6", r"0.8"], 1,
                 say="Two sets overlap with Jaccard similarity point six. What's the chance their MinHash values are equal?",
                 reveal="Exactly point six: the minimum lands in the overlap with that probability.")
        head = label(r"MinHash: \ one number that agrees with probability $J$", font_size=34).to_edge(UP, buff=0.35)
        rng = random.Random(7)
        A = set(range(0, 14))
        B = set(range(6, 22))
        U = sorted(A | B)
        order = U[:]
        rng.shuffle(order)
        cells = VGroup()
        for x in order:
            col = YES if (x in A and x in B) else (DATA if x in A else LAM)
            cells.add(Square(side_length=0.42, stroke_width=1, stroke_color=GREY_C, fill_color=col, fill_opacity=0.7))
        cells.arrange(RIGHT, buff=0.04).move_to(UP * 1.0)
        leg = VGroup(label(r"only in $A$", font_size=18, color=DATA), label(r"in both", font_size=18, color=YES),
                     label(r"only in $B$", font_size=18, color=LAM)).arrange(RIGHT, buff=0.6).next_to(cells, UP,
                                                                                                  buff=0.3)
        arrow = Arrow(cells[0].get_bottom() + DOWN * 0.7, cells[0].get_bottom(), color=HEAD, buff=0.05)
        txt = label(r"a random order of all shingles: \ the first one belonging to $A \cup B$", font_size=20,
                    color=HEAD).next_to(arrow, DOWN, buff=0.1).align_to(cells, LEFT)
        lines = VGroup(
            label(r"$h_{\min}(A) = h_{\min}(B)$ \ exactly when that first shingle is in both \ (here it is only "
                  r"in $A$: \ they differ)", font_size=22, color=WHITE),
            MathTex(r"\Pr[h_{\min}(A) = h_{\min}(B)] = \frac{|A \cap B|}{|A \cup B|} = J", font_size=36, color=YES),
            label(r"100 independent ideal rows: \ worst standard error 0.05; \ affine hashes are an approximation", font_size=21, color=LAM),
            label(r"Broder (1997), \ for AltaVista's crawl of the Web", font_size=19, color=GREY_B),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            (
            
            "In 1997 Andrei Broder found a way to compare two passages with a single number. <bookmark mark='a'/> "
            "Put all their shingles in one random order. <bookmark mark='b'/> Now look at which comes first. If "
            "it belongs to both passages, they agree. If it belongs to only one, they don't. Every shingle is "
            "equally likely to be first. <bookmark mark='c'/> So the chance that they agree is exactly the share "
            "they have in common. <bookmark mark='d'/> Do it a hundred times, and you have a good estimate, "
            "typically within about five hundredths. Real programs use quick hashes in place of a truly random "
            "order. So that's an approximation, and we tested it."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(cells), FadeIn(leg))
            vo.wait_until("a")
            self.play(GrowArrow(arrow), FadeIn(txt))
            vo.wait_until("b")
            self.play(FadeIn(lines[0]), Indicate(cells[0]))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
            vo.wait_until("d")
            self.play(FadeIn(lines[2]), FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def bands(self):
        d = load("minhash")
        head = label(r"Banding: \ hash the signatures themselves", font_size=34).to_edge(UP, buff=0.35)
        pts = VGroup(
            label(r"cut each signature into $b = 20$ bands of $r = 5$ numbers", font_size=21, color=WHITE),
            label(r"two paragraphs become candidates if \textbf{some} band matches exactly", font_size=21,
                  color=WHITE),
            MathTex(r"\Pr[\text{candidates}] = 1 - (1 - J^{\,r})^{b}", font_size=36, color=YES),
            label(r"independent minwise model: \ smooth probability curve, \ not a hard threshold", font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.25).to_edge(LEFT, buff=0.5).shift(UP * 0.5)
        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 1, 0.25], x_length=5.0, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(RIGHT, buff=0.7).shift(DOWN * 0.4)
        curve = ax.plot(lambda s: 1 - (1 - s ** 5) ** 20, x_range=[0, 1], color=YES)
        dots = VGroup(*[Dot(ax.c2p(c["lo"] + 0.05, c["hit"]), radius=0.07, color=HEAD) for c in d["curve"]])
        xl = VGroup(*[label(f"{x:.1f}", font_size=16, color=GREY_B).next_to(ax.c2p(x, 0), DOWN, buff=0.1)
                      for x in (0, 0.2, 0.4, 0.6, 0.8, 1.0)])
        xt = label(r"similarity $J$", font_size=18, color=GREY_A).next_to(xl, DOWN, buff=0.1)
        yt = label(r"found", font_size=18, color=GREY_A).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        leg = label(r"dots: 600 planted copies with words changed at random", font_size=17, color=HEAD
                    ).next_to(ax, DOWN, buff=0.75)
        with self.voiceover(
            (
            
            "Each passage is now just a hundred numbers. But there are still hundreds of millions of pairs. "
            "<bookmark mark='a'/> So cut each hundred into twenty bands of five, and sort the passages by band. "
            "<bookmark mark='b'/> Two passages are compared only if some band matches exactly. <bookmark "
            "mark='c'/> Say they share a part J. One band matches with a chance of J to the fifth. With twenty "
            "bands, at least one matches with the chance you see here. <bookmark mark='d'/> Near-copies almost "
            "always meet, and strangers almost never do. In between, it's a smooth curve. The dots are six "
            "hundred copies that we edited ourselves, to compare with the theory."
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(xt), FadeIn(yt))
            for mk, p in zip("abcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
                if mk == "c":
                    self.play(Create(curve))
            self.play(LaggedStart(*[GrowFromCenter(x) for x in dots], lag_ratio=0.15), FadeIn(leg))
        self.wait(0.3)
        self.clear_scene()

    def novels(self):
        d = load("minhash")
        head = label(r"Near-duplicates in thirty novels", font_size=34).to_edge(UP, buff=0.35)
        stats = VGroup(
            label(rf"{words(d['paragraphs'])} paragraphs, \ {big_m(d['shingles'])} shingles, \ "
                  rf"{big_m(d['pairs'])} pairs", font_size=22, color=GREY_A),
            label(rf"signatures: \ {d['t_sig']:.1f} s; \ banding: \ {d['t_band']:.1f} s; \ candidates: \ "
                  rf"{d['candidates']}", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.2).next_to(head, DOWN, buff=0.35)
        rows = []
        for t in d["truth"]:
            a, b = t["a"], t["b"]
            where = a if a == b else rf"{a} \ / \ {b}"
            rows.append([f"{t['j']:.2f}", where, r"\textit{" + tex_escape(t["text_a"][:44]) + r"...}",
                         r"found" if t["found"] else r"---"])
        tab = grid_table([r"$J$", r"where", r"begins", r"LSH"], rows, widths=[0.9, 5.0, 5.8, 1.0], row_h=0.42,
                         font_size=16, mono_cols=(),
                         colors=[[YES if t["found"] else GREY_A, WHITE, GREY_B, YES if t["found"] else GREY_D]
                                 for t in d["truth"]]).next_to(stats, DOWN, buff=0.4)
        note_ = VGroup(
            label(r"exact inventory: \ every posting list; \ all positive-intersection pairs; \ no shingle-ID collisions",
                  font_size=19, color=GREY_A),
            label(r"observed recall: \ $J\ge0.2$: 3/7; \ $J\ge0.5$: 2/2; \ $J\ge0.8$: 1/1", font_size=19, color=WHITE),
            label(r"in practice: \ Google's near-duplicate crawler \ (SimHash), \ dedup of LLM training data "
                  r"(MinHash)", font_size=19, color=LAM),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            f"Now the novels. <bookmark mark='a'/> We use collision-free dictionary IDs for whole five-word shingles."
            f' The producer records actual signature and banding times, yielding '
            f"{d['candidates']}"
            f" candidate pairs. Timing includes the stated stages only. <bookmark mark='b'/> An exhaustive inverted "
            f'index includes every posting list, even common shingles. Every pair with positive intersection is '
            f'checked using exact integer intersection and union counts. Seven pairs have Jaccard similarity at least'
            f" one fifth. <bookmark mark='c'/> Recall is reported with its threshold: finding two of two pairs above "
            f'one half does not mean finding all seven above one fifth. The table gives exact scores and candidate '
            f"flags for the full seven-pair inventory. <bookmark mark='d'/> Broader applications include web-page "
            f'similarity and training-data deduplication. SimHash is a different locality-sensitive sketch; practical'
            f' systems must also select thresholds and verify candidate pairs.'
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(stats))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2), FadeIn(note_[0]))
            vo.wait_until("c")
            self.play(FadeIn(note_[1]))
            vo.wait_until("d")
            self.play(FadeIn(note_[2]))
        self.wait(0.3)
        self.clear_scene()


def tex_escape(t):
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"),
                 ("{", r"\{"), ("}", r"\}"), ("~", r"\~{}"), ("^", r"\^{}"), ('"', "")):
        t = t.replace(a, b)
    return t


def big_m(n):
    if n >= 1e8:
        return f"{n / 1e6:.0f} million"
    if n >= 1e6:
        return f"{n / 1e6:.1f} million"
    return words(n)
