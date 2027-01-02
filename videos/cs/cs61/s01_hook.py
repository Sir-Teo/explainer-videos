from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs61.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load


class Hook(WatchScene):
    def construct(self):
        self.name()
        self.same_program()
        self.title(PART)

    def name(self):
        with self.voiceover(
            "Could the length of your name make a program run slower? <bookmark mark='a'/> It sounds silly. But "
            "your computer hands your user name to every program you start, and the program has to put it "
            "somewhere. <bookmark mark='b'/> A longer name takes a few more bytes, and everything after it moves "
            "along. <bookmark mark='c'/> In 2009 researchers showed that a shift like that, in something the "
            "program never looks at, can be enough to decide which of two versions wins a race. <bookmark "
            "mark='d'/> So when somebody says their code is ten percent faster, what have they really measured?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("p1 > clock"), r"can your name slow a program down?"),
                B.Panel(picture("passport > laptop"), r"every program is handed your name"),
                B.Panel(picture("tape"), r"a longer name pushes the rest along"),
                B.Panel(picture("trophy > ?"), r"and that can decide who wins"),
                B.Panel(B.say_(r'10\% faster?', '#FFD166', 130), r"what did they measure?"),
            ])
        self.clear_scene()

    def same_program(self):
        b = load("bias")
        env = b["env"]
        head = label(r"The same program, \ timed again and again", font_size=36).to_edge(UP, buff=0.3)
        lo = min(r["median"] for r in env)
        hi = max(r["median"] for r in env)
        ax = Axes(x_range=[0, 4096, 1024], y_range=[lo * 0.9, hi * 1.08, (hi - lo) / 3], x_length=10.0,
                  y_length=4.2, axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.5)
        xt = VGroup(*[label(rf"{v:,}", font_size=16, color=GREY_B).next_to(ax.c2p(v, lo * 0.9), DOWN, buff=0.1)
                      for v in (0, 1024, 2048, 3072, 4096)])
        xl = label(r"bytes added to the environment", font_size=18, color=GREY_A).next_to(ax, DOWN, buff=0.45)
        yt = VGroup(*[label(rf"{v:.3f}", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.12)
                      for v in (lo, (lo + hi) / 2, hi)])
        yl = label(r"seconds", font_size=18, color=GREY_A).next_to(yt, UP, buff=0.25).align_to(yt, RIGHT)
        dots = VGroup(*[Dot(ax.c2p(r["bytes"], r["median"]), radius=0.06, color=HEAD) for r in env])
        line = VMobject(color=HEAD, stroke_width=1.5).set_points_as_corners([d.get_center() for d in dots])
        spread = label(rf"spread of the medians: \ {100 * b['env_spread']:.0f}\%", font_size=22, color=NO).next_to(
            ax, UP, buff=0.05).align_to(ax, RIGHT)
        foot = wrapped_label(r"one C program, \ compiled once; \ only an unused environment variable changes \ "
                             r"(after Mytkowicz, \ Diwan, \ Hauswirth and Sweeney, \ 2009)", 12.4, font_size=19,
                             color=GREY_A).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Here is one C program, compiled once, timed on this machine. <bookmark mark='a'/> The only thing we "
            "change between runs is the size of an environment variable the program never reads, from nothing to "
            "four kilobytes. <bookmark mark='b'/> The median time moves by up to "
            f"{100 * b['env_spread']:.0f} percent. In 2009 Todd Mytkowicz and colleagues showed that such changes "
            "shift where the stack begins, and with it the alignment of hot data, and that this alone could decide "
            "which of two compiler settings looked faster. <bookmark mark='c'/> But is our spread that effect, or only noise? This machine "
            "randomizes where the stack begins on every run, which smears the effect out, and chapter two will show "
            "that noise alone could explain what we see. Telling the two apart, and not fooling yourself, is what "
            "this part is about."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(foot))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.08), run_time=3)
            vo.wait_until("b")
            self.play(Create(line), FadeIn(spread))
            vo.wait_until("c")
            self.play(Indicate(spread, color=HEAD))
        self.wait(0.4)
        self.clear_scene()

_ = (BG, DATA, KERN, LAM, NO, YES)
