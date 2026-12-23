from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ67.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ reading a paper, \ a forecast, \ an op-ed", r"What should a careful reader "
             r"ask of each?", "Chapter fourteen. In practice: reading a paper, a forecast, an op-ed.",
             scale=("world",), horizon=("a day",))
        self.paper()
        self.prior()
        self.forecast_oped()

    def paper(self):
        cards = point_cards([
            (r"the design", r"what variation identifies the effect, \ and could it have been chosen after seeing "
             r"results?", TRUE, "lever"),
            (r"the evidence", r"how far past 1.96? \ how many outcomes and specifications? \ was there a plan?",
             PUB, "ruler"),
            (r"the size", r"is the effect plausible, \ or the size only a lucky estimate could have? \ what do "
             r"other studies find?", FAIL, "weights"),
            (r"the record", r"are the data and code public, \ and has anyone reproduced or replicated it?", FIRST, "code_page"),
        ], width=12.6, cols=2, font_size=19, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"reading a paper", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Four questions for any empirical paper. <bookmark mark='a'/> The design: what variation identifies the "
            "effect, and could it have been chosen after seeing the results? <bookmark mark='b'/> The evidence: how "
            "far past the line is the key test, how many outcomes and specifications were tried, and was there a "
            "plan? <bookmark mark='c'/> The size: is the effect plausible, or is it the size that only a lucky "
            "estimate could produce, given the study's power? And what do other studies find? <bookmark mark='d'/> "
            "And the record: are the data and code public, and has anyone reproduced or replicated it?"
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def prior(self):
        P = load("playit")
        B_ = P["by_z"]
        tag = island_tag(r"the simulated field's own odds \ (chapter one)", corner=DL, font_size=16)
        with self.voiceover(
            "Put numbers on it. <bookmark mark='a'/> A new paper reports an instrumental-variables estimate with a "
            "p-value of four in a hundred. <bookmark mark='b'/> In the simulated field, results like it replicate "
            f"about {100 * B_[0]['rate']:.0f} percent of the time. <bookmark mark='c'/> And their true effects are, "
            f"on average, about {100 * B_[0]['true_over_orig']:.0f} percent of what was published. <bookmark "
            "mark='d'/> So a reader's best guess is a smaller effect than the paper's, held with less confidence, "
            "until someone replicates it. <bookmark mark='e'/> A pre-registered trial with a p-value below one in a "
            "thousand deserves a very different reading. The p-value is the same kind of number; what it means "
            "depends on the process that produced it."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.newspaper(2.4), D.calculator(1.8), buff=1.0), r"put numbers on it", E.ACCENT),
                B.Panel(B.row(D.newspaper(2.2), B.say_(r"$p = 0.04$", PUB, 170), buff=0.9), r"a new paper, an instrumental variable", PUB),
                B.Panel(B.row(B.donut(B_[0]["rate"], TRUE, r=1.35)), r"how often results like it replicate, in the simulated field", TRUE),
                B.Panel(B.bars([(100, r"", r"as published", GREY_B), (100 * B_[0]["true_over_orig"], rf"{100 * B_[0]['true_over_orig']:.0f}\%", r"the true effect", TRUE)], width=1.8, buff=2.8), r"on average", TRUE),
                B.Panel(B.row(B.named(B.coins(6, 2.0, color=PUB), r"it says", PUB, 46), B.arrow(), B.named(B.coins(2, 0.8, color=TRUE), r"guess smaller", TRUE, 46), label("?", font_size=140, color=E.ACCENT), buff=0.9), r"and hold it loosely, until someone replicates it", E.ACCENT),
                B.Panel(B.row(B.named(label(r"$p < 0.001$", font_size=120, color=TRUE), r"a plan first: another matter", TRUE, 46), B.pic("clipboard", 1.9), buff=1.2), r"what $p$ means depends on what produced it", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def forecast_oped(self):
        cards = point_cards([
            (r"a forecast", r"a number with an interval, \ a date and a record: \ how did this forecaster do "
             r"before? \ (Part 57)", FIRST, "crystal"),
            (r"a model's claim", r"what is assumed, \ what is estimated, \ and would the claim survive a "
             r"different, \ reasonable assumption?", STATE, "$f(x)$"),
            (r"an op-ed", r"separate the is from the ought: \ which sentences are evidence, \ which are values?",
             PUB, "scales"),
            (r"a consensus", r"read the Dial, \ not the loudest estimate: \ is it settled, \ does it depend on the "
             r"setting, \ or is it contested?", TRUE, "megaphone"),
        ], width=12.6, cols=2, font_size=19, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"reading a forecast, \ a model, \ an op-ed", font_size=30, color=E.ACCENT).to_edge(UP,
                                                                                                         buff=0.5)
        with self.voiceover(
            "The same habits for everything else economists say in public. <bookmark mark='a'/> A forecast should "
            "come with an interval, a date and a record: how has this forecaster done before? Part fifty-seven "
            "scored the professionals. <bookmark mark='b'/> A model's claim rests on assumptions: which are "
            "estimated, which assumed, and would the claim survive a different, reasonable one? <bookmark "
            "mark='c'/> An op-ed mixes evidence with values; this series' is-and-ought card separates the two. "
            "<bookmark mark='d'/> And when someone tells you what economists know, read the Dial rather than the "
            "loudest estimate: settled within a range, depending on the setting, or contested."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
