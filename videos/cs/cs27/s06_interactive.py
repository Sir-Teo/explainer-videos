from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono)


def pentagraph(edges, center, r=0.8, color=DATA):
    pos = [center + r * np.array([np.cos(PI / 2 + 2 * PI * i / 5), np.sin(PI / 2 + 2 * PI * i / 5), 0])
           for i in range(5)]
    es = VGroup(*[Line(pos[u], pos[v], stroke_width=2.5, color=color) for u, v in edges])
    ds = VGroup(*[Dot(p, radius=0.08, color=WHITE) for p in pos])
    return VGroup(es, ds)


class Interactive(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.gni()
        self.classes()

    def way_in(self):
        with self.voiceover(
            "Your friend swears that two colas taste different. To you they're exactly the same. <bookmark "
            "mark='a'/> So you turn your back, pour one of them in secret, and ask which one it is. <bookmark "
            "mark='b'/> Once could be luck. Twenty times in a row couldn't. <bookmark mark='c'/> You still can't "
            "taste it, and yet you're convinced. What else could somebody prove, just by answering questions?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.can(2.6),B.say_(r"$\ne$","#FFD166",130),D.can(2.6),buff=0.8), r"are they different?"),
                B.Panel(B.row(D.can(2.2),B.arrow(),B.pic("teacup",2.0),B.arrow(),B.say_(r"which?","#FFD166",90),buff=0.5), r"poured in secret"),
                B.Panel(B.row(pix.tick(1.1),pix.tick(1.1),pix.tick(1.1),B.say_(r"$\times$ 20","#4ADE80",100),buff=0.5), r"twenty in a row"),
                B.Panel(picture("person > speech > person"), r"convinced, just by asking"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Interactive proofs", r"Can a conversation prove more than a document?", lit=(1985,), extra=((1985, r"Goldwasser--Micali--Rackoff; \ Babai"),), part=PART, said="Chapter five. Interactive proofs.")

    def gni(self):
        self.ask(r"No short certificate is known that two graphs are \\ \emph{not} isomorphic. Can a verifier still be convinced?",
                 [r"no", r"yes, by interaction"], 1,
                 say="Nobody knows a short certificate that two graphs are different. Can a prover still convince you?",
                 reveal="Yes. Secretly scramble one graph and ask which one it came from. Only a real difference lets the prover answer every time.")
        g = load("gni")
        head = label(r"Proving two graphs are \textbf{not} the same", font_size=32).to_edge(UP, buff=0.3)
        G0 = pentagraph(g["G0"], LEFT * 4.6 + UP * 1.0, color=DATA)
        G1 = pentagraph(g["G1"], LEFT * 2.2 + UP * 1.0, color=HEAD)
        l0 = label(r"$G_0$", font_size=22, color=DATA).next_to(G0, DOWN, buff=0.1)
        l1 = label(r"$G_1$", font_size=22, color=HEAD).next_to(G1, DOWN, buff=0.1)
        steps = VGroup(
            flush(r"1. \ the verifier secretly picks $b \in \{0, 1\}$ \\ and a random relabelling of $G_b$",
                  font_size=20, color=WHITE),
            label(r"2. \ the prover, \ all-powerful, \ says which graph it came from", font_size=20, color=WHITE),
            label(r"3. \ the verifier accepts if the answer is $b$", font_size=20, color=WHITE),
            label(rf"not isomorphic: \ the prover can always tell: \ {g['honest_rate'] * 100:.0f}\% right", font_size=20,
                  color=YES),
            flush(rf"isomorphic \ (a 5-cycle relabelled): \ the prover can only guess: \\ {g['bluff_rate'] * 100:.0f}\% "
                  r"right in 2,000 rounds", font_size=20, color=NO),
            label(r"after $k$ rounds a bluffer survives with probability $2^{-k}$: \ $10^{-6}$ after 20", font_size=20,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(VGroup(G0, G1), RIGHT, buff=0.7).align_to(G0, UP)
        fit_right(steps)
        note = label(r"no short certificate for non-isomorphism is known: \ interaction does what a written proof "
                     r"apparently cannot", font_size=21, color=LAM).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "Now the colas become two networks. To prove they're the same, you show which point matches which. "
            "But how do you prove they're different? <bookmark mark='a'/> The checker tosses a coin in secret, "
            "picks one of the two, scrambles its names, and shows it. <bookmark mark='b'/> The prover, who can "
            "compute anything, says which one it was. <bookmark mark='c'/> If the answer matches the coin, the "
            "checker is happier. <bookmark mark='d'/> If the two really differ, the prover can always tell, and "
            "ours never missed. <bookmark mark='e'/> If they're the same, all that's left is to guess. Our "
            "bluffer got forty-nine per cent right, in two thousand rounds. <bookmark mark='f'/> After twenty "
            "rounds, a bluffer has less than one chance in a million. <bookmark mark='g'/> Nobody knows a short "
            "written proof that does this."
        ) as vo:
            self.play(FadeIn(head), FadeIn(G0), FadeIn(G1), FadeIn(l0), FadeIn(l1))
            for mk, st in zip("abcdef", steps):
                vo.wait_until(mk)
                self.play(FadeIn(st, shift=UP * 0.1))
            vo.wait_until("g")
            self.play(FadeIn(note))
        self.wait(0.3)
        self.clear_scene()

    def classes(self):
        with self.voiceover(
            
            "Here are the rules of the game. The checker is quick and has coins. The prover can compute anything, "
            "and may be lying. <bookmark mark='a'/> They talk for a reasonable number of rounds. <bookmark "
            "mark='b'/> If the claim is true, an honest prover convinces the checker at least two times in three. "
            "<bookmark mark='c'/> If it's false, no prover, however cunning, gets through more than one time in "
            "three. Repeat it, and both get as good as you like. <bookmark mark='d'/> Goldwasser, Micali and "
            "Rackoff set this up in 1985. <bookmark mark='e'/> László Babai had a version where everyone can see "
            "the coins. <bookmark mark='f'/> It turns out that hiding them hardly matters. <bookmark mark='g'/> "
            "An ordinary written proof is just one message, and that gives you NP. Talking gives you a class "
            "called IP, and what that equals is a surprise."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(B.named(D.person(2.2, DATA), r"verifier", DATA, 48), B.pic("speech", 1.9), B.named(B.pic("robot_head", 2.2), r"prover", LAM, 48), buff=0.9), r"a proof can be a conversation", HEAD),
                B.Panel(B.row(B.pic("clock", 2.0), *[x for _ in range(2) for x in (B.arrow(1.2, DATA), B.arrow(1.2, LAM).rotate(PI))], label(r"$n^{O(1)}$ rounds", font_size=70), buff=0.35), r"short talk, unlimited prover", WHITE),
                B.Panel(B.row(pix.box(r"true", YES, 76), B.arrow(), B.donut(2 / 3, YES, r=1.4, says=r"$\ge \frac23$"), buff=0.9), r"completeness: some prover convinces you", YES),
                B.Panel(B.row(pix.box(r"false", NO, 76), B.arrow(), B.donut(1 / 3, NO, r=1.4, says=r"$\le \frac13$"), buff=0.9), r"soundness: no prover fools you often", NO),
                B.Panel(B.row(B.pic("dice", 2.2), B.pic("eye_crossed", 2.2), B.pic("key", 2.0), buff=0.9), r"1985: private coins, and zero knowledge", DATA),
                B.Panel(B.row(B.pic("dice", 2.4), B.pic("eye", 2.4), buff=1.2), r"Arthur and Merlin: the coins are public", HEAD),
                B.Panel(B.row(B.named(B.row(B.pic("dice", 1.5), B.pic("eye_crossed", 1.6), buff=0.2), r"private", DATA, 50), label("=", font_size=150), B.named(B.row(B.pic("dice", 1.5), B.pic("eye", 1.6), buff=0.2), r"public", HEAD, 50), buff=0.8), r"equal power, over many rounds", LAM),
                B.Panel(B.row(pix.math(r"\mathrm{NP} \;\subseteq\; \mathrm{IP} = \mathrm{PSPACE}", HEAD, 120), buff=0), r"one message is NP; talking gives this", GREY_A),
            ])
        self.clear_scene()
