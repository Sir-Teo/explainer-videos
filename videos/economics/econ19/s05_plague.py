from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ19.common import *  # noqa: F403


class Plague(VoiceoverScene):
    def construct(self):
        card(self, 4, r"The Black Death as an experiment", r"What happens to wages when nearly half the workers die?",
             "Chapter four. The Black Death as an experiment.",
             lit={1348: r"the plague reaches England", 1351: r"the Statute of Labourers", 1381: r"the Peasants' Revolt"},
             scale=("nation",), horizon=("a century",))
        self.series()
        self.lessons()

    def series(self):
        b = load("plague")
        t = np.array(b["years"], float)
        top = plane([1300, 1700], [0, 6000], center=UP * 1.35 + LEFT * 0.7, x_length=10.4, y_length=2.3,
                    xticks=[1300, 1400, 1500, 1600, 1700], yticks=[0, 2000, 4000, 6000],
                    ylabel=r"England's population, \ thousands", xfmt=lambda v: f"{v:.0f}",
                    yfmt=lambda v: f"{v:,.0f}".replace(",", "{,}"), font_size=16)
        bot = plane([1300, 1700], [0, 80], center=DOWN * 1.85 + LEFT * 0.7, x_length=10.4, y_length=2.3,
                    xticks=[1300, 1400, 1500, 1600, 1700], yticks=[0, 20, 40, 60, 80],
                    ylabel=r"real wages, \ 1900 = 100", xfmt=lambda v: f"{v:.0f}", font_size=16)
        cp = path(top, t, b["pop"], color=POP, width=3.5, smooth=False)
        cw = path(bot, t, b["wage"], color=WAGE, width=3.5, smooth=False)
        band = VGroup(*[Rectangle(width=max(abs(a.ax.c2p(1351, 0)[0] - a.ax.c2p(1348, 0)[0]), 0.06), height=2.3,
                                  stroke_width=0, fill_color=DEATH, fill_opacity=0.3).move_to(
            [(a.ax.c2p(1348, 0)[0] + a.ax.c2p(1351, 0)[0]) / 2, a.ax.get_center()[1], 0]) for a in (top, bot)])
        k = b["key"]
        n1 = label(rf"1348--51: \ {k['1348']['pop'] / 1000:.1f} \ million \ $\to$ \ {k['1351']['pop'] / 1000:.1f}: \ "
                   rf"{100 * b['drop']:.0f}\% die", font_size=19, color=POP).move_to(top.ax.c2p(1490, 5300))
        n2 = label(rf"real wages: \ $\times${b['wage_x_1400']:.1f} by 1400, \ $\times${b['wage_x_1450']:.1f} by 1450",
                   font_size=19, color=WAGE).move_to(bot.ax.c2p(1610, 70))
        n3 = label(rf"by 1650: \ {k['1650']['pop'] / 1000:.1f} \ million, \ and wages back to {k['1650']['wage']:.0f}",
                   font_size=19, color=GREY_A).move_to(bot.ax.c2p(1560, 14))
        src = data_tag(data.cite("millennium"), corner=DR, font_size=12)
        with self.voiceover(
            "In the summer of 1348 the plague reached England. <bookmark mark='a'/> Within three years, by the "
            f"estimates in the Bank of England's dataset, the population fell from about {k['1348']['pop'] / 1000:.1f} "
            f"million to {k['1351']['pop'] / 1000:.1f} million: {100 * b['drop']:.0f} percent of the people died. "
            "Later outbreaks kept it falling for a century. <bookmark mark='b'/> Nothing else had changed: the land, "
            "the tools, the crops. So Malthus's model makes a sharp prediction, and it came true. Real wages rose to "
            f"about {b['wage_x_1400']:.1f} times their level of 1348 by 1400, and {b['wage_x_1450']:.1f} times by 1450. "
            "<bookmark mark='c'/> Then the reversal. As the population recovered, reaching about "
            f"{k['1650']['pop'] / 1000:.1f} million by 1650, wages fell back to where they had been before the plague. "
            "The mechanism ran backwards and then forwards again, over three centuries."
        ) as vo:
            self.play(FadeIn(top), FadeIn(src), FadeIn(band))
            vo.wait_until("a")
            self.play(Create(cp), run_time=3, rate_func=linear)
            self.play(FadeIn(n1))
            vo.wait_until("b")
            self.play(FadeIn(bot), Create(cw), run_time=3, rate_func=linear)
            self.play(FadeIn(n2))
            vo.wait_until("c")
            self.play(FadeIn(n3))
        self.clear_scene()

    def lessons(self):
        tag = published_tag(r"Voigtländer and Voth, RES 80(2) (2013)", corner=DR, font_size=16)
        with self.voiceover(
            "The plague also showed who gained and who resisted. <bookmark mark='a'/> Landlords and employers tried "
            "to hold wages down by law: the Statute of Labourers of 1351 capped them at their old levels. "
            "<bookmark mark='b'/> The cap failed, and in 1381 the Peasants' Revolt rose partly against such rules. "
            "<bookmark mark='c'/> For the survivors, the fifteenth century was a golden age of labour, with more "
            "meat, more ale and better clothes. <bookmark mark='d'/> In north-western Europe part of the gain stuck: "
            "more people lived in towns, married later, and kept wages higher. <bookmark mark='e'/> Nico Voigtländer "
            "and Joachim Voth argued that plague, war and towns, the three horsemen of riches, kept Europe richer "
            "than its technology alone would allow. <bookmark mark='f'/> But not out of the trap. By 1650, English "
            "wages were back to about their level of 1300."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.named(D.person(2.4, color=GDP), r"landlord", GDP, 46), label(r"vs", font_size=70), B.named(D.person(2.4, color=WAGE), r"labourer", WAGE, 46), buff=1.4), r"who gained, and who resisted?", E.ACCENT),
                B.Panel(B.row(D.gavel(2.2), label(r"1351", font_size=130), B.coins(4, 1.5), B.pic("lock", 1.5), buff=0.7), r"a law to cap wages at their old level", DEATH),
                B.Panel(B.row(B.crossed(D.certificate(2.6, title="LABOURERS")), B.people(8, WAGE, 1.1, 4), label(r"1381", font_size=120, color=DEATH), buff=0.8), r"it failed, and helped set off a revolt", DEATH),
                B.Panel(B.row(D.cow(2.2), D.barrel(1.7), D.tshirt(1.7, WAGE), buff=1.1), r"for survivors, a golden age: meat, ale, clothes", WAGE),
                B.Panel(B.row(*[B.named(m, t, UK, 44) for m, t in ((B.city(2.6), r"towns"), (B.pic("ring", 1.7), r"later marriage"), (B.coins(5, 1.7), r"higher wages"))], buff=1.2), r"in the north-west, part of it stuck", UK),
                B.Panel(B.row(*[B.note_(t, DEATH, 60, 3.0) for t in (r"plague", r"war", r"towns")], B.pic("horse", 1.9), buff=0.4), r"the three horsemen of riches", DEATH),
                B.Panel(B.plot((lambda x: 0.3 + 2.2 * x if x < 0.25 else 0.85 if x < 0.4 else 0.85 - 0.55 * min(1, (x - 0.4) / 0.5), WAGE), (lambda x: 0.3, GREY_D), names=((r"1300", 0.0, -0.13, GREY_A), (r"1650", 0.93, -0.13, GREY_A))), r"but not out of the trap (schematic)", WAGE),
            ], tag=tag)
        self.clear_scene()
