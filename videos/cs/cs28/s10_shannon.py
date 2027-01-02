from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs28.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load)


class Shannon(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.capacity()
        self.random_codes()
        self.proof()

    def way_in(self):
        with self.voiceover(
            "Two people are trying to talk at a party. The louder the music, the more they have to repeat. "
            "<bookmark mark='a'/> To be really sure, you'd think they'd have to talk slower and slower, until "
            "they hardly said anything. <bookmark mark='b'/> Then, in 1948, one man proved that it isn't so. "
            "Every amount of noise has a speed limit. Stay under it, and you can be as sure as you like. "
            "<bookmark mark='c'/> How can that be true?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("person + speaker + person"), r"talking at a loud party"),
                B.Panel(picture("speech > hourglass"), r"slower and slower?"),
                B.Panel(picture("gauge_face"), r"there is a speed limit"),
                B.Panel(picture("person > speech > seal"), r"sure, and still fast?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Shannon's theorem", r"What is the price of noise?", lit=(1948, 1948), extra=((1948, r"``A Mathematical Theory of Communication''"),), part=PART, said="Chapter nine. Shannon's theorem.")

    def capacity(self):
        self.wrong_idea(r"more reliability always costs rate, \\ down to zero",
                        r"below capacity, the error goes to zero \\ at a fixed rate",
                        narration="Engineers in the 1940s believed that every extra bit of reliability costs rate, without limit.",
                        right_narration="Shannon proved otherwise. Below a channel's capacity, the error can be made as small "
                                        "as you like at a fixed rate.")
        self.clear_scene()
        self.ask(r"Each bit flips with probability $11\%$. \\ Best rate with error going to zero:",
                 [r"zero", r"about $1/2$", r"$0.89$"], 1,
                 say="Each bit flips with probability eleven percent. What is the best rate at which the error can be driven to zero?",
                 reveal="About one half: one minus the entropy of the noise.")
        s = load("shannon")
        head = label(r"Capacity: \ $C = 1 - H(p)$", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 0.5, 0.1], y_range=[0, 1.02, 0.25], x_length=6.0, y_length=4.2,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.55).to_edge(
            LEFT, buff=1.0)
        xt = VGroup(*[label(f"{x:g}", font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (0.1, 0.2, 0.3, 0.4, 0.5)])
        yt = VGroup(*[label(f"{y:g}", font_size=15, color=GREY_A).next_to(ax.c2p(0, y), LEFT, buff=0.08)
                      for y in (0.25, 0.5, 0.75, 1.0)])
        xl = label(r"flip probability $p$", font_size=17, color=GREY_A).next_to(ax, DOWN, buff=0.35)
        yl = label(r"bits of information per bit sent", font_size=17, color=GREY_A).rotate(PI / 2).next_to(
            ax, LEFT, buff=0.45)
        curve = VMobject(color=YES, stroke_width=3).set_points_smoothly([ax.c2p(p, c) for p, c in s["cap_curve"]])
        half = DashedLine(ax.c2p(0, 0.5), ax.c2p(0.5, 0.5), color=GREY_B, stroke_width=1.5)
        mark = Dot(ax.c2p(0.11, 0.5), radius=0.08, color=HEAD)
        ml = label(r"rate $\tfrac12$ works up to $p \approx 0.11$", font_size=17, color=HEAD).next_to(mark, UR,
                                                                                                  buff=0.08)
        lines = VGroup(
            flush(r"\textbf{Shannon} \ (1948): \ for every rate $R < C$ there are codes \\ whose error probability "
                  r"goes to \textbf{zero} as the length grows", font_size=21, color=YES),
            label(r"and for $R > C$, \ the error stays bounded away from zero", font_size=21, color=NO),
            flush(r"noise costs a \textbf{fixed fraction} of the rate, \ not all of it: \\ at $p = 0.1$, \ 53\% "
                  r"of the channel still carries data, \ reliably", font_size=21, color=WHITE),
            flush(r"$H(p)$ is the entropy of the noise \ (Part 21, \ and \textit{AI, Built} 1): \\ the channel "
                  r"spends that much on uncertainty", font_size=21, color=DATA),
            flush(r"repetition at $p = 0.1$ fell to rate 4\% for one error in six million; \\ Shannon promises 53\% "
                  r"with error as small as you like", font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.7).align_to(ax, UP)
        fit_right(lines)
        with self.voiceover(
            
            "Claude Shannon settled it in 1948, before Hamming had even published. <bookmark mark='a'/> Every "
            "noisy channel has a number, its capacity. As long as you send more slowly than that, there are codes "
            "with as few errors as you like. They just have to be long. <bookmark mark='b'/> Send faster than "
            "that, and no code can save you. <bookmark mark='c'/> So noise takes a fixed share, and no more. If "
            "one bit in ten flips, you can still use fifty-three per cent of the channel, almost without error. "
            "<bookmark mark='d'/> What you lose is exactly the uncertainty in the noise, its entropy. <bookmark "
            "mark='e'/> Repeating got us down to four per cent, and it still wasn't certain."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl))
            self.play(Create(curve))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]), Create(half), FadeIn(mark), FadeIn(ml))
            for mk, ln in zip("bcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def random_codes(self):
        s = load("shannon")
        head = label(r"Random codes, \ decoded optimally", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[6, 30, 4], y_range=[0, 0.6, 0.1], x_length=6.0, y_length=4.2,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.55).to_edge(
            LEFT, buff=1.0)
        xt = VGroup(*[label(str(x), font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (8, 12, 16, 20, 24, 28)])
        yt = VGroup(*[label(f"{y:g}", font_size=15, color=GREY_A).next_to(ax.c2p(6, y), LEFT, buff=0.08)
                      for y in (0.1, 0.2, 0.3, 0.4, 0.5)])
        xl = label(r"block length $n$ \ (rate $\tfrac12$)", font_size=17, color=GREY_A).next_to(ax, DOWN, buff=0.35)
        yl = label(r"block error", font_size=17, color=GREY_A).rotate(PI / 2).next_to(ax, LEFT, buff=0.45)
        cols = {"0.05": YES, "0.11": HEAD, "0.15": NO}
        curves = VGroup()
        keys = VGroup()
        for p in ("0.05", "0.11", "0.15"):
            pts = [ax.c2p(r["n"], r[p]) for r in s["rows"]]
            curves.add(VGroup(VMobject(color=cols[p], stroke_width=3).set_points_as_corners(pts),
                              *[Dot(q, radius=0.06, color=cols[p]) for q in pts]))
            keys.add(label(rf"$p = {p}$: \ $C = {s['capacity'][p]:.2f}$", font_size=18, color=cols[p]))
        keys.arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(ax.c2p(12, 0.53))
        r0, r1 = s["rows"][0], s["rows"][-1]
        lines = VGroup(
            flush(r"random $[n, n/2]$ linear codes; \ maximum-likelihood \\ decoding by a table of coset leaders",
                  font_size=21, color=WHITE),
            flush(rf"below capacity: \ the error \textbf{{falls}} with length \\ ({r0['0.05'] * 100:.0f}\% at $n$ = 8, "
                  rf"\ {r1['0.05'] * 100:.0f}\% at $n$ = 28)", font_size=21, color=YES),
            flush(rf"above capacity: \ it \textbf{{rises}} \\ ({r0['0.15'] * 100:.0f}\% to {r1['0.15'] * 100:.0f}\%)",
                  font_size=21, color=NO),
            label(r"at capacity: \ roughly flat", font_size=21, color=HEAD),
            flush(r"the catch: \ decoding a random code takes \\ a table of size $2^{n-k}$: \ hopeless for $n$ = 1000",
                  font_size=21, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.7).align_to(ax, UP)
        fit_right(lines)
        with self.voiceover(
            
            "You can watch the theorem begin to work. <bookmark mark='a'/> We made codes completely at random, "
            "and decoded them as well as anyone could. <bookmark mark='b'/> With five per cent flips there's room "
            "to spare. Make the codes longer, and failures fall, from eleven per cent of blocks to five. "
            "<bookmark mark='c'/> With fifteen per cent flips there's too much noise, and longer codes only make "
            "it worse. <bookmark mark='d'/> Right at the limit, hardly anything changes. <bookmark mark='e'/> But "
            "there's a catch, and it took fifty years. To decode a random code you need an enormous table. "
            "Shannon proved that good codes exist. He didn't say how to use one."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(Create(curves[0]), FadeIn(keys[0]), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(Create(curves[2]), FadeIn(keys[2]), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(Create(curves[1]), FadeIn(keys[1]), FadeIn(lines[3]))
            vo.wait_until("e")
            self.play(FadeIn(lines[4]))
        self.wait(0.3)
        self.clear_scene()

    def proof(self):
        head = label(r"Why random codes work", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"send $n$ bits: \ about $pn$ of them flip, \ and the received word lies near a sphere of radius "
                  r"$pn$", font_size=22, color=WHITE),
            label(r"that sphere holds about $2^{nH(p)}$ words: \ the \textbf{typical} errors \ (\textit{AI, Built} 1)",
                  font_size=22, color=DATA),
            label(r"pick $2^{nR}$ codewords at random; \ decode to the one whose sphere contains what arrived",
                  font_size=22, color=HEAD),
            label(r"another codeword lands in that sphere with probability about $2^{nR} \cdot 2^{nH(p)} / 2^n = "
                  r"2^{-n(C - R)}$", font_size=22, color=YES),
            label(r"so for $R < C$ the error vanishes \textbf{on average over codes}: \ some code must be that good",
                  font_size=22, color=YES),
            label(r"converse \ (Fano's inequality): \ $nR$ bits cannot squeeze through $nC$ bits of real "
                  r"information", font_size=22, color=NO),
            label(r"a proof by \textbf{counting} that constructs nothing: \ the codes of the next three chapters "
                  r"took 45 years", font_size=22, color=LAM),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            
            "Shannon's proof is about room again. <bookmark mark='a'/> Send n bits. About p n of them flip, so "
            "what arrives is roughly that far from what you sent. <bookmark mark='b'/> So around each codeword "
            "there's a cloud of likely arrivals. Its size depends on the entropy. <bookmark mark='c'/> Now choose "
            "the codewords at random, and when something arrives, see whose cloud it's in. <bookmark mark='d'/> "
            "The danger is that it's in two clouds at once. If there are few enough codewords, that chance "
            "shrinks as n grows. <bookmark mark='e'/> Few enough means: below capacity. On average, random codes "
            "work, so at least one of them does. <bookmark mark='f'/> And above capacity, they simply don't fit. "
            "<bookmark mark='g'/> It's a strange proof. It tells you that good codes are everywhere, and never "
            "shows you one."
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdefg", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"How many errors does Reed--Solomon fix?", r"Half its check symbols; erasures, all of them"),
             (r"What is capacity on the binary symmetric channel?", r"$1 - H(p)$")],
            narration="Checkpoint. How many errors can a Reed-Solomon code fix? And what is the capacity of the binary symmetric channel?",
            answers_narration="Half as many as its check symbols, or as many erasures. And one minus the entropy of p.")
