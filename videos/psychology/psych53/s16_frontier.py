from __future__ import annotations

from videos.psychology.psych53.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ new assessments, \ old questions", r"Do new ways of assessing people "
                     r"predict better?", scale=("society",))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("controller ?", r"games as tests: fun, thin evidence", MODEL),
            ("tv robot_head", r"interviews scored by machines", PERSON),
            ("robot_head book ruler", r"essays scored fast, biases included", AUTH),
            ("!clipboard p5 coins_up", r"better measures of real performance", GOOD),
        ], narration="Do new ways of assessing people predict better? <bookmark mark='a'/> Game-based assessments score puzzles "
           "and games for traits and abilities. They're engaging, and their evidence of validity for job performance "
           "is thin. <bookmark mark='b'/> Automated interviews score video or text answers with models. Structure is "
           "built in, but what the score measures needs the old validation. <bookmark mark='c'/> Language models "
           "score essays and work samples. They're reliable and fast, and they can inherit the biases of the ratings "
           "they learned from. <bookmark mark='d'/> And performance without ratings: objective records and many "
           "raters instead of one annual rating. A better criterion would change every validity in this part.")

    def open(self):
        board_section(self, [
            ("sieve scatter ?", r"corrections", MODEL),
            ("house laptop calendar", r"remote and hybrid work", PERSON),
            ("scales robot_head ?", r"algorithmic fairness", AUTH),
            ("hardhat hourglass exam", r"validity over time", GOOD),
        ], narration="And the open problems. <bookmark mark='a'/> Corrections: how restricted were the samples behind each "
           "validity? The argument of 2022 isn't settled. <bookmark mark='b'/> Remote and hybrid work: the long-run "
           "effects on promotion, learning and innovation, not just output. <bookmark mark='c'/> Algorithmic "
           "fairness: which definition of fairness a hiring model should meet, when the definitions conflict. "
           "<bookmark mark='d'/> And validity over time, because jobs change faster than validation studies are run.")
