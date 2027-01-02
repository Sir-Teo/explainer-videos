from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono)


class Oracle(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.padding()
        self.attack()

    def way_in(self):
        with self.voiceover(
            "Did you ever play battleships? You call out a square, and the other player says hit, or miss. That's "
            "all you ever get. <bookmark mark='a'/> The first few are wasted. Then there's a hit, and you know "
            "where to look next. <bookmark mark='b'/> Twenty questions later you've got the whole fleet, and your "
            "opponent never told you where anything was. <bookmark mark='c'/> Now suppose a server will play that "
            "game with you, as often as you like."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.grid([[0]*6 for _ in range(6)],on="#FF7A7A",side=0.5),picture("ship").scale_to_fit_height(2.2),buff=0.9), r"hit, or miss?"),
                B.Panel(pix.grid([[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,1,0,0,0],[0,0,0,0,0,0]],on="#FF7A7A",side=0.6), r"one hit, and you have a lead"),
                B.Panel(pix.grid([[1,1,1,0,0,0],[0,0,0,0,0,1],[0,0,0,0,0,1],[1,1,1,1,0,1],[0,0,0,0,0,1]],on="#FF7A7A",side=0.6), r"soon you see them all"),
                B.Panel(picture("server_rack + speech"), r"a server that plays along"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Bleichenbacher's oracle", r"Can one bit of feedback reveal a whole message?", lit=(1998, 2017), extra=((1998, r"Bleichenbacher"), (2017, r"ROBOT")), part=PART, said="Chapter six. Bleichenbacher's oracle.")

    def padding(self):
        self.ask(r"A server answers only ``valid padding'' or not. \\ Can an attacker decrypt an RSA ciphertext?",
                 [r"no", r"yes"], 1,
                 say="A server only tells you whether an RSA ciphertext decrypts to valid padding. Can that one bit decrypt a message?",
                 reveal="Yes. Bleichenbacher showed how in 1998, by multiplying the ciphertext and watching the answers.")
        head = label(r"PKCS \#1 v1.5, \ and a server that complains", font_size=34).to_edge(UP, buff=0.3)
        parts = [("00", GREY_B, 0.6), ("02", HEAD, 0.6), ("random nonzero bytes", GREY_A, 5.4), ("00", GREY_B, 0.6),
                 ("message", YES, 2.4)]
        boxes = VGroup()
        for t, c, w in parts:
            r = Rectangle(width=w, height=0.7, stroke_color=c, stroke_width=2, fill_color=BG, fill_opacity=1)
            boxes.add(VGroup(r, label(t, font_size=20, color=c).move_to(r)))
        boxes.arrange(RIGHT, buff=0).next_to(head, DOWN, buff=0.7)
        lines = VGroup(
            label(r"RSA encryption in TLS until 2018: \ pad the message like this, \ then $c = m^e \bmod n$",
                  font_size=22, color=WHITE),
            label(r"the server decrypts, \ and if the first two bytes aren't \texttt{00 02}, \ says so: \ an "
                  r"\textbf{oracle}", font_size=22, color=NO),
            label(r"RSA is malleable: \ send $c \cdot s^e$, \ and the server checks $m \cdot s$ instead", font_size=22,
                  color=HEAD),
            label(r"each `valid' answer means $2B \le m s \bmod n < 3B$, \ with $B = 2^{8(k-2)}$: \ a narrow window",
                  font_size=22, color=DATA),
            label(r"each window narrows the interval that must hold $m$; \ repeat until one number is left",
                  font_size=22, color=YES),
        ).arrange(DOWN, buff=0.22).next_to(boxes, DOWN, buff=0.6)
        with self.voiceover(
            
            "For twenty years, secure websites played exactly that game. <bookmark mark='a'/> A message was "
            "filled up to full length like this: nought, two, some random bytes, a nought, and then the message. "
            "<bookmark mark='b'/> When a server opened one, it checked that pattern. Early servers sent back a "
            "different error if it was wrong. That's your hit or miss. <bookmark mark='c'/> Now use the "
            "multiplying trick, and the server will check m times s, for any s you like. <bookmark mark='d'/> "
            "When it says yes, you've learned that m times s starts with nought, two. That puts it in a narrow "
            "window. <bookmark mark='e'/> Every yes rules out more. In 1998 Daniel Bleichenbacher showed how to "
            "choose each shot, until there's only one number left."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.3), FadeIn(lines[0]))
            for mk, ln in zip("bcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()

    def attack(self):
        o = load("oracle")
        head = label(r"The interval, \ shrinking", font_size=34).to_edge(UP, buff=0.3)
        r0, r1 = o["runs"]
        ax = Axes(x_range=[0, 140000, 20000], y_range=[0, 400, 100], x_length=6.6, y_length=3.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.6).to_edge(
            LEFT, buff=1.0)
        cols = {256: DATA, 384: HEAD}
        curves = VGroup()
        for run in (r0, r1):
            pts = [ax.c2p(0, run["bits"] - 16)] + [ax.c2p(q, w) for q, w in run["trace"]]
            curves.add(VMobject(color=cols[run["bits"]], stroke_width=3).set_points_as_corners(pts))
        xt = VGroup(*[label(f"{x // 1000}k", font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (0, 40000, 80000, 120000)])
        yt = VGroup(*[label(str(y), font_size=15, color=GREY_A).next_to(ax.c2p(0, y), LEFT, buff=0.08)
                      for y in (0, 100, 200, 300, 400)])
        xl = label(r"queries to the oracle", font_size=17, color=GREY_A).next_to(xt, DOWN, buff=0.12)
        yl = label(r"bits of uncertainty about $m$", font_size=17, color=GREY_A).next_to(ax, UP, buff=0.1).align_to(
            ax, LEFT)
        keys = VGroup(*[label(rf"{r['bits']}-bit key", font_size=18, color=cols[r['bits']]) for r in (r0, r1)]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.1).move_to(ax.c2p(80000, 150))
        notes = VGroup(
            flush(rf"256-bit key: \\ {r0['queries']:,} queries, \ {r0['seconds']:.0f} s".replace(",", "{,}"),
                  font_size=20, color=DATA),
            flush(rf"384-bit key: \\ {r1['queries']:,} queries, \ {r1['seconds']:.0f} s".replace(",", "{,}"),
                  font_size=20, color=HEAD),
            label(rf"recovered: \ \texttt{{{r0['recovered']}}}", font_size=20, color=YES),
            flush(r"real keys: \ about a million \\ queries: \ ``the million-message \\ attack''", font_size=20,
                  color=WHITE),
            flush(r"ROBOT \ (2017): \ still alive \\ on major websites", font_size=20, color=NO),
            flush(r"TLS 1.3 dropped RSA key \\ transport entirely", font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "We built a server that says only valid or invalid, and played. <bookmark mark='a'/> The curve shows "
            "how much we still don't know. It falls slowly, until there's a first hit. Then it drops, by about "
            "one bit per question. <bookmark mark='b'/> It took thirty-three thousand questions for a small key, "
            "and a hundred and twenty-nine thousand for a bigger one. <bookmark mark='c'/> And there's the "
            "message. We had no key, and we never found the primes. <bookmark mark='d'/> For real keys you need "
            "about a million, so people call it the million message attack. <bookmark mark='e'/> Servers went on "
            "leaking for years, sometimes only through their timing. In 2017 a study called ROBOT found it still "
            "worked on famous websites. <bookmark mark='f'/> The newest version of the web's security, TLS 1.3, "
            "threw this whole method out."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(Create(curves[0]), FadeIn(keys[0]), run_time=2.0)
            vo.wait_until("b")
            self.play(Create(curves[1]), FadeIn(keys[1]), FadeIn(notes[0]), FadeIn(notes[1]), run_time=2.0)
            for mk, n_ in zip("cdef", notes[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why does RSA decryption work?", r"$ed \equiv 1 \pmod{\varphi(n)}$, and Euler's theorem"),
             (r"Why is textbook RSA insecure?", r"It is deterministic: guesses can be encrypted and compared")],
            narration="Checkpoint. Why does RSA decryption undo encryption? And why is textbook RSA insecure?",
            answers_narration="e times d is one modulo phi of n, and Euler's theorem does the rest. And it is deterministic, "
                              "so an attacker can encrypt guesses and compare.")
