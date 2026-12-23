from __future__ import annotations

from videos.psychology.psych56.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ machines, \ interviews and tools", r"What will change in the "
                     r"courtroom?", scale=("society",))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("face robot_head reject", r"machine face recognition", AUTH),
            ("person + robot_head", r"humans with machines", GOOD),
            ("speech brain shield_check", r"interviewing", MODEL),
            ("gauge_face clipboard", r"risk tools under audit", PERSON),
        ], narration="What will change in the courtroom? <bookmark mark='a'/> Machine face recognition is far better than "
           "people in good images, worse in poor ones, and has error rates that differ across groups. A match is a "
           "lead, not an identification. <bookmark mark='b'/> In some face-matching studies, examiners and algorithms "
           "combined did better than either alone. <bookmark mark='c'/> Interviewing methods like the cognitive "
           "interview and PEACE get more correct detail without more errors. <bookmark mark='d'/> And risk tools are "
           "coming under laws that require validation and bias audits, as hiring tools are.")

    def open(self):
        board_section(self, [
            ("lineup ?", r"field ground truth", MODEL),
            ("brain calendar*2", r"memory over months", PERSON),
            ("p10 weights ?", r"juries and statistics", AUTH),
            ("scales two_crowds", r"which fairness", GOOD),
        ], narration="And the open problems. <bookmark mark='a'/> Field ground truth: how accurate are real identifications? "
           "Exonerations are a biased sample. <bookmark mark='b'/> Memory over months: what a year of retelling does "
           "to a witness's account. <bookmark mark='c'/> Juries and statistics: how to present a likelihood ratio so "
           "that jurors use it correctly. <bookmark mark='d'/> And which fairness: what a risk tool owes each group "
           "when base rates differ.")
