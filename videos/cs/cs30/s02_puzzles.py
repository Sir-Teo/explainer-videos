from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load)


class Puzzles(WatchScene):
    def construct(self):
        self.card()
        self.keys()
        self.puzzles()
        self.secret_history()

    def card(self):
        self.chapter(1, r"Key distribution and Merkle's puzzles", r"Can two strangers ever share a secret?", lit=(1974, 1976), extra=((1974, r"Merkle's puzzles"),), part=PART, said="Chapter one. Key distribution, and Merkle's puzzles.")

    def keys(self):
        self.ask(r"Every pair of a thousand people \\ needs its own shared key. How many keys?",
                 [r"$1000$", r"about $500{,}000$", r"$1{,}000{,}000$"], 1,
                 say="A thousand people, and every pair needs its own secret key. How many keys is that?",
                 reveal="About half a million: n times n minus one, over two.")
        head = label(r"Every pair needs its own key", font_size=34).to_edge(UP, buff=0.3)
        n = 8
        pts = [np.array([-3.0 + 1.9 * math.cos(2 * math.pi * i / n + 0.3), 0.6 + 1.9 * math.sin(2 * math.pi * i / n +
                                                                                                 0.3), 0])
               for i in range(n)]
        dots = VGroup(*[Dot(p, radius=0.13, color=DATA) for p in pts])
        edges = VGroup(*[Line(pts[i], pts[j], stroke_width=1.6, color=HEAD) for i in range(n) for j in range(i + 1, n)])
        notes = VGroup(
            label(r"$n$ people: \ $\binom{n}{2} = n(n-1)/2$ keys", font_size=24, color=HEAD),
            label(r"8 people: \ 28 keys; \ a million: \\ 500 billion", font_size=22, color=WHITE),
            label(r"each delivered in person, \\ by courier, \ in advance", font_size=22, color=GREY_A),
            label(r"a trusted centre helps \\ \ (Kerberos, \ Part 55), \\ but it can read everything", font_size=22,
                  color=NO),
            label(r"the internet: \ billions of strangers \\ who need a key \textbf{now}", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.0, 0.3, 0])
        with self.voiceover(
            "Everything in Part 29 assumed that the two sides already shared a key. Where does it come from? "
            "<bookmark mark='a'/> If every pair of people needs its own key, n people need n times n minus one over "
            "two keys. Eight people need twenty-eight; a million need five hundred billion. <bookmark mark='b'/> For "
            "most of history each key was carried by hand, by courier, before any message could be sent. Governments "
            "ran fleets of couriers carrying key material. <bookmark mark='c'/> A trusted centre that shares a key "
            "with everyone reduces the count, and Kerberos, in Part 55, works this way; but the centre can read "
            "everything. <bookmark mark='d'/> On the internet, strangers meet billions of times a day, and need a "
            "key immediately."
        ) as vo:
            self.play(FadeIn(head), FadeIn(dots))
            vo.wait_until("a")
            self.play(Create(edges), FadeIn(notes[0]), FadeIn(notes[1]), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(notes[2]))
            vo.wait_until("c")
            self.play(FadeIn(notes[3]))
            vo.wait_until("d")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def puzzles(self):
        d = load("puzzles")
        head = label(r"Merkle's puzzles: \ the first public key exchange", font_size=34).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(r"1. \ Alice makes $n$ independently salted puzzles; \\ each hides an ID and key under one of $n$ weak keys",
                  font_size=21, color=WHITE),
            label(r"2. \ Bob picks one puzzle at random and solves it: \ about $n$ work; \ he announces its number",
                  font_size=21, color=HEAD),
            label(r"3. \ Alice looks the number up: \ both now hold that puzzle's key", font_size=21, color=DATA),
            label(r"4. \ Eve doesn't know which puzzle: \ she must solve about half of them: \ $n^2/4$ work",
                  font_size=21, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(head, DOWN, buff=0.45)
        tab = grid_table([r"puzzles $n$", r"Bob's tries \ (measured)", r"Eve model \ ($\approx n^2/4$)", r"agreed?"],
                         [[f"{r['n']:,}", f"{r['bob']:,}", f"{r['eve']:,}", "yes" if r["agreed"] else "no"]
                          for r in d["rows"]], widths=[2.0, 3.0, 3.0, 1.4], row_h=0.5, font_size=21,
                         mono_cols=(0, 1, 2, 3))
        tab.next_to(steps, DOWN, buff=0.45)
        lines = VGroup(
            label(r"only a \textbf{quadratic} gap: \ a billion puzzles for Bob means a billion billion for Eve",
                  font_size=21, color=YES),
            label(r"Barak--Mahmoody \ (2009): \ quadratic barrier in the classical random-oracle model",
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "In 1974 Ralph Merkle, an undergraduate at Berkeley, proposed a way out, in a course project his "
            "professor didn't understand. <bookmark mark='a'/> Alice makes many puzzles. Each holds an identifying "
            "number and a key, locked under a deliberately weak key that takes some effort to find. Each puzzle "
            "uses a separate public salt in its hash checks and pad, preventing one weak-key lookup table from "
            "unlocking all the puzzles. The identifying number stays encrypted. <bookmark "
            "mark='b'/> Bob picks one puzzle at random, solves it, and announces its number in public. <bookmark "
            "mark='c'/> Alice looks up which key that number belongs to. Now they share it. <bookmark mark='d'/> Eve "
            "hears the number, but doesn't know which puzzle it came from, so she has to solve puzzles until she finds "
            "it: about half of them in the simple independent brute-force model. <bookmark mark='e'/> We measured "
            "Bob's search and successful agreement. Eve's table entries are modeled work, approximately n squared "
            "over four; we did not time an optimal attacker. <bookmark mark='f'/> That gap is only quadratic: a "
            "determined Eve with a big computer catches up. <bookmark mark='g'/> Barak and Mahmoody proved a "
            "quadratic barrier for classical key agreement in the ideal random-oracle model. This model is the "
            "scope of the theorem; it is not a claim about every possible concrete hash construction."
        ) as vo:
            self.play(FadeIn(head))
            for mk, st in zip("abcd", steps):
                vo.wait_until(mk)
                self.play(FadeIn(st, shift=RIGHT * 0.1))
            vo.wait_until("e")
            self.play(FadeIn(tab))
            vo.wait_until("f")
            self.play(FadeIn(lines[0]))
            vo.wait_until("g")
            self.play(FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()

    def secret_history(self):
        with self.voiceover(
            "The structure was found twice. <bookmark mark='a'/> At GCHQ, the British signals agency, James Ellis "
            "argued in 1970 that encryption without a shared secret was possible. Clifford Cocks, a young "
            "mathematician, found a way in 1973: essentially RSA. Malcolm Williamson found the Diffie-Hellman exchange "
            "in 1974. All of it stayed classified. <bookmark mark='b'/> In public, Diffie and Hellman published in "
            "1976, and Rivest, Shamir and Adleman at MIT found RSA in 1977. GCHQ told its story only in 1997. "
            "<bookmark mark='c'/> The idea in both: a key you can publish to the world, which locks a secret that "
            "only you can open. The next two chapters build the mathematics it needs."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("light_bulb", 2.4), B.pic("light_bulb", 2.4), buff=1.6), r"discovered twice", HEAD),
                B.Panel(B.row(B.named(D.folder(2.0, NO, "SECRET"), r"GCHQ", NO, 50), *[B.named(D.person(1.8, c), t, c, 42) for t, c in ((r"Ellis, 1970", GREY_A), (r"Cocks, 1973", NO), (r"Williamson, 1974", HEAD))], buff=0.8), r"first in secret: RSA, four years early", NO),
                B.Panel(B.row(B.named(D.newspaper(2.2), r"in public", YES, 50), B.named(pix.box(r"Diffie, Hellman", DATA, 54), r"1976", GREY_A, 48), B.named(pix.box(r"RSA", YES, 70), r"1977", GREY_A, 48), buff=0.8), r"then in the open; GCHQ spoke in 1997", DATA),
                B.Panel(B.row(B.named(B.pic("lock", 2.4), r"publish this", YES, 50), B.named(B.pic("key", 2.2), r"keep this", HEAD, 50), buff=1.8), r"a key anyone may have, to lock what only you open", YES),
            ])
        self.clear_scene()
