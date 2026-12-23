from __future__ import annotations

from videos.psychology.psych60.common import *  # noqa: F403


class Behaviour(VoiceoverScene):
    def construct(self):
        card_section(self, 12, r"A science of machine behaviour", r"What does psychology bring?", scale=("society",))
        self.rahwan()
        self.toolkit()

    def rahwan(self):
        board_section(self, [
            ("robot_head rat magnifier", r"study machines as we study animals", WHITE),
            ("gear shield_check robot_head ?", r"we know the code, not the behaviour", MODEL),
            ("flask scales repeat", r"a century of method already fits", GOOD),
            ("calendar robot_head swap", r"every result needs a date", AUTH),
        ], narration="What does psychology bring? <bookmark mark='a'/> In 2019 Iyad Rahwan and colleagues proposed studying "
           "machines as animals are studied: their behaviour in the wild, its development, its function, and its "
           "evolution. <bookmark mark='b'/> Engineers know the code but not the behaviour that emerges from training "
           "and use. <bookmark mark='c'/> Psychology's century of method fits: experiments, controls, reliability, "
           "samples and replication. <bookmark mark='d'/> And machines change, so a result is about a model at a "
           "date, like a Ledger row.", tag=published_tag(r"Rahwan et al.\ (2019)"))

    def toolkit(self):
        board_section(self, [
            ("dice mask", r"Part 2", MODEL),
            ("ruler exam", r"Parts 3 and 45", PERSON),
            ("lock two_paths", r"Part 4", AUTH),
            ("robot_head*4", r"Part 47", GOOD),
            ("robot_head vs robot_head", r"Part 48", SYMP),
        ], narration="Here's the toolkit, part by part. <bookmark mark='a'/> Part 2: randomize, control, and blind the scorer. "
           "<bookmark mark='b'/> Parts 3 and 45: construct validity, reliability, and item response theory. "
           "<bookmark mark='c'/> Part 4: preregister, count the forking paths, and report every model tried. "
           "<bookmark mark='d'/> Part 47: the model is the subject, so test many models, not many prompts. "
           "<bookmark mark='e'/> And Part 48: compare fitted models of behaviour, not single scores.")
