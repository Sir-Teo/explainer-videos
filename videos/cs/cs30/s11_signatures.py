from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono)


class Signatures(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ecdsa()
        self.reuse()

    def way_in(self):
        with self.voiceover(
            "You sign a letter with a pen, and your signature looks the same every time. That's how people know "
            "it's yours. <bookmark mark='a'/> It's also how they can cheat. Cut it out, stick it under another "
            "letter, and photocopy the lot. <bookmark mark='b'/> So on a computer, a signature that always looks "
            "the same is worth nothing. <bookmark mark='c'/> It has to be different for every letter, so nobody "
            "can move it. And still anyone must be able to see that it's yours. How?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("envelope + seal"), r"the same every time"),
                B.Panel(picture("snip > two_docs"), r"cut it out, stick it on"),
                B.Panel(B.row(D.laptop(2.5),B.say_(r"\$0","#FF7A7A",140),buff=0.8), r"worth nothing here"),
                B.Panel(picture("seal vs seal"), r"always different, always yours"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Signatures", r"How do you prove a message came from you?", lit=(1991, 2010), extra=((1991, r"DSA"), (2010, r"the PS3 key")), part=PART, said="Chapter ten. Signatures.")

    def ecdsa(self):
        self.wrong_idea(r"signing is encrypting with the private key",
                        r"a signature is its own scheme, \\ with padding, hashing and fresh randomness",
                        narration="A common picture: to sign, you encrypt with your private key.",
                        right_narration="Textbook RSA signing that way is forgeable. Real signatures hash and pad, and ECDSA "
                                        "encrypts nothing at all: it is a proof built with a fresh nonce.")
        self.clear_scene()
        e = load("ecdsa")
        head = label(r"ECDSA", font_size=34).to_edge(UP, buff=0.3)
        sign = VGroup(
            label(r"\textbf{sign} \ (private key $d$, \ public $Q = dG$):", font_size=22, color=HEAD),
            MathTex(r"k \text{ random}, \quad r = (kG)_x \bmod n, \quad s = k^{-1}(z + r d) \bmod n", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        verify = VGroup(
            label(r"\textbf{verify} \ (anyone, \ with $Q$):", font_size=22, color=YES),
            MathTex(r"u_1 = z s^{-1}, \quad u_2 = r s^{-1}, \quad (u_1 G + u_2 Q)_x \overset{?}{=} r", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        block = VGroup(sign, verify).arrange(DOWN, aligned_edge=LEFT, buff=0.45).next_to(head, DOWN, buff=0.5)
        lines = VGroup(
            label(r"$z$: \ the message's hash; \ it works because $u_1 G + u_2 Q = s^{-1}(z + r d)\,G = kG$",
                  font_size=21, color=WHITE),
            label(r"a signature anyone can check, \ that only the holder of $d$ can make: \ \textbf{unforgeable}",
                  font_size=21, color=YES),
            label(r"RFC 6979 \ (2013): \ derive $k$ from $d$ and the message by HMAC, \ so no random generator is "
                  r"needed", font_size=21, color=DATA),
            label(rf"ours reproduces its P-256 test signature: \ $r = $ \texttt{{{e['r'][2:18]}}}$\ldots$ \ "
                  rf"({'matches' if e['r'] == e['r_expected'] else 'differs'})", font_size=21, color=YES),
            label(r"the nonce $k$ must be secret, \ uniform, \ and \textbf{never reused}", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.18).next_to(block, DOWN, buff=0.45)
        with self.voiceover(
            
            "Here's how it's done on a curve. This kind, called ECDSA, signs most of the web's certificates and "
            "most Bitcoin payments. <bookmark mark='a'/> To sign, pick a fresh random number, k, and hop k times. "
            "Where you land gives you r. Then mix k, the message and your secret into a second number, s. "
            "<bookmark mark='b'/> To check it, anyone takes your public point and the message, and does two sets "
            "of hops. They should land on r. <bookmark mark='c'/> And they do, because your secret cancels out "
            "and k hops are left. <bookmark mark='d'/> Only you could have made that pair, and anybody can check "
            "it. <bookmark mark='e'/> Since bad random numbers are so dangerous, there's a standard way to work "
            "out k from your key and the message. <bookmark mark='f'/> Ours gives exactly the signature printed "
            "in that standard. <bookmark mark='g'/> It all hangs on k. Keep it secret, and never use it twice."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(sign))
            vo.wait_until("b")
            self.play(FadeIn(verify))
            for mk, ln in zip("cdefg", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()

    def reuse(self):
        self.ask(r"Two ECDSA signatures with the same nonce $k$. \\ The attacker learns...", [r"nothing",
                 r"the private key"], 1,
                 say="Two ECDSA signatures on different messages, made with the same nonce. What can an attacker learn?",
                 reveal="The private key, with a few lines of algebra.")
        e = load("ecdsa")
        head = label(r"One repeated nonce", font_size=34).to_edge(UP, buff=0.3)
        sigs = VGroup(
            VGroup(mono("game update 3.55", 20, WHITE), label(rf"$r = $ \texttt{{{e['r1'][2:]}}}$\ldots$", font_size=20,
                                                                 color=NO),
                   label(rf"$s_1 = $ \texttt{{{e['s1'][2:]}}}$\ldots$", font_size=20, color=GREY_A)),
            VGroup(mono("game update 3.56", 20, WHITE), label(rf"$r = $ \texttt{{{e['r1'][2:]}}}$\ldots$", font_size=20,
                                                                 color=NO),
                   label(rf"$s_2 = $ \texttt{{{e['s2'][2:]}}}$\ldots$", font_size=20, color=GREY_A)),
        )
        for s in sigs:
            s.arrange(RIGHT, buff=0.5)
        sigs.arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(head, DOWN, buff=0.5)
        same = SurroundingRectangle(VGroup(sigs[0][1], sigs[1][1]), color=NO, buff=0.08)
        eqs = VGroup(
            MathTex(r"s_1 - s_2 = k^{-1}(z_1 - z_2) \;\Rightarrow\; k = \frac{z_1 - z_2}{s_1 - s_2}", font_size=34,
                    color=HEAD),
            MathTex(r"d = \frac{s_1 k - z_1}{r}", font_size=34, color=NO),
        ).arrange(DOWN, buff=0.3).next_to(sigs, DOWN, buff=0.5)
        lines = VGroup(
            label(rf"recovered $k$: \ {'correct' if e['k_ok'] else 'wrong'}; \ private key $d$: \ "
                  rf"{'correct' if e['d_ok'] else 'wrong'}", font_size=22, color=NO),
            label(rf"and with it, \ a valid signature on \texttt{{homebrew loader}}: \ "
                  rf"{'verifies' if e['forged_ok'] else 'fails'}", font_size=22, color=NO),
            label(r"2010: \ Sony's PlayStation 3 used the same $k$ for every signature; \ fail0verflow recovered the "
                  r"master key", font_size=22, color=WHITE),
            label(r"biased nonces leak too: \ a few bits of bias in many signatures, \ and lattices \ (chapter 14) "
                  r"find $d$", font_size=22, color=GREY_A),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "And if you do use it twice? <bookmark mark='a'/> Here are two signatures on two messages. The first "
            "number, r, is the same in both, and that gives the game away. <bookmark mark='b'/> Take one s from "
            "the other. Your secret drops out, and what's left tells you k. <bookmark mark='c'/> Once you've got "
            "k, one more line gives you the secret key. <bookmark mark='d'/> We did it, and then signed something "
            "the owner never agreed to. It passes. <bookmark mark='e'/> It really happened. In 2010 a group "
            "called fail0verflow noticed that Sony had signed its PlayStation 3 software with the same k every "
            "time. Two signatures were enough to work out the master key. <bookmark mark='f'/> Even a k that's "
            "only slightly predictable will give you away in the end."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(sigs), Create(same))
            vo.wait_until("b")
            self.play(FadeIn(eqs[0]))
            vo.wait_until("c")
            self.play(FadeIn(eqs[1]))
            vo.wait_until("d")
            self.play(FadeIn(lines[0]), FadeIn(lines[1]))
            vo.wait_until("e")
            self.play(FadeIn(lines[2]))
            vo.wait_until("f")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()
