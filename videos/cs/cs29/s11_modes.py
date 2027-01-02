from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs29.common import (block_image, BG, DATA, HEAD, NO, PART, YES, load, mono, pixel_image)


class Modes(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.four()
        self.oracle_idea()
        self.oracle_run()

    def way_in(self):
        with self.voiceover(
            "You have a code that works on one postcard at a time, and a long letter to send. So you cut it into "
            "postcards. <bookmark mark='a'/> Two of them happen to say the same thing, and in code they look the "
            "same too. Anybody in the post office can see that. <bookmark mark='b'/> Then your friend, trying to "
            "help, writes back: sorry, number three made no sense. <bookmark mark='c'/> It's only good manners. "
            "Could it give the whole letter away?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("envelope > envelope*3"), r"one letter, many postcards"),
                B.Panel(picture("envelope = envelope"), r"two that look the same"),
                B.Panel(picture("speech > envelope"), r"number three made no sense"),
                B.Panel(picture("speech > eye > ?"), r"can good manners hurt?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Modes of operation", r"How do you encrypt more than 16 bytes?", lit=(1980, 2002), extra=((1980, r"FIPS 81: \ ECB, CBC, \ldots"), (2002, r"Vaudenay's padding oracle"),
                                   (2014, r"POODLE")), part=PART, said="Chapter ten. Modes of operation.")

    def four(self):
        p = load("penguin")
        head = label(r"The logo, \ four ways", font_size=34).to_edge(UP, buff=0.3)
        imgs = Group(pixel_image(p["plain"], p["w"], p["h"], height=2.1),
                     *[block_image(p[k], p["w"], p["h"], height=2.1) for k in ("ecb", "cbc", "ctr")])
        imgs.arrange(RIGHT, buff=0.35).next_to(head, DOWN, buff=0.4)
        names = [(r"plaintext", GREY_A), (r"ECB", NO), (r"CBC", YES), (r"CTR", YES)]
        forms = [r"P_i", r"C_i = E_k(P_i)", r"C_i = E_k(P_i \oplus C_{i-1})", r"C_i = P_i \oplus E_k(N \,\|\, i)"]
        caps = VGroup()
        for im, (n, c), f in zip(imgs, names, forms):
            caps.add(VGroup(label(n, font_size=21, color=c), MathTex(f, font_size=22, color=WHITE)).arrange(
                DOWN, buff=0.1).next_to(im, DOWN, buff=0.15))
        lines = VGroup(
            label(rf"ECB: \ each block alone: \ {p['distinct_ecb']} distinct ciphertext blocks of {p['blocks']}, \ "
                  r"the same as the picture: \ deterministic, \ so not even CPA-secure", font_size=20, color=NO),
            label(rf"CBC \ (1976): \ XOR in the previous ciphertext \ (a random IV first): \ {p['distinct_cbc']} "
                  r"distinct blocks", font_size=20, color=YES),
            label(r"CTR: \ encrypt a counter, \ XOR it in: \ a stream cipher from a block cipher, \ parallel, \ "
                  r"random access", font_size=20, color=DATA),
            label(r"CTR's rule: \ never reuse a nonce under one key, \ or it is the two-time pad of chapter 4",
                  font_size=20, color=HEAD),
            label(r"(ciphertexts drawn block by block, \ each in the colour of its own first three bytes)",
                  font_size=17, color=GREY_B),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "AES does one small postcard, sixteen bytes. What about a long letter? <bookmark mark='a'/> You could "
            "do each one by itself. But the same bytes always come out the same, and our logo shows what happens. "
            "Eighty-five different blocks went in, and eighty-five came out, in the same places. <bookmark "
            "mark='b'/> An idea from 1976: mix every block with the disguised one before it, and start with "
            "something random. Now they're all different. <bookmark mark='c'/> Or encrypt a counter, one, two, "
            "three, and mix the results into your message. That makes AES into a stream, and you can do the "
            "blocks in any order, or all at once. <bookmark mark='d'/> It has one rule. Never start the counter "
            "from the same place twice with the same key. If you do, you've used the one-time pad twice."
        ) as vo:
            self.play(FadeIn(head), FadeIn(imgs[0]), FadeIn(caps[0]), FadeIn(lines[4]))
            vo.wait_until("a")
            self.play(FadeIn(imgs[1]), FadeIn(caps[1]), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(imgs[2]), FadeIn(caps[2]), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(imgs[3]), FadeIn(caps[3]), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def oracle_idea(self):
        self.ask(r"A server only says ``bad padding'' or ``ok''. \\ Can an attacker decrypt the message?",
                 [r"no", r"yes, byte by byte"], 1,
                 say="A server answers one bit: was the padding good or bad? Can an attacker use that to decrypt a message?",
                 reveal="Yes, byte by byte, with at most two hundred and fifty-six guesses each.")
        head = label(r"A server that says too much", font_size=34).to_edge(UP, buff=0.3)
        pad = VGroup(*[mono(t, 20, c) for t, c in (("... 41 54 21", WHITE), ("05 05 05 05 05", HEAD))]).arrange(
            RIGHT, buff=0.15)
        pl = label(r"PKCS\#7: \ fill the last block with $n$ bytes of value $n$", font_size=21, color=WHITE)
        top = VGroup(pl, pad).arrange(DOWN, buff=0.2).next_to(head, DOWN, buff=0.4)
        f = MathTex(r"P_i = D_k(C_i) \oplus C_{i-1}", font_size=40, color=YES).next_to(top, DOWN, buff=0.45)
        steps = VGroup(
            label(r"1. \ the server decrypts, \ checks the padding, \ and answers \textit{bad padding} or "
                  r"\textit{bad MAC}: \ an \textbf{oracle}", font_size=21, color=WHITE),
            label(r"2. \ the attacker changes the last byte of $C_{i-1}$ by XOR with a guess $g \oplus "
                  r"\texttt{01}$, \ and sends $C_{i-1}' \, C_i$", font_size=21, color=DATA),
            label(r"3. \ padding is valid only if the last byte of $P_i$ became \texttt{01}: \ that is, \ the guess "
                  r"$g$ was the byte", font_size=21, color=HEAD),
            label(r"4. \ at most 256 tries per byte; \ then aim for \texttt{02 02}, \ and so on, \ right to left",
                  font_size=21, color=YES),
            label(r"Vaudenay \ (2002); \ in SSL and TLS: \ Lucky Thirteen \ (2013), \ POODLE \ (2014)",
                  font_size=21, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(f, DOWN, buff=0.45)
        with self.voiceover(
            
            "Now your helpful friend, who says which postcard made no sense. <bookmark mark='a'/> Messages have "
            "to fill whole blocks, so you pad the end. If three bytes are missing, write three, three, three. "
            "<bookmark mark='b'/> When the server decrypts a block, its last step is to mix in the block before. "
            "So whatever you do to that earlier block shows up in the result, bit for bit. <bookmark mark='c'/> "
            "Suppose the server then checks the padding, and its reply tells you when it's bad. Even a slower "
            "reply will do. <bookmark mark='d'/> So change the last byte of the earlier block, and send it in. "
            "<bookmark mark='e'/> The padding looks right only when the hidden byte has turned into a one, and "
            "that tells you what it was. <bookmark mark='f'/> It takes at most two hundred and fifty-six tries. "
            "Then aim for two twos, then three threes, and work your way left. <bookmark mark='g'/> Serge "
            "Vaudenay described this in 2002. Versions of it kept breaking secure web connections for the next "
            "ten years and more."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(top))
            vo.wait_until("b")
            self.play(FadeIn(f))
            for mk, st in zip("cdefg", steps):
                vo.wait_until(mk)
                self.play(FadeIn(st, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def oracle_run(self):
        d = load("padding")
        head = label(r"The attack, \ run", font_size=34).to_edge(UP, buff=0.3)
        msg = d["message"]
        nblk = d["blocks"]
        blocks = VGroup()
        for b in range(nblk):
            r = Rectangle(width=4.0, height=0.7, stroke_color=DATA, stroke_width=2, fill_color=BG, fill_opacity=1)
            blocks.add(VGroup(r, label(rf"$C_{b + 1}$", font_size=20, color=DATA).next_to(r, UP, buff=0.08)))
        blocks.arrange(RIGHT, buff=0.25).next_to(head, DOWN, buff=0.7)
        dx = 4.0 / 16
        chars = VGroup()
        order = []
        for b in range(nblk):
            for j in range(16):
                i = 16 * b + j
                ch = msg[i] if i < len(msg) else "·"
                m = mono("_" if ch == " " else ch, 20, YES if i < len(msg) else GREY_C)
                m.move_to(blocks[b][0].get_left() + RIGHT * dx * (j + 0.5))
                chars.add(m)
        for b in range(nblk):
            for j in range(15, -1, -1):
                order.append(16 * b + j)
        counter = Integer(0, font_size=36, color=HEAD)
        ql = label(r"queries to the oracle:", font_size=22, color=GREY_A)
        cg = VGroup(ql, counter).arrange(RIGHT, buff=0.3).next_to(blocks, DOWN, buff=0.7)
        lines = VGroup(
            label(rf"recovered: \ \texttt{{{msg.replace(' ', '~')}}}", font_size=21, color=YES),
            label(rf"{d['queries']:,} queries, \ {d['per_byte']:.0f} per byte, \ {d['seconds']:.1f} seconds; \ no "
                  r"key, \ only \textit{valid} or \textit{invalid}".replace(",", "{,}", 1), font_size=21, color=WHITE),
            label(r"against $2^{128}$ for the key: \ the cipher was never touched", font_size=21, color=HEAD),
            label(r"the lesson: \ check integrity \textbf{before} decrypting: \ encrypt-then-MAC, \ or an AEAD "
                  r"mode \ (next chapter)", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "We built such a server, and tried it. <bookmark mark='a'/> Here are three blocks, encrypted with AES "
            "under a key the attacker never sees. All they can ask is: is the padding right? Watch the message "
            "appear from the right of each block. <bookmark mark='b'/> PIN equals four nine two one; transfer "
            "approved by the bank. <bookmark mark='c'/> It took six thousand four hundred and twelve questions, "
            "and two seconds. Guessing the key would have taken two to the hundred and twenty-eight. Nobody "
            "touched AES at all. <bookmark mark='d'/> The mistake was to open the letter before checking whether "
            "it's genuine."
        ) as vo:
            self.play(FadeIn(head), FadeIn(blocks), FadeIn(cg))
            vo.wait_until("a")
            anims = []
            for k, i in enumerate(order):
                anims.append(FadeIn(chars[i]))
            self.play(LaggedStart(*anims, lag_ratio=1.0), ChangeDecimalToValue(counter, d["queries"]),
                      run_time=6.0, rate_func=linear)
            vo.wait_until("b")
            self.play(FadeIn(lines[0]))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does IND-CPA security ask?", r"No efficient attacker tells which message was encrypted"),
             (r"Why is ECB insecure?", r"Equal blocks give equal ciphertext")],
            narration="Checkpoint. What does chosen-plaintext security ask? And why is ECB mode insecure?",
            answers_narration="No efficient attacker can tell which of two messages was encrypted. And equal blocks encrypt to "
                              "equal blocks, as the penguin showed.")
