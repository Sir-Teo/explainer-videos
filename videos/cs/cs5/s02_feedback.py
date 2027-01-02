from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs5.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, NO, ONE, PART, WIRE, YES, ZERO, gate, load,
                                  nand_latch, wave)


def val_col(v):
    return ONE if v else ZERO


class Feedback(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.latch_live()
        self.waves()
        self.ring()

    def way_in(self):
        with self.voiceover(
            "Stand two playing cards on a table, and lean one against the other. <bookmark mark='a'/> Neither "
            "card can stand up alone. Each one stays up only because the other does. <bookmark mark='b'/> Take "
            "your hands away, and they're still standing. They're holding a position that nobody is holding for "
            "them. <bookmark mark='c'/> Could two gates prop each other up like that, and hold on to a one or a "
            "zero?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(Rectangle(width=1.5, height=2.4, stroke_color='#FFFFFF', fill_color='#FF7A7A', fill_opacity=1), Rectangle(width=1.5, height=2.4, stroke_color='#FFFFFF', fill_color='#5AC8FA', fill_opacity=1), buff=0.8), r"two playing cards"),
                B.Panel(VGroup(Line([-1.0, -1.3, 0], [-0.04, 1.3, 0], stroke_width=16, color='#FF7A7A'), Line([1.0, -1.3, 0], [0.04, 1.3, 0], stroke_width=16, color='#5AC8FA'), Line([-3, -1.4, 0], [3, -1.4, 0], stroke_width=5, color='#8E9AAD')), r"each holds the other up"),
                B.Panel(B.row(B.pic('hand', 1.9), VGroup(Line([-1.0, -1.3, 0], [-0.04, 1.3, 0], stroke_width=16, color='#FF7A7A'), Line([1.0, -1.3, 0], [0.04, 1.3, 0], stroke_width=16, color='#5AC8FA')), pix.tick(1.2), buff=1.2), r"hands off, and still standing"),
                B.Panel(B.row(pix.box(r'gate', '#5AC8FA', 70, w=2.2, h=1.5), B.say_(r'$\rightleftarrows$', '#FFD166', 130), pix.box(r'gate', '#4CD98A', 70, w=2.2, h=1.5), buff=0.5), r"could two gates do it?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Feedback", r"How can gates hold a bit?", part=PART, said="Chapter one. Feedback.")

    # ------------------------------------------------------------------
    def latch_live(self):
        head = label(r"The SR latch", font_size=40).to_edge(UP, buff=0.35)
        lat = nand_latch(scale=1.1).move_to(LEFT * 3.0 + DOWN * 0.1)
        rows = VGroup()
        hdr = VGroup(*[MathTex(t, font_size=28, color=GREY_B) for t in (r"\bar S", r"\bar R", r"Q", r"\text{meaning}")])
        rows.add(hdr)
        for s, r, q, m, c in ((0, 1, "1", r"\text{set}", YES), (1, 0, "0", r"\text{reset}", YES),
                              (1, 1, r"Q", r"\text{hold: remember}", HEAD),
                              (0, 0, r"?", r"\text{both outputs } 1\text{: forbidden}", NO)):
            rows.add(VGroup(MathTex(str(s), font_size=30, color=DATA), MathTex(str(r), font_size=30, color=DATA),
                            MathTex(q, font_size=30, color=c), MathTex(m, font_size=26, color=c)))
        for i, r in enumerate(rows):
            for j, m in enumerate(r):
                if j < 3:
                    m.move_to([1.2 + 0.85 * j, 1.6 - 0.62 * i, 0])
                else:
                    m.move_to([3.7, 1.6 - 0.62 * i, 0], aligned_edge=LEFT)
        why = label(r"a NAND outputs 1 whenever either input is 0: \\ so $\bar S = 0$ forces $Q = 1$, \ and then "
                    r"$\bar Q = \overline{1 \cdot 1} = 0$ holds it", font_size=24, color=GREY_A).to_edge(DOWN, buff=0.5)

        def paint(s, r, q, qn):
            return [lat.s_in.animate.set_stroke(val_col(s)), lat.r_in.animate.set_stroke(val_col(r)),
                    lat.q_out.animate.set_stroke(val_col(q)), lat.w1.animate.set_stroke(val_col(q)),
                    lat.qn_out.animate.set_stroke(val_col(qn)), lat.w2.animate.set_stroke(val_col(qn))]

        with self.voiceover(
            
            "Here is the latch again. Its inputs are called S bar and R bar, for set and reset. The bar means the "
            "input acts when it's zero. <bookmark mark='a'/> A NAND gate gives one whenever either of its inputs "
            "is zero. So pull S bar down to zero, and Q becomes one. The lower gate now sees two ones, so its "
            "output, Q bar, is zero. And that zero comes round and holds Q at one. <bookmark mark='b'/> Now let "
            "go of S bar. Nothing changes. Q bar is still zero, and it keeps Q at one. The latch remembers being "
            "set. <bookmark mark='c'/> Pull R bar to zero, and the same thing happens the other way round. Q goes "
            "to zero, and stays there when you let go. <bookmark mark='d'/> One thing is forbidden: pulling both "
            "to zero. Then both outputs are one, which doesn't mean anything. And if you let go of both at once, "
            "the latch has no idea which way to fall."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lat), FadeIn(hdr))
            self.play(*paint(1, 1, 0, 1))
            vo.wait_until("a")
            self.play(*paint(0, 1, 1, 0), FadeIn(rows[1]), FadeIn(why))
            vo.wait_until("b")
            self.play(*paint(1, 1, 1, 0), FadeIn(rows[3]))
            vo.wait_until("c")
            self.play(*paint(1, 0, 0, 1), FadeIn(rows[2]))
            self.play(*paint(1, 1, 0, 1))
            vo.wait_until("d")
            self.play(*paint(0, 0, 1, 1), FadeIn(rows[4]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def waves(self):
        d = load("latch")["sr"]
        n = len(d["Q"])
        head = label(r"Tick by tick, \ one gate delay per tick", font_size=36).to_edge(UP, buff=0.35)
        dx = 11.0 / n
        x0 = -5.2
        ws = VGroup(wave(d["S_"], x0=x0, y=1.4, dx=dx, color=DATA, name=r"\bar S"),
                    wave(d["R_"], x0=x0, y=0.5, dx=dx, color=DATA, name=r"\bar R"),
                    wave(d["Q"], x0=x0, y=-0.4, dx=dx, color=YES, name=r"Q"),
                    wave(d["Qn"], x0=x0, y=-1.3, dx=dx, color=YES, name=r"\bar Q"))
        phases = [(3, 7, r"set"), (7, 12, r"hold"), (12, 16, r"reset"), (16, 21, r"hold"), (21, 25, r"both 0"),
                  (25, n, r"released together")]
        marks = VGroup()
        for a, b, t in phases:
            col = NO if "both" in t or "released" in t else GREY_B
            marks.add(VGroup(DashedLine([x0 + dx * a, 2.1, 0], [x0 + dx * a, -1.5, 0], color=GREY_D, stroke_width=1),
                             label(t, font_size=20, color=col).move_to([x0 + dx * (a + b) / 2, 2.25, 0])))
        osc = label(r"in this idealized model the two gates chase each other forever: \\ each flips because the other "
                    r"just flipped", font_size=26, color=NO).to_edge(DOWN, buff=0.9)
        real = note(r"real gates are never perfectly matched: \ the latch falls one way, \ at a random time \ "
                    r"(chapters 2 and 5)", font_size=22).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Simulated in this series' library, with every gate taking one tick to respond, here is the whole story. "
            "<bookmark mark='a'/> Set, and Q rises one tick later, Q bar one tick after that. Hold, and nothing moves. "
            "Reset, and the pair flips back. <bookmark mark='b'/> Then the forbidden input: both outputs go to one. "
            "And when both inputs are released on the same tick, something new happens. Each gate sees the other's "
            "one, and flips to zero; then each sees the other's zero, and flips back to one. In this perfectly "
            "symmetric model they chase each other forever. <bookmark mark='c'/> Real gates are never perfectly "
            "matched, so a real latch eventually falls into one state or the other. Which one, and when, is the "
            "subject of the next chapter and of chapter five."
        ) as vo:
            self.play(FadeIn(head))
            self.play(LaggedStart(*[Create(w) for w in ws], lag_ratio=0.15), FadeIn(marks[:4]), run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(marks[4:]))
            self.play(FadeIn(osc))
            vo.wait_until("c")
            self.play(FadeIn(real))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def ring(self):
        self.ask(r"Three inverters in a loop. \\ What happens?", [r"it settles at 0", r"it settles at 1",
                 r"it oscillates forever"], 2,
                 say="Two gates in a loop remember. What do three inverters in a loop do?",
                 reveal="They oscillate forever: an odd loop has no state it can agree on.")
        d = load("latch")["ring"]
        head = label(r"An odd loop: \ the ring oscillator", font_size=38).to_edge(UP, buff=0.35)
        gs = VGroup(*[gate("NOT", size=0.8) for _ in range(3)]).arrange(RIGHT, buff=1.0).move_to(UP * 1.2)
        ws = VGroup(*[Line(gs[i].out(), gs[i + 1].inp[0](), color=WIRE, stroke_width=3) for i in range(2)])
        back = VMobject(color=WIRE, stroke_width=3).set_points_as_corners([
            gs[2].out(), gs[2].out() + RIGHT * 0.4, gs[2].out() + RIGHT * 0.4 + DOWN * 0.9,
            gs[0].inp[0]() + LEFT * 0.4 + DOWN * 0.9, gs[0].inp[0]() + LEFT * 0.4, gs[0].inp[0]()])
        w = wave(d, x0=-4.5, y=-1.0, dx=0.5, color=HEAD, name=r"x_0")
        txt = VGroup(label(r"three inverters: \ no stable state, \ so it oscillates with period $2 \times 3$ gate delays",
                           font_size=26, color=GREY_A),
                     label(r"used to measure gate delay on every new chip process, \ to make clocks, \\ and, with noise, "
                           r"\ to make random bits", font_size=24, color=HEAD)).arrange(DOWN, buff=0.25).to_edge(DOWN,
                                                                                                         buff=0.45)
        with self.voiceover(
            
            "Two gates in a loop make a memory. Put three inverters in a loop, and you get something else. "
            "<bookmark mark='a'/> Each one wants its output to be the opposite of its input. Go round an odd "
            "number of them, and you arrive back contradicting yourself. So in our model the loop never settles. "
            "A change chases round and round it. Each signal flips every three gate delays, and repeats every "
            "six. A real ring does this too, if its gates amplify enough. <bookmark mark='b'/> It's called a ring "
            "oscillator. Chip makers use it to measure how fast a new factory process is. It makes a cheap clock. "
            "And its tiny, unpredictable jitter is one of the places where processors get truly random numbers."
        ) as vo:
            self.play(FadeIn(head), FadeIn(gs), Create(ws), Create(back))
            vo.wait_until("a")
            self.play(Create(w), run_time=2.5)
            self.play(FadeIn(txt[0]))
            vo.wait_until("b")
            self.play(FadeIn(txt[1]))
        self.wait(0.3)
        self.clear_scene()
