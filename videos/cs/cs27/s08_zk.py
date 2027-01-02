from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono)

PAL = [DATA, HEAD, YES]


def petersen(center, r1=1.5, r2=0.75):
    pos = []
    for i in range(5):
        a = PI / 2 + 2 * PI * i / 5
        pos.append(center + r1 * np.array([np.cos(a), np.sin(a), 0]))
    for i in range(5):
        a = PI / 2 + 2 * PI * i / 5
        pos.append(center + r2 * np.array([np.cos(a), np.sin(a), 0]))
    return pos


class ZeroKnowledge(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.cave()
        self.protocol()
        self.measured()
        self.simulator()

    def way_in(self):
        with self.voiceover(
            "At the door of a club they ask if you're over eighteen, and you hand over a card. <bookmark "
            "mark='a'/> Now a stranger knows your name, your address and the day you were born. <bookmark "
            "mark='b'/> They only needed one word: yes. <bookmark mark='c'/> Could you prove that one thing, "
            "beyond any doubt, and let nothing else slip?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("door",2.6),B.say_(r"18+","#FFD166",120),buff=0.9), r"are you over eighteen?"),
                B.Panel(B.row(D.member_card(2.4),B.arrow(),pix.over(B.say_(r"name","#FF7A7A",60),B.say_(r"address","#FF7A7A",60),B.say_(r"birthday","#FF7A7A",60)),buff=0.7), r"far more than they asked"),
                B.Panel(B.row(pix.tick(1.6),B.say_(r"yes","#4ADE80",150),buff=0.7), r"this was all they needed"),
                B.Panel(picture("lock + seal"), r"prove it, and tell nothing"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Zero knowledge", r"Can you prove something without revealing anything else?", lit=(1985, 1986), extra=((1985, r"GMR"), (1986, r"Goldreich--Micali--Wigderson")), part=PART, said="Chapter seven. Zero knowledge.")

    def cave(self):
        self.ask(r"Someone without the secret word enters the cave. \\ They survive one challenge with probability...",
                 [r"$0$", r"$1/2$", r"$1/4$"], 1,
                 say="Someone who doesn't know the secret word walks into the cave. What's their chance of surviving one challenge?",
                 reveal="One half: they guess which side you'll call. Twenty rounds bring it below one in a million.")
        head = label(r"Ali Baba's cave", font_size=34).to_edge(UP, buff=0.35)
        ring = Annulus(inner_radius=1.0, outer_radius=1.5, color=GREY_D, fill_opacity=0.6).shift(LEFT * 3.4)
        door = Line(ring.get_center() + UP * 1.0, ring.get_center() + UP * 1.5, color=NO, stroke_width=8)
        entr = Rectangle(width=0.5, height=1.0, color=GREY_D, fill_opacity=0.6).next_to(ring, DOWN, buff=-0.05)
        la = label(r"A", font_size=22, color=DATA).move_to(ring.get_center() + LEFT * 1.25)
        lb = label(r"B", font_size=22, color=HEAD).move_to(ring.get_center() + RIGHT * 1.25)
        lines = VGroup(
            label(r"a ring-shaped cave, \ a magic door at the back", font_size=21, color=WHITE),
            label(r"Peggy enters by path A or B; \ Victor then shouts which path to come back by", font_size=21,
                  color=DATA),
            label(r"if she knows the word, \ she always can; \ if not, \ she is caught half the time", font_size=21,
                  color=NO),
            label(r"20 rounds: \ a bluffer survives with probability $2^{-20}$", font_size=21, color=HEAD),
            flush(r"Victor learns \textbf{nothing} about the word: \ he could have filmed the same video with an "
                  r"actor \\ by editing out the failures", font_size=21, color=YES),
            label(r"Quisquater and others, \ ``How to explain zero-knowledge protocols to your children'' \ (1989)",
                  font_size=19, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ring, RIGHT, buff=0.8)
        fit_right(lines)
        with self.voiceover(
            "Here is the classic story. <bookmark mark='a'/> A cave is shaped like a ring, with a door at the back "
            "that opens only with a secret word. <bookmark mark='b'/> Peggy walks in by one of two paths while Victor "
            "waits outside. Then Victor shouts which path she should come back by. <bookmark mark='c'/> If she "
            "knows the word, she can always comply, opening the door if needed. If not, she is caught half the time. "
            "<bookmark mark='d'/> After twenty rounds, a bluffer survives with probability one in a million. "
            "<bookmark mark='e'/> And Victor learns nothing about the word. He could have produced an identical "
            "video with an actor who doesn't know it, by simply editing out the failed rounds. <bookmark mark='f'/> "
            "That is the definition of zero knowledge: whatever the verifier sees, he could have simulated himself."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ring), FadeIn(door), FadeIn(entr), FadeIn(la), FadeIn(lb))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def protocol(self):
        z = load("zk")
        head = label(r"A zero-knowledge proof of 3-colourability \ (GMW, 1986)", font_size=30).to_edge(UP, buff=0.3)
        pos = petersen(LEFT * 3.8 + DOWN * 0.3)
        edges = z["edges"]
        es = VGroup(*[Line(pos[u], pos[v], stroke_width=2, color=GREY_B) for u, v in edges])
        boxes = VGroup(*[VGroup(Square(side_length=0.32, color=GREY_A, fill_color=GREY_D, fill_opacity=1).move_to(p),
                                mono("?", 14, WHITE).move_to(p)) for p in pos])
        u, v = edges[7]
        opened = VGroup(*[Circle(radius=0.17, color=PAL[c], fill_opacity=1).move_to(pos[w])
                          for w, c in ((u, (z["colouring"][u] + 1) % 3), (v, (z["colouring"][v] + 1) % 3))])
        hl = Line(pos[u], pos[v], stroke_width=6, color=LAM)
        steps = VGroup(
            label(r"1. \ the prover \textbf{permutes} the three colours at random", font_size=20, color=WHITE),
            label('2. commit to every colour with a salted hash; binding/hiding require assumptions', font_size=20, color=DATA),
            label(r"3. \ the verifier picks one random \textbf{edge}", font_size=20, color=LAM),
            label(r"4. \ the prover opens just those two commitments", font_size=20, color=WHITE),
            label(r"5. \ accept if the two colours differ; \ repeat with fresh colours", font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.5).shift(UP * 0.4)
        fit_right(steps)
        with self.voiceover(
            
            "Here's the same idea with a map. I know how to colour it with three colours, and I want to prove "
            "that without showing you. <bookmark mark='a'/> Every round, I first swap the three colours around at "
            "random. <bookmark mark='b'/> Then I seal each region's colour in its own envelope. On a computer "
            "that's a hash with some random salt. <bookmark mark='c'/> Now you pick two neighbours, any two. "
            "<bookmark mark='d'/> I open just those two envelopes. <bookmark mark='e'/> If the colours differ, I "
            "pass. We do it again, with fresh colours. This is the protocol of Goldreich, Micali and Wigderson. "
            "And since so many problems turn into colouring, anything with a checkable answer can be proved this "
            "way, if the envelopes hold."
        ) as vo:
            self.play(FadeIn(head), Create(es), FadeIn(boxes))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(Create(hl), FadeIn(steps[2]))
            vo.wait_until("d")
            self.play(FadeIn(opened), FadeIn(steps[3]))
            vo.wait_until("e")
            self.play(FadeIn(steps[4]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        z = load("zk")
        head = label(r"A cheater, \ measured", font_size=34).to_edge(UP, buff=0.35)
        rows = [[str(r["k"]), f"{r['empirical']:.4f}", f"{r['theory']:.4f}"] for r in z["survive"]]
        tab = grid_table([r"rounds $k$", r"survived \ (2,000 runs)", r"$(1 - 2/15)^k$"], rows, widths=[2.0, 3.2, 2.6],
                         row_h=0.42, font_size=20, mono_cols=(), colors=[[WHITE, NO, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).to_edge(LEFT, buff=1.0)
        notes = VGroup(
            flush(rf"a cheating prover with a colouring that has \\ {z['bad_edges']} bad edges out of {z['m']}",
                  font_size=21, color=WHITE),
            label(r"caught whenever the verifier picks a bad edge", font_size=21, color=NO),
            flush(r"with one bad edge, \ the worst case: \\ survival $(1 - 1/m)^k$", font_size=21, color=HEAD),
            label(rf"{z['rounds_for_1e9']} rounds make it $< 10^{{-9}}$", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(tab, RIGHT, buff=0.7).align_to(tab, UP)
        fit_right(notes)
        with self.voiceover(
            
            "What if I'm bluffing? <bookmark mark='a'/> This colouring has two bad edges among its fifteen. "
            "<bookmark mark='b'/> Each round I get away with it thirteen times in fifteen. So after k rounds, "
            "it's that to the power k. Our two thousand trials follow the formula closely. <bookmark mark='c'/> "
            "With only one bad edge, I'd last longer. <bookmark mark='d'/> But after three hundred and one "
            "rounds, even that bluffer has less than one chance in a billion."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab), FadeIn(notes[0]))
            for mk, n_ in zip("bcd", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def simulator(self):
        z = load("zk")
        head = label('Opened-colour marginals; full zero knowledge needs more', font_size=34).to_edge(UP, buff=0.3)
        pairs = z["dist"]["pairs"]
        names = [f"{a + 1}{b + 1}" for a, b in pairs]
        bars = VGroup()
        for k, (r, sm) in enumerate(zip(z["dist"]["real"], z["dist"]["sim"])):
            b1 = Rectangle(width=0.32, height=r * 12, stroke_width=0, fill_color=DATA, fill_opacity=0.85)
            b2 = Rectangle(width=0.32, height=sm * 12, stroke_width=0, fill_color=HEAD, fill_opacity=0.85)
            b1.move_to([k * 1.0, r * 6, 0])
            b2.move_to([k * 1.0 + 0.36, sm * 6, 0])
            nm = mono(names[k], 16, GREY_A).move_to([k * 1.0 + 0.18, -0.25, 0])
            bars.add(VGroup(b1, b2, nm))
        bars.next_to(head, DOWN, buff=0.7).to_edge(LEFT, buff=1.0)
        leg = VGroup(label('real opened-colour pairs', font_size=19, color=DATA),
                     label(r"simulated, \ no colouring known", font_size=19, color=HEAD)).arrange(RIGHT, buff=0.5)
        leg.next_to(bars, DOWN, buff=0.4)
        lines = VGroup(
            flush(r"what the verifier sees each round: \\ two different colours, \ uniformly random", font_size=21,
                  color=WHITE),
            label('a simulator samples the same ordered-colour-pair marginal without a colouring', font_size=21, color=HEAD),
            label(r"6,000 rounds each: \ every pair near $\tfrac16$", font_size=21, color=YES),
            label('this histogram checks a marginal; full simulation must include commitments and verifier state', font_size=21,
                  color=DATA),
            label('Fiat--Shamir: suitable public-coin protocols, transcript binding and additional security analysis', font_size=20, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(bars, RIGHT, buff=0.8).align_to(bars, UP)
        fit_right(lines)
        with self.voiceover(
            
            "And what have you learned from me? <bookmark mark='a'/> Each round you saw two different colours, "
            "and every pair was equally likely. <bookmark mark='b'/> You could have made that up at home, without "
            "knowing anything about my colouring. <bookmark mark='c'/> Here are six thousand real rounds beside "
            "six thousand invented ones. Each pair turns up about one time in six. <bookmark mark='d'/> That's "
            "only part of a proof. A full one must also fake the envelopes and the whole conversation, even for a "
            "checker who cheats. <bookmark mark='e'/> And you can often drop the conversation altogether: let a "
            "hash of what's been said so far pick the questions. That's the Fiat–Shamir trick, and it needs care."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bars), FadeIn(leg))
            for mk, ln in zip("abcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
