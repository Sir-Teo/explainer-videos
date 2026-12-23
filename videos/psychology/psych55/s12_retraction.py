from __future__ import annotations

from videos.psychology.psych55.common import *  # noqa: F403


class Retraction(VoiceoverScene):
    def construct(self):
        card_section(self, 11, r"A nudge that never was", r"What happens when a celebrated nudge was never real?",
                     scale=("society",))
        self.story()
        self.overload()

    def story(self):
        board_section(self, [
            ("quill lease shield_check", r"2012: sign first, and cheat less?", WHITE),
            ("capitol lease*3", r"governments copied it onto forms", MODEL),
            ("p15 flask 0", r"2020: the authors repeat it. no effect", AUTH),
            ("magnifier !table", r"2021: the data were fabricated", AUTH),
            ("repeat folder", r"caught by a replication and open data", GOOD),
        ], narration="What happens when a celebrated nudge was never real? <bookmark mark='a'/> In 2012 a paper reported that "
           "signing an honesty pledge at the top of a form, rather than the bottom, reduced cheating, including in an "
           "insurer's mileage reports. <bookmark mark='b'/> It was cited in government guidance and copied into "
           "forms. <bookmark mark='c'/> In 2020 the original authors and others ran a large replication, and found no "
           "effect. <bookmark mark='d'/> In 2021 analysts showed that the mileage data were fabricated, as Part 50 "
           "described, and the paper was retracted. <bookmark mark='e'/> The field's safeguards did work, "
           "eventually: a replication, and open data.", tag=published_tag(r"Kristal et al.\ (2020)"))

    def overload(self):
        board_section(self, [
            ("24 vs 6 bottle", r"24 jams, or six? six sold more", WHITE),
            ("shelf > bottle", r"so fewer options sell more?", MODEL),
            ("forest 0", r"ten years on: about zero on average", AUTH),
            ("options ? maze", r"only when choosing is hard", PERSON),
        ], narration="Another famous result has been contested rather than retracted. <bookmark mark='a'/> In 2000 Sheena "
           "Iyengar and Mark Lepper found that shoppers offered twenty-four jams stopped more often, but bought far "
           "less often, than those offered six. <bookmark mark='b'/> Choice overload became a design rule: fewer "
           "options sell more. <bookmark mark='c'/> But in 2010 Benjamin Scheibehenne and colleagues' meta-analysis "
           "found an average effect near zero, with wide variation. <bookmark mark='d'/> Alexander Chernev and "
           "colleagues found that overload appears when choosers lack clear preferences, when options are hard to "
           "compare, or when the decision is complex. Conditions, not a law.", tag=published_tag(r"Iyengar \& Lepper (2000)"))
