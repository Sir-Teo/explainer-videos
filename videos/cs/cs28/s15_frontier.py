from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs28.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.capacity()
        self.local()
        self.good()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "Somebody finds a scratched disc with a thousand hours of music on it. You only want one song. "
            "<bookmark mark='a'/> Do you have to repair the whole disc first? <bookmark mark='b'/> Perhaps you "
            "could glance at two or three places, and have your answer. <bookmark mark='c'/> It sounds like "
            "cheating. It's also where some of the newest ideas about damaged messages come from."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("disc > ear"), r"you only want one song"),
                B.Panel(picture("disc + wrench"), r"repair all of it first?"),
                B.Panel(picture("disc + eye"), r"or just glance at it?"),
                B.Panel(picture("light_bulb > ?"), r"where new ideas come from"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Frontier: \ capacity and locality", r"What is still unknown about codes?", lit=(2008, 2023), extra=((2008, r"Guruswami--Rudra"), (2021, r"c$^3$-LTCs; \ good qLDPC"),
                                                     (2023, r"Reed--Muller")), part=PART, said="Chapter fourteen. The frontier: capacity and locality.")

    def capacity(self):
        with self.voiceover(
            
            "Some of the newest results are about the oldest codes. <bookmark mark='a'/> Reed-Muller codes go "
            "back to 1954. They're polynomials again, this time in many variables. <bookmark mark='b'/> Do they "
            "reach Shannon's limit? For lost bits, the answer came in 2016: yes, because of their symmetry. "
            "<bookmark mark='c'/> For flipped bits, Emmanuel Abbe and Colin Sandon proved it in 2023, nearly "
            "seventy years after the codes were invented. <bookmark mark='d'/> Here's another idea. When there's "
            "too much damage for one answer, return a short list. <bookmark mark='e'/> Madhu Sudan showed in 1997 "
            "that this works far beyond the usual limit. <bookmark mark='f'/> And Venkatesan Guruswami and Atri "
            "Rudra pushed it as far as anything can go."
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
            
            "Here's how to get one song off the scratched disc. <bookmark mark='a'/> Store the parity of every "
            "possible selection of your bits. To learn bit number i, pick a random selection, and look up two "
            "answers: with that bit, and without it. If they differ, the bit is a one. <bookmark mark='b'/> Each "
            "answer on its own is at a random place. So if a small share is spoiled, you're nearly always right, "
            "and you can ask fifteen times and take a vote. <bookmark mark='c'/> That's called a locally "
            "decodable code. <bookmark mark='d'/> The price is enormous, though: the length doubles with every "
            "bit. With two looks you can't avoid that. With three, nobody knows how short it can be."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab), FadeIn(tl))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def good(self):
        with self.voiceover(
            
            "In 2021 two breakthroughs came at once. <bookmark mark='a'/> Suppose you only want to know whether a "
            "disc is damaged, by looking at a few random places. <bookmark mark='b'/> For decades nobody knew "
            "whether you could do that without paying for it, in length or in how much damage the code survives. "
            "<bookmark mark='c'/> You can. Two teams found such codes independently, using networks where "
            "everything is well connected to everything else. <bookmark mark='d'/> One of the constructions also "
            "gave the first really good codes for quantum computers, an open question for twenty years. <bookmark "
            "mark='e'/> Those machines can't work without error correction at all. <bookmark mark='f'/> And codes "
            "you can test at a glance are what those proofs you can check at a glance are made of."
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
            
            "Here's what's still open. <bookmark mark='a'/> Can any long binary code beat picking at random? "
            "<bookmark mark='b'/> Where exactly is the truth, in that gap on the beach? <bookmark mark='c'/> Can "
            "we write down one code that's even as good as random? <bookmark mark='d'/> How short can a code be "
            "if you may look at three places to recover a bit? <bookmark mark='e'/> How good can fast decoders "
            "get for short messages, like the ones your phone sends all day? <bookmark mark='f'/> And is there a "
            "quick way to decode Reed-Muller codes near the limit? <bookmark mark='g'/> This film's research "
            "problem takes a small case of the fifth, and you can run it."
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
