from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ14.common import *  # noqa: F403


class Tradeoff(VoiceoverScene):
    def construct(self):
        card(self, 4, r"Insurance against incentives", r"How large a share should the agent get, \ and what makes it "
             r"smaller?", "Chapter four. Insurance against incentives.",
             lit={1987: r"Holmström and Milgrom", 2002: r"Prendergast's puzzle"}, scale=("person", "firm"),
             horizon=("a year",))
        self.formula()
        self.curves()
        self.evidence()

    def formula(self):
        p = load("playit")
        tag = published_tag(r"Holmström and Milgrom, Econometrica 55(2) (1987)", corner=DR, font_size=16)
        with self.voiceover(
            "Friday's contract in the Play it had a formula behind it, from Bengt Holmström and Paul Milgrom in 1987. "
            "<bookmark mark='a'/> Friday is paid a fixed amount plus a share beta of the harvest, which is effort plus "
            "luck. <bookmark mark='b'/> Friday works until the share of one more basket matches the cost of the "
            "effort it takes, so effort is the share divided by c, a number for how quickly effort grows tiring. "
            "<bookmark mark='c'/> The luck Friday carries costs them one half times r, their dislike of risk, times "
            "the share squared, times the variance of the luck. <bookmark mark='d'/> The fixed pay only moves money "
            "between them, so the best share is the one that makes the most for the two together: the harvest, less "
            "the cost of the effort, less the cost of the risk. <bookmark mark='e'/> And that share is one over one "
            "plus r times c times sigma squared. <bookmark mark='f'/> In the Play it, r times c times sigma squared "
            "was a half, so the best share was two-thirds."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.person(2.4, color=FRIDAY), D.certificate(3.0, title="CONTRACT"), buff=1.0), r"the formula behind the game", E.ACCENT),
                B.Panel(MathTex(r"\text{pay} = \alpha + \beta\,(e + \text{luck})", font_size=130), r"a fixed part, and a share $\beta$", PAY),
                B.Panel(MathTex(r"e = \frac{\beta}{c}", font_size=190, color=EFFORT), r"a bigger share, more effort", EFFORT),
                B.Panel(MathTex(r"\tfrac12\, r\, \beta^2 \sigma^2", font_size=180, color=RISK), r"but the luck Friday carries has a cost", RISK),
                B.Panel(B.stack([(r"kept by the two", 3.4, EQ), (r"cost of effort", 1.4, EFFORT), (r"cost of risk", 0.9, RISK)]), r"choose the share that leaves most for both (schematic)", EQ),
                B.Panel(MathTex(r"\beta^* = \frac{1}{1 + r\,c\,\sigma^2}", font_size=170), r"and that share is", E.ACCENT),
                B.Panel(B.donut(2 / 3, PAY, says=r"$\frac{2}{3}$"), rf"with $r c \sigma^2 = {p['r'] * p['c'] * p['sigma'] ** 2:g}$: two-thirds", PAY),
            ], tag=tag)
        self.clear_scene()

    def curves(self):
        t = load("tradeoff")
        sig = np.array(t["sigma"])
        cols = [EFFORT, PAY, RISK]
        names = [r"", r"Friday: \ ", r""]
        ax = plane([0, 10], [0, 1.05], center=LEFT * 2.8 + DOWN * 0.3, x_length=6.4, y_length=4.6,
                   xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.25, 0.5, 0.75, 1], xlabel=r"luck in the harvest, \ "
                   r"$\sigma$ \ (baskets)", ylabel=r"the best share, \ $\beta^*$", font_size=16,
                   xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.2f}")
        a = ax.ax
        cs = VGroup(*[path(ax, sig, cur, color=col, width=3) for cur, col in zip(t["curves"], cols)])
        ls = VGroup(*[label(rf"{nm}$r = {r:g}$", font_size=15, color=col).next_to(a.c2p(10, cur[-1]), RIGHT, buff=0.1)
                      for nm, r, cur, col in zip(names, t["rs"], t["curves"], cols)])
        here = t["here"]
        hd = Dot(a.c2p(5, here["beta_star"]), radius=0.09, color=E.ACCENT)
        hl = label(r"the Play it", font_size=15, color=E.ACCENT).next_to(hd, UR, buff=0.06)
        side = VGroup(
            label(r"no luck: \ give Friday everything, \\ the grove is as good as theirs", font_size=21),
            label(r"more luck, \ or more dislike of it \\ (green: barely minds risk; \ red: minds it a lot): "
                  r"\\ a smaller share, \ more insurance", font_size=21, color=GREY_A),
            label(r"and effort that responds strongly \\ (a small $c$) \ calls for a larger share", font_size=21,
                  color=PAY),
            label(rf"what not seeing effort costs here: \\ {here['agency_cost']:.2f} of the "
                  rf"{here['first_best_surplus']:.0f} baskets a day", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.35)
        tag = agora_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Draw the best share against the luck in the harvest. <bookmark mark='a'/> With no luck at all, the "
            "harvest shows effort exactly, so give Friday everything: Friday pays a fixed rent, and the grove is as "
            "good as theirs. <bookmark mark='b'/> The more luck there is, and the more Friday dislikes it, the "
            "smaller the share, and the more of the luck Crusoe takes on as insurance. Three Fridays: one who barely "
            "minds risk, ours, and one who minds it a great deal. <bookmark mark='c'/> And where effort responds "
            "strongly to pay, a larger share is worth its risk. <bookmark mark='d'/> At the Play it's numbers, not "
            "seeing effort costs a third of everything the two of them could have made."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(cs[1]), FadeIn(ls[1]))
            vo.wait_until("a")
            self.play(FadeIn(side[0]), Indicate(ax.ax.y_axis, color=EFFORT))
            vo.wait_until("b")
            self.play(Create(cs[0]), Create(cs[2]), FadeIn(ls[0]), FadeIn(ls[2]), FadeIn(side[1]), run_time=2)
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(hd, scale=1.5), FadeIn(hl), FadeIn(side[3]))
        self.clear_scene()

    def evidence(self):
        tag = published_tag(r"Prendergast, JEL 37(1) (1999); \ JPE 110(5) (2002)", corner=DR, font_size=16)
        with self.voiceover(
            "This is a clean prediction, and economists went looking for it. <bookmark mark='a'/> Riskier jobs should "
            "have weaker incentives. <bookmark mark='b'/> Canice Prendergast surveyed the studies in 1999. The "
            "evidence is mixed, and it often goes the other way. <bookmark mark='c'/> Outlets in riskier places are "
            "more often franchised, which hands the manager the profit, and executives of volatile firms are often "
            "paid more, not less, on results. <bookmark mark='d'/> In 2002 Prendergast offered an explanation: where "
            "things are uncertain, the principal doesn't know what the agent ought to be doing. "
            "<bookmark mark='e'/> So the principal delegates, and pays on results, because watching the agent's "
            "inputs tells you little there. <bookmark mark='f'/> The trade-off between insurance and incentives is "
            "real, but uncertainty also changes what the principal can watch, and that can outweigh it."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.magnifier(1.4), B.pic("scatter", 2.8), buff=0.9), r"economists went looking for it", E.ACCENT),
                B.Panel(B.plot((lambda x: 0.85 - 0.7 * x, RISK), names=((r"riskier job", 0.85, -0.13, GREY_A), (r"weaker incentives", 0.75, 0.62, RISK))), r"the prediction", RISK),
                B.Panel(B.row(B.named(B.arrow(2.0, RISK), r"sometimes", RISK, 44), B.named(B.arrow(2.6, SIGNAL).flip(), r"often the other way", SIGNAL, 44), buff=1.6), r"1999: the evidence is mixed", GREY_A),
                B.Panel(B.row(B.named(D.restaurant(3.0), r"risky place: franchised", SIGNAL, 40), B.named(D.briefcase(2.2), r"risky firm: paid on results", SIGNAL, 40), buff=1.6), r"more risk, stronger incentives", SIGNAL),
                B.Panel(B.row(D.person(2.4, color=CRUSOE), B.bubble(r"what should you even be doing?", CRUSOE, 46), buff=0.4), r"where things are uncertain, the boss can't say", CRUSOE),
                B.Panel(B.row(B.crossed(B.pic("eye", 2.4)), B.arrow(), D.wheat(2.2), B.coins(4, 1.6), buff=0.8), r"so let them choose, and pay on results", PAY),
                B.Panel(B.row(D.umbrella(2.0), D.scales(2.8), B.coins(5, 1.9), buff=1.0), r"insurance or incentives: real, but not alone", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
