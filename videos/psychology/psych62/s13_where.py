from __future__ import annotations

from videos.psychology.psych62.common import *  # noqa: F403


class Where(VoiceoverScene):
    def construct(self):
        card_section(self, 12, r"Where to go", r"What next?", scale=("person",))
        self.reading()
        self.skills()

    def reading(self):
        board_section(self, [
            ("brain neuron", r"the brain", MODEL),
            ("brain gear", r"the mind's models", PERSON),
            ("ruler dice", r"measurement", GOOD),
            ("world p5", r"people and societies", SYMP),
            ("two_chairs stethoscope", r"the clinic", CARE),
        ], narration="What next? Here is reading, by direction. <bookmark mark='a'/> For the brain: Kandel and colleagues' "
           "Principles of Neural Science, and Dayan and Abbott's Theoretical Neuroscience. <bookmark mark='b'/> For "
           "the mind's models: Busemeyer and Diederich's Cognitive Modeling, and Farrell and Lewandowsky's "
           "Computational Modeling of Cognition and Behavior. <bookmark mark='c'/> For measurement: Borsboom's "
           "Measuring the Mind, and McElreath's Statistical Rethinking. <bookmark mark='d'/> For people and "
           "societies: Henrich's The WEIRDest People in the World, and Kahneman's Thinking, Fast and Slow, read with "
           "this series' Ledger beside it. <bookmark mark='e'/> And for the clinic: Barlow's Clinical Handbook of "
           "Psychological Disorders, with the care chapters of Parts 39 to 42 and 57.")

    def skills(self):
        board_section(self, [
            ("dice mask", r"design", GOOD),
            ("ruler", r"measurement", MODEL),
            ("intervals two_paths", r"inference", PERSON),
            ("laptop gear", r"models", CROWD),
            ("scales magnifier", r"judgement", YOU),
        ], narration="What travels from this course, whatever you do next? <bookmark mark='a'/> Design: a comparison that rules "
           "out the boring explanations, with randomization, blinding and the right control, from Part 2. "
           "<bookmark mark='b'/> Measurement: asking how reliable and how valid before asking how big, from Part 3. "
           "<bookmark mark='c'/> Inference: power, intervals, forking paths and the denominator, from Parts 4 and "
           "50. <bookmark mark='d'/> Models: writing an idea as code, fitting it, and asking what it rules out, from "
           "Part 48. <bookmark mark='e'/> And judgement: reading any claim, your own included, against its Ledger "
           "row.")
