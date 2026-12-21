from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ17.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ refugees, \ learning and large markets", r"What can matching do with data, \ and "
             r"what does it look like when the market is huge?", "Chapter fifteen. Frontier: refugees, learning and "
             "large markets.", lit={2009: r"Kojima and Pathak", 2016: r"Azevedo and Leshno", 2018: r"Bansak et al."},
             scale=("person", "nation", "world"), horizon=("a decade",))
        self.refugees()
        self.cutoffs()
        self.open_q()

    def refugees(self):
        tag = published_tag(r"Bansak et al., Science 359(6373) (2018)", corner=DR, font_size=16)
        def family(col, h=1.9):
            return VGroup(D.person(h, color=col), D.person(h * 0.9, color=col), D.person(h * 0.55, color=col)).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
        with self.voiceover(
            "The newest matching markets learn from data. <bookmark mark='a'/> Refugee families are placed in "
            "towns by rules of thumb and the space available. <bookmark mark='b'/> Yet where a family "
            "lands can decide whether its adults find work. <bookmark mark='c'/> In 2018 Kirk Bansak and colleagues "
            "used past arrivals to learn which kinds of families found work in which places, "
            "<bookmark mark='d'/> and then matched each new family to where it was predicted to do best, within "
            "each place's capacity. <bookmark mark='e'/> Their predicted employment rates were roughly forty to "
            "seventy percent higher, using data from the United States and Switzerland. "
            "<bookmark mark='f'/> These are predictions from past data, not yet the results of an experiment, and a "
            "design must also count what the families themselves want."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.laptop(3.2), B.pic("matching", 2.6), buff=1.2), r"matching markets that learn", E.ACCENT),
                B.Panel(B.row(family(HELD), B.arrow(), D.house(1.8), D.house(1.8), D.house(1.8), buff=0.6), r"families placed wherever there is room", GREY_A),
                B.Panel(B.row(B.named(D.briefcase(2.2), r"here, a job", STABLE, 40), B.named(B.crossed(D.briefcase(2.2)), r"there, none", REJECT, 40), buff=2.4), r"where you land can decide it", HELD),
                B.Panel(B.then(D.spreadsheet(w=3.4, h=2.4), D.gear(1.0, color=MECH), D.briefcase(2.0)), r"learn who found work where", MECH),
                B.Panel(B.row(*[VGroup(family(STABLE, 1.3), D.house(1.7, color=c)).arrange(DOWN, buff=0.3) for c in ("#C9D3E0", SCHOOL, HELD)], buff=1.5), r"match each family to its best place", STABLE),
                B.Panel(B.bars([(100, r"100", r"as placed", GREY_B), (155, r"+40 to 70\%", r"as matched", E.ACCENT)], width=1.8, buff=2.6), r"more predicted to find work", E.ACCENT),
                B.Panel(B.row(family(HELD), B.bubble(r"and what do we want?", HELD, 48), buff=0.5), r"a prediction, not yet an experiment", GREY_A),
            ], tag=tag)
        self.clear_scene()

    def cutoffs(self):
        tag = published_tag(r"Kojima and Pathak, AER 99(3) (2009); \ Azevedo and Leshno, JPE 124(5) (2016)",
                            corner=DR, font_size=16)
        with self.voiceover(
            "The other frontier is size. <bookmark mark='a'/> Fuhito Kojima and Parag Pathak showed in 2009 that in "
            "a very large match, almost nobody on either side can gain by lying. <bookmark mark='b'/> And Eduardo "
            "Azevedo and Jacob Leshno showed in 2016 that a large stable matching can be described by one number "
            "per school: its cutoff. <bookmark mark='c'/> Each student goes to the best school whose cutoff they "
            "clear. <bookmark mark='d'/> Cutoffs rise when a school is popular, just like prices, and they settle "
            "where the places demanded equal the places available. <bookmark mark='e'/> The market without prices "
            "had prices after all, paid in priority rather than money."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.people(60, GREY_B, 0.62, 20, buff=0.1), r"the other frontier is size", E.ACCENT),
                B.Panel(B.people(60, STABLE, 0.62, 20, buff=0.1, lit=tuple(j for j in range(60) if j != 27), other=REJECT), r"in a large match, almost no lie pays", STABLE),
                B.Panel(B.row(*[VGroup(label(t, font_size=64, color=SCHOOL), D.schoolhouse(2.2)).arrange(DOWN, buff=0.3) for t in (r"82", r"67", r"51")], buff=1.6), r"one number per school: its cutoff (an example)", SCHOOL),
                B.Panel(B.row(B.named(D.person(2.0, color=YOU), r"score 70", YOU, 42), B.arrow(), VGroup(label(r"67", font_size=64, color=SCHOOL), D.schoolhouse(2.2)).arrange(DOWN, buff=0.3), buff=0.9), r"go to the best one you clear", WHITE),
                B.Panel(B.plot((lambda x: 0.9 - 0.8 * x, SCHOOL), (lambda x: 0.12 + 0.75 * x, STABLE)), r"cutoffs rise with demand, like prices", E.ACCENT),
                B.Panel(B.row(B.crossed(B.coins(5, 2.4)), B.note_(r"priority", HELD, 64), buff=1.6), r"prices after all, paid in priority", HELD),
            ], tag=tag)
        self.clear_scene()

    def open_q(self):
        with self.voiceover(
            "And the open questions. <bookmark mark='a'/> How should a match learn about people while it places "
            "them, without treating them as experiments? <bookmark mark='b'/> How should fairness, diversity and "
            "priority be written into an algorithm? <bookmark mark='c'/> When should a platform show prices, and "
            "when should it simply match? <bookmark mark='d'/> And how can a design earn the trust of the people "
            "it places?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("matching", 3.0), label("?", font_size=200, color=E.ACCENT), buff=1.0), r"open questions", E.ACCENT),
                B.Panel(B.row(B.people(4, WHITE, 1.7), D.flask(2.6), buff=1.2), r"learn about people without experimenting on them?", WHITE),
                B.Panel(B.row(D.scales(3.2), D.laptop(3.2), buff=1.2), r"how do you write fairness into code?", SCHOOL),
                B.Panel(B.row(D.price_tag("$", 2.6), label(r"or", font_size=70), B.pic("matching", 2.6), buff=1.0), r"show a price, or just match?", MECH),
                B.Panel(B.row(B.people(5, STABLE, 1.6), B.pic("shield_check", 2.4), buff=1.0), r"how does a design earn trust?", STABLE),
            ])
        self.clear_scene()
