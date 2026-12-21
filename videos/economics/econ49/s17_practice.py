from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ49.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 15, r"In practice: \ crime, \ schools and health", r"Who uses these ideas, and how?",
             "Chapter fifteen. In practice: crime, schools and health.", lit={1995: r"DiIulio"},
             scale=("city", "nation"), horizon=("a year", "a decade"))
        self.people()
        self.called()

    def people(self):
        with self.voiceover(
            "Who uses the economic approach to everyday life? <bookmark mark='a'/> Police chiefs and city "
            "budgets, deciding how many officers to hire and where to send them, with estimates like those of "
            "chapter three. <bookmark mark='b'/> Sentencing commissions and parole boards, weighing the certainty "
            "of punishment against its length, and the cost of a year in prison. <bookmark mark='c'/> School "
            "districts, choosing class sizes, hiring and paying teachers, and running lotteries for places that "
            "double as experiments. <bookmark mark='d'/> Health systems and insurers, setting co-payments, "
            "reviewing hospital mergers and negotiating drug prices. <bookmark mark='e'/> And welfare offices and "
            "statisticians, deciding whom a benefit should be paid to, the lesson of chapter seven."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.briefcase(2.4), D.scales(2.4), buff=1.0), r"who uses this?", E.ACCENT),
                B.Panel(B.row(B.people(5, POLICE, 1.4), B.city(3.2), label("?", font_size=150, color=E.ACCENT), buff=0.8), r"how many police, and where?", POLICE),
                B.Panel(B.row(D.gavel(1.9), B.named(B.pic("dice", 1.6), r"certain?", CHANCE, 46), label(r"or", font_size=60), B.named(B.pic("hourglass", 1.6), r"long?", CRIME, 46), buff=0.8), r"what sort of sentence?", CRIME),
                B.Panel(B.row(D.schoolhouse(2.2), D.chalkboard(2.2), B.pic("dice", 1.6), buff=0.9), r"class sizes, teachers' pay, lotteries for places", SCHOOL),
                B.Panel(B.row(D.hospital(2.4), D.price_tag("$", 1.7), D.vial(1.8), buff=0.9), r"co-payments, mergers, the price of drugs", HEALTH),
                B.Panel(B.row(D.note_bill(2.2), B.arrow(), D.person(2.0, color=MEN), label(r"or", font_size=60), D.person(2.0, color=WOMEN), buff=0.7), r"and whom should a benefit be paid to?", WOMEN),
            ])
        self.clear_scene()

    def called(self):
        c = calls.CALLS["diiulio_1995"]
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=18)
        cc.move_to(UP * 1.5)
        ax = plane([1989, 2011], [0, 160], center=DOWN * 2.0 + LEFT * 0.8, x_length=7.6, y_length=2.6,
                   xticks=[1990, 1995, 2000, 2005, 2010], yticks=[0, 50, 100, 150], xfmt=lambda x: f"{x:.0f}",
                   yfmt=lambda x: f"{x:.0f}", font_size=12)
        yl = label(r"juvenile arrests for violent crime, \ rate, \ 1994 = 100", font_size=13,
                   color=GREY_A).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        pred = DashedLine(ax.ax.c2p(1995, 100), ax.ax.c2p(2010, 150), color=LOSS, stroke_width=2.4)
        pred_l = label(r"the forecast: \ up \ (schematic)", font_size=13, color=LOSS).next_to(
            ax.ax.c2p(2010, 150), LEFT, buff=0.1)
        p94 = dot(ax, 1994, 100, WHITE, 0.07)
        p04 = dot(ax, 2004, 50, GAIN, 0.07)
        act = DashedLine(ax.ax.c2p(1994, 100), ax.ax.c2p(2004, 50), color=GAIN, stroke_width=2.4)
        act_l = label(r"2004: \ half", font_size=13, color=GAIN).next_to(p04, DOWN, buff=0.1)
        cap = label(r"two points from OJJDP's \\ bulletins; \ the path \\ between them is not \\ drawn from data",
                    font_size=12, color=GREY_A).next_to(ax, RIGHT, buff=0.35)
        tag = published_tag(r"DiIulio, \ The Weekly Standard (1995); \ OJJDP bulletins", corner=DL, font_size=11)
        with self.voiceover(
            "Called it? A forecast about crime. <bookmark mark='a'/> In November 1995 the political scientist John "
            "DiIulio warned of a coming wave of juvenile super-predators: some two hundred and seventy thousand more "
            "young predators on American streets by 2010 than in 1990. The projection rested on the number of boys "
            "who would be teenagers and on the rise in youth violence of the early 1990s. <bookmark mark='b'/> "
            "What happened: juvenile violence had already turned. <bookmark mark='c'/> By 2004 the arrest rate of "
            "juveniles for violent crime was half its 1994 peak. <bookmark mark='d'/> The verdict: wrong. DiIulio "
            "later said so himself, but by then most states had passed laws making it easier to try children as "
            "adults. A forecast that extrapolates a trend, without a model of why people offend, is a forecast of "
            "the past."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1][0]), FadeIn(cc.left), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(ax), FadeIn(yl), FadeIn(p94), run_time=1.0)
            self.play(Create(pred), FadeIn(pred_l), run_time=1.5)
            vo.wait_until("b")
            self.play(FadeIn(cc.right))
            vo.wait_until("c")
            self.play(Create(act), FadeIn(p04), FadeIn(act_l), FadeIn(cap), run_time=1.5)
            vo.wait_until("d")
            self.play(FadeIn(cc.stamp, scale=1.3))
        self.clear_scene()
