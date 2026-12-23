from __future__ import annotations

from videos.psychology.psych62.common import *  # noqa: F403


class Ethics(VoiceoverScene):
    def construct(self):
        card_section(self, 3, r"Ethics as practice", r"What does a researcher owe the people studied?",
                     scale=("society",))
        self.belmont()
        self.data()
        self.failures()

    def belmont(self):
        board_section(self, [
            ("quill person", r"respect for persons", MODEL),
            ("heart scales", r"beneficence", GOOD),
            ("scales p10", r"justice", PERSON),
            ("lock folder", r"data", SYMP),
        ], narration="What does a researcher owe the people studied? The Belmont Report of 1979 named three principles. "
           "<bookmark mark='a'/> Respect for persons: informed consent, the right to stop, and extra protection for "
           "those who can't consent for themselves. <bookmark mark='b'/> Beneficence: minimize harm, and weigh what "
           "remains against what will be learned. <bookmark mark='c'/> Justice: the burdens and benefits of research "
           "shared fairly, not borne by whoever is convenient. <bookmark mark='d'/> And today, data: open data that "
           "protects people, with consent for sharing, identifiers removed, and access rules for what can't be made "
           "safe. This dissertation uses only data that was published openly, with consent, for reuse.", tag=historical_tag(r"Belmont Report (1979)"))

    def failures(self):
        board_section(self, [
            ("mask bolt person", r"studies that deceived and distressed", WHITE),
            ("magnifier briefcase", r"2015: the profession's own officials, investigated", AUTH),
            ("stop_sign bars_cell", r"psychologists barred from such interrogations", GOOD),
            ("eye scales", r"good intentions weren't enough", YOU),
        ], narration="The profession has failed, and its codes record the failures. <bookmark mark='a'/> Part 2 met the "
           "studies that changed the rules: deception without debriefing, and distress without consent. "
           "<bookmark mark='b'/> In 2015 an independent review commissioned by the American Psychological "
           "Association found that its officials had kept its ethics policy in line with military interrogation "
           "practice. <bookmark mark='c'/> The association then changed its policy to bar psychologists from "
           "national-security interrogations. <bookmark mark='d'/> Codes exist because good intentions weren't "
           "enough. Ethics is a practice, checked by others.", tag=historical_tag(r"Hoffman et al.\ (2015)"))

    def data(self):
        board_section(self, [
            ("quill repeat", r"consent for reuse", MODEL),
            ("mask ? pin", r"de-identification", AUTH),
            ("folder shield_check", r"this film's data", GOOD),
            ("speech person", r"the participant's view", PERSON),
        ], narration="Ethics continues after the session ends. <bookmark mark='a'/> Open data needs consent that says so: "
           "participants agree to what will be shared, with whom, and for how long. <bookmark mark='b'/> Removing "
           "names isn't the same as anonymity. Age, postcode and one rare answer can identify a person, so share at "
           "the coarsest level the analysis needs. <bookmark mark='c'/> This part's analysis uses trial-level data "
           "that the original authors posted openly, fetched and checked, and never copied into the course. "
           "<bookmark mark='d'/> And from the participant's side: report back what was found, in plain words, to "
           "the people who gave their time.")
