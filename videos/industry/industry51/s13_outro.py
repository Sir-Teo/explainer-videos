from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("an insurer keeps a few cents of each premium dollar, if it keeps the right pool", PLAN),
                 ("risk adjustment pays for sickness, so diagnoses become money", OUT),
                 ("employers and the government pay most premiums; insurers often just administer", EMPLOYER),
                 ("benefit managers trade a place on the drug list for a share of the list price", PBM),
                 ("the largest insurers own every link, and pay themselves", STOCK)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "So where does the money go between the premium and the pill? <bookmark mark='a'/> To an insurer that keeps a few cents "
             "of each premium dollar, if it keeps the right pool. <bookmark mark='b'/> Through risk adjustment, which pays for "
             "sickness, and so turns diagnoses into money. <bookmark mark='c'/> Mostly from employers and the government, with the "
             "insurer often just running the plan. <bookmark mark='d'/> Through benefit managers, who trade a place on the drug list "
             "for a share of the list price. <bookmark mark='e'/> And, more and more, around a circle inside one company that owns "
             "every link.",
             base=[head("Between the premium and the pill")], steps=list(g))

    def close(self):
        c = draw.member_card(2.6, color="#C79A2B", plan="HEALTH PLAN").move_to([-4.2, 0.3, 0])
        b = draw.pill_bottle(1.9).move_to([0, 0.3, 0])
        p = draw.insulin_pen(3.2).move_to([4.0, 0.3, 0])
        nxt = tx("Next: Part 52, Education", 26, STOCK, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("Back to the counter where we began. Lilly kept about twenty-four dollars a pen; the rest of the list price was "
                            "shared out along the way, among companies the patient never meets. Now picture a different counter: a student "
                            "arriving at a state university in 1963, paying a couple of hundred dollars a year in tuition. Her granddaughter "
                            "is quoted many times that, even after inflation, and it is another list price that few people pay in full. Why "
                            "does a degree keep getting dearer? Next time: education."):
            self.play(LaggedStart(FadeIn(c), FadeIn(b), FadeIn(p), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
