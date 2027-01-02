from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Simd(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.scan()
        self.autovec()
        self.swiss()

    def way_in(self):
        with self.voiceover(
            "You have thirty-two biscuits to cut out of a sheet of dough. <bookmark mark='a'/> One cutter, one "
            "press, one biscuit. That's thirty-two presses. <bookmark mark='b'/> Now fix thirty-two cutters to "
            "one big frame. One press, and they're all done. <bookmark mark='c'/> There's a catch: every biscuit "
            "gets the same shape. A processor owns a tool like that. What work fits it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(VGroup(*[Circle(radius=0.34, stroke_color='#B97A3C', stroke_width=3).set_fill('#E3B778', 1) for _ in range(8)]).arrange(RIGHT, buff=0.15), r"thirty-two to cut"),
                B.Panel(B.row(Circle(radius=0.9, stroke_color='#B97A3C', stroke_width=3).set_fill('#E3B778', 1), B.say_(r'$\times$ 32', '#FF7A7A', 130), buff=0.6), r"one press each"),
                B.Panel(VGroup(*[Circle(radius=0.34, stroke_color='#B97A3C', stroke_width=3).set_fill('#E3B778', 1) for _ in range(32)]).arrange_in_grid(4, 8, buff=0.12), r"one press for all"),
                B.Panel(D.chip(2.6), r"which work fits this tool?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Algorithm engineering II: \ SIMD and hashing", r"What if one instruction could "
                            r"look at 32 bytes?", lit=(2017, 2019), extra=((2017, r"Abseil's Swiss tables"),
                                                                           (2019, r"simdjson")), part=PART, said="Chapter ten. Algorithm engineering, part two: vector instructions and hashing.")

    def scan(self):
        self.ask(r"One AVX2 compare classifies \\ how many bytes as letters?", [r"1", r"8", r"32"], 2,
                 say="One AVX2 instruction checks bytes against a range. How many bytes at once?",
                 reveal="Thirty-two.")
        t = load("simd")["token"]
        head = label(r"Finding words, \ 32 bytes at a time", font_size=34).to_edge(UP, buff=0.3)
        text = "It was the best of times, it wa"
        cw = 0.34
        cells = VGroup(*[VGroup(Rectangle(width=cw, height=0.46, stroke_color=GREY_D, stroke_width=1),
                                mono(ch if ch != " " else "_", 18, WHITE)) for ch in text])
        for c in cells:
            c[1].move_to(c[0])
        cells.arrange(RIGHT, buff=0).next_to(head, DOWN, buff=0.5).shift(RIGHT * 0.9)
        is_l = [ch.isalpha() for ch in text]
        bits = VGroup(*[mono("1" if b else "0", 18, YES if b else GREY_C).next_to(c, DOWN, buff=0.12)
                        for b, c in zip(is_l, cells)])
        starts = [b and (i == 0 or not is_l[i - 1]) for i, b in enumerate(is_l)]
        sb = VGroup(*[mono("1" if b else "0", 18, HEAD if b else GREY_C).next_to(x, DOWN, buff=0.12)
                      for b, x in zip(starts, bits)])
        bl = label(r"letters $L$", font_size=18, color=YES).next_to(bits, LEFT, buff=0.2)
        sl = label(r"starts $L \mathbin{\&} \lnot(L \ll 1)$", font_size=18, color=HEAD).next_to(sb, LEFT, buff=0.2)
        steps = VGroup(
            label(r"load 32 bytes; \ OR \texttt{0x20} lower-cases letters; \ subtract \texttt{'a'}; \ letters are "
                  r"those $\le 25$", font_size=21, color=WHITE),
            label(r"one \texttt{movemask} turns 32 comparisons into a 32-bit word $L$", font_size=21, color=YES),
            label(r"word starts and ends are bit operations on $L$; \ popcount counts them", font_size=21, color=HEAD),
            label(rf"the whole corpus, \ {t['bytes'] / 1e6:.0f} MB: \ byte by byte {t['scalar_s'] * 1000:.1f} ms "
                  rf"\ ({t['bytes'] / t['scalar_s'] / 1e9:.2f} GB/s); \ AVX2 {t['simd_s'] * 1000:.1f} ms \ "
                  rf"({t['bytes'] / t['simd_s'] / 1e9:.1f} GB/s): \ {t['scalar_s'] / t['simd_s']:.1f}$\times$",
                  font_size=21, color=YES),
            label(rf"both find {words(t['words'])} words and {words(t['letters'])} letters; \ simdjson parses JSON this "
                  r"way \ (Langdale and Lemire, 2019)", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.2).next_to(sb, DOWN, buff=0.45)
        with self.voiceover(
            
            "Where do the words begin? That's the question a word counter asks most. <bookmark mark='a'/> So load "
            "thirty-two letters at once, turn capitals into small letters, and ask of all of them together: are "
            "you between a and z? <bookmark mark='b'/> One more instruction gathers the thirty-two answers into "
            "thirty-two bits. <bookmark mark='c'/> A word starts where there's a letter and the place before it "
            "isn't one. That's a shift and an and. <bookmark mark='d'/> Here are the times for the whole shelf of "
            "novels, one byte at a time, and thirty-two at a time. We checked every letter and every word start. "
            "<bookmark mark='e'/> A program called simdjson reads web data with the same kind of trick."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cells))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(b) for b in bits], lag_ratio=0.03), FadeIn(bl), FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(b) for b in sb], lag_ratio=0.03), FadeIn(sl), FadeIn(steps[2]))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
            vo.wait_until("e")
            self.play(FadeIn(steps[4]))
        self.wait(0.3)
        self.clear_scene()

    def autovec(self):
        v = load("vector")
        o1, o3 = v["o1"], v["o3"]
        head = label(r"Letting the compiler vectorize", font_size=34).to_edge(UP, buff=0.35)
        rows = [[r"\texttt{y[i] = a * x[i] + y[i]}", f"{o1['saxpy']:.2f}", f"{o3['saxpy']:.2f}",
                 rf"{o1['saxpy'] / o3['saxpy']:.1f}$\times$"],
                [r"\texttt{s += x[i]}", rf"{o1['isum']:.2f}", f"{o3['isum']:.2f}", rf"{o1['isum'] / o3['isum']:.1f}$\times$"],
                [r"\texttt{x[i] += x[i - 1]}", rf"{o1['prefix']:.2f}", f"{o3['prefix']:.2f}",
                 rf"{o1['prefix'] / o3['prefix']:.1f}$\times$"]]
        tab = grid_table([r"loop \ (65,536 elements)", r"\texttt{-O1}, \ ns", r"\texttt{-O3 -march=native}",
                          r"speedup"], rows, widths=[4.8, 2.0, 3.4, 1.6], row_h=0.48, font_size=21, mono_cols=(),
                         colors=[[YES] * 4, [YES] * 4, [NO] * 4])
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        notes = VGroup(
            label(r"independent iterations: \ the compiler packs 8 or 16 values into each vector instruction", font_size=21,
                  color=YES),
            label(r"\texttt{restrict} promises the arrays don't overlap; \ without it the compiler must check or give up",
                  font_size=21, color=WHITE),
            label(r"prefix iterations are dependent; \ this timer also includes an array copy \\ the build comparison changes several optimizations", font_size=21, color=NO),
            label(r"write simple loops over arrays, \ and read the compiler's report \ (\texttt{-fopt-info-vec})",
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "Often you don't have to do this by hand. The compiler will. <bookmark mark='a'/> Here are three "
            "small loops, compiled first with little effort and then with a lot. In the first two, each step "
            "stands alone, so the compiler packs many into one instruction. <bookmark mark='b'/> It needs to know "
            "that the two arrays don't overlap. The word restrict is your promise that they don't. If you break "
            "it, the program may simply be wrong. <bookmark mark='c'/> In the third loop, each step needs the "
            "result of the one before, so they can't all go at once. <bookmark mark='d'/> The stronger setting "
            "changes other things too, so don't credit the whole gain to vectors. If you want to be sure, read "
            "the instructions it produced."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[1])), FadeIn(VGroup(*tab.cells[2])), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[3])), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def swiss(self):
        s = load("simd")
        head = label(r"Swiss tables: \ probing 16 slots with one compare", font_size=32).to_edge(UP, buff=0.3)
        cw = 0.34
        ctrl = [0x80, 0x15, 0x80, 0x3a, 0x15, 0x80, 0x07, 0x61, 0x80, 0x80, 0x15, 0x22, 0x80, 0x4c, 0x80, 0x09]
        grp = VGroup(*[VGroup(Rectangle(width=cw, height=0.46, stroke_color=GREY_B, stroke_width=1).set_fill(
            GREY_D if c == 0x80 else DATA, 0.25 if c == 0x80 else 0.5),
            mono("--" if c == 0x80 else f"{c:02x}", 13, WHITE)) for c in ctrl])
        for g in grp:
            g[1].move_to(g[0])
        grp.arrange(RIGHT, buff=0).next_to(head, DOWN, buff=0.55).to_edge(LEFT, buff=0.8)
        gl = label(r"one group: \ 16 control bytes", font_size=18, color=GREY_A).next_to(grp, UP, buff=0.1)
        hits = VGroup(*[SurroundingRectangle(grp[i], color=YES, buff=0.02, stroke_width=3)
                        for i, c in enumerate(ctrl) if c == 0x15])
        expl = VGroup(
            label(r"hash $\to$ $H_1$ picks the group, \ $H_2$ = 7 bits", font_size=20, color=WHITE),
            label(r"compare $H_2$ with all 16 bytes: \ a bitmask of candidates", font_size=20, color=YES),
            label(r"an empty byte in the group ends the search", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(grp, RIGHT, buff=0.5)
        if expl.get_right()[0] > 6.9:
            expl.shift(LEFT * (expl.get_right()[0] - 6.9))

        def pick(rows, k):
            return next(r for r in rows if r["logcap"] == k)
        h5 = pick(s["load_0.5"], 24)
        h8 = pick(s["load_0.875"], 24)
        rows = [[r"\texttt{std::unordered\_map} \ (chaining)", f"{h5['umap_get']:.0f}", f"{h8['umap_get']:.0f}",
                 f"{h8['umap_ins']:.0f}"],
                [r"linear probing", f"{h5['linear_get']:.0f}", f"{h8['linear_get']:.0f}", f"{h8['linear_ins']:.0f}"],
                [r"Swiss-style \ (SSE2 groups)", f"{h5['swiss_get']:.0f}", f"{h8['swiss_get']:.0f}",
                 f"{h8['swiss_ins']:.0f}"]]
        tab = grid_table([r"OA cap $2^{24}$, \ ns per operation", r"find, \ request $\tfrac12$", r"find, \ request $\tfrac78$",
                          r"insert, \ request $\tfrac78$"], rows, widths=[5.0, 2.2, 2.2, 2.4], row_h=0.46, font_size=21,
                         mono_cols=(), colors=[[GREY_A] * 4, [NO] * 4, [YES] * 4])
        tab.next_to(grp, DOWN, buff=0.8).set_x(0)
        notes = VGroup(
            label('half the probes reuse inserted keys; half are random; every answer checked', font_size=20,
                  color=GREY_A),
            label('load requests apply to OA tables; unordered map has its own bucket count', font_size=21, color=YES),
            label('teaching SSE2 groups and this GCC chained map; no hardware-miss counters', font_size=21,
                  color=NO),
            label(r"Google's Abseil (2017), \ Rust's \texttt{HashMap}, \ Facebook's F14: \ all this design", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.18).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            
            "The same tool speeds up a hash table. <bookmark mark='a'/> Beside each slot, keep one small byte: "
            "either empty, or seven bits of the key's hash. Sixteen of them sit side by side. <bookmark "
            "mark='b'/> One instruction compares all sixteen, and points at the few slots worth opening. Then you "
            "check the full key. <bookmark mark='c'/> We raced three tables: the standard one, a simple open one, "
            "and this one, which is called a Swiss table. <bookmark mark='d'/> Here are the times for finding and "
            "adding, with the tables half full and nearly full. The standard table chooses its own size. "
            "<bookmark mark='e'/> Ours is a small teaching copy. Google's version, Abseil, does far more, and the "
            "hash tables in Rust are built on the same design."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(grp), FadeIn(gl), FadeIn(expl[0]))
            vo.wait_until("b")
            self.play(Create(hits), FadeIn(expl[1]), FadeIn(expl[2]))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(FadeIn(notes[1]))
            vo.wait_until("e")
            self.play(FadeIn(notes[2]), FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why is $3^n$ the submask total?", r"Each bit: outside, mask only, or both"),
             (r"What does SIMD trade?", r"One instruction across many data lanes")],
            narration="Checkpoint. Why do submask enumerations total three to the n? And what does SIMD trade?",
            answers_narration="Each bit is outside the mask, in the mask only, or in both. And it applies one instruction "
                              "to many lanes of data at once.")
