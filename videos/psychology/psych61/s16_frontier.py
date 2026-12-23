from __future__ import annotations

from videos.psychology.psych61.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ a science that studies itself", r"Can a field measure its own "
                     r"progress?", scale=("society",))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("dice book", r"metascience", MODEL),
            ("book repeat calendar", r"living reviews", PERSON),
            ("world shield_check", r"global samples by default", GOOD),
            ("robot_head map_dots", r"machine-assisted design", SYMP),
        ], narration="Can a field measure its own progress? First, what's new. <bookmark mark='a'/> Metascience runs "
           "randomized trials of journal policies, peer review and training. <bookmark mark='b'/> Living reviews "
           "update meta-analyses as studies arrive, with dates like the Ledger's. <bookmark mark='c'/> Networks make "
           "cross-cultural testing the first study, not the last. <bookmark mark='d'/> And surrogate models and "
           "adaptive designs choose the next experiment.")

    def open(self):
        board_section(self, [
            ("growth_line bookshelf ?", r"measuring progress", AUTH),
            ("star p10", r"credit", MODEL),
            ("gear clock ?", r"theory", PERSON),
            ("crystal person ?", r"prediction", GOOD),
        ], narration="And the open problems. <bookmark mark='a'/> How to tell a field that's accumulating knowledge from one "
           "that isn't. <bookmark mark='b'/> How to reward contributions to big teams, data and replications. "
           "<bookmark mark='c'/> Whether formal theory and integrative design speed discovery, tested as "
           "interventions. <bookmark mark='d'/> And what limits the predictability of human lives, and whether it "
           "can be raised.")
