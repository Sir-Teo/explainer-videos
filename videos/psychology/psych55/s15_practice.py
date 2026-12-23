from __future__ import annotations

from videos.psychology.psych55.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card_section(self, 14, r"In practice: \ a trial, \ designed", r"How would you test a letter to a million "
                     r"people?", scale=("society",))
        self.where()
        self.trial()

    def where(self):
        board_section(self, [
            ("capitol envelope dice", r"behavioural insights teams", MODEL),
            ("phone growth_line ab", r"growth and retention", PERSON),
            ("syringe hospital", r"public health", GOOD),
            ("calendar coin ruler", r"policy evaluation", SYMP),
        ], narration="Where is this a job? <bookmark mark='a'/> In behavioural insights teams: government units that redesign "
           "letters, forms and services, and test them by trial. <bookmark mark='b'/> In growth and retention, where "
           "product teams run onboarding, reminder and pricing experiments. <bookmark mark='c'/> In public health: "
           "vaccination reminders, screening invitations, smoking cessation. <bookmark mark='d'/> And in policy "
           "evaluation: what persists after the trial, and what it costs per unit of change.")

    def trial(self):
        board_section(self, [
            ("envelope coin ?", r"a new letter: do more people pay?", WHITE),
            ("clipboard lock 30", r"one outcome, written down first", MODEL),
            ("8{,}400 p10", r"to see two points, 8,400 people an arm", PERSON),
            ("envelope envelope envelope dice", r"three letters, by lottery", SYMP),
            ("intervals calendar", r"report the interval, whatever it says", GOOD),
            ("coin > gavel", r"the cost per extra payment, then decide", YOU),
        ], narration="Here's a worked trial: reminders for unpaid fines. <bookmark mark='a'/> The question: does a redesigned "
           "reminder letter raise payment within thirty days? <bookmark mark='b'/> The primary outcome, preregistered: "
           "paid in full within thirty days, from administrative records. One outcome and one analysis, written down "
           "first. <bookmark mark='c'/> Power: a plausible effect is one or two points on a base of about thirty "
           "percent. To detect two points with eighty percent power takes about eighty-four hundred people per arm. "
           "<bookmark mark='d'/> The arms: the old letter, the new letter, and the new letter with a norm line, "
           "randomized by person, with balance checked. <bookmark mark='e'/> Report the effect with its interval, "
           "whatever it is. Check who it worked for only as planned, and follow up at six months for persistence. "
           "<bookmark mark='f'/> Then compute the cost per extra payment, and decide.")
