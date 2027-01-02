from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono)


class Pcp(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.theorem()
        self.linearity()
        self.dinur()

    def way_in(self):
        with self.voiceover(
            "Somebody has knitted an enormous blanket, and perhaps dropped one stitch. To find it, you'd have to "
            "look at every stitch there is. <bookmark mark='a'/> Now suppose it were knitted so cleverly that one "
            "dropped stitch makes holes all over. <bookmark mark='b'/> Then you'd glance at three places, and "
            "you'd know. <bookmark mark='c'/> Could anybody write a mathematical proof like that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.grid([[0]*12 if r!=3 else [0]*8+[1]+[0]*3 for r in range(6)],on="#FF7A7A",side=0.42),D.magnifier(1.3),buff=0.7), r"one dropped stitch, somewhere"),
                B.Panel(B.row(pix.grid([[1 if (5*r+3*c+r*c)%4==0 else 0 for c in range(12)] for r in range(6)],on="#FF7A7A",side=0.42),buff=0.7), r"now there are holes everywhere"),
                B.Panel(picture("eye + eye + eye"), r"three glances will do"),
                B.Panel(B.row(D.book(2.6),B.pic("eye",1.8),B.say_(r"?","#FFD166",140),buff=0.7), r"a proof like that?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"The PCP theorem", r"How few bits of a proof must you read?", lit=(1992, 2005), extra=((1992, r"Arora--Safra; \ ALMSS"), (2005, r"Dinur")), part=PART, said="Chapter eight. The PCP theorem.")

    def theorem(self):
        head = label(r"Probabilistically checkable proofs", font_size=34).to_edge(UP, buff=0.3)
        bits = VGroup(*[Square(side_length=0.2, stroke_color=GREY_D, stroke_width=0.5,
                               fill_color=DATA if (i * 37 + 11) % 5 < 2 else BG, fill_opacity=0.9)
                        for i in range(320)]).arrange_in_grid(rows=5, cols=64, buff=0.02)
        bits.scale_to_fit_width(12.6).next_to(head, DOWN, buff=0.45)
        picks = [17, 141, 290]
        marks = VGroup(*[SurroundingRectangle(bits[i], color=HEAD, buff=0.03, stroke_width=3) for i in picks])
        bl = label(r"a proof of polynomial length, \ written in a special robust format", font_size=19,
                   color=GREY_A).next_to(bits, DOWN, buff=0.12)
        lines = VGroup(
            label(r"\textbf{PCP}$(O(\log n), O(1))$: \ the verifier uses $O(\log n)$ random bits \ and reads only "
                  r"\textbf{a constant number} of bits of the proof", font_size=22, color=WHITE),
            label(r"a correct proof of a true statement is always accepted", font_size=22, color=YES),
            label(r"for a false statement, \ \textbf{every} purported proof is rejected with probability $\ge "
                  r"\tfrac12$", font_size=22, color=NO),
            label(r"\textbf{the PCP theorem}: \ NP = PCP$(O(\log n), O(1))$ \ (Arora--Safra; \ Arora, \ Lund, \ "
                  r"Motwani, \ Sudan, \ Szegedy, \ 1992)", font_size=22, color=HEAD),
            label('H\\aa stad: 3 queries; completeness $1-\\varepsilon$, soundness $\\tfrac12+\\varepsilon$', font_size=22,
                  color=LAM),
        ).arrange(DOWN, buff=0.25).next_to(bl, DOWN, buff=0.4)
        with self.voiceover(
            
            "The blanket exists. It's called the PCP theorem. <bookmark mark='a'/> Any proof can be rewritten so "
            "that the checker tosses a few coins and reads only a fixed number of bits, however long the proof "
            "is. <bookmark mark='b'/> If the claim is true, there's a proof that always passes. <bookmark "
            "mark='c'/> If it's false, every proof you could write fails at least half the time. One small typo "
            "in a good proof may still go unnoticed. A false claim won't. <bookmark mark='d'/> It was finished in "
            "1992, by Arora, Safra, Lund, Motwani, Sudan and Szegedy. <bookmark mark='e'/> Later Håstad got the "
            "reading down to three bits. Then a good proof passes almost always, and a false claim only slightly "
            "more than half the time."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bits), FadeIn(bl))
            vo.wait_until("a")
            self.play(Create(marks), FadeIn(lines[0]))
            for mk, ln in zip("bcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def linearity(self):
        self.ask(r"Test $f(x) + f(y) = f(x + y)$ at random $x, y$. \\ A function far from linear...",
                 [r"may pass almost always", r"fails at least as often as its distance"], 1,
                 say="Check whether f of x plus f of y equals f of x plus y, at random points. Can a far-from-linear function pass?",
                 reveal="No: it fails at least as often as its distance from every linear function.")
        b = load("blr")
        head = label(r"A 3-bit test you can run: \ linearity", font_size=32).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 0.45, 0.1], y_range=[0, 0.55, 0.1], x_length=5.4, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.6).to_edge(
            LEFT, buff=1.0)
        pts = VGroup(*[Dot(ax.c2p(r["distance"], r["reject"]), radius=0.06, color=HEAD) for r in b["rows"]])
        curve = ax.plot(lambda d: 3 * d - 6 * d * d, x_range=[0, 0.25], color=YES, stroke_width=2.5)
        xl = label(r"distance from the nearest linear function", font_size=17, color=GREY_A).next_to(ax, DOWN,
                                                                                                   buff=0.3)
        yl = label(r"rejection probability", font_size=17, color=GREY_A).rotate(PI / 2).next_to(ax, LEFT, buff=0.3)
        ticks = VGroup(*[label(f"{x:g}", font_size=14, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                         for x in (0.1, 0.2, 0.3, 0.4)],
                       *[label(f"{y:g}", font_size=14, color=GREY_A).next_to(ax.c2p(0, y), LEFT, buff=0.08)
                         for y in (0.1, 0.3, 0.5)])
        cl = label(r"$3\delta - 6\delta^2$", font_size=20, color=YES).next_to(ax.c2p(0.25, 0.375), DR, buff=0.1)
        notes = VGroup(
            label(r"is $f: \{0,1\}^8 \to \{0,1\}$ a parity of some subset of bits?", font_size=20, color=WHITE),
            flush(r"\textbf{BLR test} \ (Blum, \ Luby, \ Rubinfeld, 1990): \\ pick random $x, y$; \ check $f(x) + "
                  r"f(y) = f(x \oplus y)$", font_size=20, color=DATA),
            label(r"three queries; \ linear functions always pass", font_size=20, color=YES),
            flush(r"we corrupted a linear function in $t$ places \\ and computed the exact rejection rate", font_size=20,
                  color=GREY_A),
            label('Bellare et al.: rejection $\\ge 3\\delta-6\\delta^2$; bound in the stated distance range', font_size=20, color=HEAD),
            flush(r"far from linear $\Rightarrow$ caught often: \\ the kind of robustness PCPs are built from",
                  font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "Here's a small piece of that which you can run. <bookmark mark='a'/> I give you a long table of "
            "answers and say it's a simple function: the parity of some of the inputs. Is it? <bookmark "
            "mark='b'/> Pick x and y at random. Look up three answers: at x, at y, and at x plus y. The first two "
            "should add up to the third. <bookmark mark='c'/> A true parity always passes. <bookmark mark='d'/> "
            "Here we spoiled the table in more and more places, and worked out exactly how often it's caught. "
            "<bookmark mark='e'/> The curve is a proven minimum: real tables fail at least that often, in this "
            "range. <bookmark mark='f'/> So three glances tell you about the whole table. Proofs you can check at "
            "a glance are built from pieces like this."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(ticks), FadeIn(notes[0]))
            for mk, n_ in zip("bcd", notes[1:4]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
            self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.1))
            vo.wait_until("e")
            self.play(Create(curve), FadeIn(cl), FadeIn(notes[4]))
            vo.wait_until("f")
            self.play(FadeIn(notes[5]))
        self.wait(0.3)
        self.clear_scene()

    def dinur(self):
        def cons(bad):
            return pix.ring(9, 1.7, chords=[(0, 3), (2, 6), (4, 7), (1, 5), (3, 8)], edge=YES, color=DATA) if not bad else VGroup(*[g for g in (pix.ring(9, 1.7, chords=[(0, 3), (2, 6), (4, 7), (1, 5), (3, 8)], edge=GREY_D, color=DATA, hot=bad, hue=NO),)])
        with self.voiceover(
            
            "In 2005 Irit Dinur found a new way to knit it. <bookmark mark='a'/> Draw the checks as a network: "
            "each line is a rule about its two ends. <bookmark mark='b'/> If the claim is false, some rule must "
            "break. But perhaps only one, and you'd hardly ever pick it. <bookmark mark='c'/> So let each point "
            "answer for its whole neighbourhood. One broken rule is now noticed from many places, and the "
            "failures about double. The list of possible answers gets longer, though. <bookmark mark='d'/> So "
            "shrink the answers again, carefully. <bookmark mark='e'/> Do both steps over and over, about log n "
            "times. In the end a fixed share of the rules breaks, and the network is still a reasonable size. "
            "<bookmark mark='f'/> That proves the PCP theorem, with hardly any algebra."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.box(r"tiny gap", NO, 50), B.arrow(), pix.box(r"big gap", NO, 100), buff=0.8), r"Dinur's proof: amplify the gap", HEAD),
                B.Panel(cons(()), r"a graph of constraints, one for each edge", WHITE),
                B.Panel(cons(((0, 1),)), r"a false case may break only one", DATA),
                B.Panel(cons(((0, 1), (2, 6), (4, 7), (1, 2))), r"powering an expander spreads the failure", HEAD),
                B.Panel(B.row(pix.cells("abcdefgh", color=LAM, side=0.75, size=36), B.arrow(), pix.cells("01", color=YES, side=1.1), buff=0.6), r"then shrink the alphabet again", LAM),
                B.Panel(B.plot((lambda x: min(0.85, 0.02 * 2 ** (7 * x)), YES), w=7, h=3.2), r"after $\log n$ stages: a constant share fails (schematic)", YES),
                B.Panel(B.row(pix.box(r"PCP theorem", YES, 80), pix.tick(1.3), buff=0.7), r"proved by combinatorics alone", GREY_A),
            ])
        self.clear_scene()
