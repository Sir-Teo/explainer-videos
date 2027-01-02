from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs29.common import (BG, DATA, HEAD, NO, PART, YES, flow_box, grid_table, load, mono)


class Prf(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ggm()
        self.feistel()

    def way_in(self):
        with self.voiceover(
            "You need a different password for every website, and you can only remember one. <bookmark mark='a'/> "
            "Suppose you had a little machine. Give it your one secret and the name of a site, and it prints a "
            "wild string of letters. Same site, same string, every time. <bookmark mark='b'/> And somebody who "
            "has seen a hundred of them still can't guess the next. <bookmark mark='c'/> You'd never have to "
            "store a thing. Can a machine like that be built?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("key > browser*3"), r"one secret, many sites"),
                B.Panel(B.row(B.pic("key",1.5),picture("gear").scale_to_fit_height(2.0),B.arrow(),pix.cells(('x', '7', 'Q', 'm', '2'),color="#4ADE80",lit=(),hue="#FF7A7A",side=1.0,size=56),buff=0.45), r"same site, same string"),
                B.Panel(picture("magnifier > !key"), r"a hundred give nothing away"),
                B.Panel(picture("gear > ?"), r"can it be built?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Pseudorandom functions and permutations", r"Can a key choose a random-looking "
                            r"function?", lit=(1973, 1986, 1988), extra=((1973, r"Feistel's networks"), (1986, r"Goldreich--Goldwasser--Micali"),
                                   (1988, r"Luby--Rackoff")), part=PART, said="Chapter seven. Pseudorandom functions and permutations.")

    def ggm(self):
        g = load("ggm")
        head = label(r"A random-looking function from a tree", font_size=34).to_edge(UP, buff=0.3)
        nodes = g["nodes"]
        pos = {}
        for p in nodes:
            d = len(p)
            idx = int(p, 2) if p else 0
            n = 2 ** d
            pos[p] = np.array([-5.6 + 11.2 * (idx + 0.5) / n, 1.9 - 1.15 * d, 0])
        path = [g["input"][:i] for i in range(len(g["input"]) + 1)]
        mobs = {}
        for p, h in nodes.items():
            on = p in path
            box = RoundedRectangle(width=1.25, height=0.48, corner_radius=0.08, stroke_color=YES if on else GREY_B,
                                   stroke_width=2.5 if on else 1.2, fill_color=BG, fill_opacity=1).move_to(pos[p])
            mobs[p] = VGroup(box, mono(h[:8], 15, WHITE if on else GREY_A).move_to(box))
        edges = VGroup()
        for p in nodes:
            if p:
                on = p in path
                e = Line(pos[p[:-1]] + DOWN * 0.25, pos[p] + UP * 0.25, color=YES if on else GREY_D,
                         stroke_width=3 if on else 1.4)
                edges.add(VGroup(e, mono(p[-1], 15, YES if on else GREY_C).move_to(e.get_center() + LEFT * 0.18)))
        seed = label(r"key $k$", font_size=17, color=HEAD).next_to(mobs[""], LEFT, buff=0.2)
        lines = VGroup(
            label(r"a \textbf{PRF} $F_k$: \ even with queries $x$ of its choice, \ no efficient attacker tells $F_k$ "
                  r"from a truly random function", font_size=21, color=WHITE),
            label(r"Goldreich, \ Goldwasser, \ Micali \ (1986): \ $G(s) = G_0(s) \,\|\, G_1(s)$; \ walk the bits of "
                  r"$x$ down the tree", font_size=21, color=DATA),
            label(rf"here $G$ is SHA-256 cut to two 8-byte halves; \ $F_k(\texttt{{{g['input']}}}) = "
                  rf"\texttt{{{g['output'][:8]}}}\ldots$", font_size=21, color=YES),
            label(r"proof: \ a \textbf{hybrid argument}: \ replace one level at a time by true randomness; \ each "
                  r"swap is invisible if $G$ is a PRG", font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.17).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "Now the password machine. Ask it anything, and it gives a wild answer, always the same one for the "
            "same question. <bookmark mark='a'/> The rule is that nobody fast can tell it from a machine that "
            "answers with fresh coin tosses and remembers them, even if they choose the questions. <bookmark "
            "mark='b'/> In 1986 Oded Goldreich, Shafi Goldwasser and Silvio Micali built one from any "
            "bit-stretcher. Take one that turns a key into two keys, a left one and a right one. Start at the top "
            "of a tree. For each bit of the question, zero means go left, and one means go right. <bookmark "
            "mark='c'/> With SHA-256 doing the stretching, the question one, zero, one brings you here, and this "
            "leaf is the answer. <bookmark mark='d'/> Why is it safe? Swap the top level for real randomness, "
            "then the next, and so on. Nobody can notice any one of those steps. And at the end, everything is "
            "random."
        ) as vo:
            self.play(FadeIn(head), FadeIn(mobs[""]), FadeIn(seed))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(e, mobs[p])) for e, p in zip(edges, [p for p in nodes if p])],
                                  lag_ratio=0.15), FadeIn(lines[1]), run_time=3.0)
            vo.wait_until("c")
            self.play(FadeIn(lines[2]), Indicate(mobs[g["input"]], color=YES))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def feistel(self):
        self.ask(r"A Feistel round uses a function $F$ that is \emph{not} invertible. \\ Is the round invertible?",
                 [r"no", r"yes"], 1,
                 say="Each Feistel round uses a function that can't be inverted. Can the round still be undone?",
                 reveal="Yes: XOR the same F of the same half again. Any function gives a permutation.")
        f = load("feistel")
        head = label(r"Feistel networks: \ permutations from functions", font_size=34).to_edge(UP, buff=0.3)
        Lb = flow_box(r"$L$", DATA, w=1.3, h=0.6, font=24)
        Rb = flow_box(r"$R$", HEAD, w=1.3, h=0.6, font=24)
        top = VGroup(Lb, Rb).arrange(RIGHT, buff=1.6).next_to(head, DOWN, buff=0.5).to_edge(LEFT, buff=1.0)
        Lo = flow_box(r"$R$", HEAD, w=1.3, h=0.6, font=24)
        Ro = flow_box(r"$L \oplus f(R)$", DATA, w=1.6, h=0.6, font=22)
        bot = VGroup(Lo, Ro).arrange(RIGHT, buff=1.3).next_to(top, DOWN, buff=2.0).align_to(top, LEFT)
        fbox = flow_box(r"$f$", YES, w=0.8, h=0.6, font=24).move_to([Rb.get_x(), top.get_y() - 1.0, 0])
        xo = MathTex(r"\oplus", font_size=40, color=WHITE).move_to([Lb.get_x(), fbox.get_y(), 0])
        wires = VGroup(
            Arrow(Rb.get_bottom(), fbox.get_top(), buff=0.05, stroke_width=2.5, color=GREY_B),
            Arrow(fbox.get_left(), xo.get_right(), buff=0.08, stroke_width=2.5, color=GREY_B),
            Arrow(Lb.get_bottom(), xo.get_top(), buff=0.08, stroke_width=2.5, color=GREY_B),
            Arrow(xo.get_bottom(), Ro.get_top(), buff=0.08, stroke_width=2.5, color=GREY_B),
            Arrow(fbox.get_bottom() + RIGHT * 0.25, Lo.get_top(), buff=0.08, stroke_width=2.5, color=GREY_B),
        )
        tab = grid_table([r"rounds", r"our test fires", r"random permutation"],
                         [[str(r["rounds"]), f"{100 * r['feistel']:.0f}%", f"{100 * r['random']:.0f}%"]
                          for r in f["rows"]], widths=[1.2, 2.6, 2.4], row_h=0.48, font_size=20, mono_cols=(1, 2))
        tab.next_to(top, RIGHT, buff=1.2).align_to(top, UP)
        tnote = label(rf"{f['trials']:,} trials each, \ 16-bit halves, \\ random round functions".replace(",", "{,}"),
                      font_size=17, color=GREY_A).next_to(tab, DOWN, buff=0.2)
        lines = VGroup(
            label(r"one round: \ $(L, R) \mapsto (R, \ L \oplus f(R))$: \ invertible for \textbf{any} $f$: \ run it "
                  r"backwards", font_size=21, color=WHITE),
            label(r"two rounds fail: \ inputs $(L_1, R)$ and $(L_2, R)$ give left outputs that XOR to $L_1 \oplus "
                  r"L_2$, \ always", font_size=21, color=NO),
            label(r"Luby and Rackoff \ (1988): \ \textbf{three} rounds of a PRF give a pseudorandom permutation; "
                  r"\ four resist decryption queries too", font_size=21, color=YES),
            label(r"DES: \ 16 Feistel rounds \ (IBM, 1977)", font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.17).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "A cipher has to be undone, and wild answers can't be. Horst Feistel, at IBM, found a way through. "
            "<bookmark mark='a'/> Cut the block in two halves. Put the right half through any function you like, "
            "mix the result into the left half, and swap them. You can always undo that, because you still have "
            "the right half, so you can work out the same mess again and take it off. <bookmark mark='b'/> How "
            "often do you have to do it? Twice isn't enough. Take two inputs with the same right half, and the "
            "difference between their left halves comes straight through. Our test spots it every time. <bookmark "
            "mark='c'/> In 1988 Michael Luby and Charles Rackoff proved that three rounds are enough, and four if "
            "the attacker can also ask for decryptions. With three, our test never fires. <bookmark mark='d'/> "
            "DES, the American standard of 1977, is sixteen of these rounds."
        ) as vo:
            self.play(FadeIn(head), FadeIn(top))
            vo.wait_until("a")
            self.play(FadeIn(fbox), FadeIn(xo), LaggedStart(*[GrowArrow(w) for w in wires], lag_ratio=0.2),
                      FadeIn(bot), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(tab.cells[0][0]), FadeIn(tab.cells[0][1]), FadeIn(tab.cells[0][2]), FadeIn(tab.rule),
                      FadeIn(VGroup(*tab.cells[1], *tab.cells[2])), FadeIn(tnote), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[3])), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()
