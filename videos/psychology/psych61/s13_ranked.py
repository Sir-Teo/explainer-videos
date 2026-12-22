from __future__ import annotations

from explainer import storyboard as B
from explainer.industry import draw as D

from videos.psychology.psych61.common import *  # noqa: F403

PROPOSALS = [
    (r"larger samples and power analysis", r"strong: \ replication rates rise with power (Part 4)", GOOD),
    (r"registered reports", r"strong: \ far more null results published; \ quality rated at least as high", GOOD),
    (r"open data and code", r"good: \ errors found and corrected; \ uptake still partial", GOOD),
    (r"big team science", r"good: \ precise answers on heterogeneity; \ slow and costly", MODEL),
    (r"preregistration alone", r"mixed: \ often vague, \ and deviations unreported", PERSON),
    (r"integrative design, \ formal theory", r"promising: \ few tests of whether they speed discovery", PERSON),
    (r"lowering the significance threshold", r"argued, \ not tested", AUTH),
]


class Ranked(VoiceoverScene):
    def construct(self):
        card_section(self, 12, r"Proposals, \ ranked by evidence", r"Which reforms work?", scale=("society",))
        self.table()

    def table(self):
        with self.voiceover(
            "Which reforms work? Here are the proposals, ranked by the evidence that they do. <bookmark mark='a'/> "
            "Larger samples and power analysis: strong evidence, since replication rates rise with power, as Part 4 "
            "showed. <bookmark mark='b'/> Registered reports: strong. Far more null results are published, and "
            "their quality is rated at least as high. <bookmark mark='c'/> Open data and code: good evidence. Errors "
            "are found and corrected, though uptake is still partial. <bookmark mark='d'/> Big team science: good, "
            "with precise answers about heterogeneity, but slow and costly. <bookmark mark='e'/> Preregistration "
            "alone: mixed. Plans are often vague, and deviations go unreported. <bookmark mark='f'/> Integrative "
            "design and formal theory: promising, with few tests of whether they speed discovery. "
            "<bookmark mark='g'/> And lowering the significance threshold: argued, but not tested."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.pair(B.pic("steps"), D.trophy()), r"which reforms work?"),
                B.Panel(B.pair(B.people(8, h=1.0, cols=4), D.battery()), r"larger samples: strong"),
                B.Panel(B.pair(B.pic("lock"), B.pic("clipboard")), r"registered reports: strong"),
                B.Panel(B.pair(B.pic("code_page"), B.pic("key")), r"open data and code: good"),
                B.Panel(B.pair(B.pic("hand"), B.pic("world")), r"big teams: good, but slow"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("quill")), r"preregistration alone: mixed"),
                B.Panel(B.pair(B.pic("bulb"), B.pic("puzzle")), r"formal theory: promising"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("speech")), r"a stricter threshold: argued, not tested"),
            ])
        self.clear_scene()
