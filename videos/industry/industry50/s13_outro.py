from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("the patient receives, the doctor decides, a payer pays", PATIENT),
                 ("each payer pays its own price: by rule, by bargain, or not at all", PAYER),
                 ("the list price is about ten times the cost, and almost nobody pays it", OUT),
                 ("private insurers make up what public payers do not", PRIVATE),
                 ("so a stay has as many prices as there are payers", STOCK)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So why does nobody know what a hospital stay costs, including the hospital? <bookmark mark='a'/> Because the patient "
             "receives the care, the doctor decides on it and a payer pays for it. <bookmark mark='b'/> Each payer pays its own price: "
             "set by rule, struck in a bargain, or not paid at all. <bookmark mark='c'/> The list price is about ten times the cost of "
             "care and almost nobody pays it. <bookmark mark='d'/> Private insurers make up what the public payers do not. "
             "<bookmark mark='e'/> So a hospital stay has as many prices as there are payers, and its cost is spread over all of "
             "them.",
             base=[head("Paid by someone else")], steps=list(g))

    def close(self):
        h = draw.hospital(2.4).move_to([-4.0, 0.3, 0])
        b = draw.hospital_bill(2.2).move_to([0.2, 0.3, 0])
        a = draw.ambulance(2.4).move_to([4.2, 0.1, 0])
        nxt = tx("Next: Part 51, Health Insurance and the Drug Channel", 26, STOCK, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("Ninety-five years after Baylor's fifty cents a month, the patient, the hospital and the payer are still three "
                            "different parties. Follow the teacher's fifty cents today. It is a premium, often paid by an employer, to "
                            "an insurer that bargains with this hospital, pays the doctors, and hands the prescriptions to a middleman, "
                            "a pharmacy benefit manager, that bargains with the drug makers. Whose side is that insurer on: the "
                            "patient's, the employer's, or its own? Next time, the payers themselves: health insurance, and the channel "
                            "that brings the drugs."):
            self.play(LaggedStart(FadeIn(h), FadeIn(b), FadeIn(a), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
