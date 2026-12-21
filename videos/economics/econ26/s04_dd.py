from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ26.common import *  # noqa: F403


class DD(VoiceoverScene):
    def construct(self):
        card(self, 3, r"Diamond and Dybvig", r"Why does a bank make everyone better off, \ and how?",
             "Chapter three. Diamond and Dybvig.", lit={1983: r"Diamond and Dybvig", 2022: r"the Nobel prize"},
             scale=("firm",), horizon=("a year",))
        self.setup_()
        self.contract()

    def setup_(self):
        d = load("dd")
        tag = published_tag(r"Diamond and Dybvig, JPE 91(3) (1983): \ 401--419", corner=DR, font_size=16)
        with self.voiceover(
            "Douglas Diamond and Philip Dybvig wrote the model in 1983; it won them a share of the Nobel prize in "
            "2022. <bookmark mark='a'/> There are three dates, and each person starts with one unit. "
            f"<bookmark mark='b'/> A share of them, here a quarter, will turn out to need their money early, at date "
            "one. The rest can wait. <bookmark mark='c'/> Nobody knows in advance which they will be, and nobody can "
            f"prove their type to anyone else. <bookmark mark='d'/> The only investment pays {d['R']:g} if it is held "
            "to date two, but only one if it is cut short. <bookmark mark='e'/> On their own, people get one if they "
            "turn out impatient, and one and a half if patient. That is a gamble on their own type, and people "
            "who dislike risk would pay to insure it."
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.then(*[B.named(person(1.7, color=c), t, c, 38) for c, t in ((GREY_A, r"date 0"), (RUN, r"date 1"), (STAY, r"date 2"))], buff=0.8), r"three dates, one unit each", E.ACCENT),
                B.Panel(B.row(*[person(2.2, color=RUN if k == 0 else STAY) for k in range(4)], buff=0.6), r"one in four will need it early", RUN),
                B.Panel(B.row(*[VGroup(person(1.8, color=GREY_B), label("?", font_size=80, color=E.ACCENT)).arrange(UP, buff=0.25) for _ in range(4)], buff=0.8), r"nobody knows which one they are", GREY_A),
                B.Panel(B.bars([(1, r"1", r"cut short at date 1", RUN), (d["R"], f"{d['R']:g}", r"held to date 2", STAY)], buff=2.6, width=1.6), r"the investment takes patience", LOAN),
                B.Panel(B.row(B.pic("dice", 2.4), B.named(B.coins(2, 1.1, color=RUN), r"1 if impatient", RUN, 38), B.named(B.coins(3, 1.7, color=STAY), rf"{d['R']:g} if patient", STAY, 38), buff=1.1), r"alone, it is a gamble on yourself", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def contract(self):
        d = load("dd")
        tag = island_tag(corner=DR, font_size=16)
        with self.voiceover(
            "A bank can provide that insurance. <bookmark mark='a'/> Choose what to pay at each date to maximize "
            "expected utility, given that whatever is paid early must come from investments cut short. "
            "<bookmark mark='b'/> The first-order condition says the marginal utility of early consumption equals "
            "R times that of late. With constant relative risk aversion, the solution is in closed form. "
            f"<bookmark mark='c'/> With a risk aversion of two, the bank pays {d['c1']:.2f} to anyone who withdraws "
            f"early and {d['c2']:.2f} to anyone who waits: more than one for the impatient, less than one and a half "
            "for the patient. <bookmark mark='d'/> That is a demand deposit. <bookmark mark='e'/> It makes everyone "
            "better off, provided only the impatient withdraw early. And that proviso is the whole problem."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(D.bank_building(3.6), r"a bank can insure you against yourself", DEPOSIT),
                B.Panel(MathTex(r"\max\; t\,u(c_1) + (1-t)\,u(c_2)\\[0.25em] t\,c_1 + (1-t)\,\frac{c_2}{R} = 1", font_size=76), r"what to pay early, what to pay late", WHITE),
                B.Panel(MathTex(r"u'(c_1) = R\,u'(c_2)\\[0.25em] c_1 = \frac{1}{t + (1-t)R^{1/\gamma - 1}}", font_size=76, color=DEPOSIT), r"balance the two at the margin", DEPOSIT),
                B.Panel(B.row(B.bars([(1, r"1", r"alone, early", GREY_B), (d["c1"], f"{d['c1']:.2f}", r"bank, early", RUN)], height=2.7, width=1.3), B.bars([(d["R"], f"{d['R']:g}", r"alone, late", GREY_B), (d["c2"], f"{d['c2']:.2f}", r"bank, late", STAY)], height=2.7 * d["R"] / d["c1"], width=1.3), buff=1.8, edge=DOWN), r"more for the unlucky, a little less for the rest", E.ACCENT),
                B.Panel(B.row(D.phone(2.8), B.coins(5, 2.4)), r"that is a bank account: take it whenever", STAY),
                B.Panel(B.row(*[person(2.2, color=RUN if k == 0 else GREY_D) for k in range(4)], buff=0.6), r"if only the impatient come early", RUN),
            ], tag=tag)
        self.clear_scene()
