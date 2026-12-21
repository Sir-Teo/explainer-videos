from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ18.common import *  # noqa: F403


def society(incomes, name, color, w=4.6):
    people = VGroup()
    for y in incomes:
        p = person(0.55 + 0.016 * y, color=color)
        people.add(VGroup(p, label(rf"{y:.0f}", font_size=20, color=WHITE).next_to(p, DOWN, buff=0.08)))
    people.arrange(RIGHT, buff=0.28, aligned_edge=DOWN)
    box = RoundedRectangle(width=w, height=people.height + 1.0, corner_radius=0.15, stroke_color=color,
                           stroke_width=2)
    people.move_to(box).shift(DOWN * 0.15)
    return VGroup(box, people, label(name, font_size=22, color=color).next_to(box, UP, buff=0.1))


class Veil(VoiceoverScene):
    def construct(self):
        card(self, 8, r"Two veils: \ Harsanyi and Rawls", r"If you didn't know who you would be, \ which society would "
             r"you choose?", "Chapter eight. Two veils: Harsanyi and Rawls.",
             lit={1955: r"Harsanyi", 1971: r"Rawls", 1975: r"Harsanyi's critique"}, scale=("person", "nation"),
             horizon=("a lifetime",))
        self.idea()
        self.choice()
        self.debate()

    def idea(self):
        tag = published_tag(r"Harsanyi, JPE 61(5) (1953) and 63(4) (1955); \ Rawls, \emph{A Theory of Justice} "
                            r"(1971)", corner=DR, font_size=16)
        with self.voiceover(
            "Two philosophers proposed the same test for fairness. <bookmark mark='a'/> Choose the rules of a society "
            "before you know who in it you will be. <bookmark mark='b'/> The economist John Harsanyi, in 1953 and "
            "1955, said: behind that veil you are equally likely to be anyone. <bookmark mark='c'/> A rational "
            "chooser maximizes expected utility, and with equal chances, expected utility is average utility. "
            "Bentham's sum falls out of prudence. <bookmark mark='d'/> John Rawls, in 1971, said that behind the "
            "veil, choosing the basic structure of the society you must live in for life, you would not gamble. "
            "<bookmark mark='e'/> You would make the worst position as good as possible. Inequalities are just only "
            "if they benefit the least advantaged: the difference principle. "
            "<bookmark mark='f'/> The same thought experiment gave two answers."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(*[D.person(2.4, color=c) for c in (HARS, RAWLS)], buff=2.0), r"two philosophers, one test", E.ACCENT),
                B.Panel(B.row(D.person(2.6, color=E.ACCENT), Rectangle(width=0.5, height=3.2, stroke_width=0, fill_color=GREY_C, fill_opacity=0.8), B.people(6, GREY_D, 1.2, 3), buff=0.7), r"choose the rules before you know who you'll be", E.ACCENT),
                B.Panel(B.row(B.pic("dice", 2.4), B.people(5, HARS, 1.7), buff=0.9), r"Harsanyi: you could be anyone, equally", HARS),
                B.Panel(B.row(B.bars([(v, "", "", HARS) for v in (1, 2, 3, 4, 5)], width=0.7, buff=0.2), B.arrow(), B.bars([(3, r"average", "", HARS)], width=1.4, top=5), buff=0.8), r"so choose the highest average", HARS),
                B.Panel(B.row(D.person(2.6, color=RAWLS), B.crossed(B.pic("dice", 2.4)), buff=1.0), r"Rawls: for a whole life, you wouldn't gamble", RAWLS),
                B.Panel(B.row(B.bars([(v, "", "", RAWLS if j == 0 else GREY_D) for j, v in enumerate((2.4, 3, 3.4, 3.8, 4.2))], width=0.9, buff=0.3)), r"raise the lowest as high as it will go", RAWLS),
                B.Panel(B.row(B.named(B.say_(r"average", HARS, 76), r"Harsanyi", HARS, 40), label(r"$\neq$", font_size=110), B.named(B.say_(r"minimum", RAWLS, 76), r"Rawls", RAWLS, 40), buff=0.9), r"one thought experiment, two answers", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def choice(self):
        v = load("veil")
        eps = np.array(v["eps"])
        a = society(v["A"], r"society A: \ equal", RAWLS).move_to(LEFT * 3.6 + UP * 2.0)
        b = society(v["B"], r"society B: \ richer, \ one left behind", HARS).move_to(RIGHT * 3.6 + UP * 2.0)
        means = VGroup(label(rf"mean {v['mean_A']:.0f}, \ minimum {min(v['A']):.0f}", font_size=19,
                             color=GREY_A).next_to(a, DOWN, buff=0.1),
                       label(rf"mean {v['mean_B']:.1f}, \ minimum {min(v['B']):.0f}", font_size=19,
                             color=GREY_A).next_to(b, DOWN, buff=0.1))
        ax = plane([0, 8], [0, 30], center=DOWN * 1.75 + LEFT * 1.5, x_length=7.2, y_length=2.9,
                   xticks=[0, 2, 4, 6, 8], yticks=[0, 10, 20, 30], xlabel=r"inequality aversion behind the veil \ "
                   r"$\varepsilon$", ylabel=r"equally distributed equivalent", font_size=17)
        ca = path(ax, eps, v["ede_A"], color=RAWLS, width=4, smooth=False)
        cb = path(ax, eps, v["ede_B"], color=HARS, width=4)
        cross = VGroup(DashedLine(ax.ax.c2p(v["cross"], 0), ax.ax.c2p(v["cross"], 30), color=E.ACCENT,
                                  stroke_width=2),
                       label(rf"$\varepsilon \approx {v['cross']:.1f}$", font_size=19,
                             color=E.ACCENT).next_to(ax.ax.c2p(v["cross"], 30), RIGHT, buff=0.08))
        verdict = VGroup(
            label(r"Rawls: \ A, \ whatever $\varepsilon$", font_size=21, color=RAWLS),
            label(rf"Harsanyi: \ B below {v['cross']:.1f}, \ A above", font_size=21, color=HARS),
            label(r"the veils differ by one number: \\ how much you fear the bottom", font_size=20,
                  color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(ax, RIGHT, buff=0.5).shift(UP * 0.3)
        with self.voiceover(
            "Put the two veils to work on two islands of five. <bookmark mark='a'/> In society A, everyone has "
            "twenty baskets. In society B, four have thirty and one has eight: more in total, a mean of twenty-five "
            "point six, but one islander left behind. <bookmark mark='b'/> Rawls chooses A, since its worst "
            "position, twenty, beats eight. <bookmark mark='c'/> Harsanyi's chooser compares expected utilities, and "
            "the answer depends on how fast utility flattens, the epsilon of chapter seven, which here is aversion "
            "to risk behind the veil. <bookmark mark='d'/> Below about one point nine, B's extra income wins; above "
            "it, the risk of being the one with eight dominates, and Harsanyi chooses A too. "
            "<bookmark mark='e'/> So the two veils differ by a single number: how much you fear the bottom."
        ) as vo:
            self.play(FadeIn(a), FadeIn(b))
            vo.wait_until("a")
            self.play(FadeIn(means))
            vo.wait_until("b")
            self.play(FadeIn(ax), Indicate(a[0], color=RAWLS), FadeIn(verdict[0]))
            vo.wait_until("c")
            self.play(Create(ca), Create(cb), run_time=2.5)
            vo.wait_until("d")
            self.play(Create(cross[0]), FadeIn(cross[1]), FadeIn(verdict[1]))
            vo.wait_until("e")
            self.play(FadeIn(verdict[2]))
        self.clear_scene()

    def debate(self):
        tag = published_tag(r"Harsanyi, APSR 69(2) (1975); \ Frohlich and Oppenheimer, \emph{Choosing Justice} "
                            r"(1992)", corner=DR, font_size=16)
        with self.voiceover(
            "The two argued for years. <bookmark mark='a'/> Harsanyi said maximin is infinitely risk averse: "
            "<bookmark mark='b'/> someone who lived by it would turn down a better life elsewhere for fear of the "
            "smallest chance of disaster on the way. <bookmark mark='c'/> Rawls answered that the original position "
            "is no ordinary gamble. <bookmark mark='d'/> It is one choice, made once, for a whole life, with no "
            "probabilities anyone could trust, and its result must be lived with. "
            "<bookmark mark='e'/> When Norman Frohlich and Joe Oppenheimer put groups of students behind a veil "
            "in the laboratory, most groups chose neither rule. They chose the highest average income subject to a "
            "floor. <bookmark mark='f'/> A minimum first, then growth."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.person(2.4, color=HARS), B.pic("speech", 2.0), D.person(2.4, color=RAWLS), buff=0.8), r"they argued for years", E.ACCENT),
                B.Panel(B.row(D.person(2.4, color=HARS), B.bubble(r"that's infinite caution", HARS, 50), buff=0.4), r"Harsanyi on Rawls", HARS),
                B.Panel(B.row(D.person(2.2, color=GREY_B), B.crossed(D.plane(3.2)), D.house(2.2, color=HARS), buff=0.8), r"you'd refuse a better life for fear of the flight", HARS),
                B.Panel(B.row(D.person(2.4, color=RAWLS), B.bubble(r"this is no ordinary bet", RAWLS, 50), buff=0.4), r"Rawls on Harsanyi", RAWLS),
                B.Panel(B.row(B.pic("dice", 2.0), label(r"$\times\, 1$", font_size=130, color=RAWLS), B.pic("lock", 2.0), buff=0.8), r"made once, for a whole life", RAWLS),
                B.Panel(B.row(D.flask(2.2), B.bars([(v, "", "", GOLD_C if j else RAWLS) for j, v in enumerate((2, 3, 4.4, 5.6))], width=0.8, buff=0.25), buff=1.1), r"in the laboratory: most chose neither", E.ACCENT),
                B.Panel(VGroup(B.bars([(v, "", "", WELF) for v in (2, 3, 4.4, 5.6)], width=0.9, buff=0.3), DashedLine([-2.9, -0.6, 0], [2.9, -0.6, 0], stroke_width=8, color=RAWLS)), r"a floor first, then growth", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
