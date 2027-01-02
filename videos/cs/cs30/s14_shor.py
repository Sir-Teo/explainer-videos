from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono)


class Shor(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.period()
        self.harvest()

    def way_in(self):
        with self.voiceover(
            "A thief takes a locked box out of your house. The thief can't open it, and doesn't seem to mind. "
            "<bookmark mark='a'/> It goes on a shelf in the garage, and there it waits. <bookmark mark='b'/> One "
            "day, in ten years or in twenty, somebody will sell a better drill. <bookmark mark='c'/> Is there "
            "anything in that box you'd still want to keep secret by then? People are collecting locked boxes "
            "like that on the internet, and the drill has already been designed."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("mask + parcel + lock"), r"stolen, but still locked"),
                B.Panel(B.row(*[B.VGroup(picture("parcel").scale_to_fit_height(1.6),B.pic("lock",0.9)).arrange(B.DOWN,buff=0.1) for _ in range(4)],buff=0.5), r"it waits on a shelf"),
                B.Panel(picture("calendar > gear"), r"one day, a better drill"),
                B.Panel(picture("lock > eye"), r"will it still matter then?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Shor's threat", r"What would a quantum computer break?", lit=(1994, 2024), extra=((1994, r"Shor"), (2024, r"FIPS 203, \ 204, \ 205")), part=PART, said="Chapter thirteen. Shor's threat.")

    def period(self):
        self.ask(r"Shor's quantum algorithm factors $n$ by finding...", [r"a lucky divisor",
                 r"the period of $a^x \bmod n$"], 1,
                 say="Shor's quantum algorithm factors n. What does the quantum computer actually find?",
                 reveal="The period of a to the x modulo n. From the period, a gcd gives the factors.")
        s = load("shor")["rows"]
        head = label(r"Factoring is finding a period", font_size=34).to_edge(UP, buff=0.3)
        r0 = s[0]
        cells = VGroup()
        for k, v in enumerate(r0["powers"]):
            sq = Square(side_length=0.62, stroke_color=GREY_B, fill_color=HEAD if v == 1 else BG,
                        fill_opacity=0.3 if v == 1 else 1)
            cells.add(VGroup(sq, mono(str(v), 20, WHITE).move_to(sq), mono(str(k), 14, GREY_C).next_to(sq, UP,
                                                                                                       buff=0.06)))
        cells.arrange(RIGHT, buff=0.06).next_to(head, DOWN, buff=0.9)
        cl = label(rf"${r0['a']}^k \bmod {r0['N']}$", font_size=22, color=GREY_A).next_to(cells, LEFT, buff=0.3)
        br = Brace(cells[:r0["r"]], DOWN, color=YES)
        bl = label(rf"period $r = {r0['r']}$", font_size=20, color=YES).next_to(br, DOWN, buff=0.1)
        others = VGroup(*[label(rf"$N = {r['N']}$, \ $a = {r['a']}$: \ $r = {r['r']}$, \ factors "
                                rf"$\gcd(a^{{r/2}} \pm 1, N) = {r['f1']}, {r['f2']}$", font_size=21, color=GREY_A)
                          for r in s[1:]]).arrange(DOWN, buff=0.12)
        lines = VGroup(
            label(rf"$a^r \equiv 1$, \ so $N \mid (a^{{r/2}} - 1)(a^{{r/2}} + 1)$: \ $\gcd(7^2 - 1, 15) = {r0['f1']}$, "
                  rf"\ $\gcd(7^2 + 1, 15) = {r0['f2']}$", font_size=22, color=WHITE),
            others,
            label(r"classically, \ finding the period is as hard as factoring", font_size=22, color=NO),
            label(r"\textbf{Shor} \ (1994): \ a quantum computer finds it in polynomial time, \ with the quantum "
                  r"Fourier transform \ (Part 53)", font_size=22, color=YES),
            label(r"the same algorithm takes discrete logarithms: \ RSA, \ Diffie--Hellman, \ and elliptic curves "
                  r"all fall", font_size=22, color=NO),
        ).arrange(DOWN, buff=0.22).next_to(bl, DOWN, buff=0.45)
        lines[3].scale_to_fit_width(min(lines[3].width, 10.5))
        with self.voiceover(
            
            "Here's the design for that drill. In 1994 Peter Shor found that a quantum computer could count the "
            "jumps, and split numbers too. It's all about rhythm. <bookmark mark='a'/> Take fifteen, and keep "
            "multiplying by seven: one, seven, four, thirteen, and back to one. The rhythm is four. <bookmark "
            "mark='b'/> Once you know that, Euclid gives you the factors, three and five. <bookmark mark='c'/> It "
            "works for twenty-one and for thirty-five. <bookmark mark='d'/> For a big number the rhythm is "
            "unbelievably long, and ordinary computers know no quick way to find it. <bookmark mark='e'/> A "
            "quantum computer can hold all the powers at once and make the rhythm stand out. We build that in "
            "Part 53. <bookmark mark='f'/> And the same idea counts jumps in any ring. So RSA, the paint and the "
            "curves would all fall together."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(cl), LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.2), run_time=2.5)
            self.play(GrowFromCenter(br), FadeIn(bl))
            vo.wait_until("b")
            self.play(FadeIn(lines[0]))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
            vo.wait_until("d")
            self.play(FadeIn(lines[2]))
            vo.wait_until("e")
            self.play(FadeIn(lines[3]))
            vo.wait_until("f")
            self.play(FadeIn(lines[4]))
        self.wait(0.3)
        self.clear_scene()

    def harvest(self):
        with self.voiceover(
            
            "How close is it? <bookmark mark='a'/> Today's largest quantum computers have about a thousand "
            "qubits, and those make far too many mistakes. <bookmark mark='b'/> To break a real RSA key you'd "
            "have to correct the mistakes as you go. In 2025 Craig Gidney worked out that it would take a bit "
            "less than a million noisy qubits, running for about a week. <bookmark mark='c'/> When will there be "
            "such a machine? Nobody knows. <bookmark mark='d'/> But people can record your messages now and wait. "
            "So anything that must stay secret for ten years is already in danger. <bookmark mark='e'/> In August "
            "2024 the American standards institute published the first replacements: one for agreeing on keys, "
            "called ML-KEM, and two for signing. <bookmark mark='f'/> Browsers and big websites already use the "
            "new one together with the old one, and you're safe as long as either holds. <bookmark mark='g'/> The "
            "ciphers from the last film are in much better shape. They only need longer keys."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(B.pic("qubit", 2.8), label("?", font_size=170, color=HEAD), buff=0.9), r"how close is the threat?", HEAD),
                B.Panel(B.row(B.pic("qubit", 2.4), B.named(B.say_("1,000", GREY_A, 130), r"noisy qubits today", GREY_A, 50), buff=1.0), r"too few, and too noisy", WHITE),
                B.Panel(B.row(B.named(B.say_("1,000,000", HEAD, 120), r"noisy qubits", GREY_A, 50), B.named(B.say_("1", HEAD, 120), r"week", GREY_A, 50), buff=1.3), r"RSA-2048, on a 2025 estimate: under this", HEAD),
                B.Panel(B.row(B.pic("clock", 2.4), label("?", font_size=200, color=GREY_A), buff=0.9), r"when? nobody knows", GREY_A),
                B.Panel(B.row(B.named(B.pic("lock", 2.0), r"recorded today", NO, 48), B.arrow(1.8), B.named(B.pic("eye", 1.9), r"read then", NO, 48), buff=0.9), r"harvest now, decrypt later", NO),
                B.Panel(B.row(*[pix.box(t, YES, 56) for t in (r"ML-KEM", r"ML-DSA", r"SLH-DSA")], B.pic("seal", 1.9), buff=0.5), r"the first standards: August 2024", YES),
                B.Panel(B.row(B.named(B.pic("lock", 2.0), r"X25519", DATA, 50), label("+", font_size=120), B.named(B.pic("lock", 2.0), r"ML-KEM", YES, 50), buff=0.8), r"hybrid: safe while either lock holds", DATA),
                B.Panel(B.row(pix.math(r"256 \to 128", GREY_A, 160), label(r"bits", font_size=80, color=GREY_A), pix.tick(1.2), buff=0.6), r"symmetric keys only halve: they survive", GREY_A),
            ])
        self.clear_scene()
