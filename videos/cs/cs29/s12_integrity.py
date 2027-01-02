from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import crypto as K
from videos.cs.cs29.common import (DATA, HEAD, NO, PART, YES, flow_box, load, mono)


def hexrow(b, color, font=18, hi=()):
    return VGroup(*[mono(f"{x:02x}", font, YES if i in hi else color) for i, x in enumerate(b)]).arrange(RIGHT,
                                                                                                         buff=0.12)


class Integrity(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.malleable()
        self.macs()
        self.aead()

    def way_in(self):
        with self.voiceover(
            "For centuries people closed their letters with a blob of hot wax and pressed a ring into it. Wax "
            "doesn't hide anything. You can hold the paper up to the light. <bookmark mark='a'/> What it tells "
            "you is that nobody has opened the letter since. <bookmark mark='b'/> So there are two different jobs "
            "here: keeping a secret, and showing that nothing has been touched. <bookmark mark='c'/> People who "
            "build secure systems mix them up all the time, and it can cost you a lot of money."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("envelope",2.4),B.Circle(radius=0.75,stroke_width=0).set_fill("#C0392B",1),buff=0.9), r"a letter closed with wax"),
                B.Panel(picture("envelope + seal"), r"nobody has opened it"),
                B.Panel(picture("lock vs seal"), r"two different jobs"),
                B.Panel(picture("!seal > note_bill"), r"mixing them up costs money"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Integrity", r"How do you know nobody changed the message?", lit=(1996, 2007), extra=((1996, r"HMAC"), (2007, r"GCM \ (NIST SP 800-38D)"),
                                   (2015, r"ChaCha20-Poly1305")), part=PART, said="Chapter eleven. Integrity.")

    def malleable(self):
        self.ask(r"CTR-mode ciphertext of ``pay 100''. Without the key, \\ can an attacker make it ``pay 900''?",
                 [r"no", r"yes"], 1,
                 say="A counter-mode ciphertext says pay one hundred. Without the key, can an attacker make it say pay nine hundred?",
                 reveal="Yes: flip the right ciphertext bits, and the same plaintext bits flip.")
        head = label(r"Encryption is not protection", font_size=34).to_edge(UP, buff=0.3)
        aes = K.AES(bytes(range(16)))
        nonce = bytes(8)
        m = b"PAY ALICE $0010."
        want = b"PAY ALICE $9910."
        c = K.ctr_encrypt(aes, nonce, m)
        delta = K.xor(m, want)
        c2 = K.xor(c, delta)
        got = K.ctr_encrypt(aes, nonce, c2)
        hi = [i for i, x in enumerate(delta) if x]
        rows = VGroup(
            VGroup(label(r"message", font_size=19, color=GREY_A), mono(m.decode(), 22, WHITE)),
            VGroup(label(r"ciphertext \ (CTR)", font_size=19, color=GREY_A), hexrow(c, DATA)),
            VGroup(label(r"attacker XORs", font_size=19, color=GREY_A), hexrow(delta, GREY_C, hi=hi)),
            VGroup(label(r"modified ciphertext", font_size=19, color=GREY_A), hexrow(c2, NO, hi=hi)),
            VGroup(label(r"receiver decrypts", font_size=19, color=GREY_A), mono(got.decode(), 22, NO)),
        )
        for r in rows:
            r.arrange(RIGHT, buff=0.4)
        rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(head, DOWN, buff=0.5)
        for r in rows:
            r[1].align_to(rows[1][1], LEFT)
        lines = VGroup(
            label(r"the attacker knows the format, \ not the key: \ XOR in \texttt{0010} $\oplus$ \texttt{9910}, "
                  r"\ and the amount changes", font_size=21, color=WHITE),
            label(r"CTR, \ CBC and the one-time pad are \textbf{malleable}: \ secrecy says nothing about tampering",
                  font_size=21, color=NO),
            label(r"a \textbf{MAC}: \ a tag $t = \mathrm{MAC}_k(m)$; \ without $k$, \ no one can make a valid tag for "
                  r"any new message", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Here's what happens without the wax. <bookmark mark='a'/> This is an order to pay somebody, "
            "encrypted with a counter. The attacker can't read it. But they know what these orders look like. "
            "<bookmark mark='b'/> Flip a bit here, and exactly that bit flips in the message. So they work out "
            "how to turn zero zero one zero into nine nine one zero, and flip those bits. <bookmark mark='c'/> "
            "The bank opens it, and pays Alice nine thousand nine hundred and ten dollars instead of ten. No key "
            "was needed. The perfect one-time pad has the same weakness. <bookmark mark='d'/> So you need digital "
            "wax: a tag, worked out from the message and a key. Without the key, nobody can make a good tag for a "
            "new message, even after seeing many real ones."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rows[0]), FadeIn(rows[1]))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[2]))
            self.play(FadeIn(rows[3]))
            vo.wait_until("c")
            self.play(FadeIn(rows[4]), FadeIn(lines[1]))
            vo.wait_until("d")
            self.play(FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()

    def macs(self):
        d = load("mac")
        head = label(r"CBC-MAC, \ its splice, \ and HMAC", font_size=34).to_edge(UP, buff=0.3)
        es = VGroup(*[flow_box(r"$E_k$", DATA, w=1.0, h=0.6, font=22) for _ in range(3)]).arrange(RIGHT, buff=1.4)
        es.next_to(head, DOWN, buff=1.2)
        ms = VGroup(*[MathTex(rf"m_{i + 1}", font_size=28, color=WHITE).next_to(e, UP, buff=0.6) for i, e in
                      enumerate(es)])
        xs = VGroup(*[MathTex(r"\oplus", font_size=30).next_to(e, UP, buff=0.12) for e in es[1:]])
        wires = VGroup(*[Arrow(ms[0].get_bottom(), es[0].get_top(), buff=0.08, stroke_width=2, color=GREY_B)])
        for i in (1, 2):
            wires.add(Arrow(ms[i].get_bottom(), xs[i - 1].get_top(), buff=0.05, stroke_width=2, color=GREY_B))
            wires.add(Arrow(xs[i - 1].get_bottom(), es[i].get_top(), buff=0.03, stroke_width=2, color=GREY_B))
            wires.add(CurvedArrow(es[i - 1].get_right(), xs[i - 1].get_left(), angle=TAU / 8, stroke_width=2,
                                  color=GREY_B))
        tag = MathTex(r"t", font_size=30, color=YES).next_to(es[2], RIGHT, buff=0.6)
        wires.add(Arrow(es[2].get_right(), tag.get_left(), buff=0.08, stroke_width=2, color=GREY_B))
        m1, m2 = d["m1"], d["m2"]
        forged = bytes.fromhex(d["forged_hex"])
        lines = VGroup(
            label(r"CBC-MAC: \ CBC with a zero IV; \ the tag is the last block: \ secure for messages of one fixed "
                  r"length", font_size=21, color=WHITE),
            label(rf"seen: \ \texttt{{{m1.replace(' ', '~').replace('$', chr(92) + '$')}}} with tag $t_1$, \ "
                  rf"\texttt{{{m2.replace(' ', '~').replace('$', chr(92) + '$')}}} with tag $t_2$", font_size=21,
                  color=GREY_A),
            label(r"forge: \ $m_1 \,\|\, (m_2 \oplus t_1)$ \ has tag $t_2$: \ the chain arrives at $E_k(m_2)$ again",
                  font_size=21, color=NO),
            label(rf"our forgery \ ({len(forged)} bytes) \ verifies: \ {'valid' if d['forgery_valid'] else 'invalid'}",
                  font_size=21, color=NO),
            label(r"\textbf{HMAC} \ (Bellare, \ Canetti, \ Krawczyk, \ 1996): \ $H\bigl((k \oplus \mathrm{opad})"
                  r"\,\|\, H((k \oplus \mathrm{ipad}) \,\|\, m)\bigr)$: \ variable-length messages, \ hash assumptions matter", font_size=21,
                  color=YES),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "How do you make one? The first idea was to chain the blocks as before, and keep only the last. "
            "<bookmark mark='a'/> That's the tag. If all your messages have the same length, it's provably as "
            "safe as the cipher. <bookmark mark='b'/> But suppose they don't, and an attacker has seen two short "
            "messages with their tags. <bookmark mark='c'/> They join them, and mix the first tag into the second "
            "message. Halfway along, the first tag cancels itself out, and the chain ends exactly as it did for "
            "the second message. So they already know the tag. <bookmark mark='d'/> Our forgery gets through. "
            "Putting the length at the front would stop it. <bookmark mark='e'/> The other way is HMAC, from "
            "1996: hash the key with the message, then hash the key again with what you got. It signs millions of "
            "web requests."
        ) as vo:
            self.play(FadeIn(head), FadeIn(es), FadeIn(ms), FadeIn(xs), FadeIn(wires), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
            vo.wait_until("e")
            self.play(FadeIn(lines[4]))
        self.wait(0.3)
        self.clear_scene()

    def aead(self):
        d = load("mac")
        with self.voiceover(
            
            "You want both, a secret and a seal. Which goes first? <bookmark mark='a'/> In 2000 Mihir Bellare and "
            "Chanathip Namprempre gave the answer. Encrypt, then put the seal on the outside. The other side "
            "checks the seal first, and never opens a fake. <bookmark mark='b'/> Today one tool does both. The "
            "most used is GCM. It encrypts with a counter, and its tag is a polynomial: your encrypted blocks are "
            "the coefficients, worked out at one secret place. <bookmark mark='c'/> Ours gives the standard's "
            "answers. <bookmark mark='d'/> But use a starting number twice, and an attacker gets an equation for "
            "that secret place, and may soon be able to forge. <bookmark mark='e'/> A survey in 2016 found a "
            "hundred and eighty-four web servers doing just that. <bookmark mark='f'/> ChaCha20 has a partner of "
            "the same kind, called Poly1305."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.box(r"encrypt", DATA, 72), pix.math("+", GREY_A, 120), pix.box(r"tag", YES, 72), pix.math("?", HEAD, 180), buff=0.6), r"secret and untampered: in which order?", HEAD),
                B.Panel(B.row(pix.box(r"check the tag", YES, 62), B.arrow(), pix.box(r"then decrypt", DATA, 62), pix.tick(1.1), buff=0.6), r"encrypt first, tag the result", WHITE),
                B.Panel(B.row(pix.math(r"\text{tag} = \cdots \oplus \sum_i B_i H^{\,m-i+1}", YES, 110), B.pic("lock", 1.9), buff=0.7), r"GCM: a polynomial, at a secret point $H$", DATA),
                B.Panel(B.row(pix.mono(d['gcm_tag'][:16], YES, 84), pix.tick(1.2), buff=0.8), r"ours matches the standard's own tests", YES),
                B.Panel(B.row(pix.box(r"$N$", NO, 70), pix.box(r"$N$", NO, 70), B.arrow(), pix.math(r"p(H) = 0", NO, 120), buff=0.6), r"the same nonce twice gives the secret away", NO),
                B.Panel(B.row(D.server_rack(2.8), B.named(B.say_("184", NO, 170), r"servers did it", GREY_A, 56), buff=1.1), r"found in 2016", NO),
                B.Panel(B.row(pix.box(r"ChaCha20", HEAD, 64), pix.math("+", GREY_A, 100), pix.box(r"Poly1305", HEAD, 64), pix.math(r"\bmod\ 2^{130} - 5", HEAD, 90), buff=0.4), r"the same idea, with a prime", HEAD),
            ])
        self.clear_scene()
