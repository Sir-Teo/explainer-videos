from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ17.common import *  # noqa: F403


class Schools(VoiceoverScene):
    def construct(self):
        card(self, 8, r"School choice", r"How should a city give out places at its public schools?",
             "Chapter eight. School choice.",
             lit={2003: r"Abdulkadiroğlu and Sönmez", 2004: r"New York's new match", 2017: r"Chen and Kesten"},
             scale=("city", "nation"), horizon=("a year",))
        self.boston()
        self.newyork()
        self.china()

    def boston(self):
        tag = published_tag(r"Abdulkadiroğlu and Sönmez, AER 93(3) (2003)", corner=DR, font_size=16)
        with self.voiceover(
            "School places are the largest matching market most people ever meet. <bookmark mark='a'/> In 2003 "
            "Atila Abdulkadiroğlu and Tayfun Sönmez looked at how American cities were giving them out. "
            "<bookmark mark='b'/> Many used the Boston rule from Play it, which tries to give as many families as "
            "possible their first choice. That sounds good. <bookmark mark='c'/> But as you found, listing a "
            "popular school first and missing it can cost you your second choice as well. "
            "<bookmark mark='d'/> So families who understood the game listed safer schools first, and families who "
            "did not paid for their honesty. <bookmark mark='e'/> They proposed deferred acceptance with students "
            "asking: the truth is safe, and no student loses a place to someone with a weaker claim to it. "
            "<bookmark mark='f'/> Boston adopted it, and other cities followed."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(*[D.schoolhouse(2.4) for _ in range(4)], buff=0.6), r"the biggest match most of us meet", SCHOOL),
                B.Panel(B.row(D.schoolhouse(2.8), D.magnifier(1.1), buff=1.0), r"2003: two economists look at the rules", E.ACCENT),
                B.Panel(B.row(D.trophy(2.4), B.note_(r"most first choices", SCHOOL, 54), buff=0.9), r"it sounds good", SCHOOL),
                B.Panel(B.row(B.crossed(B.note_(r"1st choice", GREY_B, 48)), B.crossed(B.note_(r"2nd choice", GREY_B, 48)), B.note_(r"3rd", REJECT, 48), buff=0.5), r"miss the first, and lose the second too", REJECT),
                B.Panel(B.row(B.named(D.person(3.0, color=STABLE), r"knows the game", STABLE, 38), B.named(D.person(1.9, color=REJECT), r"honest", REJECT, 38), buff=2.0, edge=DOWN), r"honest families paid for it", REJECT),
                B.Panel(B.row(B.people(4, STABLE, 1.6), B.pic("shield_check", 2.4), buff=1.2), r"their fix: the truth is safe, the claims are fair", STABLE),
                B.Panel(B.then(D.schoolhouse(2.4), B.many(lambda k: D.schoolhouse(1.3), 6, 3, 0.25)), r"Boston adopted it, and others followed", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def newyork(self):
        n = load("roth")["nyc"]
        base_y, sc = -2.2, 3.6 / 32000
        bars = VGroup()
        for i, (v, c) in enumerate(((n["unassigned_before"], REJECT), (n["unassigned_after"], STABLE))):
            h = v * sc
            r = Rectangle(width=1.6, height=h, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to(
                [-3.6 + 3.0 * i, base_y + h / 2, 0])
            bars.add(r)
        base = Line([-5.2, base_y, 0], [0.4, base_y, 0], color=GREY_B, stroke_width=2)
        labs = VGroup(label(r"before", font_size=21, color=GREY_A).next_to(bars[0], DOWN, buff=0.2),
                      label(r"after", font_size=21, color=GREY_A).next_to(bars[1], DOWN, buff=0.2))
        vals = VGroup(label(rf"about {n['unassigned_before']:,}".replace(",", "{,}"), font_size=24,
                            color=REJECT).next_to(bars[0], UP, buff=0.1),
                      label(rf"about {n['unassigned_after']:,}".replace(",", "{,}"), font_size=24,
                            color=STABLE).next_to(bars[1], UP, buff=0.1))
        head = label(r"New York's high schools: \ students placed by the administration at schools they never chose",
                     font_size=24, color=E.ACCENT).to_edge(UP, buff=0.4)
        side = VGroup(
            label(rf"about {n['entering']:,} students \\ start high school each year".replace(",", "{,}"),
                  font_size=21),
            label(r"the old system: \ offers and waiting \\ lists by post, \ one round at a time", font_size=21,
                  color=REJECT),
            label(r"a congested market: \\ the waiting lists couldn't move", font_size=21, color=GREY_A),
            label(r"from 2003--04: \ one stable \\ clearinghouse, \ students asking", font_size=21, color=STABLE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.6)
        tag = published_tag(r"Abdulkadiroğlu, Pathak and Roth, AER 95(2) (2005); \ Roth, Nobel lecture (2012)",
                            corner=DR, font_size=12)
        with self.voiceover(
            "New York's problem was different. <bookmark mark='a'/> Almost ninety thousand students start high "
            "school there each year. <bookmark mark='b'/> Under the old system, schools sent offers by post, and "
            "a student holding two offers had to send one back before anyone on a waiting list could be admitted. "
            "<bookmark mark='c'/> It was the congestion of the 1940s hospitals again: the waiting lists could not "
            "move fast enough, and just before school began about thirty thousand students had no place at all, "
            "and were assigned by the administration to schools they had never listed. "
            "<bookmark mark='d'/> From 2003, with Abdulkadiroğlu, Parag Pathak and Roth, the city ran one stable "
            "clearinghouse with students asking. Almost at once, the thirty thousand fell to about three thousand."
        ) as vo:
            self.play(FadeIn(head), FadeIn(base), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), GrowFromEdge(bars[0], DOWN), FadeIn(labs[0]), FadeIn(vals[0]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), GrowFromEdge(bars[1], DOWN), FadeIn(labs[1]), FadeIn(vals[1]))
        self.clear_scene()

    def china(self):
        tag = published_tag(r"Chen and Kesten, JPE 125(1) (2017)", corner=DR, font_size=16)
        with self.voiceover(
            "The largest school match of all is for China's universities. <bookmark mark='a'/> Millions of "
            "students sit the national examination each year and are placed province by province. "
            "<bookmark mark='b'/> Under the old sequential rule, much like Boston's, a strong student who aimed too "
            "high with a first choice could end up with nothing good. <bookmark mark='c'/> Many provinces have "
            "moved to a parallel rule, which treats a student's first several choices together, deferring "
            "acceptance among them, before moving on to the next group. <bookmark mark='d'/> Yan Chen and Onur "
            "Kesten showed that it lies between Boston's rule and deferred acceptance: <bookmark mark='e'/> safer "
            "to be honest under, and more stable, than the rule it replaced."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.mortarboard(2.6), B.people(24, SCHOOL, 0.8, 8, buff=0.12), buff=1.2), r"the largest school match of all", SCHOOL),
                B.Panel(B.then(B.people(18, GREY_B, 0.8, 6, buff=0.12), B.pic("exam", 2.4), D.mortarboard(2.2)), r"millions of students, one exam", GREY_A),
                B.Panel(B.row(D.person(2.2, color=REJECT), B.crossed(B.note_(r"1st choice", GREY_B, 50)), D.trophy(1.6).set_opacity(0.25), buff=0.7), r"aim too high, and fall", REJECT),
                B.Panel(B.row(VGroup(*[B.note_(t, HELD, 44, 1.5) for t in "123"]).arrange(RIGHT, buff=0.12), B.arrow(), VGroup(*[B.note_(t, GREY_B, 44, 1.5) for t in "456"]).arrange(RIGHT, buff=0.12), buff=0.6), r"the parallel rule: a few choices at a time", HELD),
                B.Panel(VGroup(Line(LEFT * 5, RIGHT * 5, stroke_width=10, color=GREY_C), Dot(ORIGIN, radius=0.28, color=STABLE), label(r"Boston", font_size=48, color=REJECT).move_to(LEFT * 4.4 + UP * 0.8), label(r"deferred acceptance", font_size=48, color=STABLE).move_to(RIGHT * 3.2 + UP * 0.8), label(r"parallel", font_size=48, color=HELD).move_to(DOWN * 0.8)), r"it lies between the two", STABLE),
                B.Panel(B.pic("shield_check", 3.2), r"safer to be honest than before", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
