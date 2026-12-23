from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych43.common import *  # noqa: F403


class Report(VoiceoverScene):
    def construct(self):
        self.card()
        self.layout()
        self.checklist()

    def card(self):
        card = chapter_card(11, r"The report", r"What does the paper say?", lit={2022: r"Chambers \& Tzavella"},
                            part=PART, scale=("person", "society"), marr=("what",))
        with self.voiceover("Chapter eleven. The report."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def layout(self):
        c, v = load("confirm"), load("verdict")
        vo_line = f"{-100 * c['vo_est']:.0f}"
        tag = published_tag(r"Chambers \& Tzavella (2022)")
        with self.voiceover(
            f"Last, the report. <bookmark mark='a'/> A registered report comes in two stages. In stage one, the "
            f"introduction, methods, planned analysis and power are reviewed and accepted before the data exist. "
            f"<bookmark mark='b'/> In stage two come the results as registered, any deviations listed, a labelled "
            f"exploratory section, and links to the data and code. Chris Chambers and Loukia Tzavella reviewed the "
            f"format's first decade in 2022. <bookmark mark='c'/> Here's the abstract this part would write. In "
            f"twenty-two laboratories, describing a face reduced correct line-up identifications by {vo_line} per "
            f"hundred, a smaller effect than first reported. In twenty-three laboratories, the depletion manipulation "
            f"had no detectable effect on self-control, and effects as large as the original's were ruled out. Both "
            f"analyses were registered in advance, and the data and code are open."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pic("two_docs"), r"last of all, the report"),
                B.Panel(B.pair(B.pic("clipboard"), B.say_(r"$\checkmark$", "#FF7A7A"), B.crossed(B.pic("scatter")), h=2.2, w=3.0, buff=0.6), r"stage one: accepted before any data exist"),
                B.Panel(B.pair(B.pic("results"), B.pic("two_docs"), B.pic("key"), h=2.2, w=3.0, buff=0.6), r"stage two: results as promised, and open"),
                B.Panel(B.row(B.named(B.pair(B.pic("speech")), r"smaller", size=40), B.named(B.pair(D.battery()), r"no effect found", size=40), buff=0.9), r"and here is this part's abstract"),
            ], tag=tag)
        self.clear_scene()

    def checklist(self):
        with self.voiceover(
            "Before the report is sent, a last check. <bookmark mark='a'/> Deviations: every change from the plan, "
            "with its reason and its effect on the result. <bookmark mark='b'/> Everything: every registered outcome "
            "reported, including the dull ones. <bookmark mark='c'/> Labels: exploratory results marked as "
            "exploratory, in the text and in the abstract. <bookmark mark='d'/> Open: data, code and materials linked, "
            "with a frozen version that reproduces every number. This part's own code does that. "
            "<bookmark mark='e'/> Who did what: each author's contribution, and any conflict of interest. "
            "<bookmark mark='f'/> And limits: what the study can't say, about its population, its setting and its "
            "measures."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(B.pic("clipboard"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"one last check before it is sent"),
                B.Panel(B.pair(B.pic("quill"), B.pic("repeat"), h=2.6, w=3.6, buff=0.7), r"what changed, and why"),
                B.Panel(B.pair(B.pic("results"), B.say_(r"$\checkmark$", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"every result, even the dull ones"),
                B.Panel(B.pair(D.magnifier(), B.say_(r"?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"exploring is labelled as exploring"),
                B.Panel(B.pair(B.pic("key"), B.pic("code_page"), h=2.6, w=3.6, buff=0.7), r"data and code that remake every number"),
                B.Panel(B.pair(B.people(3, "#FFD166"), B.pic("quill"), h=2.6, w=3.6, buff=0.7), r"who did what"),
                B.Panel(B.pair(B.pic("map_dots"), B.say_(r"?", "#FF7AC6"), h=2.6, w=3.6, buff=0.7), r"and what the study can't say"),
            ])
        self.clear_scene()
