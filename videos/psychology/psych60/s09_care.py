from __future__ import annotations

from videos.psychology.psych60.common import *  # noqa: F403


class Care(VoiceoverScene):
    def construct(self):
        card_section(self, 8, r"Machines as helpers and companions", r"Can a chatbot help, \ and what would show it?",
                     scale=("person",))
        self.evidence()
        self.design()
        self.standards()

    def evidence(self):
        board_section(self, [
            ("phone clipboard growth_line", r"scripted chatbots: small, short gains", WHITE),
            ("robot_head vs hourglass", r"2025: better than a waiting list", GOOD),
            ("robot_head vs two_chairs ?", r"but never tested against a therapist", AUTH),
            ("phone heart ?", r"less lonely, or more? unknown", MODEL),
        ], narration="Can a chatbot help, and what would show it? <bookmark mark='a'/> Scripted chatbots that deliver CBT "
           "exercises have been tested in small, short trials, with modest improvements against information-only "
           "controls. <bookmark mark='b'/> In 2025 Michael Heinz and colleagues randomized about two hundred adults to "
           "a generative chatbot built for therapy, or to a waiting list, and found larger falls in depression and "
           "anxiety symptoms during the trial. <bookmark mark='c'/> But waiting-list controls flatter any treatment, "
           "as Part 42 showed, and there's no trial yet against a human therapist or an active control. "
           "<bookmark mark='d'/> Companion apps: many users report less loneliness, but heavy use goes with more "
           "loneliness in some studies, and the direction of cause is unknown.", tag=published_tag(r"Heinz et al.\ (2025)"))

    def standards(self):
        board_section(self, [
            ("capsule scales", r"an active control", GOOD),
            ("calendar*3", r"lasting outcomes", MODEL),
            ("reject clipboard", r"harms counted", AUTH),
            ("world hand", r"who it reaches", PERSON),
        ], narration="So what do Part 42's standards require? <bookmark mark='a'/> An active control: the comparison a patient "
           "would otherwise get, not a waiting list. <bookmark mark='b'/> Lasting outcomes, measured over months by "
           "people blind to the arm. <bookmark mark='c'/> Harms counted: wrong advice, dependence, privacy, and how "
           "the system responds when someone needs urgent help. <bookmark mark='d'/> And who it reaches: whether it "
           "adds care for people who had none, or replaces care for people who had some.")

    def design(self):
        board_section(self, [
            ("target clipboard", r"scope", MODEL),
            ("robot_head bell_ring > person", r"escalation", AUTH),
            ("scales calendar", r"comparison", GOOD),
            ("lock heart", r"privacy", PERSON),
        ], narration="What would a well-designed helper look like? <bookmark mark='a'/> Scope: it says what it's for, such as "
           "practising a skill or tracking mood, and what it isn't for, such as diagnosis or emergencies. "
           "<bookmark mark='b'/> Escalation: it detects when a person needs more than it can give, and connects them "
           "to a person, and that detector is tested like any classifier, for its misses. <bookmark mark='c'/> "
           "Comparison: it's judged against an active control, not a waiting list, as Part 42 required, on outcomes "
           "measured weeks later. <bookmark mark='d'/> And privacy: what people tell it is health data, stored, "
           "shared and deleted under the same rules as a clinic's.")
