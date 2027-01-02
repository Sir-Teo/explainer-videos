from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load)


class Puzzles(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.keys()
        self.puzzles()
        self.secret_history()

    def way_in(self):
        with self.voiceover(
            "You want to post a ring to a friend, but the postman steals anything that isn't locked. You can lock "
            "the box. Your friend just hasn't got your key. <bookmark mark='a'/> So you send it locked. Your "
            "friend can't open it, adds a second lock, and sends it back. <bookmark mark='b'/> You take yours "
            "off, and post it once more. Now only your friend's lock is left. <bookmark mark='c'/> The ring "
            "arrives, and no key ever went through the post. Can you do that with words?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.Circle(radius=0.85,stroke_width=18,color="#FFD166"),B.pic("mask",1.7),buff=0.9), r"the postman steals"),
                B.Panel(B.row(picture("parcel").scale_to_fit_height(2.2),B.pic("lock",1.7),B.say_("+","#9CA3AF",100),B.pic("lock",1.7),buff=0.35), r"two locks on one box"),
                B.Panel(B.row(picture("parcel").scale_to_fit_height(2.2),B.crossed(B.pic("lock",1.7)),B.pic("lock",1.7),buff=0.4), r"take yours off"),
                B.Panel(B.row(B.Circle(radius=0.85,stroke_width=18,color="#FFD166"),pix.tick(1.1),B.crossed(B.pic("key",1.8)),buff=0.7), r"and no key was posted"),
            ])
        self.clear_scene()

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
            flush(r"8 people: \ 28 keys; \ a million: \\ 500 billion", font_size=22, color=WHITE),
            flush(r"each delivered in person, \\ by courier, \ in advance", font_size=22, color=GREY_A),
            flush(r"a trusted centre helps \\ \ (Kerberos, \ Part 55), \\ but it can read everything", font_size=22,
                  color=NO),
            flush(r"the internet: \ billions of strangers \\ who need a key \textbf{now}", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.0, 0.3, 0])
        with self.voiceover(
            
            
            "All our ciphers need a key that both sides already have. So where does it come from? <bookmark "
            "mark='a'/> If every two people need a key of their own, eight people need twenty-eight. A million "
            "people need five hundred billion. <bookmark mark='b'/> For most of history somebody had to carry "
            "each one by hand. <bookmark mark='c'/> You could have one trusted centre that shares a key with "
            "everybody. That's far fewer keys, but the centre can read everything. <bookmark mark='d'/> And on "
            "the internet strangers meet billions of times a day, and they need a key right now."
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
            flush(r"1. \ Alice makes $n$ independently salted puzzles; \\ each hides an ID and key under one of $n$ weak keys",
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
            
            
            "The first idea came from a student. In 1974 Ralph Merkle handed in a plan for a course project at "
            "Berkeley, and his professor didn't understand it. <bookmark mark='a'/> Alice makes lots of puzzles. "
            "In each one she hides a number and a key, and it takes a bit of work to open. Each is locked in its "
            "own way, so there's no short cut for all of them. <bookmark mark='b'/> Bob picks one at random, "
            "opens it, and calls out its number. <bookmark mark='c'/> Alice looks up which key belongs to it. Now "
            "they share a key. <bookmark mark='d'/> Eve heard the number too. But she doesn't know which puzzle "
            "it came from, so she has to open about half of them. <bookmark mark='e'/> We measured Bob's work. "
            "Eve's is worked out from a simple model, and it grows with the square. <bookmark mark='f'/> That's a "
            "head start, but not a wall: a big enough computer catches up. <bookmark mark='g'/> Could a cleverer "
            "plan do better? Boaz Barak and Mohammad Mahmoody proved that the answer is no, if all you have is an "
            "ideal scrambler."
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
            
            
            "The answer was found twice. <bookmark mark='a'/> At GCHQ, the British signals agency, James Ellis "
            "argued in 1970 that it must be possible to send secrets without sharing a key first. In 1973 a young "
            "mathematician there, Clifford Cocks, found a way. A year later Malcolm Williamson found another. All "
            "of it was locked away. <bookmark mark='b'/> Out in the open, Whitfield Diffie and Martin Hellman "
            "published theirs in 1976, and Ron Rivest, Adi Shamir and Leonard Adleman found RSA in 1977. GCHQ "
            "told its story only in 1997. <bookmark mark='c'/> The idea is the same: one key you give to the "
            "whole world, and another that you keep."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("light_bulb", 2.4), B.pic("light_bulb", 2.4), buff=1.6), r"discovered twice", HEAD),
                B.Panel(B.row(B.named(D.folder(2.0, NO, "SECRET"), r"GCHQ", NO, 50), *[B.named(D.person(1.8, c), t, c, 42) for t, c in ((r"Ellis, 1970", GREY_A), (r"Cocks, 1973", NO), (r"Williamson, 1974", HEAD))], buff=0.8), r"first in secret: RSA, four years early", NO),
                B.Panel(B.row(B.named(D.newspaper(2.2), r"in public", YES, 50), B.named(pix.box(r"Diffie, Hellman", DATA, 54), r"1976", GREY_A, 48), B.named(pix.box(r"RSA", YES, 70), r"1977", GREY_A, 48), buff=0.8), r"then in the open; GCHQ spoke in 1997", DATA),
                B.Panel(B.row(B.named(B.pic("lock", 2.4), r"publish this", YES, 50), B.named(B.pic("key", 2.2), r"keep this", HEAD, 50), buff=1.8), r"a key anyone may have, to lock what only you open", YES),
            ])
        self.clear_scene()
