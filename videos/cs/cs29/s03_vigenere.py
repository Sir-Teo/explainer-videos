from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import crypto as K
from videos.cs.cs29.common import (BG, DATA, HEAD, NO, PART, YES, fit_right, load, mono)

A2Z = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def chi2(col, shift):
    n = len(col)
    obs = [0] * 26
    for c in col:
        obs[(A2Z.index(c) - shift) % 26] += 1
    return sum((obs[i] - n * K.ENGLISH_FREQ[A2Z[i]]) ** 2 / (n * K.ENGLISH_FREQ[A2Z[i]]) for i in range(26))


class Vigenere(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.many()
        self.coincidence()
        self.columns()

    def way_in(self):
        with self.voiceover(
            "Seven friends write a secret letter together. Each has an alphabet of their own, and they take "
            "turns, one letter each, round and round. <bookmark mark='a'/> Now the same letter can come out in "
            "seven different ways, so counting tells you nothing. <bookmark mark='b'/> But the first friend wrote "
            "letter one, and letter eight, and letter fifteen. <bookmark mark='c'/> If only you knew how many "
            "friends there were."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.people(7,"#5AC8FA",h=1.5,cols=7), r"seven friends, taking turns"),
                B.Panel(B.row(B.say_("E","#FFD166",120),B.arrow(),pix.cells(('K', 'Q', 'X', 'E', 'V', 'B', 'M'),color="#5AC8FA",lit=(),hue="#FF7A7A",side=1.0,size=56),buff=0.5), r"one letter, seven disguises"),
                B.Panel(B.row(pix.cells(tuple("1234567"),color="#5AC8FA",lit=(0,),side=0.8,size=44),pix.cells(("8","9","10","11","12","13","14"),color="#5AC8FA",lit=(0,),side=0.8,size=36),buff=0.15), r"the same friend again"),
                B.Panel(B.row(B.people(3,"#5AC8FA",h=1.9),B.say_("?","#FFD166",180),buff=0.7), r"how many friends?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Vigen\`ere and the index of coincidence", r"What if every letter has its own shift?", lit=(1854, 1863, 1922), extra=((1854, r"Babbage breaks Vigen\`ere"), (1863, r"Kasiski"),
                                                           (1922, r"Friedman: \ coincidence")), part=PART, said="Chapter two. Vigenère, and the index of coincidence.")

    def many(self):
        v = load("vigenere")
        head = label(r"Many shifts, \ by a keyword", font_size=34).to_edge(UP, buff=0.3)
        n = 28
        dx = 0.42
        pt = v["plain"][:n]
        key = (v["key"] * 5)[:n]
        ct = v["cipher60"][:n]

        def row(s, color):
            g = VGroup(*[mono(c, 21, color).move_to([dx * i, 0, 0]) for i, c in enumerate(s)])
            return g
        rp, rk, rc = row(pt, WHITE), row(key, HEAD), row(ct, DATA)
        grid = VGroup(rp, rk, rc).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.6)
        tags = VGroup(*[label(t, font_size=18, color=c).next_to(r, LEFT, buff=0.3) for t, c, r in
                        ((r"plain", GREY_A, rp), (r"key", HEAD, rk), (r"cipher", DATA, rc))])
        VGroup(grid, tags).move_to([0, grid.get_y(), 0])
        es = [i for i, c in enumerate(pt) if c == "E"]
        marks = VGroup(*[SurroundingRectangle(VGroup(rp[i], rc[i]), color=YES, buff=0.06, stroke_width=2) for i in es])
        lines = VGroup(
            label(r"Bellaso \ (1553), \ later credited to Vigen\`ere: \ shift each letter by the next letter of a "
                  r"keyword", font_size=22, color=WHITE),
            label(r"the same plain letter becomes different cipher letters: \ the counts flatten out", font_size=22,
                  color=YES),
            label(r"\textit{le chiffre ind\'echiffrable}: \ trusted for 300 years", font_size=22, color=HEAD),
            label(r"Babbage \ (1854, \ unpublished) \ and Kasiski \ (1863): \ find the keyword's \textbf{length}, "
                  r"\ and it falls apart", font_size=22, color=NO),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "The seven friends are a keyword. <bookmark mark='a'/> Giovan Battista Bellaso described this in "
            "1553, though Blaise de Vigenère later got the credit. Shift each letter by the next letter of the "
            "word, here BABBAGE, over and over. A shifts by nothing, B by one, G by six. <bookmark mark='b'/> "
            "These five E's come out as K, E, F, E and K. The counts flatten out, and al-Kindi has nothing to "
            "hold on to. <bookmark mark='c'/> People called it the cipher that can't be read, and trusted it for "
            "three hundred years. <bookmark mark='d'/> Then Charles Babbage, in 1854, and Friedrich Kasiski, in "
            "1863, saw the weak spot. Find out how long the keyword is, and it's just a few simple shifts."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rp), FadeIn(tags[0]))
            vo.wait_until("a")
            self.play(FadeIn(rk), FadeIn(tags[1]), FadeIn(lines[0]))
            self.play(FadeIn(rc), FadeIn(tags[2]))
            vo.wait_until("b")
            self.play(Create(marks), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def coincidence(self):
        self.ask(r"Shift a Vigen\`ere ciphertext against itself. \\ Matching letters spike when the shift is...",
                 [r"random", r"a multiple of the key length"], 1,
                 say="Slide a Vigenere ciphertext against itself and count matching letters. When do the matches spike?",
                 reveal="At multiples of the key length, where the same shift lines up.")
        v = load("vigenere")
        head = label(r"The index of coincidence", font_size=34).to_edge(UP, buff=0.3)
        sc = {int(k): s for k, s in v["scores"].items()}
        ax = Axes(x_range=[0, 21, 1], y_range=[0.03, 0.075, 0.01], x_length=7.2, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.55).to_edge(
            LEFT, buff=0.9)
        bars = VGroup()
        for L, s in sc.items():
            top = ax.c2p(L, s)
            base = ax.c2p(L, 0.03)
            bars.add(Rectangle(width=0.22, height=top[1] - base[1], stroke_width=0,
                               fill_color=YES if s > 0.06 else DATA, fill_opacity=0.85).move_to(base, aligned_edge=DOWN))
        xt = VGroup(*[label(str(L), font_size=15, color=GREY_A).next_to(ax.c2p(L, 0.03), DOWN, buff=0.1)
                      for L in (1, 5, 7, 10, 14, 15, 20)])
        yt = VGroup(*[label(f"{y:.2f}", font_size=15, color=GREY_A).next_to(ax.c2p(0, y), LEFT, buff=0.1)
                      for y in (0.04, 0.05, 0.06, 0.07)])
        xl = label(r"guessed key length $L$", font_size=17, color=GREY_A).next_to(xt, DOWN, buff=0.15)
        eng = DashedLine(ax.c2p(0, v["ioc_plain"]), ax.c2p(21, v["ioc_plain"]), color=YES, stroke_width=1.5)
        rnd = DashedLine(ax.c2p(0, v["ioc_random"]), ax.c2p(21, v["ioc_random"]), color=NO, stroke_width=1.5)
        el = label(rf"English: \ {v['ioc_plain']:.3f}", font_size=16, color=YES).next_to(eng, UP, buff=0.05).align_to(
            ax, RIGHT)
        rl = label(r"random: \ $1/26 = 0.038$", font_size=16, color=NO).next_to(rnd, UP, buff=0.05).align_to(ax, RIGHT)
        for t_ in (el, rl):
            t_.add_background_rectangle(color=BG, opacity=0.85, buff=0.04)
        notes = VGroup(
            flush(r"IC: \ the chance that two letters \\ picked at random are equal", font_size=20, color=WHITE),
            flush(r"$\mathrm{IC} = \sum_c p_c^2$: \ English is lumpy, \\ so it scores high", font_size=20,
                  color=GREY_A),
            flush(rf"whole ciphertext: \ {v['ioc_cipher']:.3f}, \\ close to random", font_size=20, color=DATA),
            flush(r"split into $L$ columns: \ if $L$ is right, \\ each column is one Caesar shift \\ of English",
                  font_size=20, color=HEAD),
            flush(rf"peaks at $L$ = 7 and 14: \\ the key has 7 letters", font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).next_to(ax, RIGHT, buff=0.5).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "So how many friends are there? William Friedman found a lovely test in 1922. <bookmark mark='a'/> "
            "Pick two letters of a text at random. What's the chance they're the same? In English, with all its "
            "E's and T's, it's about six and a half per cent. If all letters were equally common, it would be "
            "under four. <bookmark mark='b'/> Our whole secret text gives four and a half, which is close to "
            "random. <bookmark mark='c'/> Now guess a length. Say seven: take every seventh letter. If you're "
            "right, one friend wrote all of those, and the chance jumps back up to English. <bookmark mark='d'/> "
            "We tried every length from one to twenty. Seven stands out, and so does fourteen, its double. The "
            "keyword has seven letters."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(FadeIn(notes[1]), Create(eng), FadeIn(el), Create(rnd), FadeIn(rl))
            vo.wait_until("b")
            self.play(FadeIn(notes[2]))
            vo.wait_until("c")
            self.play(FadeIn(notes[3]))
            vo.wait_until("d")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), run_time=2.5)
            self.bring_to_front(el, rl)
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def columns(self):
        v = load("vigenere")
        head = label(r"Seven Caesar ciphers", font_size=34).to_edge(UP, buff=0.3)
        ct = v["cipher"]
        L = len(v["recovered"])
        col = ct[0::L]
        ch = [chi2(col, s) for s in range(26)]
        best = min(range(26), key=lambda s: ch[s])
        ax = Axes(x_range=[0, 26, 1], y_range=[0, 3.2, 1], x_length=6.4, y_length=2.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.7).to_edge(
            LEFT, buff=0.8)
        import math
        bars = VGroup()
        for s in range(26):
            y = math.log10(ch[s])
            base = ax.c2p(s + 0.5, 0)
            top = ax.c2p(s + 0.5, y)
            bars.add(Rectangle(width=0.18, height=top[1] - base[1], stroke_width=0,
                               fill_color=YES if s == best else DATA, fill_opacity=0.85).move_to(base,
                                                                                             aligned_edge=DOWN))
        letters = VGroup(*[mono(A2Z[s], 13, YES if s == best else GREY_A).next_to(ax.c2p(s + 0.5, 0), DOWN, buff=0.08)
                           for s in range(26)])
        yl = label(r"mismatch with English \ ($\chi^2$, \ log scale)", font_size=16, color=GREY_A).next_to(
            ax, UP, buff=0.3).align_to(ax, LEFT)
        xl = label(r"shift of column 1", font_size=16, color=GREY_A).next_to(letters, DOWN, buff=0.12)
        keyrow = VGroup(*[mono(c, 34, HEAD) for c in v["recovered"]]).arrange(RIGHT, buff=0.25)
        keyrow.next_to(ax, RIGHT, buff=0.9).align_to(ax, UP).shift(DOWN * 0.4)
        kl = label(r"the key, \ column by column", font_size=18, color=GREY_A).next_to(keyrow, UP, buff=0.2)
        dec = K.vigenere(ct, v["recovered"], decrypt=True)
        out = mono(dec[:40], 20, YES).next_to(VGroup(ax, letters, xl), DOWN, buff=0.45).to_edge(LEFT, buff=0.8)
        lines = VGroup(
            label(r"each column: \ try all 26 shifts, \ keep the one whose counts look most like English",
                  font_size=21, color=WHITE),
            label(rf"the key: \ \texttt{{{v['recovered']}}} \ (correct), \ and all 600 letters decrypt",
                  font_size=21, color=YES),
            label(r"the lesson: \ a short key, \ reused, \ leaves patterns; \ statistics find them", font_size=21,
                  color=HEAD),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "With the length known, each column is a Caesar cipher. <bookmark mark='a'/> For the first column, try "
            "all twenty-six shifts and measure how far each result's letter counts are from English. One shift, B, "
            "fits far better than any other. <bookmark mark='b'/> Repeat for each of the seven columns, and the "
            "keyword reads itself off: BABBAGE. All six hundred letters decrypt. <bookmark mark='c'/> The lesson "
            "outlives the cipher. A short key used over and over leaves patterns in the ciphertext, and statistics "
            "will find them. Every cipher in this part either uses its key once, like Shannon's, or stretches it "
            "into something that never repeats."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(letters), FadeIn(yl), FadeIn(xl))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.05), FadeIn(lines[0]),
                      run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(kl), LaggedStart(*[FadeIn(k, shift=DOWN * 0.2) for k in keyrow], lag_ratio=0.3),
                      FadeIn(lines[1]))
            self.play(FadeIn(out))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()
