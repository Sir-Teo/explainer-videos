from __future__ import annotations

from videos.psychology.psych57.common import *  # noqa: F403


class Feedback(VoiceoverScene):
    def construct(self):
        card_section(self, 10, r"Measurement-based care", r"Do therapists know when a patient is getting worse?")
        self.lambert()
        self.rci()

    def lambert(self):
        board_section(self, [
            ("stethoscope !crystal", r"therapists rarely see decline coming", AUTH),
            ("clipboard growth_line", r"a short form, against the expected course", MODEL),
            ("two_paths bell_ring", r"off track? the therapist is told", PERSON),
            ("p10/3 shield_check", r"it helps those going off track most", GOOD),
            ("bell_ring hand", r"an alarm needs someone to act on it", YOU),
        ], narration="Do therapists know when a patient is getting worse? <bookmark mark='a'/> Often not. Therapists "
           "overestimate their patients' improvement, and rarely predict who will deteriorate. <bookmark mark='b'/> "
           "Michael Lambert's system gives a short questionnaire every session and compares it with the expected "
           "course for similar patients. <bookmark mark='c'/> Patients who are off track trigger a signal to the "
           "therapist, with suggestions. <bookmark mark='d'/> Trials and meta-analyses find that feedback improves "
           "outcomes, mostly for the off-track patients, and reduces deterioration. <bookmark mark='e'/> It's Part "
           "51's alarm, in a clinic. A signal is only useful if it's calibrated and someone acts on it.", tag=published_tag(r"Lambert et al.\ (2018)"))
        board_section(self, [
            ("clipboard ruler", r"short, \ sensitive measures", MODEL),
            ("growth_line p10", r"expected trajectories", PERSON),
            ("heart !gavel", r"a culture", GOOD),
            ("random_walk ?", r"honesty about noise", AUTH),
        ], narration="What does measurement-based care need? <bookmark mark='a'/> Short, sensitive measures, questionnaires that "
           "change with recovery, kept short by Part 45's item response theory. <bookmark mark='b'/> Expected "
           "trajectories, from thousands of earlier patients, which are Part 47's growth curves. "
           "<bookmark mark='c'/> A culture in which therapists see the data as help, not as an audit, or it's ignored. "
           "<bookmark mark='d'/> And honesty about noise. One bad week isn't a trend, which is Part 47's single-case "
           "lesson.")

    def rci(self):
        sd, rel = 5.0, 0.85
        sem = sd * np.sqrt(1 - rel)
        sdiff = np.sqrt(2) * sem
        crit = 1.96 * sdiff
        board_section(self, [
            ("two_squares ? ruler", r"bigger than chance could make it?", WHITE),
            ("intervals clipboard", r"every score comes with an error", MODEL),
            ("4 ? 6", r"four points could be noise; six is not", PERSON),
            ("bell_ring ruler bed", r"so ring only when the change is real", YOU),
        ], narration="When is a change real? <bookmark mark='a'/> In 1991 Neil Jacobson and Paula Truax defined a reliable "
           "change: one larger than the measurement could produce by chance. <bookmark mark='b'/> Work it through "
           "with illustrative numbers: a depression scale with a standard deviation of five and a reliability of "
           "zero point eight five. The standard error of one score is about one point nine, and of a difference "
           "about two point seven. <bookmark mark='c'/> So a change of more than about five point four points is "
           "reliable. A patient four points worse might be noise, and one six points worse isn't. "
           "<bookmark mark='d'/> That's Part 3's reliability at the bedside, and the alert a monitoring system "
           "raises should use it.")
