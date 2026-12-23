from __future__ import annotations

from videos.psychology.psych51.common import *  # noqa: F403


class Errors(VoiceoverScene):
    def construct(self):
        card_section(self, 3, r"Slips, \ lapses and mistakes", r"Is every error the same kind of failure?")
        self.kinds()
        self.srk()
        self.blame()

    def kinds(self):
        board_section(self, [
            ("hand > lever ?", r"right plan, wrong action", SYMP),
            ("clipboard cloud_head", r"right plan, a step forgotten", MODEL),
            ("maze > reject", r"wrong plan, carried out well", PERSON),
            ("hand stop_sign", r"a rule broken, on purpose", AUTH),
        ], narration="Not every error is the same failure. <bookmark mark='a'/> Slips: the right plan, the wrong action, like "
           "the gear lever for the flap lever. Design catches them, with coding and interlocks. "
           "<bookmark mark='b'/> Lapses: the right plan, with a step forgotten. The fuel cap left off, or a checklist "
           "item skipped after an interruption. That's Part 19's working memory. <bookmark mark='c'/> Mistakes: the "
           "wrong plan, carried out well. A misdiagnosis, or a rule applied where it doesn't fit. Feedback and other "
           "people catch them. <bookmark mark='d'/> And violations: a rule broken on purpose, often because the rule "
           "was unworkable. Donald Norman and James Reason drew these lines.", tag=published_tag(r"Reason (1990)"))

    def srk(self):
        board_section(self, [
            ("brain bolt", r"fast, fluent, and prone to slips", GOOD),
            ("clipboard > hand", r"if this, then that", MODEL),
            ("brain maze hourglass", r"from first principles: slow, and error-prone", AUTH),
        ], narration="Jens Rasmussen added a ladder of control. <bookmark mark='a'/> Skill-based: fluent, automatic action, fast "
           "and accurate, and prone to slips when attention wanders. <bookmark mark='b'/> Rule-based: if this, then "
           "that. Procedures and learned patterns, whose errors are good rules misapplied. <bookmark mark='c'/> "
           "Knowledge-based: reasoning from first principles in a new situation. It's slow and effortful, and it's "
           "where most mistakes are made. An emergency often pushes an operator down this ladder, at the worst "
           "possible moment.")

    def blame(self):
        board_section(self, [
            ("gear shield_check person reject", r"old: the system is safe, the person failed", AUTH),
            ("magnifier > gear", r"new: the error is a symptom", GOOD),
            ("two_paths or maze", r"hindsight sees one path; they saw a forest", MODEL),
            ("lever ?", r"which design made this error likely?", YOU),
        ], narration="This changes the question. <bookmark mark='a'/> The old view says the system is safe, and human error is "
           "the cause of accidents. <bookmark mark='b'/> The new view says human error is a symptom of trouble deeper "
           "in the system, so ask why the action made sense at the time. <bookmark mark='c'/> Hindsight sees the path "
           "to the accident, as Sidney Dekker puts it. The operator saw a forest of possible paths. "
           "<bookmark mark='d'/> So this part's question becomes: which design made this error likely?")
