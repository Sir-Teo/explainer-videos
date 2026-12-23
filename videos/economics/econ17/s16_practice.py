from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ17.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ clearinghouses and platforms", r"Who designs matching markets today, \ and "
             r"what does the work involve?", "Chapter fourteen. In practice: clearinghouses and platforms.",
             lit={1998: r"the doctors' redesign", 2004: r"New England's kidney exchange"},
             scale=("firm", "city", "nation"), horizon=("a year",))
        self.where()
        self.work()

    def where(self):
        rows = point_cards([
            (r"clearinghouses", r"doctors, \ psychologists, \\ dentists, \ pharmacists", STABLE, "stethoscope"),
            (r"school districts", r"enrolment offices that \\ run a match each year", SCHOOL, "schoolhouse"),
            (r"kidney exchanges", r"national and regional \\ programmes", KIDNEY, "kidney"),
            (r"platforms", r"rides, \ rooms, \ dates, \\ freelance work", MECH, "taxi"),
            (r"resettlement agencies", r"placing refugee \\ families", HELD, "house"),
            (r"governments", r"university entrance, \\ public housing", GREY_A, "capitol"),
        ], width=12.6, cols=3, font_size=22, fill=5.5).move_to(DOWN * 0.3)
        head = label(r"where matching markets are designed", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Matching markets are designed in many places now. <bookmark mark='a'/> Clearinghouses place doctors, "
            "and also clinical psychologists, dentists and pharmacists, among others. School districts run a match "
            "each year. Kidney exchanges run national and regional programmes. Platforms match riders with drivers, "
            "guests with rooms, people with people, and clients with freelancers, usually with prices as well. "
            "Resettlement agencies place refugee families. <bookmark mark='b'/> And governments allocate university "
            "places and public housing."
        ) as vo:
            self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(rows.cards[0], shift=UP * 0.1))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in rows.cards[1:5]], lag_ratio=0.8), run_time=10)
            vo.wait_until("b")
            self.play(FadeIn(rows.cards[5], shift=UP * 0.1))
        self.clear_scene()

    def work(self):
        tag = published_tag(r"Roth, Econometrica 70(4) (2002), ``The Economist as Engineer''", corner=DR,
                            font_size=16)
        with self.voiceover(
            "Roth called this work the economist as engineer. <bookmark mark='a'/> It starts by learning the "
            "market: who wants what, who has the right to decide, and what is forbidden. <bookmark mark='b'/> Then "
            "choosing the algorithm, weighing stability, efficiency and the safety of telling the truth, and "
            "deciding who asks. <bookmark mark='c'/> Then the details theory leaves out: couples, siblings, ties, "
            "quotas, places that come in pairs. <bookmark mark='d'/> Then simulating the design on last year's "
            "lists before anyone depends on it. <bookmark mark='e'/> Then explaining it to parents, doctors and "
            "surgeons, and persuading them to trust it, which is often the hardest part. "
            "<bookmark mark='f'/> And finally evaluating, using the lotteries the match itself runs."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.person(2.6, color=E.ACCENT), D.wrench(2.2), D.hardhat(1.6), buff=0.9), r"the economist as engineer", E.ACCENT),
                B.Panel(B.row(D.magnifier(1.3), B.people(5, GREY_B, 1.5), buff=0.9), r"learn who wants what, and who decides", GREY_A),
                B.Panel(B.row(D.scales(3.0), B.pic("matching", 2.6), buff=1.4), r"choose the algorithm, and who asks", STABLE),
                B.Panel(B.many(lambda j: B.note_((r"couples", r"siblings", r"ties", r"quotas")[j], HELD, 46, 3.6), 4, 2, 0.4), r"the details theory leaves out", HELD),
                B.Panel(B.row(D.laptop(3.4), B.table_(w=3.6, h=2.6), buff=1.0), r"run it on last year's lists", PROPOSE),
                B.Panel(B.row(D.person(2.4, color=E.ACCENT), B.bubble(r"trust me", E.ACCENT, 46), B.people(5, GREY_B, 1.3), buff=0.5), r"explain it, the hardest part", E.ACCENT),
                B.Panel(B.row(B.pic("dice", 2.4), B.arrow(), D.flask(2.6), buff=0.9), r"then learn from its lotteries", GREY_A),
            ], tag=tag)
        self.clear_scene()
