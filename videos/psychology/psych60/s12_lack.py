from __future__ import annotations

from videos.psychology.psych60.common import *  # noqa: F403


class Lack(VoiceoverScene):
    def construct(self):
        card_section(self, 11, r"What machines lack, \ and have", r"What would a child-like learner need?",
                     scale=("person",))
        self.lake()
        self.data()
        self.conscious()

    def lake(self):
        board_section(self, [
            ("cradle bulb", r"Lake and colleagues, \ 2017", MODEL),
            ("exam cradle robot_head", r"developmental benchmarks", PERSON),
            ("cradle tv robot_head", r"child-scale learning", GOOD),
            ("robot_head << cradle", r"so far", AUTH),
        ], narration="What would a child-like learner need? <bookmark mark='a'/> In 2017 Brenden Lake and colleagues argued "
           "that people learn new concepts from one or a few examples, build causal models, and use intuitive "
           "physics and psychology from infancy. <bookmark mark='b'/> Developmental benchmarks now give models "
           "Part 30's tests of object permanence, number and agency. <bookmark mark='c'/> Child-scale learning trains "
           "models on a child's amount of language, or on video from a head-mounted camera on one child. "
           "<bookmark mark='d'/> So far, models trained this way learn some words and categories, and much of the gap "
           "remains.", tag=published_tag(r"Lake et al.\ (2017)"))

    def conscious(self):
        board_section(self, [
            ("brain clipboard", r"each theory names what it would need", WHITE),
            ("blueprint robot_head", r"check the design against the list", MODEL),
            ("speech /= heart", r"it would describe feelings either way", AUTH),
            ("scales reject reject", r"wrong either way has a cost", YOU),
        ], narration="Part 27 left a question open. Here it is, asked of machines. <bookmark mark='a'/> The theories of Part "
           "27, global workspace, higher-order and recurrent processing, each name functions a system would need. "
           "<bookmark mark='b'/> One approach checks a system's architecture against those indicators, theory by "
           "theory. <bookmark mark='c'/> Behaviour alone can't settle it: a system trained on human text will "
           "describe experience whether or not it has any. <bookmark mark='d'/> The question is open, and both kinds "
           "of mistake, attributing too much or too little, have costs.")

    def data(self):
        board_section(self, [
            ("cradle speech book", r"a child: millions of words a year", WHITE),
            ("robot_head bookshelf*2", r"a model: trillions", AUTH),
            ("cradle eye hand", r"the child brings more, or sees more", MODEL),
            ("robot_head tv cradle ?", r"so train one on a single childhood", GOOD),
        ], narration="There's also a data gap. <bookmark mark='a'/> A child hears on the order of millions of words a year, and "
           "speaks fluently by school age. <bookmark mark='b'/> Large language models are trained on trillions of "
           "words, several orders of magnitude more. Michael Frank set out the gap in 2023. <bookmark mark='c'/> So "
           "a model's fluency isn't evidence of a child's learning mechanism. The child brings more prior structure, "
           "or learns from richer input, sight, touch and other people, or both. <bookmark mark='d'/> The open "
           "experiment is to train models on what one child could have heard and seen, and ask what they learn.")
