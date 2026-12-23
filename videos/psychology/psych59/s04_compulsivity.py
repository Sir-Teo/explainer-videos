from __future__ import annotations

from videos.psychology.psych59.common import *  # noqa: F403


class Compulsivity(VoiceoverScene):
    def construct(self):
        card_section(self, 3, r"Compulsivity and model-based control", r"Is compulsion a habit that planning cannot "
                     r"override?")
        self.gillan()
        self.caveats()

    def gillan(self):
        board_section(self, [
            ("star repeat or map_dots", r"repeat what paid, or plan ahead?", WHITE),
            ("laptop p15 1{,}400", r"1,400 people online, one task, many forms", MODEL),
            ("repeat !map_dots", r"more compulsive, less planning", GOOD),
            ("venn", r"it cuts across the diagnoses", PERSON),
        ], narration="Is compulsion a habit that planning can't override? <bookmark mark='a'/> Part 17's two-step task separates "
           "model-free learning, repeating what was rewarded, from model-based planning, which uses the task's "
           "structure. <bookmark mark='b'/> In 2016 Claire Gillan and colleagues had about fourteen hundred online "
           "participants do the task and many symptom questionnaires. <bookmark mark='c'/> A factor analysis of the "
           "questionnaires found three transdiagnostic dimensions. One, compulsive behaviour and intrusive thought, "
           "went with less model-based control. <bookmark mark='d'/> The link was with a dimension that cuts across "
           "diagnoses, as in Part 39, not with any one diagnosis.", tag=published_tag(r"Gillan et al.\ (2016)"))

    def caveats(self):
        d = load("attenuate")
        board_section(self, [
            ("hist !person", r"size", AUTH),
            ("ruler ? repeat", r"reliability", MODEL),
            ("repeat shield_check", r"replication", GOOD),
            ("hand > gear > ?", r"the next step", PERSON),
        ], narration="What limits it? <bookmark mark='a'/> Size: the association is small. It describes a population, not a "
           "patient, which is Part 47's point. <bookmark mark='b'/> Reliability: the task's model-based index has "
           "modest retest reliability. A true correlation of zero point five, measured with reliabilities of zero "
           "point four and zero point eight, shows as about zero point two eight. <bookmark mark='c'/> Replication: "
           "the online finding has replicated in further online and clinical samples. <bookmark mark='d'/> And the "
           "next step is to show that changing model-based control changes compulsion. That needs an intervention, "
           "not a correlation.")
