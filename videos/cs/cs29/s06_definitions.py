from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs29.common import (CTRL, DATA, HEAD, NO, PART, YES, flow_box)


class Definitions(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.bounded()
        self.game()
        self.reductions()

    def way_in(self):
        with self.voiceover(
            "A man sells you a lock. Nobody has ever opened it, he says. <bookmark mark='a'/> Fine, but who "
            "tried? For how long? And did they have to open it, or was it enough to feel one pin move? <bookmark "
            "mark='b'/> So you make him an offer. Anyone can have the lock for as long as they like, and practise "
            "on a hundred others just like it. If they can learn anything at all about what's inside, you get "
            "your money back. <bookmark mark='c'/> Now a promise means something."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("person + lock"), r"nobody has ever opened it"),
                B.Panel(picture("lock + hourglass + ?"), r"who tried, and for how long?"),
                B.Panel(picture("lock*6"), r"practise as much as you like"),
                B.Panel(picture("clipboard > seal"), r"a promise you can test"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"What secure means", r"What can we promise if keys are short?", lit=(1883, 1982), extra=((1883, r"Kerckhoffs's principles"), (1982, r"Goldwasser--Micali: \ semantic "
                                                                             r"security")), part=PART, said="Chapter five. What secure means.")

    def bounded(self):
        head = label(r"An attacker with limited computing", font_size=34).to_edge(UP, buff=0.3)
        rows = [(56, r"$2^{56}$: \ every DES key; \ Deep Crack, \ 56 hours \ (1998)", NO),
                (64, r"$2^{64}$: \ done for SHA-1 collisions and RC5 keys", CTRL),
                (94, r"$2^{94}$: \ every Bitcoin miner on Earth, \ for a year of hashing", HEAD),
                (128, r"$2^{128}$: \ every AES-128 key", YES)]
        x0, scale = -6.0, 6.0 / 128
        bars = VGroup()
        for i, (b, t, c) in enumerate(rows):
            y = 1.6 - i * 0.75
            r = Rectangle(width=b * scale, height=0.4, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to(
                [x0 + b * scale / 2, y, 0])
            bars.add(VGroup(r, label(t, font_size=20, color=WHITE).next_to(r, RIGHT, buff=0.2)))
        axl = label(r"work, \ as a power of two \ (bar length $\propto$ exponent)", font_size=17,
                    color=GREY_A).next_to(bars, UP, buff=0.3).align_to(bars, LEFT)
        lines = VGroup(
            label(r"Kerckhoffs \ (1883): \ assume the enemy knows the system; \ only the \textbf{key} is secret",
                  font_size=21, color=WHITE),
            label(r"the attacker runs in \textbf{probabilistic polynomial time} in the key length $n$", font_size=21,
                  color=DATA),
            label(r"success beyond guessing must be \textbf{negligible}: \ smaller than $1/n^c$ for every $c$, \ "
                  r"like $2^{-n}$", font_size=21, color=HEAD),
            label(r"in practice: \ $2^{128}$ work is more than all the world's computers could do before the Sun "
                  r"burns out", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Shannon leaves no way round: a short key always tells an attacker something, if they have for ever. "
            "So let's say they don't. <bookmark mark='a'/> First, a rule from Auguste Kerckhoffs, in 1883. Assume "
            "the enemy knows exactly how your system works. Designs get published, leaked and stolen. Only the "
            "key is secret. <bookmark mark='b'/> Second, the attacker is a fast algorithm. It may toss coins, but "
            "it can't run for ever. <bookmark mark='c'/> Third, it may do better than guessing, but only by a "
            "hair, so small that you can forget about it. <bookmark mark='d'/> What does that mean in numbers? In "
            "1998 a special machine tried every key of an old cipher, DES, in fifty-six hours. All the Bitcoin "
            "miners in the world do about two to the ninety-four sums a year. Trying every AES key would take "
            "seventeen billion times more."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(axl), LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars], lag_ratio=0.4), run_time=3.0)
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def game(self):
        self.ask(r"Can a \emph{deterministic} encryption scheme \\ hide which of two messages was sent?",
                 [r"yes, with a long key", r"no, not after one query"], 1,
                 say="The attacker may ask for encryptions of messages it chooses. Can a deterministic scheme then hide which of two messages was sent?",
                 reveal="No: it encrypts both, and compares. Secure encryption must be randomized, or use a nonce.")
        head = label(r"Security as a game: \ IND-CPA", font_size=34).to_edge(UP, buff=0.3)
        L = label(r"challenger \\ (holds $k$, \ flips $b$)", font_size=20, color=HEAD).move_to([-3.6, 2.2, 0])
        R = label(r"adversary $\mathcal{A}$", font_size=20, color=NO).move_to([3.6, 2.2, 0])
        lx, rx = -3.6, 3.6
        vl = DashedLine([lx, 1.75, 0], [lx, -1.4, 0], color=GREY_D)
        vr = DashedLine([rx, 1.75, 0], [rx, -1.4, 0], color=GREY_D)
        msgs = [(1.4, r"any messages $m$", "R"), (1.0, r"$\mathrm{Enc}_k(m)$", "L"),
                (0.35, r"two messages $m_0, m_1$ \ (same length)", "R"), (-0.05, r"$\mathrm{Enc}_k(m_b)$", "L"),
                (-0.6, r"more queries", "R"), (-1.15, r"guess $b'$", "R")]
        arrows = VGroup()
        for y, t, d in msgs:
            a, b = ([rx, y, 0], [lx, y, 0]) if d == "R" else ([lx, y, 0], [rx, y, 0])
            ar = Arrow(a, b, buff=0.05, stroke_width=2.5, color=NO if d == "R" else HEAD,
                       max_tip_length_to_length_ratio=0.04)
            arrows.add(VGroup(ar, label(t, font_size=19, color=WHITE).next_to(ar, UP, buff=0.05)))
        lines = VGroup(
            label(r"secure if every efficient $\mathcal{A}$ has $\bigl|\Pr[b' = b] - \tfrac12\bigr|$ negligible: "
                  r"\ it learns nothing it could use", font_size=21, color=YES),
            label(r"Goldwasser and Micali \ (1982): \ this is equivalent to \textbf{semantic security}: \ no "
                  r"function of $m$ leaks", font_size=21, color=WHITE),
            label(r"stateless encryption needs fresh randomness; \\ nonce-based encryption instead requires "
                  r"correct nonce management", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Here's that offer to lock-pickers, as a game. Shafi Goldwasser and Silvio Micali wrote it down in "
            "1982. <bookmark mark='a'/> One side holds the key. The attacker may ask it to encrypt anything, as "
            "often as they like. <bookmark mark='b'/> Then the attacker hands over two messages. The other side "
            "tosses a coin, and encrypts one of them. <bookmark mark='c'/> After more questions, the attacker has "
            "to say which. <bookmark mark='d'/> If nobody fast can beat a coin toss by any real margin, the "
            "scheme is secure. You can't even tell apart two messages you chose yourself, so you've learned "
            "nothing useful. That work helped win them the Turing Award. <bookmark mark='e'/> And one thing "
            "follows at once. If the same message always looks the same, the attacker asks for both beforehand "
            "and compares. So you have to add something new every time: fresh randomness, or a number you never "
            "use twice. Different schemes have different rules for it, and breaking those rules is how things go "
            "wrong."
        ) as vo:
            self.play(FadeIn(head), FadeIn(L), FadeIn(R), Create(vl), Create(vr))
            vo.wait_until("a")
            self.play(FadeIn(arrows[0]))
            self.play(FadeIn(arrows[1]))
            vo.wait_until("b")
            self.play(FadeIn(arrows[2]))
            self.play(FadeIn(arrows[3]))
            vo.wait_until("c")
            self.play(FadeIn(arrows[4]), FadeIn(arrows[5]))
            vo.wait_until("d")
            self.play(FadeIn(lines[0]), FadeIn(lines[1]))
            vo.wait_until("e")
            self.play(FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()

    def reductions(self):
        head = label(r"Proof by reduction", font_size=34).to_edge(UP, buff=0.3)
        outer = RoundedRectangle(width=6.2, height=3.0, corner_radius=0.2, stroke_color=YES, stroke_width=2.5).move_to(
            [-2.6, 0.5, 0])
        ot = label(r"$\mathcal{B}$: \ attacks the \textbf{primitive}", font_size=20, color=YES).next_to(
            outer.get_top(), DOWN, buff=0.2)
        inner = flow_box(r"$\mathcal{A}$: \ breaks the \textbf{scheme}", NO, w=3.6, h=1.2, font=20).move_to(
            outer.get_center() + DOWN * 0.35)
        cin = Arrow(outer.get_left() + LEFT * 1.0 + DOWN * 0.35, inner.get_left(), buff=0.05, color=GREY_B,
                    stroke_width=2.5)
        cout = Arrow(inner.get_right(), outer.get_right() + RIGHT * 0.9 + DOWN * 0.35, buff=0.05, color=GREY_B,
                     stroke_width=2.5)
        notes = VGroup(
            flush(r"$\mathcal{B}$ simulates the scheme \\ for $\mathcal{A}$, \ using the \\ primitive it is "
                  r"given", font_size=19, color=WHITE),
            flush(r"if $\mathcal{A}$ wins with \\ advantage $\varepsilon$, \ $\mathcal{B}$ wins \\ with "
                  r"advantage $\ge \varepsilon / q$", font_size=19, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(outer, RIGHT, buff=1.2)
        lines = VGroup(
            label(r"so: \ \textit{if the primitive is secure, \ the scheme is secure} \ (contrapositive)", font_size=21,
                  color=YES),
            label(r"nobody can prove any primitive is secure: \ that would prove P $\ne$ NP \ (Part 26)", font_size=21,
                  color=NO),
            label(r"so cryptography is a tower of reductions on a few assumptions, \ attacked for decades", font_size=21,
                  color=WHITE),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "How do you prove that a scheme wins? Nobody can do it directly. So we make a bargain. <bookmark "
            "mark='a'/> Suppose somebody, call them A, can break the scheme. Then build a second attacker, B, "
            "that goes after one small part of it, and uses A as a tool. <bookmark mark='b'/> If A succeeds, B "
            "nearly always does too. <bookmark mark='c'/> So as long as that small part holds, the whole scheme "
            "holds. <bookmark mark='d'/> Why not prove the small part as well? Because that would settle P versus "
            "NP. <bookmark mark='e'/> So it's a tower. Big schemes stand on small parts, and those stand on a few "
            "hard problems that everyone has been attacking for decades. Let's build the small parts."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Create(outer), FadeIn(ot), FadeIn(inner), GrowArrow(cin), GrowArrow(cout), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[0]))
            vo.wait_until("d")
            self.play(FadeIn(lines[1]))
            vo.wait_until("e")
            self.play(FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()
