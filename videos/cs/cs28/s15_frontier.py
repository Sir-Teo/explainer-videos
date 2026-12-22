from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs28.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.capacity()
        self.local()
        self.good()
        self.open_()

    def card(self):
        self.chapter(14, r"Frontier: \ capacity and locality", r"What is still unknown about codes?", lit=(2008, 2023), extra=((2008, r"Guruswami--Rudra"), (2021, r"c$^3$-LTCs; \ good qLDPC"),
                                                     (2023, r"Reed--Muller")), part=PART, said="Chapter fourteen. The frontier: capacity and locality.")

    def capacity(self):
        with self.voiceover(
            "Some of the newest results are about the oldest codes. <bookmark mark='a'/> Reed-Muller codes, from "
            "1954, evaluate low-degree polynomials in many variables. <bookmark mark='b'/> Do they reach Shannon's "
            "capacity? On erasure channels, Shrinivas Kudekar and coauthors proved yes in 2016, using only the "
            "codes' symmetry. <bookmark mark='c'/> For every binary symmetric channel, Emmanuel Abbe and Colin "
            "Sandon proved it in 2023, nearly seventy years after the codes were invented. <bookmark mark='d'/> "
            "Another idea: when there are too many errors to decode uniquely, return a short list of candidates. "
            "<bookmark mark='e'/> Madhu Sudan showed in 1997 that Reed-Solomon codes can be list-decoded well past "
            "half their distance. <bookmark mark='f'/> And Venkatesan Guruswami and Atri Rudra found folded "
            "Reed-Solomon codes that correct a fraction of errors approaching one minus the rate: the best "
            "possible."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.book(2.0, GREY_B), B.arrow(), B.pic("seal", 2.4), buff=0.9), r"old codes, new theorems", HEAD),
                B.Panel(B.row(pix.math(r"1 + x_1 + x_2x_3", DATA, 110), B.arrow(), pix.bits("11100001", size=80), buff=0.7), r"Reed--Muller, 1954: a polynomial's values", WHITE),
                B.Panel(B.row(pix.cells(("1", "?", "0", "1", "?"), colors=[DATA, GREY_C, DATA, DATA, GREY_C], side=1.2, size=64), pix.tick(1.1), B.say_("2016", DATA, 100), buff=0.8), r"they reach capacity when bits are erased", DATA),
                B.Panel(B.row(pix.cells(("1", "0", "0", "1", "1"), color=DATA, lit=(1,), hue=NO, side=1.2, size=64), pix.tick(1.1), B.say_("2023", YES, 100), buff=0.8), r"and when bits are flipped, 70 years on", YES),
                B.Panel(B.row(pix.cells(("?", "?", "1", "?"), color=NO, side=1.1, size=60), B.arrow(), B.pic("clipboard", 2.4), buff=0.8), r"too many errors? Return a short list", HEAD),
                B.Panel(B.row(B.named(Circle(radius=0.75, stroke_width=7, color=GREY_B), r"half the distance", GREY_A, 50), B.arrow(), B.named(Circle(radius=1.3, stroke_width=7, color=HEAD), r"Sudan, 1997", HEAD, 50), buff=0.9), r"decoding far past the old radius", HEAD),
                B.Panel(pix.math(r"\text{errors} \to 1 - R", YES, 150), r"folded codes: the best possible", YES),
            ])
        self.clear_scene()

    def local(self):
        self.ask(r"A message encoded with every parity of its bits, \\ then corrupted. To read one bit you need...",
                 [r"the whole word", r"two queries"], 1,
                 say="Store every parity of a message, then corrupt some of it. How much must you read to recover one bit?",
                 reveal="Two queries: f of x plus f of x plus e i, at a random x.")
        d = load("local")
        head = label(r"Reading one bit from a damaged codeword", font_size=34).to_edge(UP, buff=0.35)
        rows = [[f"{r['delta'] * 100:g}\\%", f"{r['one'] * 100:.1f}\\%", f"{r['bound'] * 100:.0f}\\%",
                 f"{r['maj15'] * 100:.1f}\\%"] for r in d["rows"]]
        tab = grid_table([r"corrupted", r"2 queries", r"bound $1 - 2\delta$", r"30 queries, \ majority"], rows,
                         widths=[2.4, 2.6, 3.0, 3.6], row_h=0.42, font_size=21, mono_cols=(),
                         colors=[[NO, YES, GREY_A, DATA]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        tl = label(rf"the Hadamard code of a {d['k']}-bit message: \ all {d['n']:,} parities; \ 3,000 trials per row"
                   .replace(",", "{,}"), font_size=18, color=GREY_A).next_to(tab, DOWN, buff=0.12)
        lines = VGroup(
            label(r"to learn bit $i$: \ read positions $a$ and $a \oplus e_i$ for a random $a$; \ their XOR is $x_i$, "
                  r"unless one is corrupted", font_size=21, color=WHITE),
            label(r"each query is uniformly random, \ so each lands on damage with probability $\delta$: \ success "
                  r"$\ge 1 - 2\delta$", font_size=21, color=YES),
            label(r"a \textbf{locally decodable code}: \ any bit from a constant number of reads, \ the cousin of "
                  r"Part 27's linearity test", font_size=21, color=HEAD),
            label(r"the price: \ length $2^k$ for $k$ bits. \ binary 2-query codes need exponential length; \\ 3-query bounds have "
                  r"large gaps", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.22).next_to(tl, DOWN, buff=0.35)
        with self.voiceover(
            "Sometimes you need one bit of a huge encoded file, not all of it. <bookmark mark='a'/> The Hadamard code "
            "stores every parity of the message. To learn bit i, read the codeword at a random position a and at a "
            "with bit i flipped; their exclusive or is the bit. <bookmark mark='b'/> Each of the two reads lands on a "
            "uniformly random position, so if a fraction delta is corrupted, the answer is right with probability "
            "at least one minus two delta. Our measurements sit just above that line, and a majority over fifteen "
            "pairs is nearly always right. <bookmark mark='c'/> This is a locally decodable code, the cousin of "
            "Part 27's linearity test. <bookmark mark='d'/> The price is length: two to the k positions for k bits. "
            "Binary two-query codes require exponential length for constant noise and success guarantees. For three queries, the optimal length is still open, with large gaps "
            "between the bounds."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab), FadeIn(tl))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def good(self):
        with self.voiceover(
            "Two linked breakthroughs came in 2021. <bookmark mark='a'/> A locally testable code lets you check, by "
            "reading a few random symbols, whether a word is a codeword or far from every codeword. <bookmark "
            "mark='b'/> For decades nobody knew whether such codes could also have constant rate and constant "
            "relative distance, the c-cubed codes. <bookmark mark='c'/> Irit Dinur, Shai Evra, Ron Livne, "
            "Alexander Lubotzky and Shahar Mozes built them, and so, independently, did Pavel Panteleev and Gleb "
            "Kalachev, using high-dimensional expanders. <bookmark mark='d'/> Panteleev and Kalachev's construction "
            "also gave the first good quantum LDPC codes, answering a twenty-year-old question. <bookmark mark='e'/> "
            "Quantum computers cannot work at all without error correction, as Part 53 shows. <bookmark mark='f'/> "
            "And locally testable codes are what the PCP theorems of Part 27 are made of."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("light_bulb", 2.4), pix.math("+", GREY_A, 130), B.pic("light_bulb", 2.4), buff=0.7), r"2021: two linked breakthroughs", HEAD),
                B.Panel(B.row(pix.cells([""] * 10, color=GREY_B, lit=(2, 6, 7), hue=HEAD, side=0.85), D.magnifier(0.9), buff=0.7), r"read three symbols; know if it is a codeword", WHITE),
                B.Panel(B.row(*[pix.box(t, GREY_A, 60) for t in (r"rate", r"distance", r"queries")], pix.math("?", HEAD, 170), buff=0.5), r"all three constant, at once?", GREY_A),
                B.Panel(B.row(pix.ring(10, 1.5, chords=[(0, 3), (1, 6), (2, 7), (4, 8), (5, 9)], color=YES), pix.tick(1.3), buff=0.9), r"yes: built from expanders, twice over", YES),
                B.Panel(B.row(B.pic("qubit", 2.6), pix.tick(1.3), buff=0.9), r"and with them, good quantum codes", DATA),
                B.Panel(B.row(B.pic("qubit", 2.2), B.pic("shield_check", 2.4), buff=1.0), r"no quantum computer works without one", LAM),
                B.Panel(B.row(pix.box(r"testable codes", HEAD, 60), B.arrow(), pix.box(r"PCP theorem", CTRL, 60), buff=0.7), r"and they are what PCPs are made of", HEAD),
            ])
        self.clear_scene()

    def open_(self):
        def bounds_plot(gap=False):
            # the two bounds on rate against distance (schematic): GV below, linear programming above
            lo, hi = (lambda x: 0.9 * (1 - x) ** 2.6), (lambda x: 0.9 * (1 - x) ** 1.3)
            return B.plot((lo, DATA), (hi, NO), w=5.4, h=3.0)
        with self.voiceover(
            "Six open problems. <bookmark mark='a'/> Whether any long binary codes beat the random ones of Gilbert "
            "and Varshamov. <bookmark mark='b'/> Where, between that bound and the linear-programming bound, the "
            "truth lies. <bookmark mark='c'/> Whether any explicit construction even matches random codes. "
            "<bookmark mark='d'/> How short a locally decodable code that reads three symbols can be. <bookmark "
            "mark='e'/> How close to capacity fast decoders can get at short lengths, which matter for control "
            "messages and the internet of things. <bookmark mark='f'/> And whether Reed-Muller codes reach capacity "
            "with an efficient decoder, not just in principle. <bookmark mark='g'/> This part's research problem "
            "takes a small, computable case of the fifth."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"six open problems", HEAD),
                B.Panel(B.row(B.pic("dice", 2.2), pix.math(r"<\ ?", HEAD, 170), buff=0.8), r"does any binary code beat the random ones?", WHITE),
                B.Panel(B.row(bounds_plot(), pix.math("?", HEAD, 170), buff=0.6), r"where, between the two bounds? (schematic)", WHITE),
                B.Panel(B.row(B.pic("dice", 2.0), pix.math("=", WHITE, 130), pix.code("def code():", "    ...", size=60), pix.math("?", HEAD, 170), buff=0.5), r"can we write one down that matches them?", WHITE),
                B.Panel(B.row(pix.cells([""] * 10, color=GREY_B, lit=(1, 5, 8), hue=HEAD, side=0.85), B.arrow(), pix.cells(("1",), color=YES, side=1.1, size=60), buff=0.6), r"recover one bit from three: how short?", WHITE),
                B.Panel(B.row(pix.bits("101101", size=100), B.pic("clock", 2.0), buff=0.9), r"fast decoders for short messages", WHITE),
                B.Panel(B.row(pix.box(r"Reed--Muller", DATA, 66), B.pic("clock", 2.0), pix.math("?", HEAD, 170), buff=0.7), r"an efficient decoder at capacity?", WHITE),
                B.Panel(B.row(pix.bits("101101", size=90), B.pic("clipboard", 2.4), buff=0.9), r"the research problem: a small case of the fifth", GREY_A),
            ])
        self.clear_scene()
