from __future__ import annotations

from videos.psychology.psych57.common import *  # noqa: F403


class Scale(VoiceoverScene):
    def construct(self):
        card_section(self, 11, r"Help at scale", r"Who else can deliver care?", scale=("society",))
        self.bench()
        self.digital()

    def bench(self):
        board_section(self, [
            ("person two_chairs person", r"grandmothers, a bench, and a method", WHITE),
            ("bar:50%/14%", r"still unwell after six months: usual care, and the bench", GOOD),
            ("mortarboard > p10", r"trained neighbours, properly supervised", MODEL),
            ("world shield_check", r"one of the best answers to the gap", YOU),
        ], narration="Who else can deliver care? <bookmark mark='a'/> Zimbabwe has very few psychiatrists. Dixon Chibanda "
           "trained lay health workers, often older women, to deliver problem-solving therapy on a wooden bench "
           "outside clinics. <bookmark mark='b'/> In 2016 Chibanda and colleagues reported a cluster-randomized trial "
           "in Harare. At six months, far fewer people in the Friendship Bench arm still had high symptom scores than "
           "with enhanced usual care. <bookmark mark='c'/> This is task-sharing: trained, supervised non-specialists "
           "delivering structured therapy, tested in trials across many countries. <bookmark mark='d'/> The evidence "
           "for task-sharing is among the strongest answers to the treatment gap.", tag=published_tag(r"Chibanda et al.\ (2016)"))

    def digital(self):
        board_section(self, [
            ("laptop + person", r"trial evidence", GOOD),
            ("phone decay", r"the engagement cliff", AUTH),
            ("flask /= coin", r"business", PERSON),
            ("!lock phone megaphone", r"privacy", MODEL),
        ], narration="And digital therapeutics? <bookmark mark='a'/> Internet-delivered CBT with some human guidance works "
           "about as well as face-to-face therapy for depression and anxiety, in trials. <bookmark mark='b'/> But "
           "there's an engagement cliff. Outside trials, most people who download a mental health app stop using it "
           "within weeks. <bookmark mark='c'/> A company whose prescription app was cleared by the US regulator went "
           "bankrupt in 2023. Evidence didn't guarantee payment. <bookmark mark='d'/> And in 2023 the US Federal "
           "Trade Commission acted against an online therapy company for sharing users' health information with "
           "advertisers.")
