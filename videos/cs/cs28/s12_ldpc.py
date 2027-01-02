from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs28.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load)

TANNER = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (1, 4), (1, 5), (2, 4), (2, 5), (2, 6), (2, 7),
          (3, 6), (3, 7), (3, 0), (3, 1)]


class Ldpc(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tanner()
        self.rounds()
        self.waterfall()
        self.history()

    def way_in(self):
        with self.voiceover(
            "Somebody has spilled tea on your crossword. You can't quite read a letter in the word across. "
            "<bookmark mark='a'/> But the word going down tells you it's an R. Now the word across makes sense, "
            "and that settles two more letters. <bookmark mark='b'/> Every word helps its neighbours, round after "
            "round, until the whole grid is clear. <bookmark mark='c'/> Could a damaged message clean itself up "
            "like that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("teacup",2.2),pix.cells(("T","?","E","E"),color="#5AC8FA",lit=(1,),hue="#FF7A7A",side=1.1,size=60),buff=0.9), r"one letter you cannot read"),
                B.Panel(B.row(pix.cells(("R","I","V","E","R"),color="#4ADE80",lit=(0,),side=1.1,size=60),buff=0.5), r"another word tells you"),
                B.Panel(picture("repeat"), r"each word helps the next"),
                B.Panel(picture("envelope > mop_bucket > envelope"), r"can a message clean itself?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"LDPC codes and belief propagation", r"How did codes finally reach Shannon's limit?", lit=(1962, 2001), extra=((1962, r"Gallager"), (1993, r"turbo codes"),
                                                     (1996, r"MacKay--Neal")), part=PART, said="Chapter eleven. LDPC codes and belief propagation.")

    def tanner(self):
        head = label(r"A sparse code on a graph", font_size=34).to_edge(UP, buff=0.3)
        var = VGroup(*[Circle(radius=0.22, color=DATA, stroke_width=3).set_fill(BG, 1).move_to([-5.8 + 0.8 * i, -1.6, 0])
                       for i in range(8)])
        chk = VGroup(*[Square(side_length=0.42, color=HEAD, stroke_width=3).set_fill(BG, 1).move_to(
            [-5.0 + 1.6 * j, 1.0, 0]) for j in range(4)])
        edges = VGroup(*[Line(chk[c].get_bottom(), var[v].get_top(), color=GREY_C, stroke_width=1.8) for c, v in TANNER])
        vl = label(r"bits \ (a small example: \ each bit in 2 checks)", font_size=18, color=DATA).next_to(var, DOWN, buff=0.2)
        cl = label(r"parity checks", font_size=18, color=HEAD).next_to(chk, UP, buff=0.2)
        up = [Dot(e.get_end(), radius=0.06, color=YES) for e in edges]
        down = [Dot(e.get_start(), radius=0.06, color=LAM) for e in edges]
        lines = VGroup(
            flush(r"\textbf{Gallager} \ (1962): \ a parity-check matrix that is almost all zeros: \\ each bit in 3 "
                  r"checks, \ each check on 6 bits", font_size=21, color=WHITE),
            label(r"the \textbf{Tanner graph} \ (1981): \ bits on one side, \ checks on the other", font_size=21,
                  color=GREY_A),
            flush(r"\textbf{belief propagation}: \ each bit tells its checks how sure it is; \\ each check replies "
                  r"what it believes the bit must be, \ from the others", font_size=21, color=YES),
            flush(r"repeat: \ local messages, \ like the inference of \textit{AI, Built} 7, \\ until every check is "
                  r"satisfied", font_size=21, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(VGroup(var, chk), RIGHT, buff=0.6).align_to(chk, UP)
        fit_right(lines)
        with self.voiceover(
            
            "Robert Gallager thought of the crossword in 1960, in his thesis. <bookmark mark='a'/> On one side "
            "are the bits, and on the other the rules. Each rule is about only six bits, and each bit is in only "
            "three rules. <bookmark mark='b'/> The bits start with what they heard, and say how sure they are. "
            "<bookmark mark='c'/> Each rule looks at its other bits, and answers: then you should be a one. "
            "<bookmark mark='d'/> They go back and forth until every rule is happy. It's called belief "
            "propagation. Because each rule is so small, a round is quick, even for a very long message."
        ) as vo:
            self.play(FadeIn(head), FadeIn(var), FadeIn(chk), FadeIn(vl), FadeIn(cl), FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(Create(edges), FadeIn(lines[1]))
            vo.wait_until("b")
            self.play(*[MoveAlongPath(d, Line(e.get_end(), e.get_start())) for d, e in zip(up, edges)],
                      FadeIn(lines[2]), run_time=1.6)
            self.remove(*up)
            vo.wait_until("c")
            self.play(*[MoveAlongPath(d, Line(e.get_start(), e.get_end())) for d, e in zip(down, edges)],
                      run_time=1.6)
            self.remove(*down)
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
            for _ in range(2):
                ups = [Dot(e.get_end(), radius=0.05, color=YES) for e in edges]
                self.play(*[MoveAlongPath(d, Line(e.get_end(), e.get_start())) for d, e in zip(ups, edges)],
                          run_time=0.8)
                self.remove(*ups)
                downs = [Dot(e.get_start(), radius=0.05, color=LAM) for e in edges]
                self.play(*[MoveAlongPath(d, Line(e.get_start(), e.get_end())) for d, e in zip(downs, edges)],
                          run_time=0.8)
                self.remove(*downs)
        self.wait(0.3)
        self.clear_scene()

    def rounds(self):
        self.ask(r"The decoder gets stuck at $9\%$ noise. \\ Does it know it failed?", [r"no", r"yes"], 1,
                 say="At nine percent noise the decoder gets stuck. Does it know it failed?",
                 reveal="Yes: some parity checks still fail. It can ask again instead of returning garbage.")
        t = load("bptrace")
        head = label(r"Belief propagation, \ round by round", font_size=34).to_edge(UP, buff=0.3)
        top = max(max(t["good"]), max(t["bad"]))
        ax = Axes(x_range=[0, 31, 5], y_range=[0, top * 1.08, 100], x_length=6.2, y_length=4.2,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.55).to_edge(
            LEFT, buff=1.0)
        xt = VGroup(*[label(str(x), font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (0, 5, 10, 15, 20, 25, 30)])
        yt = VGroup(*[label(str(y), font_size=15, color=GREY_A).next_to(ax.c2p(0, y), LEFT, buff=0.08)
                      for y in (100, 200, 300, 400)])
        xl = label(r"round", font_size=17, color=GREY_A).next_to(ax, DOWN, buff=0.35)
        yl = label(r"wrong bits in the block", font_size=17, color=GREY_A).rotate(PI / 2).next_to(ax, LEFT, buff=0.45)
        g = VMobject(color=YES, stroke_width=3).set_points_as_corners([ax.c2p(i, v) for i, v in enumerate(t["good"])])
        b = VMobject(color=NO, stroke_width=3).set_points_as_corners([ax.c2p(i, v) for i, v in enumerate(t["bad"])])
        gl = label(rf"$p$ = {t['p_good']}", font_size=18, color=YES).next_to(ax.c2p(4, t["good"][4]), DL, buff=0.1)
        bl = label(rf"$p$ = {t['p_bad']}", font_size=18, color=NO).next_to(ax.c2p(20, t["bad"][20]), UP, buff=0.12)
        notes = VGroup(
            label(rf"one block of {t['n']:,} bits".replace(",", "{,}"), font_size=20, color=WHITE),
            flush(rf"$p$ = {t['p_good']}: \ {t['good'][0]} bits arrive flipped; \\ round by round the errors melt "
                  rf"away: \ zero after {len(t['good']) - 1} rounds", font_size=20, color=YES),
            flush(rf"$p$ = {t['p_bad']}: \ {t['bad'][0]} flipped; \\ the decoder gets stuck near {t['bad'][-1]} "
                  r"\\ and stops after 30 rounds", font_size=20, color=NO),
            flush(r"the decoder knows when it has failed: \\ some parity checks stay unsatisfied", font_size=20,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            "Here is the decoder at work on one block of our code. <bookmark mark='a'/> At seven percent noise, "
            "three hundred and forty-two bits arrive flipped. Round by round, the beliefs sharpen and the errors "
            "melt away: none are left after fourteen rounds. <bookmark mark='b'/> At nine percent, four hundred and "
            "thirty-two bits are flipped, and the decoder gets stuck at around three hundred, no matter how long it "
            "runs. <bookmark mark='c'/> But it knows: some parity checks are still unsatisfied, so a failed block is "
            "reported, not silently passed on."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(Create(g), FadeIn(gl), FadeIn(notes[1]), run_time=2.0)
            vo.wait_until("b")
            self.play(Create(b), FadeIn(bl), FadeIn(notes[2]), run_time=2.0)
            vo.wait_until("c")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def waterfall(self):
        d = load("ldpc")
        head = label(r"The waterfall", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0.035, 0.115, 0.01], y_range=[0, 1.02, 0.25], x_length=6.2, y_length=4.2,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.55).to_edge(
            LEFT, buff=1.0)
        xt = VGroup(*[label(f"{x:g}", font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (0.04, 0.06, 0.08, 0.1)])
        yt = VGroup(*[label(f"{int(y * 100)}\\%", font_size=15, color=GREY_A).next_to(ax.c2p(0.035, y), LEFT,
                                                                                    buff=0.08)
                      for y in (0.25, 0.5, 0.75, 1.0)])
        xl = label(r"channel flip probability $p$", font_size=17, color=GREY_A).next_to(ax, DOWN, buff=0.35)
        yl = label(r"blocks not decoded", font_size=17, color=GREY_A).rotate(PI / 2).next_to(ax, LEFT, buff=0.45)
        pts = [ax.c2p(r["p"], r["fer"]) for r in d["rows"]]
        curve = VMobject(color=YES, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(q, radius=0.06, color=YES) for q in pts])
        bp = DashedLine(ax.c2p(0.084, 0), ax.c2p(0.084, 1.02), color=HEAD, stroke_width=2)
        sh = DashedLine(ax.c2p(0.11, 0), ax.c2p(0.11, 1.02), color=NO, stroke_width=2)
        bpl = label(r"BP reference \\ $\approx 0.084$", font_size=15, color=HEAD).next_to(bp, UP, buff=0.05).shift(LEFT * 0.35)
        shl = label(r"Shannon \\ 0.11", font_size=15, color=NO).next_to(sh, UP, buff=0.05)
        last_ok = max(r["p"] for r in d["rows"] if r["fer"] == 0)
        notes = VGroup(
            flush(rf"a (3,6) code of length {d['n']:,}: \ design rate $\tfrac12$, \\ 100 blocks per point, \ 50 rounds of "
                  r"BP".replace(",", "{,}"), font_size=20, color=WHITE),
            flush(rf"0 failures in 100 trials up to $p$ = {last_ok:g}; \\ parity checks decide when BP stops", font_size=20, color=YES),
            flush(r"density evolution predicts the cliff \\ for long codes: \ 0.084 \ (Richardson and Urbanke)",
                  font_size=20, color=HEAD),
            flush(rf"BEC density evolution, \ numerical threshold: \\ {d['bec_threshold']:.4f}, \ against "
                  r"capacity's 0.5", font_size=20, color=DATA),
            flush(r"irregular degrees close the gap: \\ within 0.0045 dB of capacity \ (Chung et al., 2001)",
                  font_size=20, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "We built one with four thousand eight hundred bits, half of them checks, and sent a hundred noisy "
            "blocks at each level. <bookmark mark='a'/> With a little noise, all hundred came back. A bit more, "
            "and suddenly almost none do. It's like walking off a waterfall. <bookmark mark='b'/> Richardson and "
            "Urbanke worked out where the edge is for very long codes of this kind: about eight point four per "
            "cent. The true limit is eleven. <bookmark mark='c'/> For lost bits the same sum fits on one line, "
            "and it gives about forty-three per cent, where fifty is the best possible. <bookmark mark='d'/> To "
            "get closer, let some bits sit in more rules than others. In 2001 a team designed a code that came "
            "within a hair of Shannon's limit."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(Create(curve), FadeIn(dots), FadeIn(notes[1]), run_time=2.0)
            vo.wait_until("b")
            self.play(Create(bp), FadeIn(bpl), Create(sh), FadeIn(shl), FadeIn(notes[2]))
            for mk, n_ in zip("cd", notes[3:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def history(self):
        def tanner(hot=()):
            # bits above, parity checks below
            at = {**{k: (1.1 * i - 2.75, 1.0) for i, k in enumerate("abcdef")}, **{k: (1.8 * i - 1.8, -1.1) for i, k in enumerate("xyz")}}
            e = ["ax", "bx", "dx", "by", "cy", "ey", "cz", "dz", "fz"]
            return pix.graph(at, e, names={k: "$+$" if k in "xyz" else "" for k in at}, lit=tuple("xyz"), hot=hot, hue=HEAD, r=0.32)
        with self.voiceover(
            
            "Its history is strange. <bookmark mark='a'/> In the 1960s no computer could run it, and it was "
            "forgotten for thirty years. <bookmark mark='b'/> Then in 1993 three people in France, Berrou, "
            "Glavieux and Thitimajshima, presented turbo codes. Two simple decoders pass their beliefs to each "
            "other, over and over. <bookmark mark='c'/> They said they'd got almost to Shannon's limit, and many "
            "people assumed they'd made a mistake. They hadn't. And it turned out to be Gallager's idea in "
            "another form. <bookmark mark='d'/> In 1996 David MacKay and Radford Neal found the old codes again, "
            "and they were just as good. <bookmark mark='e'/> Today they're in Wi-Fi, in satellite television, in "
            "5G and in the drive inside your laptop. <bookmark mark='f'/> Turbo codes carried 3G and 4G, and they "
            "still talk to spacecraft."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(tanner(), B.pic("hourglass", 2.2), buff=1.0), r"a strange history", HEAD),
                B.Panel(B.row(B.named(label(r"Gallager", font_size=84, color=DATA), r"1962", GREY_A, 56), B.arrow(), D.folder(2.4), pix.math(r"\text{30 years}", GREY_A, 90), buff=0.7), r"too slow for the machines, so forgotten", GREY_A),
                B.Panel(B.row(pix.over(pix.box(r"code 1", HEAD, 56, w=3.0), pix.box(r"code 2, shuffled", HEAD, 56), buff=0.3), B.pic("repeat", 2.2), buff=1.0), r"1993, turbo codes: two codes trade beliefs", HEAD),
                B.Panel(B.row(B.people(6, GREY_B, h=1.1, cols=3), pix.math(r"\text{a mistake?}", GREY_A, 80), pix.cross(1.0), buff=0.7), r"so near Shannon's limit that few believed it", WHITE),
                B.Panel(B.row(tanner(), B.named(label(r"MacKay, Neal", font_size=76, color=DATA), r"1996", GREY_A, 56), buff=0.9), r"found again, and just as good", DATA),
                B.Panel(B.row(*[B.named(m, t, YES, 48) for m, t in ((B.pic("wave", 1.6), r"Wi-Fi"), (D.cell_tower(2.0), r"5G"), (D.satellite_dish(1.8), r"satellite TV"), (D.chip(1.6, YES), r"SSDs"))], buff=1.0), r"now they are everywhere", YES),
                B.Panel(B.row(D.cell_tower(2.4), D.rocket(2.8), buff=1.4), r"turbo codes: 3G, 4G and deep space", LAM),
            ])
        self.clear_scene()
