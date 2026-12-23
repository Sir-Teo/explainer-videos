from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ18.common import *  # noqa: F403

WHO = ("ana", "bo", "chidi", "dara", "friday")


class Median(VoiceoverScene):
    def construct(self):
        card(self, 4, r"Ways out: \ single peaks and May's theorem", r"When can majority rule be trusted?",
             "Chapter four. Ways out: single peaks and May's theorem.",
             lit={1948: r"Black", 1952: r"May", 1957: r"Downs"}, scale=("community", "nation"), horizon=("a year",))
        self.line()
        self.downs()
        self.may()

    def line(self):
        sp = load("peaks")
        nl = NumberLine(x_range=[0, 10, 1], length=11.0, include_numbers=True, font_size=22, color=GREY_B).move_to(
            UP * 0.35)
        nl.wide_shot = True         # five people and one line: the median is read off all of them
        head = label(r"five islanders' ideal size for the new granary, \ in hundreds of baskets", font_size=30,
                     color=E.ACCENT).to_edge(UP, buff=0.4)
        dots = VGroup()
        for k, x in zip(WHO, sp["peaks"]):
            c = color_of(k)
            dots.add(VGroup(Dot(nl.n2p(x), radius=0.12, color=c), islander(k, 0.55).next_to(nl.n2p(x), UP, buff=0.25)))
        rows = VGroup(
            label(r"each prefers sizes nearer their own: \ a single peak", font_size=29),
            label(r"3 against 5: \ the three whose peaks are 3 or below vote 3; \ 3 wins, \ 3 to 2", font_size=29,
                  color=WELF),
            label(rf"the median, \ {sp['median']:.0f}, \ beats every other size: \ the Condorcet winner",
                  font_size=30, color=E.ACCENT),
            label(rf"not the average, \ {sp['mean']:.1f}: \ the two who want a big granary can't pull it their way",
                  font_size=28, color=GREY_A),
        ).arrange(DOWN, buff=0.2).next_to(nl, DOWN, buff=0.5)
        med = VGroup(DashedLine(nl.n2p(sp["median"]) + DOWN * 0.3, nl.n2p(sp["median"]) + UP * 1.6, color=E.ACCENT,
                                stroke_width=3),
                     label(r"median", font_size=28, color=E.ACCENT).next_to(nl.n2p(sp["median"]) + UP * 1.6, UP,
                                                                           buff=0.05))
        tag = published_tag(r"Black, JPE 56(1) (1948)", corner=DR, font_size=13)
        with self.voiceover(
            "The first way out restricts what people may want. Five islanders are deciding how big to build a new "
            "granary, and each has an ideal size. <bookmark mark='a'/> Each prefers sizes nearer their own ideal: "
            "their preferences have a single peak, on a line. <bookmark mark='b'/> Put three hundred baskets against "
            "five hundred. The three islanders whose ideals are three or below prefer three, and three wins. "
            "<bookmark mark='c'/> In fact the median ideal, three, beats every other size in a straight vote. "
            "Duncan Black proved in 1948 that with single-peaked preferences, the median voter's favourite is a "
            "Condorcet winner, and majority rule never cycles. <bookmark mark='d'/> Notice that it is the median, not "
            "the average of four point four: the two who want a much bigger granary cannot pull the outcome their "
            "way, however much they want it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(nl), FadeIn(dots), FadeIn(tag))
            for mk, r in zip("abcd", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
                if mk == "c":
                    self.play(Create(med[0]), FadeIn(med[1]))
        self.clear_scene()

    def downs(self):
        tag = published_tag(r"Downs, \emph{An Economic Theory of Democracy} (1957)", corner=DR, font_size=16)
        with self.voiceover(
            "In 1957 Anthony Downs turned the result into a theory of elections. <bookmark mark='a'/> Two parties "
            "compete for votes along a single line from left to right. <bookmark mark='b'/> Each moves toward the "
            "median voter, because that is where the majority is. <bookmark mark='c'/> So their platforms converge, "
            "and the median voter decides. <bookmark mark='d'/> The escape is narrow, though. If politics has two "
            "dimensions, taxes and, say, immigration, single peaks no longer guarantee a winner, and the cycles come "
            "back. <bookmark mark='e'/> And real parties also answer to activists, donors and primary voters, as "
            "part forty-seven explores."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.book(2.2), label(r"1957", font_size=130, color=E.ACCENT), buff=1.0), r"Anthony Downs: a theory of elections", E.ACCENT),
                B.Panel(VGroup(Line(LEFT * 5, RIGHT * 5, stroke_width=9, color=GREY_C), label(r"left", font_size=48, color=GREY_B).move_to([-5, -0.7, 0]), label(r"right", font_size=48, color=GREY_B).move_to([5, -0.7, 0]), D.person(1.5, color=VOTE["B"]).move_to([-3.6, 1.0, 0]), D.person(1.5, color=VOTE["C"]).move_to([3.6, 1.0, 0])), r"two parties on one line", GREY_A),
                B.Panel(VGroup(Line(LEFT * 5, RIGHT * 5, stroke_width=9, color=GREY_C), Dot(ORIGIN, radius=0.2, color=WELF), D.person(1.5, color=VOTE["B"]).move_to([-2.2, 1.0, 0]), D.person(1.5, color=VOTE["C"]).move_to([2.2, 1.0, 0]), Arrow([-1.4, 0.7, 0], [-0.2, 0.7, 0], buff=0, stroke_width=9, color=VOTE["B"]), Arrow([1.4, 0.7, 0], [0.2, 0.7, 0], buff=0, stroke_width=9, color=VOTE["C"])), r"each moves to where the majority is", WELF),
                B.Panel(VGroup(Line(LEFT * 5, RIGHT * 5, stroke_width=9, color=GREY_C), Dot(ORIGIN, radius=0.2, color=WELF), D.person(1.5, color=VOTE["B"]).move_to([-0.8, 1.0, 0]), D.person(1.5, color=VOTE["C"]).move_to([0.8, 1.0, 0])), r"and the median voter decides", WELF),
                B.Panel(VGroup(B.frame_(5.6, 3.4), *[Dot([x, y, 0], radius=0.17, color=c) for x, y, c in ((1.2, 2.6, VOTE["A"]), (4.4, 2.2, VOTE["B"]), (2.8, 0.7, VOTE["C"]))], CurvedArrow([1.4, 2.8, 0], [4.2, 2.5, 0], angle=-0.6, color=CYCLE, stroke_width=7), CurvedArrow([4.4, 1.9, 0], [3.1, 0.6, 0], angle=-0.6, color=CYCLE, stroke_width=7), CurvedArrow([2.5, 0.7, 0], [1.2, 2.3, 0], angle=-0.6, color=CYCLE, stroke_width=7)), r"with two issues, the cycles come back", CYCLE),
                B.Panel(B.row(D.capitol(2.6), B.arrow(1.4).flip(), B.named(B.coins(5, 2.0), r"donors", GREY_A, 40), B.named(B.people(3, GREY_A, 1.4), r"activists", GREY_A, 40), buff=0.8), r"and real parties answer to others too", GREY_B),
            ], tag=tag)
        self.clear_scene()

    def may(self):
        tag = published_tag(r"May, Econometrica 20(4) (1952)", corner=DR, font_size=16)
        def ballot(order, h=2.6):
            slip = RoundedRectangle(width=1.5, height=0.62 * len(order) + 0.3, corner_radius=0.08, stroke_width=0, fill_color="#EEF1F6", fill_opacity=1)
            rows = VGroup(*[VGroup(RoundedRectangle(width=1.2, height=0.5, corner_radius=0.08, stroke_width=0, fill_color=VOTE[o], fill_opacity=1),
                                   label(o, font_size=34, color=BLACK)) for o in order]).arrange(DOWN, buff=0.12)
            g = VGroup(slip, rows.move_to(slip))
            return g.scale(h / g.height)
        
        def chip(o, h=1.3):
            return B.note_(o, VOTE[o], 80, 1.3).set(height=h)
        with self.voiceover(
            "With only two options, the picture is clean. <bookmark mark='a'/> Ask for three things. The rule "
            "should be anonymous, counting every voter the same. <bookmark mark='b'/> It should be neutral, treating "
            "the two options the same. <bookmark mark='c'/> And it should be positively responsive: one more vote "
            "for x never hurts x, and breaks a tie in its favour. <bookmark mark='d'/> Kenneth May proved in 1952 "
            "that simple majority rule is the only rule with all three. Between two options, majority rule is not "
            "one choice among many; it is the fair one."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(chip("A", 1.9), label(r"or", font_size=80), chip("B", 1.9), buff=0.9), r"with only two options, it is clean", E.ACCENT),
                B.Panel(B.row(*[VGroup(D.person(1.5, color=c), label("1", font_size=70, color=RULE)).arrange(DOWN, buff=0.2) for c in (ANA, BO, DARA, FRIDAY)], buff=0.9), r"anonymous: every voter counts the same", RULE),
                B.Panel(B.row(chip("A", 1.6), label("=", font_size=130), chip("B", 1.6), buff=0.8), r"neutral: both options count the same", RULE),
                B.Panel(B.row(B.stack([(r"", 5, VOTE["A"]), (r"$+1$ vote", 1, WHITE)], height=2.8, width=1.4), B.stack([("", 5, VOTE["B"])], height=2.33, width=1.4), buff=0.8, edge=DOWN), r"responsive: one more vote breaks a tie", RULE),
                B.Panel(B.row(B.people(9, WELF, 1.4, 9, lit=(0, 1, 2, 3, 4), other=GREY_C), buff=1), r"May, 1952: only majority rule has all three", WELF),
            ], tag=tag)
        self.clear_scene()
