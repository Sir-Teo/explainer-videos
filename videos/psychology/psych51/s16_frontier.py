from __future__ import annotations

from videos.psychology.psych51.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ supervising learning machines", r"What changes when the automation "
                     r"learns?", scale=("person", "society"))
        self.new()
        self.assistants()
        self.open()

    def new(self):
        board_section(self, [
            ("photo > robot_head > reject", r"looks ordinary to you, and still it fails", AUTH),
            ("robot_head speech shield_check ?", r"fluent, so it sounds right", PERSON),
            ("robot_head > robot_head ?", r"an update can change what it does well", MODEL),
            ("person > car*6", r"one supervisor, many machines", SYMP),
        ], narration="What changes when the automation learns? <bookmark mark='a'/> Classic automation fails at known edges. A "
           "learned system can fail on an input that looks ordinary to a person. <bookmark mark='b'/> An assistant's "
           "confident, well-written answer invites Part 25's trust in fluency, whether or not it's right. "
           "<bookmark mark='c'/> Reliability shifts. An update can change what the system does well, so trust that "
           "was calibrated last month may be wrong today. <bookmark mark='d'/> And monitoring scales. One supervisor "
           "may watch many vehicles or agents, which is vigilance and takeover, multiplied.")

    def assistants(self):
        board_section(self, [
            ("scanner > person robot_head", r"readers, with and without a machine's advice", WHITE),
            ("robot_head reject > stethoscope reject", r"wrong advice pulls even experts along", AUTH),
            ("person or robot_head ?", r"who reads first, and what is shown?", MODEL),
            ("person + robot_head > hospital", r"test the team, not the machine", YOU),
        ], narration="Decision aids are already in high-stakes work. <bookmark mark='a'/> Radiology, pathology and dermatology "
           "have tested readers with and without an algorithm's suggestion. <bookmark mark='b'/> Correct suggestions "
           "improve readers. Incorrect ones pull them along, experts included. That's automation bias, measured. "
           "<bookmark mark='c'/> The design questions are this part's: when to show the suggestion, how to show its "
           "uncertainty, and who reads first. <bookmark mark='d'/> And the evaluation question is the human with the "
           "machine, not the machine alone.")

    def open(self):
        board_section(self, [
            ("eye /= brain", r"looking is not the same as ready", MODEL),
            ("speech > gauge_face ?", r"explanations: better judgement, or just more trust?", PERSON),
            ("hand > decay", r"keeping a skill you rarely use", AUTH),
            ("crash > folder repeat", r"near misses as shared data", GOOD),
        ], narration="And the open problems. <bookmark mark='a'/> Monitoring that measures an operator's readiness, not just "
           "where their eyes point. <bookmark mark='b'/> Explanations: which ones improve calibration, and which only "
           "raise trust. <bookmark mark='c'/> Skill: keeping human skill alive when the machine does the work most of "
           "the time. That's Bainbridge's problem, and it's still unsolved. <bookmark mark='d'/> And measurement: near "
           "misses and takeovers treated as data, with shared, open incident reporting for learned systems.")
