from __future__ import annotations

from videos.psychology.psych62.common import *  # noqa: F403


class Kant(VoiceoverScene):
    def construct(self):
        card_section(self, 11, r"The verdict on Kant", r"Was he right?", scale=("person", "society"))
        self.three()
        self.right()
        self.fourth()

    def three(self):
        board_section(self, [
            ("tangent calculator shield_check", r"1. mathematics", GOOD),
            ("dice flask shield_check", r"2. experiment", GOOD),
            ("eye person mask", r"3. observation", PERSON),
        ], narration="So, was Kant right? <bookmark mark='a'/> On mathematics: answered. Weber's and Fechner's laws, Hick's "
           "logarithm, signal detection, the diffusion model and the Rescorla-Wagner rule are equations about the "
           "mind that predict measurements. <bookmark mark='b'/> On experiment: answered. Minds are randomized, "
           "manipulated and recombined every day, from Donders's subtraction in Part 1 to the registered report you "
           "just saw. <bookmark mark='c'/> On observation, Kant was right, and it was answered anyway. Observing "
           "does disturb: demand characteristics, Clever Hans, placebo, and the limits of introspection. And the "
           "field learned to measure the disturbance and control it, with blinding, control groups and "
           "behavioural measures.")

    def fourth(self):
        board_section(self, [
            ("star trophy > person", r"rewarded for new and striking results", AUTH),
            ("!person > !book", r"it failed us, because scientists are people", MODEL),
            ("lock folder p10", r"registered plans, open data, big teams", GOOD),
            ("brain flask shield_check", r"possible, hard, and about scientists too", YOU),
        ], narration="There's a fourth objection Kant didn't make. <bookmark mark='a'/> The observer's incentives: researchers "
           "are rewarded for positive, new and striking results, as Parts 4, 50 and 61 showed. "
           "<bookmark mark='b'/> It produced the failed rows of the Ledger, not because minds can't be studied, but "
           "because the people studying them are people. <bookmark mark='c'/> It too is being answered, with "
           "registered reports, open data, big teams, and a Ledger with dates. <bookmark mark='d'/> So here's the "
           "verdict. A science of the mind is possible. It's hard. And it has to be a science of its own scientists "
           "too.")

    def right(self):
        board_section(self, [
            ("ruler brain ?", r"measuring is the hard part", WHITE),
            ("eye > person swap", r"being watched does change us", MODEL),
            ("speech /= flask", r"asking yourself isn't enough", GOOD),
            ("stop_sign > wrench", r"not reasons to stop, but problems to solve", AUTH),
        ], narration="Before the verdict, what Kant got right. <bookmark mark='a'/> That measurement is the hard part. Sixty-two "
           "parts later, reliability and validity are still where most findings live or die. <bookmark mark='b'/> "
           "That observing changes the observed. Demand, expectation, and the grain of truth in the Hawthorne story "
           "are designed around, not wished away. <bookmark mark='c'/> That a science of mind needs more than "
           "introspection. Every chapter here rests on behaviour, physiology, or models scored against data. "
           "<bookmark mark='d'/> His error was to treat these as reasons it couldn't be done, rather than as the "
           "problems the methods would have to solve.")
