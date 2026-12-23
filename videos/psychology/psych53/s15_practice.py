from __future__ import annotations

from videos.psychology.psych53.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card_section(self, 14, r"In practice: \ a selection system, \ designed", r"How would you hire 100 people "
                     r"well?", scale=("society",))
        self.where()
        self.system()

    def where(self):
        board_section(self, [
            ("exam speech scales", r"talent assessment", MODEL),
            ("growth_line p5", r"people analytics", PERSON),
            ("note_bill scales", r"compensation", SYMP),
            ("clipboard heart", r"engagement surveys", GOOD),
        ], narration="Where is this a job? <bookmark mark='a'/> In talent assessment: designing and validating tests, "
           "interviews and assessment centres, under professional guidelines and the law. <bookmark mark='b'/> In "
           "people analytics: turnover, performance and engagement data inside a company, where Part 47's levels and "
           "Part 2's causes apply. <bookmark mark='c'/> In compensation: pay systems that reward what matters "
           "without crowding out what isn't paid for. <bookmark mark='d'/> And in engagement surveys, with Part 46's "
           "question writing and honest reporting of change.")

    def system(self):
        u, imp, fr = load("utility"), load("impact"), load("frontier")
        k = int(np.argmax(fr["validity"]))
        board_section(self, [
            ("magnifier hardhat", r"first, what does the job need?", WHITE),
            ("speech exam calculator", r"an interview, a work test, fixed weights", MODEL),
            ("0.6 coins_up", r"valid enough to earn millions", GOOD),
            ("p10/3 0.8 scales", r"check who it leaves out", AUTH),
            ("calendar star scatter", r"a year later: did it predict?", PERSON),
            ("clipboard lock", r"and write it all down, first", YOU),
        ], narration="Here's a worked design: a hundred hires from five hundred applicants. <bookmark mark='a'/> Start with a "
           "job analysis: the tasks, and the knowledge, skills and abilities they need. <bookmark mark='b'/> Use a "
           "structured interview and a job-knowledge test or a work sample, scored by rule and combined by fixed "
           "weights. <bookmark mark='c'/> The composite's expected validity is in the mid zero point fours, and the "
           "utility over five years is in the millions, against testing costs in the tens of thousands. "
           "<bookmark mark='d'/> Check adverse impact on the pilot sample. If the ratio falls below zero point eight, "
           "look along the frontier for a less discriminatory alternative with similar validity. "
           "<bookmark mark='e'/> Then run a predictive validation: collect performance a year later, with a good "
           "criterion, and correct only for the restriction that actually happened. <bookmark mark='f'/> And keep a "
           "decision log, written before the data: what counts as success, and when the system would be changed.")
