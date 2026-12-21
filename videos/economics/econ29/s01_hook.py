from __future__ import annotations

from explainer import storyboard as B

from explainer.industry import draw as D
from videos.economics.econ29.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.paper()
        self.twins()
        self.question()
        self.title()

    def paper(self):
        """The recipe drawn: a smooth growth path, knocked by random shocks, wobbles like a business cycle."""
        tag = published_tag(r"Kydland and Prescott, \emph{Econometrica} 50(6) (1982): 1345--1370; the path is simulated by "
                            r"the Island's model", corner=DR, font_size=16)
        cover = VGroup(Rectangle(width=2.9, height=3.9, stroke_color=GREY_B, stroke_width=2, fill_color="#1C2B45",
                                 fill_opacity=1),
                       label(r"Econometrica", font_size=34, color=WHITE), label(r"November 1982", font_size=26, color=GREY_A))
        cover[1].move_to(cover[0].get_top() + DOWN * 0.7)
        cover[2].move_to(cover[0].get_bottom() + UP * 0.6)
        cover.move_to(LEFT * 1.9 + UP * 0.5)
        pair = VGroup(person(1.5, color=TECH), person(1.5, color=OUTPUT)).arrange(RIGHT, buff=0.35).move_to(RIGHT * 2.2 + UP * 0.4)
        y = np.asarray(load("rbc")["sim_hp"]["y"], float)[:120]
        t = np.arange(len(y))
        ax = plane([0, 120], [-4, 40], center=LEFT * 0.4 + UP * 0.5, x_length=12.0, y_length=5.2, xlabel=r"time",
                   ylabel=r"output", font_size=30)
        grow = 0.27 * t
        smooth_ = path(ax, t, grow, GREY_B, 4)
        wob = path(ax, t, grow + 1.6 * y, OUTPUT, 5, smooth=False)
        big = []        # the largest quarterly changes, far enough apart to be told apart
        for k in np.argsort(-np.abs(np.diff(y))):
            if 20 <= k <= 112 and all(abs(k - j) >= 9 for j in big) and len(big) < 7:
                big.append(int(k))
        bolts = VGroup(*[Arrow(ax.ax.c2p(k, grow[k] + 13 * s_), ax.ax.c2p(k, grow[k] + 2.5 * s_), buff=0, stroke_width=6,
                               color=TECH, max_tip_length_to_length_ratio=0.3)
                         for k in big for s_ in [1 if y[k + 1] < y[k] else -1]])
        with self.voiceover(
            "In November 1982, the journal Econometrica published a paper by Finn Kydland and Edward Prescott "
            "called Time to Build and Aggregate Fluctuations. <bookmark mark='a'/> They took the growth model of "
            "Part twenty, added random shocks to technology, and chose its numbers from the long-run facts of "
            "growth. <bookmark mark='b'/> The result, they said, looked like the American business cycle. "
            "<bookmark mark='c'/> If that was true, recessions were not failures at all. They were the economy's "
            "best response to bad luck, and policy had nothing to fix. <bookmark mark='d'/> That claim turned out "
            "to be mostly wrong. But the method they used to make it won completely, and it is the method this part "
            "teaches."
        ) as vo, self.wide():
            self.play(FadeIn(cover, shift=RIGHT * 0.2), FadeIn(pair), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeOut(cover), FadeOut(pair), FadeIn(ax), Create(smooth_), run_time=1.6)
            self.play(*self.phrase(label(r"growth + random shocks", font_size=46, color=TECH)),
                      LaggedStart(*[GrowArrow(b) for b in bolts], lag_ratio=0.25, run_time=2.6))
            vo.wait_until("b")
            self.play(*self.phrase(label(r"out comes a business cycle", font_size=46, color=OUTPUT)),
                      FadeOut(bolts), smooth_.animate.set_stroke(opacity=0.35), Create(wob), run_time=3.0)
            vo.wait_until("c")
            fix = VGroup(D.capitol(1.7), D.wrench(1.1)).arrange(RIGHT, buff=0.35).move_to(LEFT * 3.4 + UP * 1.9)
            cross = Cross(fix, stroke_color=TECH, stroke_width=8)
            self.play(FadeIn(fix), *self.phrase(label(r"so there is nothing to fix?", font_size=46, color=HOLD)))
            self.play(Create(cross))
            vo.wait_until("d")
            self.play(FadeOut(fix), FadeOut(cross),
                      *self.phrase(VGroup(label(r"the claim: mostly wrong", font_size=42, color=TECH),
                                          label(r"the method: won", font_size=42, color=OUTPUT)).arrange(RIGHT, buff=1.0)))
        self.clear_scene()

    def twins(self):
        F = load("facts")
        R = load("rbc")
        us = np.array(F["cyc"]["y"])[-200:]
        isl = np.array(R["sim_hp"]["y"])[-200:]
        q = np.arange(200)
        top = plane([0, 200], [-7, 7], center=UP * 1.55 + LEFT * 1.6, x_length=9.4, y_length=2.5,
                    yticks=[-5, 0, 5], yfmt=lambda v: f"{v:+.0f}" if v else "0", font_size=15)
        bot = plane([0, 200], [-7, 7], center=DOWN * 1.75 + LEFT * 1.6, x_length=9.4, y_length=2.5,
                    yticks=[-5, 0, 5], yfmt=lambda v: f"{v:+.0f}" if v else "0", font_size=15)
        z1, z2 = seg(top, 0, 0, 200, 0, GREY_D, 1.5), seg(bot, 0, 0, 200, 0, GREY_D, 1.5)
        a = path(top, q, np.clip(us, -7, 7), OUTPUT, 2.5, smooth=False)
        b = path(bot, q, np.clip(isl, -7, 7), OUTPUT, 2.5, smooth=False)
        la = label(r"A", font_size=34, color=E.ACCENT).next_to(top, LEFT, buff=0.25)
        lb = label(r"B", font_size=34, color=E.ACCENT).next_to(bot, LEFT, buff=0.25)
        unit = label(r"output, \ \% from trend, \ 200 quarters", font_size=17, color=GREY_B).next_to(top, UP,
                                                                                                    buff=0.12)
        ka = label(r"America, \\ 1970--2019", font_size=21, color=OUTPUT).next_to(top, RIGHT, buff=0.3)
        kb = label(r"the Island's model: \\ no money, \\ no unemployment, \\ no market failure", font_size=19,
                   color=TECH).next_to(bot, RIGHT, buff=0.3)
        for k in (ka, kb):
            if k.get_right()[0] > 7.0:
                k.shift(LEFT * (k.get_right()[0] - 6.95))
        tag = data_tag(r"BEA: \ real GDP, \ via FRED; \ the Island: \ simulated", corner=DR, font_size=12)
        with self.voiceover(
            "Here is what they meant. Two series of output, each measured as a percentage gap from its trend, two "
            "hundred quarters each. <bookmark mark='a'/> One of them is America's. <bookmark mark='b'/> The other is "
            "a model with no money, no unemployment, no monopolies and no market failures of any kind: a single "
            "household that saves and works as it pleases, hit by random changes in technology. "
            "<bookmark mark='c'/> Which is which? A is America, from 1970 to 2019. B is the Island's model, which "
            "you will build in this part. They are not the same, but at a glance they are hard to tell apart, and "
            "that resemblance changed macroeconomics."
        ) as vo:
            self.play(FadeIn(top), FadeIn(bot), FadeIn(z1), FadeIn(z2), FadeIn(la), FadeIn(lb), FadeIn(unit),
                      FadeIn(tag), run_time=0.8)
            vo.wait_until("a")
            self.play(Create(a), run_time=2.5)
            vo.wait_until("b")
            self.play(Create(b), run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(ka), FadeIn(kb))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "This part's question: could booms and slumps be an economy's best response to shocks it cannot avoid? "
            "<bookmark mark='a'/> To answer it you need a tool for problems that never end: dynamic programming. "
            "<bookmark mark='b'/> Then a way to build an economy with shocks in it, choose its numbers, and solve "
            "it. <bookmark mark='c'/> And then the test: how close does it come to the data, and where exactly does "
            "it fail?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.plot((lambda x: 0.5 + 0.3 * np.sin(12 * x), OUTPUT), w=5.4, h=3.0), label("?", font_size=190, color=E.ACCENT), buff=0.8), r"could a slump be the best we can do?", E.ACCENT),
                B.Panel(B.row(B.pic("repeat", 2.8), B.say_(r"$t = 0, 1, 2, \dots$", VALUE, 90), buff=0.9), r"a tool for problems that never end", VALUE),
                B.Panel(B.row(B.pic("dice", 2.2), B.arrow(), D.factory(2.8), B.arrow(), D.calculator(1.8), buff=0.7), r"build an economy with shocks, and solve it", TECH),
                B.Panel(B.row(B.plot((lambda x: 0.5 + 0.3 * np.sin(12 * x), GREY_B), (lambda x: 0.5 + 0.24 * np.sin(12 * x + 0.5), OUTPUT), w=5.4, h=3.0, names=((r"data", 0.25, 0.97, GREY_B), (r"model", 0.8, 0.97, OUTPUT))), D.magnifier(1.1), buff=0.7), r"then: how close, and where does it fail? (schematic)", TRUTH_C),
            ])
        self.clear_scene()

    def title(self):
        R = load("rbc")
        mini = plane([0, 120], [-4, 4], x_length=4.2, y_length=1.4)
        logo = path(mini, np.arange(120), np.clip(np.array(R["sim_hp"]["y"])[-120:], -4, 4), OUTPUT, 3, smooth=False)
        t = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 29 \ $\cdot$ \ The Cycle as Equilibrium", font_size=34, color=E.ACCENT)
        VGroup(logo, t, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part twenty-nine: the cycle as equilibrium."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(t), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
