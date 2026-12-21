from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ53.common import *  # noqa: F403


class Dynamic(VoiceoverScene):
    def construct(self):
        card(self, 3, r"Beliefs on and off the path", r"What should you believe after something that should not "
                                                         r"happen?",
             "Chapter three. Beliefs on and off the path.", lit={1982: r"Kreps and Wilson", 1987: r"Cho and Kreps"},
             scale=("person",), horizon=("a day",))
        self.pbe()
        self.beer()
        self.intuitive()

    def pbe(self):
        tag = published_tag(r"Kreps and Wilson, \ Econometrica (1982): \ sequential equilibrium", corner=DR,
                            font_size=16)
        with self.voiceover(
            "When moves happen in turn and some players know more, a later player learns from what an earlier one "
            "did. The equilibrium has to say what everyone believes. <bookmark mark='a'/> A perfect Bayesian "
            "equilibrium specifies a strategy for every player at every point where they move, <bookmark "
            "mark='b'/> a belief at every point about what has happened before, <bookmark mark='c'/> strategies "
            "that are best given those beliefs, <bookmark mark='d'/> and beliefs that follow Bayes's rule wherever "
            "it can be applied. <bookmark mark='e'/> The trouble is the points that are never reached in "
            "equilibrium. Bayes's rule says nothing there, and an odd belief about something that should never "
            "happen can hold up a strange equilibrium. Part thirteen met this with Spence's signals."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.4, color=SENDER), B.arrow(), B.pic("eye", 1.8), D.person(2.4, color=RECEIVER), buff=0.7), r"later players learn from earlier moves", E.ACCENT),
                B.Panel(B.row(B.say_(r"1", SENDER, 150), B.pic("two_paths", 2.6), buff=1.0), r"a strategy at every point", SENDER),
                B.Panel(B.row(B.say_(r"2", BELIEF, 150), D.person(2.3, color=RECEIVER), B.pic("light_bulb", 1.9), buff=0.8), r"a belief at every point", BELIEF),
                B.Panel(B.row(B.say_(r"3", GAIN, 150), B.pic("light_bulb", 1.8), B.arrow(), B.pic("ring", 2.0), buff=0.8), r"strategies best, given those beliefs", GAIN),
                B.Panel(B.row(B.say_(r"4", THEORY, 150), MathTex(r"P(\theta \mid s) = \frac{P(s \mid \theta)\,P(\theta)}{P(s)}", font_size=96), buff=0.8), r"beliefs that follow Bayes's rule", THEORY),
                B.Panel(B.row(B.pic("two_paths", 2.4), label("?", font_size=190, color=ERR), buff=0.7), r"but on the path never taken, Bayes is silent", ERR),
            ], tag=tag)
        self.clear_scene()

    def beer(self):
        Bq = load("beer")
        pools = Bq["pools"]
        head = label(r"beer or quiche", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.5)
        setup = VGroup(
            label(rf"a newcomer is strong \ ({100 * Bq['p_strong']:.0f}\%) \ or weak", font_size=21, color=WHITE),
            label(r"breakfast: \ the strong prefer beer, \ the weak quiche \ (worth 1)", font_size=21, color=WHITE),
            label(r"a bully sees the breakfast, \ then decides whether to duel", font_size=21, color=WHITE),
            label(r"the bully wins only against the weak; \ avoiding a duel is worth 2 to the newcomer",
                  font_size=21, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(head, DOWN, buff=0.4)
        cards = VGroup()
        for pool, col in (("beer", STRONG), ("quiche", WEAK)):
            r = pools[pool]
            off = "quiche" if pool == "beer" else "beer"
            body = VGroup(
                label(rf"both types eat {pool}; \ no duel", font_size=19, color=WHITE),
                label(rf"strong gets {r['payoffs']['strong']:.0f}, \ weak gets {r['payoffs']['weak']:.0f}",
                      font_size=19, color=GREY_A),
                label(rf"after {off}: \ the bully believes ``weak'' and duels", font_size=19, color=BELIEF),
                label(r"no one wants to deviate: \ an equilibrium", font_size=19, color=GAIN),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            box = RoundedRectangle(width=5.8, height=2.3, corner_radius=0.12, stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.08)
            title = label(rf"everyone has {pool}", font_size=22, color=col).next_to(box, UP, buff=0.1)
            cards.add(VGroup(box, body.move_to(box), title))
        cards.arrange(RIGHT, buff=0.5).to_edge(DOWN, buff=0.5)
        tag = published_tag(r"Cho and Kreps, \ QJE 102(2) (1987)", corner=DR, font_size=12)
        with self.voiceover(
            "The classic example is In-Koo Cho and David Kreps's. <bookmark mark='a'/> A newcomer walks into a "
            "tavern. Ninety percent of newcomers are strong, the rest weak. <bookmark mark='b'/> The strong "
            "prefer beer for breakfast, the weak prefer quiche. <bookmark mark='c'/> A bully watches the "
            "breakfast and decides whether to pick a fight. <bookmark mark='d'/> He wins only against the weak, "
            "and avoiding a fight is worth more to the newcomer than the breakfast. <bookmark mark='e'/> One "
            "equilibrium: everyone has beer, and the bully, who learns nothing, does not fight. If he ever saw "
            "quiche, he would believe the eater weak and fight, so nobody eats quiche. <bookmark mark='f'/> A "
            "second: everyone has quiche, and the bully believes that whoever has beer is weak, so the strong "
            "swallow their quiche too. Both satisfy every rule so far."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for mk, r_ in zip("abcd", setup):
                vo.wait_until(mk)
                self.play(FadeIn(r_, shift=RIGHT * 0.1))
            vo.wait_until("e")
            self.play(FadeIn(cards[0], shift=UP * 0.1))
            vo.wait_until("f")
            self.play(FadeIn(cards[1], shift=UP * 0.1))
        self.clear_scene()

    def intuitive(self):
        Bq = load("beer")
        q = Bq["pools"]["quiche"]
        def beer(h=2.3):
            mug = RoundedRectangle(width=0.62 * h, height=0.8 * h, corner_radius=0.06 * h, stroke_width=0, fill_color="#F6C453", fill_opacity=1)
            handle = Arc(radius=0.2 * h, start_angle=-PI / 2, angle=PI, stroke_width=16, color="#C7D0DC").next_to(mug, RIGHT, buff=-0.02)
            foam = VGroup(*[Circle(radius=0.13 * h, stroke_width=0, fill_color=WHITE, fill_opacity=1) for _ in range(4)]).arrange(RIGHT, buff=-0.09 * h).move_to(mug.get_top())
            return VGroup(handle, mug, foam)
        
        def quiche(w=2.6):
            crust = Polygon([-0.5 * w, 0, 0], [0.5 * w, 0, 0], [0.4 * w, -0.24 * w, 0], [-0.4 * w, -0.24 * w, 0], stroke_width=0, fill_color="#C98A4B", fill_opacity=1)
            top = Ellipse(width=w, height=0.26 * w, stroke_width=0, fill_color="#F6D98A", fill_opacity=1)
            bits = VGroup(*[Dot([x * w, y * w, 0], radius=0.03 * w, color=c) for x, y, c in ((-0.28, 0.01, "#7BD88F"), (-0.08, 0.05, "#E8554E"), (0.1, -0.03, "#7BD88F"), (0.28, 0.03, "#E8554E"))])
            return VGroup(crust, top, bits)
        with self.voiceover(
            "Cho and Kreps asked which off-path beliefs are reasonable. <bookmark mark='a'/> In the quiche "
            "equilibrium, who could possibly gain by switching to beer? <bookmark mark='b'/> Not the weak: even "
            f"without a fight, beer gives them {q['deviation_best']['weak']:.0f}, less than the "
            f"{q['payoffs']['weak']:.0f} they get now. <bookmark mark='c'/> The strong could: beer without a fight "
            f"would give them {q['deviation_best']['strong']:.0f}, more than {q['payoffs']['strong']:.0f}. "
            "<bookmark mark='d'/> So the only sensible reading of a beer is that the drinker is strong, and the "
            "bully should leave him alone. <bookmark mark='e'/> But then the strong would switch, and the quiche "
            "equilibrium falls apart: it fails what they called the intuitive criterion. <bookmark mark='f'/> The "
            "beer equilibrium survives. The same test picks out the least costly separating equilibrium of "
            "Spence's education signals in Part thirteen."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("light_bulb", 2.2), B.crossed(B.pic("cloud", 2.0)), buff=1.1), r"which beliefs are reasonable?", E.ACCENT),
                B.Panel(B.row(quiche(), B.arrow(), beer(), label("?", font_size=160, color=E.ACCENT), buff=0.7), r"who could gain by switching to beer?", BELIEF),
                B.Panel(B.row(D.person(2.4, color=WEAK), B.named(label(f"{q['payoffs']['weak']:.0f}", font_size=130, color=GREY_B), r"now", GREY_A, 46), B.arrow(), B.named(label(f"{q['deviation_best']['weak']:.0f}", font_size=130, color=LOSS), r"at best", LOSS, 46), buff=0.7), r"not the weak", WEAK),
                B.Panel(B.row(D.person(2.4, color=STRONG), B.named(label(f"{q['payoffs']['strong']:.0f}", font_size=130, color=GREY_B), r"now", GREY_A, 46), B.arrow(), B.named(label(f"{q['deviation_best']['strong']:.0f}", font_size=130, color=GAIN), r"at best", GAIN, 46), buff=0.7), r"the strong could", STRONG),
                B.Panel(B.row(beer(), label("=", font_size=120), D.person(2.4, color=STRONG), buff=0.8), r"so a beer must mean strong: leave them alone", STRONG),
                B.Panel(B.row(D.person(2.2, color=STRONG), B.arrow(), beer(), B.crossed(quiche()), buff=0.7), r"then the strong switch, and quiche falls apart", ERR),
                B.Panel(B.row(beer(), B.pic("shield_check", 2.0), D.mortarboard(2.2), buff=0.9), r"beer survives. so does Spence's cheapest signal", GAIN),
            ])
        self.clear_scene()
