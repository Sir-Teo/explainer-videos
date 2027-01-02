from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Lz(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.arcs()
        self.deflate()
        self.lz78()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "Look at the words of a song. The chorus comes four times, but the songbook prints it only once. "
            "<bookmark mark='a'/> After that it just says: chorus. <bookmark mark='b'/> Everybody knows what to "
            "do. Go back, and sing that part again. <bookmark mark='c'/> How far can you take this? Most writing "
            "repeats itself far more than you'd think."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("microphone > code_page"), r"the chorus is printed once"),
                B.Panel(B.row(pix.box('verse', size=46), pix.box('chorus', color='#FFD166', size=46), pix.box('verse', size=46), pix.box('chorus', color='#FFD166', size=46), buff=0.35), r"after that, just a word"),
                B.Panel(picture("repeat > microphone"), r"go back, and sing it again"),
                B.Panel(B.row(D.book(2.4), B.arrow(), D.parcel(1.5), buff=0.8), r"how far does this go?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Compression, \ I: \ Lempel and Ziv", r"How do you say it again, shorter?", lit=(1977, 1978), extra=((1977, r"LZ77"), (1978, r"LZ78")), part=PART, said="Chapter ten. Compression, part one: Lempel and Ziv.")

    def arcs(self):
        self.ask(r"An LZ77 back-reference points to...", [r"a dictionary of English words",
                 r"earlier text, inside a sliding window"], 1,
                 say="What does a Lempel-Ziv back-reference point to?",
                 reveal="Earlier text, within a sliding window: copy so many bytes from so far back.")
        d = load("lz")
        head = label(r"LZ77: \ point back to where you said it before", font_size=32).to_edge(UP, buff=0.3)
        txt = d["passage"][:150]
        per = 50
        lines = [txt[i:i + per] for i in range(0, len(txt), per)]
        cw = 0.245
        rows = VGroup()
        for r, ln in enumerate(lines):
            rows.add(VGroup(*[mono(c if c != " " else "·", 15, WHITE) for c in ln]))
            for k, m in enumerate(rows[-1]):
                m.move_to([-6.1 + k * cw, 1.6 - r * 1.3, 0])
        arcs = VGroup()
        for pos, L, D in d["arcs"]:
            if pos + L > len(txt):
                continue
            src = pos - D
            r1, c1 = divmod(src, per)
            r2, c2 = divmod(pos, per)
            a = np.array([-6.1 + c1 * cw, 1.6 - r1 * 1.3 + 0.2, 0])
            b = np.array([-6.1 + c2 * cw, 1.6 - r2 * 1.3 + 0.2, 0])
            arc = ArcBetweenPoints(b, a, angle=0.9 if r1 == r2 else 0.5, color=LAM, stroke_width=2)
            ul = VGroup(*[Line([-6.1 + ((pos + k) % per) * cw - cw / 2, 1.6 - ((pos + k) // per) * 1.3 - 0.18, 0],
                               [-6.1 + ((pos + k) % per) * cw + cw / 2, 1.6 - ((pos + k) // per) * 1.3 - 0.18, 0],
                               color=HEAD, stroke_width=3) for k in range(L)])
            tag = mono(f"({L},{D})", 12, HEAD).next_to(ul, DOWN, buff=0.04)
            arcs.add(VGroup(arc, ul, tag))
        side = VGroup(
            label(r"a match: \ (length, \ distance) \ copies $L$ characters from $D$ back", font_size=21, color=HEAD),
            label(r"a window of 32 KB; \ matches of 3 to 258 characters \ (DEFLATE's limits)", font_size=21,
                  color=GREY_A),
            label(r"find matches with a hash table of 3-character prefixes \ (Part 17)", font_size=21, color=DATA),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "In 1977 Abraham Lempel and Jacob Ziv proposed the idea behind zip, gzip and PNG. <bookmark mark='a'/> "
            "Read the text left to right. Whenever the next stretch has appeared recently, don't write it again: "
            "write a pair, how long it is and how far back it was. Here is the opening of A Tale of Two Cities. "
            "It was the, of times, it was the: each repetition becomes an arc back to its first appearance. "
            "<bookmark mark='b'/> The search looks back over a window, thirty-two kilobytes in DEFLATE, and "
            "matches from three to two hundred and fifty-eight characters. <bookmark mark='c'/> Finding the "
            "longest match fast is a hashing problem: index every three-character prefix in the window, and follow "
            "the chain of earlier positions with the same prefix."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rows))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.3), FadeIn(side[0]), run_time=4.0)
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
        self.wait(0.3)
        self.clear_scene()

    def deflate(self):
        with self.voiceover(
            
            "Zip and gzip use a format called DEFLATE. It takes those copies, and packs them once more with "
            "Huffman's code. <bookmark mark='a'/> Letters and lengths share one alphabet of two hundred and "
            "eighty-six symbols. Distances have their own, with thirty. <bookmark mark='b'/> Large numbers go "
            "into a few buckets, with some extra bits to say exactly which one. That keeps the alphabets small. "
            "<bookmark mark='c'/> The code can be sent along with the data, in packed form. Or a fixed one can be "
            "used. <bookmark mark='d'/> The neatest trick is to wait. Before it takes a copy, it checks whether "
            "starting one letter later would give a longer one. <bookmark mark='e'/> The levels from one to nine "
            "say how hard to look. Unpacking is quick every time, since it's little more than copying. <bookmark "
            "mark='f'/> Phil Katz designed it in 1993. Since then it has gone everywhere."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.parcel(2.2), pix.box(r"zip", HEAD, 90), buff=0.9), r"inside DEFLATE", HEAD),
                B.Panel(B.row(B.named(B.say_("286", DATA, 150), r"letters and lengths", GREY_A, 50), B.named(B.say_("30", LAM, 150), r"distances", GREY_A, 50), buff=1.6), r"two alphabets", WHITE),
                B.Panel(B.row(pix.math(r"1000", WHITE, 130), B.arrow(), pix.box(r"bucket 19", HEAD, 60), pix.math("+", GREY_A, 90), pix.box(r"8 bits", GREY_B, 60), buff=0.5), r"big values: a bucket, and the rest raw", GREY_A),
                B.Panel(B.row(pix.tree(("", ("", "e", "t"), ("", "a", "z")), dx=1.0, dy=1.05, color=LAM, r=0.38, size=48), D.parcel(2.0), buff=1.1), r"each block can bring its own codebook", LAM),
                B.Panel(pix.over(pix.cells(tuple("abcde"), colors=[YES] * 3 + [GREY_C] * 2, side=0.95), pix.cells(tuple("abcde"), colors=[GREY_C] + [HEAD] * 4, side=0.95), buff=0.35), r"wait one letter: is there a longer match?", YES),
                B.Panel(B.row(B.named(B.pic("hourglass", 2.0), r"squeeze: as hard as you like", GREY_A, 48), B.named(B.pic("clock", 2.0), r"unpack: always quick", YES, 48), buff=1.4), r"levels one to nine", HEAD),
                B.Panel(B.row(*[pix.box(t, c, 60) for t, c in ((r"zip", DATA), (r"gzip", YES), (r"PNG", LAM), (r"the web", HEAD))], buff=0.6), r"Phil Katz, 1993, and everywhere since", GREY_A),
            ])
        self.clear_scene()

    def lz78(self):
        head = label(r"LZ78 and LZW: \ grow a dictionary of phrases", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"read the longest phrase already in the dictionary; \ emit its number; \ add it plus the next "
                  r"character", font_size=22, color=WHITE),
            label(r"\texttt{a}, \ \texttt{b}, \ \texttt{ab}, \ \texttt{aba}, \ \dots: \ the phrases grow by one "
                  r"character each time", font_size=22, color=LAM),
            label(r"Welch (1984): \ start with all 256 bytes; \ Unix \texttt{compress}, \ GIF", font_size=22,
                  color=GREY_A),
            label('classic universal LZ schemes: \\ asymptotic entropy rate for stationary ergodic sources', font_size=22, color=YES),
            label('a fixed 32 KB window is a separate constraint; \\ no universality claim for this instrument', font_size=22, color=HEAD),
        )
        lines[:2].arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.45)
        lines[2:].arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.5)
        text = "abababababababab"
        book, i, parse = {"": 0}, 0, []
        while i < len(text):
            w = ""
            while i + len(w) < len(text) and w + text[i + len(w)] in book:
                w += text[i + len(w)]
            c = text[i + len(w)] if i + len(w) < len(text) else ""
            parse.append((w + c, book[w], c))
            if c:
                book[w + c] = len(book)
            i += len(w) + 1
        chips = VGroup()
        for k, (ph, ref, c) in enumerate(parse):
            box = VGroup(*[VGroup(Square(side_length=0.5, stroke_color=LAM, stroke_width=1.5), mono(ch, 22, WHITE))
                           for ch in ph]).arrange(RIGHT, buff=0)
            for b_ in box:
                b_[1].move_to(b_[0])
            num = mono(str(k + 1), 15, HEAD).next_to(box, UP, buff=0.1)
            out = mono(f"({ref},{c})" if c else f"({ref})", 15, YES).next_to(box, DOWN, buff=0.12)
            chips.add(VGroup(box, num, out))
        chips.arrange(RIGHT, buff=0.18, aligned_edge=UP).move_to(DOWN * 0.1)
        if chips.width > 13.0:
            chips.width = 13.0
        cap = label(r"above: \ the phrase's number; \ below: \ what is written, \ (earlier phrase, next character)",
                    font_size=18, color=GREY_A).next_to(chips, DOWN, buff=0.3)
        with self.voiceover(
            
            "A year later Ziv and Lempel had a second idea. <bookmark mark='a'/> Keep a numbered list of phrases. "
            "Find the longest one that fits, and write its number. Then add that phrase plus one more letter to "
            "the list. <bookmark mark='b'/> So phrases grow by a letter at a time, and common ones soon have "
            "their own number. <bookmark mark='c'/> Terry Welch's version starts with every single byte on the "
            "list. It was used in Unix's compress, and in GIF pictures. <bookmark mark='d'/> And they proved "
            "something remarkable. For a very broad class of sources, the cost for each letter comes down to the "
            "entropy, the lowest there is. <bookmark mark='e'/> That holds in the long run, for the classic "
            "schemes with no limit on memory."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(lines[0], shift=UP * 0.1))
            self.play(LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.35), FadeIn(cap), run_time=3.0)
            for mk, ln in zip("bcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("lz")
        head = label('Payload cost models against decoded codec files', font_size=34).to_edge(UP, buff=0.35)
        rows = [[r["book"], f"{r['n'] / 1000:.0f}", f"{r['ours'] / 1000:.0f}", f"{r['zlib'] / 1000:.0f}",
                 f"{r['lzw'] / 1000:.0f}", f"{r['bz2'] / 1000:.0f}", f"{r['xz'] / 1000:.0f}"] for r in d["rows"]]
        tab = grid_table([r"KB", r"text", 'LZ77 bit model', r"\texttt{zlib -9}", 'LZW model', r"\texttt{bzip2}",
                          r"\texttt{xz}"], rows, widths=[3.0, 1.2, 2.8, 1.6, 1.2, 1.4, 1.2], row_h=0.5,
                         font_size=19, mono_cols=(), colors=[[WHITE, GREY_A, YES, DATA, GREY_A, LAM, HEAD]] * len(rows))
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        md = next(r for r in d["rows"] if r["book"] == "Moby Dick")
        notes = VGroup(
            label(rf"\textit{{Moby-Dick}}: \ {words(md['matches'])} matches \ (mean {md['mean_len']:.1f} characters) "
                  rf"and {words(md['literals'])} literals", font_size=20, color=WHITE),
            label('models omit framing and codebooks; \\ no DEFLATE stream is emitted; \\ tokens round-trip', font_size=20,
                  color=YES),
            label(r"\texttt{bzip2} sorts \ (chapter 8); \ \texttt{xz} \ (LZMA) \ models what follows each match",
                  font_size=20, color=GREY_A),
            label(r"DEFLATE is LZ77 plus Huffman \ (Part 19, \ and \textit{AI, Built}, Part 1): \ zip, \ gzip, \ PNG, "
                  r"\ HTTP", font_size=20, color=DATA),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "How well does it work on real books? Here are three novels. <bookmark mark='a'/> Every packed "
            "version was unpacked again, and compared with the original, byte for byte. <bookmark mark='b'/> The "
            "first columns are our own estimates. They count the copies and the letters, and leave out the "
            "headers and the code tables. <bookmark mark='c'/> The columns for zlib, bzip2 and xz are real files. "
            "On these three books, this is how they compare. <bookmark mark='d'/> Real formats also have to say "
            "how the code was built, and where each block ends, and that costs a little more."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
