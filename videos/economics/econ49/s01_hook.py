from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ49.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.parking()
        self.sum()
        self.question()
        self.title()

    def parking(self):
        T = tables.BECKER_1968.data
        head = label(r"New York, \ the 1960s", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.6)
        opts = VGroup()
        for t_, sub, col in ((r"the car park", r"a sure cost, \\ paid every time", REGULAR),
                             (r"the street", r"free, \ unless a warden \\ comes by: \ then a fine", FINE)):
            box = RoundedRectangle(width=4.6, height=1.9, corner_radius=0.14, stroke_color=col, stroke_width=2.4,
                                   fill_color=col, fill_opacity=0.08)
            txt = VGroup(label(t_, font_size=28, color=col), label(sub, font_size=19, color=GREY_A)).arrange(
                DOWN, buff=0.18).move_to(box)
            opts.add(VGroup(box, txt))
        opts.arrange(RIGHT, buff=1.2).move_to(UP * 0.6)
        vs = label(r"or", font_size=24, color=GREY_B).move_to(opts)
        who = VGroup(label(r"Gary Becker, \ late for a student's oral examination at Columbia", font_size=22,
                           color=WHITE),
                     label(r"Columbia had no faculty parking", font_size=18, color=GREY_A)).arrange(DOWN, buff=0.15)
        who.next_to(opts, DOWN, buff=0.7)
        weigh = VGroup(*[label(t_, font_size=20, color=c_) for t_, c_ in (
            (r"the chance of a ticket", CHANCE), (r"$\times$ \ the fine", FINE),
            (r"against \ the price of the car park", REGULAR))]).arrange(RIGHT, buff=0.3)
        weigh.next_to(opts, DOWN, buff=0.35)
        who.next_to(weigh, DOWN, buff=0.45)
        res = label(r"he parked in the street, \ and was not ticketed", font_size=22, color=GAIN).next_to(who, DOWN,
                                                                                                       buff=0.35)
        city = label(r"and the city? \ how often to check the cars, \ how large to make the fine", font_size=21,
                     color=E.ACCENT).next_to(res, DOWN, buff=0.3)
        tag = published_tag(tables.BECKER_1968.tag, corner=DR, font_size=11)
        with self.voiceover(
            "Some time in the 1960s, an economist was driving to Columbia University in New York, late for the oral "
            "examination of a student in economic theory. <bookmark mark='a'/> Columbia had no parking for its "
            "teachers. He had two choices. <bookmark mark='b'/> A car park, which cost money for certain. <bookmark "
            "mark='c'/> Or the street, which was illegal and free, unless a warden came by and wrote a ticket. "
            "<bookmark mark='d'/> There was no time to think about it for long. He weighed the chance of a ticket, "
            "the size of the fine, and the price of the car park, and parked in the street. <bookmark mark='e'/> He "
            "was not ticketed. The economist was Gary Becker. <bookmark mark='f'/> On the walk to the examination "
            "room, he said later, it occurred to him that the city had probably made a similar calculation, in "
            "deciding how often to check "
            "the cars and how large to make the fine. His paper, Crime and Punishment: An Economic Approach, "
            f"appeared in {T['paper']}."
        ) as vo:
            B.meanwhile(self, vo, "a", B.pair(D.car(), B.pic("clock"), h=2.8, w=4.4),
                        r"an economist, late, looking for a place to park", also=(FadeIn(head), FadeIn(tag)))
            self.play(FadeIn(who, shift=UP * 0.1))
            vo.wait_until("b")
            self.play(FadeIn(opts[0], shift=UP * 0.1))
            vo.wait_until("c")
            self.play(FadeIn(vs), FadeIn(opts[1], shift=UP * 0.1))
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(w_, shift=UP * 0.1) for w_ in weigh], lag_ratio=0.5), run_time=2.0)
            self.play(Indicate(opts[1], color=WHITE, scale_factor=1.04), opts[0].animate.set_opacity(0.35))
            vo.wait_until("e")
            self.play(FadeIn(res, shift=UP * 0.1))
            vo.wait_until("f")
            self.play(FadeIn(city, shift=UP * 0.1))
        self.clear_scene()

    def sum(self):
        with self.voiceover(
            "The arithmetic is short. <bookmark mark='a'/> Park in the street if the chance of a ticket times the "
            "fine is less than the price of the car park. <bookmark mark='b'/> Say a warden comes one day in ten "
            "and the fine is thirty dollars: an expected cost of three dollars. <bookmark mark='c'/> If the car park "
            "costs five, the street is cheaper, for anyone who does not mind the risk. <bookmark mark='d'/> Becker's "
            "claim was that the same arithmetic, the gain from an act against the chance and size of a penalty, "
            "applies to theft, to cheating on taxes and to speeding, and that most offenders are not different "
            "kinds of people, just people facing different prices."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.car(3.0, color=YOU), D.calculator(1.9), buff=1.0), r"the arithmetic is short", E.ACCENT),
                B.Panel(B.row(B.named(B.row(B.pic("dice", 1.5), label(r"$\times$", font_size=80), D.certificate(1.9, title="FINE"), buff=0.3), r"chance $\times$ fine", FINE, 48), label(r"$<$", font_size=140), B.named(D.coin(0.8), r"the car park", GREY_A, 48), buff=1.0), r"then park in the street", YOU),
                B.Panel(MathTex(r"\tfrac{1}{10} \times \$30 = \$3", font_size=190, color=FINE), r"a warden one day in ten, a thirty-dollar fine", FINE),
                B.Panel(B.bars([(3, r"\$3", r"the street", GAIN), (5, r"\$5", r"the car park", GREY_B)], width=1.8, buff=2.8), r"the street is cheaper, if you don't mind risk", GAIN),
                B.Panel(B.row(B.named(B.crossed(D.shop(1.9)), r"theft", CRIME, 46), B.named(D.calculator(1.7), r"tax", FINE, 46), B.named(D.race_car(2.8), r"speeding", CHANCE, 46), buff=1.1), r"Becker: not different people, just different prices", CRIME),
            ])
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "Becker spent the next thirty years applying the model of choice under constraint to things economists "
            "had left to others, <bookmark mark='n'/> and won the Nobel prize for it in 1992. This part's question: "
            "how far can that model be pushed into the rest of life? <bookmark mark='a'/> To crime: do penalties "
            "deter, and how would we know? <bookmark mark='b'/> To the family: the use of time, marriage, how many "
            "children and who decides. <bookmark mark='c'/> To schools and health. <bookmark mark='d'/> And to "
            "addiction, where the model is most strained, and where its critics say it breaks."
        ) as vo:
            B.storyboard(self, vo, "nabcd", [
                B.Panel(B.row(D.person(2.4), B.arrow(), D.scales(2.6), buff=1.0), r"Becker took the model of choice where few had", E.ACCENT),
                B.Panel(B.row(D.trophy(2.4), label(r"1992", font_size=150, color=E.ACCENT), buff=0.9), r"and won the Nobel prize. how far can it go?", E.ACCENT),
                B.Panel(B.row(D.gavel(2.2), B.pic("lock", 1.9), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"crime: do penalties deter?", CRIME),
                B.Panel(B.row(D.house(2.6), B.people(2, WOMEN, 1.8), B.people(3, CHILD, 0.9), buff=0.6, edge=DOWN), r"the family: time, marriage, children, and who decides", WOMEN),
                B.Panel(B.row(D.schoolhouse(2.4), D.stethoscope(2.2), buff=1.4), r"schools, and health", SCHOOL),
                B.Panel(B.row(B.pic("repeat", 2.2), D.bottle(2.4, DRUG), B.pic("chain_break", 1.8), buff=1.0), r"and addiction, where critics say it breaks", DRUG),
            ])
        self.clear_scene()

    def title(self):
        F = load("film")
        mini = plane([1950, 2023], [0, 1], x_length=4.2, y_length=1.4)
        v = np.array(F["v"])
        v = (v - v.min()) / (v.max() - v.min())
        logo = path(mini, F["t"], v, CHILD, 2.6, smooth=False)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 49 \ $\cdot$ \ The Economic Approach", font_size=34, color=E.ACCENT)
        VGroup(logo, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part forty-nine: the economic approach."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
