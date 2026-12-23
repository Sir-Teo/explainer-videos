from __future__ import annotations

from videos.psychology.psych57.common import *  # noqa: F403


class Sleep(VoiceoverScene):
    def construct(self):
        card_section(self, 7, r"Sleep, \ treated", r"Can insomnia be treated without pills?", scale=("person",))
        self.cbti()

    def cbti(self):
        board_section(self, [
            ("bed snip", r"sleep restriction", MODEL),
            ("bed !phone", r"stimulus control", PERSON),
            ("cloud_head magnifier", r"cognitive work", SYMP),
            ("growth_line >> pill_bottle", r"the evidence", GOOD),
            ("!person phone", r"the gap", AUTH),
        ], narration="Can insomnia be treated without pills? <bookmark mark='a'/> Cognitive behavioural therapy for insomnia "
           "starts with sleep restriction: time in bed is cut to the time actually slept, then lengthened. That's "
           "Part 10's sleep pressure, built up deliberately. <bookmark mark='b'/> Stimulus control: the bed is only "
           "for sleep, and you get up if you're awake. That's Part 16's conditioning, re-learned. "
           "<bookmark mark='c'/> Cognitive work: worry about sleep keeps people awake, so beliefs about the costs of a "
           "bad night are tested. <bookmark mark='d'/> Trials find large improvements that last beyond the end of "
           "treatment, and guidelines recommend it before sleeping pills. <bookmark mark='e'/> The gap is that there "
           "are few trained therapists. Digital versions have trial evidence, with the usual drop-out.")
        board_section(self, [
            ("hourglass moon", r"pressure to sleep, and a clock that opens the gate", WHITE),
            ("bed decay", r"long hours in bed spread sleep thin", AUTH),
            ("!bed > hourglass moon", r"less time in bed: deeper sleep", GOOD),
            ("brain > bed", r"a model of the mind becomes a treatment", YOU),
        ], narration="Why does it work? <bookmark mark='a'/> In Part 10's model, Alexander Borbely's two processes: sleep "
           "pressure builds with time awake, and the circadian clock opens the gate. <bookmark mark='b'/> Spending "
           "long hours in bed awake spreads sleep thin, so pressure is low at bedtime. <bookmark mark='c'/> "
           "Restriction concentrates it: more pressure, faster sleep and fewer awakenings. Then the window grows. "
           "<bookmark mark='d'/> It's a model of the mind turned into a treatment, which is the series' theme, in "
           "one clinic.")
