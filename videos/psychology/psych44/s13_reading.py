from __future__ import annotations

from explainer import storyboard as B
from explainer.industry import draw as D

from videos.psychology.psych44.common import *  # noqa: F403


class Reading(VoiceoverScene):
    def construct(self):
        self.card()
        self.abstract()
        self.checklist()

    def card(self):
        card = chapter_card(12, r"Reading an SEM paper", r"What should a reader ask?", lit=(), part=PART,
                            scale=("person",), marr=("what",))
        with self.voiceover("Chapter twelve. Reading an SEM paper."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def abstract(self):
        head = heading(r"An abstract, \ invented for practice")
        box = RoundedRectangle(corner_radius=0.12, width=12.6, height=2.5, stroke_color=GREY_B, stroke_width=1.5)
        box.move_to([0, 1.3, 0])
        text = wrapped_label(r"``In 412 employees surveyed once, \ a structural equation model showed that workload "
                             r"leads to burnout, \ which leads to turnover intention. \ The model fit well (CFI = 0.96, "
                             r"\ RMSEA = 0.05), \ and burnout fully mediated the effect of workload.''", 12.0, 22,
                             WHITE).move_to(box)
        notes = rows_of([
            (r"surveyed once: \ ``leads to'' is a direction that one wave of data cannot show (chapters 9 and 10)", AUTH),
            (r"fit well: \ by fixed cut-offs, \ which pass wrong models (chapter 5); \ and the reversed chain fits "
             r"identically", AUTH),
            (r"fully mediated: \ the mediator was not manipulated, \ and here nothing was (chapter 8)", AUTH),
            (r"what it does show: \ the three measures are related as a chain would imply", GOOD),
        ], 12.4, 20, 0.3).move_to([0, -1.6, 0])
        tag = label(r"invented for this chapter", font_size=14, color=GREY_B).to_corner(DR, buff=0.3)
        with self.voiceover(
            "Here is an abstract, invented for practice, in a shape you'll meet often. Four hundred and twelve "
            "employees, surveyed once. Workload leads to burnout, which leads to turnover intention. The model fit "
            "well, and burnout fully mediated the effect. <bookmark mark='a'/> Surveyed once: leads to is a direction "
            "that one wave of data can't show. <bookmark mark='b'/> Fit well: by fixed cut-offs, which pass wrong "
            "models, and the reversed chain fits identically. <bookmark mark='c'/> Fully mediated: the mediator wasn't "
            "manipulated, and here nothing was. <bookmark mark='d'/> What it does show: the three measures are "
            "related the way a chain would imply. So would other diagrams."
        ) as vo:
            self.play(FadeIn(head), FadeIn(box), FadeIn(text), FadeIn(tag))
            for m, r in zip("abcd", notes):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def checklist(self):
        with self.voiceover(
            "Eight questions for any paper with a path diagram. <bookmark mark='a'/> Is the diagram drawn, with every "
            "fixed and free parameter, and the degrees of freedom? Which equivalent models fit as well, and why were "
            "they set aside? Were the data collected over time, or in an experiment, for the arrows that need it? Is "
            "the chi-square reported, and fit judged for this model, not by fixed cut-offs? Was the model changed "
            "after looking at the fit, and does the paper say so? Was invariance tested before groups were compared? "
            "Are the measures reliable, and is measurement modelled? And are the data and code open, so another "
            "analyst can fit a different diagram?"
        ) as vo:
            B.storyboard(self, vo, ["Is the diagram", "Which equivalent models", "Were the data", "Is the chi-square", "Was the model", "Was invariance tested", "Are the measures", "And are the"], [
                B.Panel(B.pair(B.pic("clipboard"), B.pic("latent")), r"eight questions for a path diagram"),
                B.Panel(B.pair(B.pic("latent"), D.magnifier()), r"is all of it drawn?"),
                B.Panel(B.pic("two_paths"), r"which rivals fit as well?"),
                B.Panel(B.pair(B.pic("calendar"), D.flask()), r"over time, or in an experiment?"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("latent")), r"does this model fit?"),
                B.Panel(B.pair(B.pic("snip"), B.pic("latent")), r"was it changed after looking?"),
                B.Panel(B.pair(D.scales(), B.people(8, h=1.0, cols=4)), r"same meaning in each group?"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("shield_check")), r"are the measures reliable?"),
                B.Panel(B.pair(B.pic("lock"), B.pic("code_page")), r"can someone else refit it?"),
            ])
        self.clear_scene()
