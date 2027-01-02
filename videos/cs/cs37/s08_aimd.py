from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs37.common import (DATA, HEAD, KERN, LAM, NO, PART, WIN, YES, axes, grid_table, load, trace)

RULEC = {"AIMD": YES, "AIAD": KERN, "MIAD": LAM, "MIMD": NO}


def phase_plane(center=ORIGIN, side=4.6):
    g = axes([0, 1.2, 0.2], [0, 1.2, 0.2], x_length=side, y_length=side, x_label=r"user 1's rate $x_1$",
             y_label=r"user 2's rate $x_2$", xticks=(0.5, 1.0), yticks=(0.5, 1.0), font=15).move_to(center)
    ax = g.ax
    eff = Line(ax.c2p(0, 1), ax.c2p(1, 0), color=WIN, stroke_width=2.5)
    fair = DashedLine(ax.c2p(0, 0), ax.c2p(1.15, 1.15), color=GREY_B, dash_length=0.1)
    opt = Dot(ax.c2p(0.5, 0.5), radius=0.08, color=WHITE)
    g.add(eff, fair, opt)
    g.eff, g.fair, g.opt = eff, fair, opt
    return g


class Aimd(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.model()
        self.trajectories()
        self.proof()

    def way_in(self):
        with self.voiceover(
            "Two flats share one fuse. One has twelve bulbs burning, the other has two. The gap is ten. <bookmark "
            "mark='a'/> Each keeps switching on one more, so the gap stays at ten. <bookmark mark='b'/> Then the "
            "fuse blows, and each switches off half. Whatever the numbers were, the gap is now five. <bookmark "
            "mark='c'/> Do that a few more times, and where do the two end up?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.named(B.say_('12', '#FFD166', 150), r'bulbs', GREY_A, 48), B.named(B.say_('2', '#5AC8FA', 150), r'bulbs', GREY_A, 48), buff=2.2), r"a gap of ten"),
                B.Panel(B.row(B.named(B.say_('18', '#FFD166', 150), r'bulbs', GREY_A, 48), B.named(B.say_('8', '#5AC8FA', 150), r'bulbs', GREY_A, 48), buff=2.2), r"both add six: still ten"),
                B.Panel(B.row(B.named(B.say_('9', '#FFD166', 150), r'bulbs', GREY_A, 48), B.named(B.say_('4', '#5AC8FA', 150), r'bulbs', GREY_A, 48), buff=2.2), r"both halve: now it's five"),
                B.Panel(picture("light_bulb vs light_bulb"), r"and after many blown fuses?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"AIMD", r"Why add slowly and cut in half?", lit=(1989, 1989), extra=((1989, r"Chiu and Jain: \ the phase plot"),), part=PART, said="Chapter seven. Additive increase, multiplicative decrease.")

    def model(self):
        head = label(r"Two users, \ one bit of feedback", font_size=36).to_edge(UP, buff=0.3)
        pp = phase_plane(center=[-3.0, -0.5, 0])
        ax = pp.ax
        el = label(r"efficient: \ $x_1 + x_2 = C$", font_size=18, color=WIN).next_to(ax.c2p(0.85, 0.15), RIGHT,
                                                                                  buff=0.1)
        fl = label(r"fair: \ $x_1 = x_2$", font_size=18, color=GREY_B).next_to(ax.c2p(1.1, 1.1), RIGHT, buff=0.05)
        ol = label(r"the goal", font_size=18, color=WHITE).next_to(pp.opt, RIGHT, buff=0.2)
        side = VGroup(
            wrapped_label(r"each user only learns, \ each round, \ whether the link was overloaded: \ $x_1 + x_2 > "
                          r"C$ \ (a loss)", 5.6, font_size=21, color=WHITE),
            wrapped_label(r"each adjusts its own rate by a rule: \ increase if not, \ decrease if so", 5.6,
                          font_size=21, color=GREY_A),
            wrapped_label(r"\textbf{additive}: \ $x \to x + a$ \ \ moves along a 45$^\circ$ line", 5.6,
                          font_size=21, color=KERN),
            wrapped_label(r"\textbf{multiplicative}: \ $x \to b\,x$ \ \ moves along a line through the origin", 5.6,
                          font_size=21, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.5, -0.3, 0])
        p = ax.c2p(0.2, 0.5)
        add = Arrow(p, ax.c2p(0.4, 0.7), buff=0, color=KERN, stroke_width=4, max_tip_length_to_length_ratio=0.2)
        mul = Arrow(ax.c2p(0.6, 0.9), ax.c2p(0.3, 0.45), buff=0, color=LAM, stroke_width=4,
                    max_tip_length_to_length_ratio=0.2)
        with self.voiceover(
            
            
            "Now make the two flats two users of one link. In 1989 Dah-Ming Chiu and Raj Jain drew it as a "
            "picture. The link's capacity is C. User one's rate runs across, and user two's runs up. <bookmark "
            "mark='a'/> On this diagonal the two rates add up to C. The link is exactly full, which is efficient. "
            "Below it there's room to spare, and above it there's too much. <bookmark mark='b'/> On the line at "
            "forty-five degrees through the origin, both get the same: fair. The goal is where they cross. "
            "<bookmark mark='c'/> Neither user can see the other. Each round, all they learn is one bit: was the "
            "link overloaded? Then each changes its own rate by a rule. <bookmark mark='d'/> Adding the same to "
            "both moves the point along a line at forty-five degrees. <bookmark mark='e'/> Multiplying both by "
            "the same number moves it along a line through the origin. Those two facts are the whole proof."
        ) as vo:
            self.play(FadeIn(head), FadeIn(pp[0]), *[FadeIn(m) for m in pp[1:5]])
            vo.wait_until("a")
            self.play(Create(pp.eff), FadeIn(el))
            vo.wait_until("b")
            self.play(Create(pp.fair), FadeIn(fl), FadeIn(pp.opt), FadeIn(ol))
            vo.wait_until("c")
            self.play(FadeIn(side[0]), FadeIn(side[1]))
            vo.wait_until("d")
            self.play(GrowArrow(add), FadeIn(side[2]))
            vo.wait_until("e")
            self.play(GrowArrow(mul), FadeIn(side[3]))
        self.wait(0.4)
        self.clear_scene()

    def trajectories(self):
        self.ask(r"Two flows, additive increase, multiplicative decrease, \\ starting unequal. They converge to...",
                 [r"unequal shares", r"the fair share"], 1,
                 say="Two flows start with unequal rates, both using additive increase and multiplicative decrease. Where do they end up?",
                 reveal="At the fair share, and at full use of the link.")
        c = load("chiujain")
        head = label(r"Four rules, \ from the same start", font_size=36).to_edge(UP, buff=0.3)
        planes = VGroup()
        paths = VGroup()
        names = VGroup()
        for k, rule in enumerate(("AIMD", "AIAD", "MIMD", "MIAD")):
            pp = phase_plane(center=[-4.9 + k * 3.27, -0.3, 0], side=2.7)
            ax = pp.ax
            pts = c[rule]["trajectory"][:80]
            path = trace(ax, pts, RULEC[rule], width=2.2)
            start = Dot(ax.c2p(*pts[0]), radius=0.06, color=RULEC[rule])
            planes.add(VGroup(pp[0], pp.eff, pp.fair, pp.opt))
            paths.add(VGroup(start, path))
            names.add(label(rf"\textbf{{{rule}}}", font_size=22, color=RULEC[rule]).next_to(pp[0], UP, buff=0.15))
        rows = [[r, f"{c[r]['fairness']:.3f}", f"{c[r]['efficiency']:.2f}"] for r in ("AIMD", "AIAD", "MIMD", "MIAD")]
        tab = grid_table([r"rule", r"fairness \ (Jain)", r"mean load"], rows, widths=[1.6, 2.2, 1.8], row_h=0.36,
                         font_size=18, mono_cols=())
        tab.to_edge(DOWN, buff=0.2).set_x(0)
        for k, r in enumerate(("AIMD", "AIAD", "MIMD", "MIAD"), start=1):
            for j in range(3):
                tab.cells[k][j].set_color(RULEC[r])
        with self.voiceover(
            "Here are four rules, each started with user one at a tenth of the link and user two at six tenths. "
            "<bookmark mark='a'/> Additive increase, multiplicative decrease. Each increase moves the point up the "
            "forty-five degree line until it crosses into overload; each halving pulls it toward the origin. The "
            "zig-zag closes in on the fairness line and oscillates around the goal. <bookmark mark='b'/> Additive "
            "increase and additive decrease slides up and down one forty-five degree line forever. The difference "
            "between the users never changes. <bookmark mark='c'/> Multiplicative both ways slides along one line "
            "through the origin. The ratio never changes: user two keeps six times user one's share. "
            "<bookmark mark='d'/> And multiplicative increase with additive decrease is worse than either: it "
            "drives user one to zero. <bookmark mark='e'/> Measured with Jain's fairness index, which is one when "
            "shares are equal, only AIMD reaches one."
        ) as vo:
            self.play(FadeIn(head), FadeIn(planes), FadeIn(names))
            for mk, p in zip("abcd", paths):
                vo.wait_until(mk)
                self.play(FadeIn(p[0]), Create(p[1]), run_time=2.5)
            vo.wait_until("e")
            self.play(FadeIn(tab))
        self.wait(0.4)
        self.clear_scene()

    def proof(self):
        def gapbars(x, y, up=0.0):
            # two rates side by side, and the gap between them
            k = 0.95
            a = Rectangle(width=1.0, height=k * x, stroke_width=0, fill_color=DATA, fill_opacity=0.9)
            b = Rectangle(width=1.0, height=k * y, stroke_width=0, fill_color=HEAD, fill_opacity=0.9).next_to(a, RIGHT, buff=0.35, aligned_edge=DOWN)
            gap = Line([a.get_x(), a.get_top()[1], 0], [a.get_x(), b.get_top()[1], 0], stroke_width=6, color=NO)
            g = VGroup(a, b, DashedLine([a.get_left()[0], b.get_top()[1], 0], b.get_corner(UL), stroke_width=4, color=GREY_B), gap)
            if up:
                g.add(*[Rectangle(width=1.0, height=k * up, stroke_width=0, fill_color=KERN, fill_opacity=1).align_to(m, DOWN).align_to(m, LEFT) for m in (a, b)])
            return g.add(MathTex("d", font_size=64, color=NO).next_to(gap, LEFT, buff=0.15))
        with self.voiceover(
            "The proof fits in four lines. <bookmark mark='a'/> Measure the unfairness by the difference between "
            "the two rates. <bookmark mark='b'/> An additive increase adds the same to both, so the difference does "
            "not change. <bookmark mark='c'/> A multiplicative decrease multiplies both by b, so it multiplies the "
            "difference by b: it halves it. <bookmark mark='d'/> The increases always carry the sum back into "
            "overload, so the halvings never stop, and after k of them the difference is b to the k times what it "
            "was: it goes to zero. Meanwhile the total rises to C, falls to half of C, and rises again: on average "
            "three quarters full, exactly the mean load we measured. <bookmark mark='e'/> Chiu and Jain proved "
            "more: among all linear rules, only additive increase with multiplicative decrease converges to "
            "fairness and efficiency from every starting point. Jacobson had chosen it by engineering intuition a "
            "year before; it was the only answer."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("seal", 2.4), B.named(B.say_("4", HEAD, 180), r"lines", GREY_A, 56), buff=1.0), r"why it always comes out fair", HEAD),
                B.Panel(gapbars(1.0, 2.6), r"measure the gap between the two", WHITE),
                B.Panel(B.row(gapbars(1.0, 2.6), B.arrow(), gapbars(1.5, 3.1, up=0.5), buff=0.8), r"both add the same: the gap stays", KERN),
                B.Panel(B.row(gapbars(1.5, 3.1), B.arrow(), gapbars(0.75, 1.55), buff=0.8), r"both halve: the gap halves", LAM),
                B.Panel(B.row(pix.math(r"d,\ \tfrac{d}{2},\ \tfrac{d}{4},\ \tfrac{d}{8},\ \ldots \to 0", YES, 140), buff=0), r"again and again, until it is gone", YES),
                B.Panel(B.row(*[pix.box(t, c, 54) for t, c in ((r"add, add", GREY_B), (r"multiply, multiply", GREY_B), (r"add, multiply", YES))], pix.tick(1.0), buff=0.4), r"the only linear rule that works from everywhere", HEAD),
            ])
        self.clear_scene()


_ = (DATA, NO)
