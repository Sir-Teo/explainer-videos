from __future__ import annotations

from explainer import storyboard as B

from explainer.industry import draw as D
from videos.economics.econ28.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.address()
        self.decade()
        self.question()
        self.title()

    def address(self):
        """The menu as a curve you can choose from, and what expectations do to it."""
        tag = published_tag(r"Friedman, ``The Role of Monetary Policy'', AER 58(1) (1968): 1--17; the curves are schematic",
                            corner=DR, font_size=16)
        when = label(r"29 December 1967", font_size=44, color=E.ACCENT).to_edge(UP, buff=0.5)
        speaker = VGroup(person(1.7, color=EXPECT), Rectangle(width=1.5, height=0.85, stroke_width=0, fill_color="#8A6A3B",
                                                               fill_opacity=1)).arrange(DOWN, buff=-0.45)
        speaker.move_to(UP * 0.9)
        crowd_ = VGroup(*[person(0.6, color=GREY_C) for _ in range(33)]).arrange_in_grid(3, 11, buff=(0.45, 0.2))
        crowd_.move_to(DOWN * 1.9)
        ax = plane([0, 10], [0, 10], center=RIGHT * 1.6 + UP * 0.45, x_length=8.2, y_length=5.0, xlabel=r"unemployment",
                   ylabel=r"inflation", font_size=30)
        u = np.linspace(1.6, 9.4, 60)
        menu = path(ax, u, 14 / (u + 0.6) - 0.6, CB, 6)
        later = path(ax, u, 14 / (u + 0.6) + 2.9, INFL, 6, yr=(0, 10))
        nat = 5.0

        def at(x, lift=0.0):
            return ax.ax.c2p(x, 14 / (x + 0.6) - 0.6 + lift)

        spot = Dot(at(nat), radius=0.16, color=WHITE)
        line_ = DashedLine(ax.ax.c2p(nat, 0), ax.ax.c2p(nat, 9.6), color=OUTPUT, stroke_width=3)
        with self.voiceover(
            "On the twenty-ninth of December 1967, in Washington, Milton Friedman gave his presidential address to "
            "the American Economic Association. <bookmark mark='a'/> Most of his audience believed that a government "
            "could choose from a menu: a little more inflation, and a little less unemployment, for as long as it "
            "liked. <bookmark mark='b'/> Friedman told them that there is always a temporary trade-off between "
            "inflation and unemployment, but no permanent one. <bookmark mark='c'/> Once people came to expect the "
            "inflation, the menu would vanish, and the unemployment would come back."
        ) as vo, self.wide():
            self.play(FadeIn(when), FadeIn(speaker, shift=UP * 0.2), FadeIn(tag))
            self.play(LaggedStart(*[FadeIn(c) for c in crowd_], lag_ratio=0.03, run_time=2.0))
            vo.wait_until("a")
            self.play(FadeOut(crowd_), FadeOut(when), speaker.animate.scale(0.85).move_to(LEFT * 5.3 + UP * 0.2), FadeIn(ax))
            self.play(Create(menu), FadeIn(spot), *self.phrase(label(r"a menu: pick a point", font_size=44, color=CB)),
                      run_time=1.4)
            self.play(MoveAlongPath(spot, path(ax, np.linspace(nat, 2.4, 30), 14 / (np.linspace(nat, 2.4, 30) + 0.6) - 0.6)),
                      run_time=2.6)
            vo.wait_until("b")
            self.play(*self.phrase(label(r"temporary, yes; permanent, no", font_size=44, color=EXPECT)), Create(line_))
            vo.wait_until("c")
            self.play(*self.phrase(label(r"people come to expect it", font_size=44, color=INFL)),
                      menu.animate.set_stroke(opacity=0.25), Create(later), run_time=1.4)
            self.play(spot.animate(path_arc=-0.3).move_to(at(nat, 3.5)), run_time=2.2)
        self.clear_scene()

    def decade(self):
        u = load("us")
        ys = np.array(u["years"])
        k = (ys >= 1960) & (ys <= 1982)
        ax = plane([2, 11], [0, 15], center=LEFT * 1.8 + DOWN * 0.3, x_length=8.0, y_length=4.8,
                   xticks=[2, 4, 6, 8, 10], yticks=[0, 5, 10, 15], xlabel=r"unemployment, \ \%",
                   ylabel=r"inflation, \ \%", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=16)
        pts = [(x, y, yr) for x, y, yr in zip(np.array(u["unemployment"])[k], np.array(u["inflation"])[k], ys[k])]
        sixties = VGroup(*[dot(ax, x, y, color=CB, r=0.07) for x, y, yr in pts if yr <= 1969])
        later = VGroup(*[dot(ax, x, y, color=INFL, r=0.07) for x, y, yr in pts if yr > 1969])
        line60 = VMobject(stroke_color=CB, stroke_width=2).set_points_as_corners(
            [ax.ax.c2p(x, y) for x, y, yr in pts if yr <= 1969])
        line70 = VMobject(stroke_color=INFL, stroke_width=2).set_points_as_corners(
            [ax.ax.c2p(x, y) for x, y, yr in pts if yr >= 1969])
        side = VGroup(
            label(r"1960s: \\ a tidy curve, \\ the menu", font_size=21, color=CB),
            label(rf"1969: \ {u['u1969']:.1f}\% unemployed, \\ {u['pi1969']:.1f}\% inflation", font_size=20,
                  color=CB),
            label(rf"1975: \ {u['u1975']:.1f}\% and {u['pi1975']:.1f}\%", font_size=20, color=INFL),
            label(rf"1980: \ {u['u1980']:.1f}\% and {u['pi1980']:.1f}\%", font_size=20, color=INFL),
            label(r"more of both", font_size=24, color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).to_edge(RIGHT, buff=0.4)
        tag = data_tag(r"BLS: \ the CPI and the unemployment rate, \ annual averages, \ via FRED", corner=DR,
                       font_size=12)
        with self.voiceover(
            "Here is what happened. America's unemployment rate across the bottom, inflation up the side, one dot "
            "a year. <bookmark mark='a'/> Through the 1960s the dots traced a neat curve: the menu. "
            f"<bookmark mark='b'/> In 1969, unemployment was {u['u1969']:.1f} percent and inflation "
            f"{u['pi1969']:.1f}. <bookmark mark='c'/> Then the curve came apart. By 1975, unemployment was "
            f"{u['u1975']:.1f} percent and inflation {u['pi1975']:.0f}. <bookmark mark='d'/> In 1980, "
            f"{u['u1980']:.1f} percent unemployed with inflation at {u['pi1980']:.1f}. "
            "<bookmark mark='e'/> Within a decade of the address, America had more inflation and more unemployment "
            "than at any time since the war."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), run_time=0.8)
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowFromCenter(d) for d in sixties], lag_ratio=0.2), Create(line60),
                      FadeIn(side[0]), run_time=2)
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[GrowFromCenter(d) for d in later], lag_ratio=0.15), Create(line70),
                      FadeIn(side[2]), run_time=3)
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "This part's question: can a country buy lower unemployment with higher inflation? "
            "<bookmark mark='a'/> Why did the menu of the 1960s vanish? <bookmark mark='b'/> How do people form "
            "their expectations of inflation, and why do those expectations matter so much? "
            "<bookmark mark='c'/> And how do you bring inflation down once everyone expects it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.named(B.people(5, UNEMP, 1.4), r"fewer out of work", UNEMP, 42), B.arrow(), B.named(D.price_tag("$ UP", 2.6), r"faster prices", INFL, 42), label("?", font_size=140, color=E.ACCENT), buff=0.6), r"can a country buy one with the other?", E.ACCENT),
                B.Panel(B.row(B.crossed(B.plot((lambda x: 0.1 + 0.8 * (1 - x) ** 2.2, INFL), w=4.6, h=2.8)), label(r"1960s", font_size=110, color=GREY_A), buff=0.9), r"why did the menu vanish?", INFL),
                B.Panel(B.row(D.person(2.4, color=EXPECT), B.bubble(r"prices will rise 5\%", EXPECT, 50), buff=0.4), r"how do people form expectations?", EXPECT),
                B.Panel(B.row(D.bank_building(2.8), B.arrow(), B.plot((lambda x: 0.85 - 0.6 * x, INFL), w=4.0, h=2.6), buff=0.9), r"and how do you bring it down?", CB),
            ])
        self.clear_scene()

    def title(self):
        p = load("phillips")
        mini = plane([1, 11], [-1, 6], x_length=4.2, y_length=1.6)
        a = load("accelerate")
        logo = VGroup(path(mini, p["u"], p["w"], CB, width=3, yr=(-1, 6)),
                      seg(mini, 5, -1, 5, 6, INFL, width=3))
        t = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 28 \ $\cdot$ \ Inflation and Expectations", font_size=34, color=E.ACCENT)
        VGroup(logo, t, sub).arrange(DOWN, buff=0.45)
        del a
        with self.voiceover("Economics, Built. Part twenty-eight: inflation and expectations."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(t), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
