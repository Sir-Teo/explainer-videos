from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs29.common import (DATA, HEAD, LAM, NO, PART, YES, flow_box)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.minicrypt()
        self.quantum()

    def way_in(self):
        with self.voiceover(
            "Drop an egg and it breaks. That takes no skill at all. Now put it back together. <bookmark "
            "mark='a'/> The whole world is full of things that are easy to do and hard to undo. <bookmark "
            "mark='b'/> Every secret on your phone rests on a hope that arithmetic has eggs as well: sums that "
            "anybody can do, and nobody can reverse. <bookmark mark='c'/> We think so. We use them every second. "
            "But nobody has ever proved that a single one exists."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.Circle(radius=1.2,stroke_width=0).stretch(0.76,0).set_fill("#F5E6CC",1),B.arrow(),B.pic("explosion",2.4),buff=0.6), r"easy to break"),
                B.Panel(B.row(B.pic("teacup",2.2),B.arrow(),B.crossed(B.pic("teacup",2.2)),buff=0.5) if 0 else B.row(B.pic("explosion",2.0),B.arrow(),B.say_("?","#FFD166",180),buff=0.6), r"hard to put back"),
                B.Panel(B.row(D.phone(2.8),B.Circle(radius=1.2,stroke_width=0).stretch(0.76,0).set_fill("#F5E6CC",1),buff=0.9), r"your secrets need such sums"),
                B.Panel(B.row(B.Circle(radius=1.2,stroke_width=0).stretch(0.76,0).set_fill("#F5E6CC",1),B.say_("?","#FFD166",180),buff=0.8), r"nobody has proved one exists"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ proofs, \ quanta and lightweight ciphers", r"What is still unknown about secrets?", lit=(1999, 2020, 2023), extra=((1999, r"H\aa stad et al.: \ PRGs from any OWF"), (2016, r"Simon's algorithm "
                                                                                          r"vs.\ modes"),
                                   (2020, r"Liu--Pass"), (2023, r"Ascon")), part=PART, said="Chapter sixteen. The frontier: proofs, quantum attackers, and lightweight ciphers.")

    def minicrypt(self):
        head = label(r"One assumption under everything", font_size=34).to_edge(UP, buff=0.3)
        owf = flow_box(r"one-way functions", YES, w=3.0, h=0.8, font=22).move_to([0, 0.6, 0])
        outs = [(r"PRGs \\ (H\aa stad et al.\ 1999)", [-4.6, 2.2]), (r"PRFs \\ (GGM 1986)", [-1.6, 2.4]),
                (r"PRPs \\ (Luby--Rackoff)", [1.6, 2.4]), (r"MACs, \ encryption", [4.6, 2.2]),
                (r"commitments \\ (Naor 1991)", [-4.6, -0.6]), (r"signatures \\ (Rompel 1990)", [4.6, -0.6])]
        boxes = VGroup(*[flow_box(t, DATA, w=2.5, h=0.9, font=18).move_to([x, y, 0]) for t, (x, y) in outs])
        arrows = VGroup()
        for b in boxes:
            if b.get_y() > owf.get_y() + 0.5:
                st, en = owf.get_top() + RIGHT * 0.5 * np.sign(b.get_x()), b.get_bottom()
            else:
                st = owf.get_left() if b.get_x() < 0 else owf.get_right()
                en = b.get_right() if b.get_x() < 0 else b.get_left()
            arrows.add(Arrow(st, en, buff=0.08, stroke_width=2.5, color=GREY_B))
        pnp = flow_box(r"P $\ne$ NP", NO, w=2.0, h=0.7, font=22).move_to([0, -1.0, 0])
        pa = Arrow(owf.get_bottom(), pnp.get_top(), buff=0.08, stroke_width=2.5, color=NO)
        lines = VGroup(
            label(r"Impagliazzo's \textbf{Minicrypt}: \ all of symmetric cryptography exists iff one-way functions do",
                  font_size=21, color=WHITE),
            label(r"and one-way functions imply P $\ne$ NP: \ so no proof is coming soon", font_size=21, color=NO),
            label(r"Liu and Pass \ (2020): \ one-way functions exist iff time-bounded Kolmogorov complexity is mildly "
                  r"hard on average", font_size=21, color=HEAD),
            label(r"AES and SHA-256 sit outside the theory: \ conjectured PRP and hash, \ backed by cryptanalysis "
                  r"alone", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.17).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Suppose just one egg exists: one sum that's easy to do and hard to undo. <bookmark mark='a'/> Then "
            "you can build everything in this film from it: fake coins, ciphers, seals, even signatures. And it "
            "works backwards too, because each of those contains an egg. Russell Impagliazzo named that world "
            "Minicrypt. <bookmark mark='b'/> But proving that one exists would also prove that P isn't NP. So "
            "don't hold your breath. <bookmark mark='c'/> In 2020 Yanyi Liu and Rafael Pass found a surprise. "
            "Eggs exist exactly if it's a little bit hard, on average, to say how far a string can be compressed "
            "by a program that isn't allowed to take too long. <bookmark mark='d'/> And the ciphers you really "
            "use aren't built like this at all. AES just mixes things up, and all we know is that nobody has "
            "broken it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(owf))
            vo.wait_until("a")
            self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(b)) for a, b in zip(arrows, boxes)],
                                  lag_ratio=0.3), FadeIn(lines[0]), run_time=3.0)
            vo.wait_until("b")
            self.play(GrowArrow(pa), FadeIn(pnp), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def quantum(self):
        self.ask(r"Grover's search against a 128-bit key. \\ Effective strength:", [r"$128$ bits", r"$64$ bits",
                 r"none"], 1,
                 say="A quantum computer runs Grover's search against a hundred-and-twenty-eight-bit key. How strong is the key then?",
                 reveal="About sixty-four bits: Grover takes a square root. Doubling the key restores the margin.")
        head = label(r"Quantum attackers", font_size=34).to_edge(UP, buff=0.3)
        lines = VGroup(
            label(r"\textbf{Grover} \ (1996): \ search $2^k$ keys in about $2^{k/2}$ quantum steps \ (Part 53)",
                  font_size=22, color=WHITE),
            label(r"but the steps are sequential: \ split the work over $m$ machines and each still needs "
                  r"$2^{k/2}/\sqrt{m}$", font_size=22, color=GREY_A),
            label(r"so AES-128 is still judged adequate, \ and AES-256 is the conservative choice for decades-long "
                  r"secrets", font_size=22, color=YES),
            label(r"\textbf{Simon's algorithm} breaks 3-round Feistel, \ Even--Mansour, \ CBC-MAC and GCM \ "
                  r"(Kuwakado--Morii, \ Kaplan et al.\ 2016)", font_size=22, color=NO),
            label(r"\ldots\ but only if the attacker can query the \textbf{keyed} cipher in superposition", font_size=22,
                  color=HEAD),
            label(r"open: \ which symmetric designs stay secure in that model, \ and what quantum computers really "
                  r"cost", font_size=22, color=LAM),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            
            "What about quantum computers? A big one would break the codes in the next film. These ones hold up "
            "better. <bookmark mark='a'/> Lov Grover's method searches all the keys in about the square root of "
            "the time. <bookmark mark='b'/> But you can't share the work out. A thousand machines aren't a "
            "thousand times faster, only about thirty. <bookmark mark='c'/> So AES with a short key is still "
            "thought to be fine, and the long key is the careful choice for secrets that must last for decades. "
            "<bookmark mark='d'/> A stranger idea, from Daniel Simon, finds hidden rhythms, and since 2010 people "
            "have used it to break several designs, among them the seal inside GCM. <bookmark mark='e'/> But "
            "there's a catch. The attacker needs your machine to run on many inputs at once, in a quantum "
            "mixture, and a web server never does that. <bookmark mark='f'/> Which designs would survive even "
            "then is still an open question."
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
