from __future__ import annotations

from videos.psychology.psych56.common import *  # noqa: F403


class Experts(VoiceoverScene):
    def construct(self):
        card_section(self, 8, r"Experts are people", r"Does an expert see what the context leads them to see?",
                     scale=("person", "society"))
        self.dror()
        self.reviews()
        self.lsu()

    def dror(self):
        board_section(self, [
            ("hand > !person", r"2004: three experts, the wrong man", AUTH),
            ("hand = hand ?", r"2006: their own old cases, slipped back in", WHITE),
            ("p5/4 swap", r"four of five changed their answer", AUTH),
            ("cloud > brain ?", r"when the print is unclear, the story fills it in", MODEL),
        ], narration="Does an expert see what the context leads them to see? <bookmark mark='a'/> In 2004 the FBI "
           "misidentified a lawyer in Oregon as the source of a fingerprint from the Madrid train bombings, and three "
           "examiners agreed. <bookmark mark='b'/> In 2006 Itiel Dror, David Charlton and Ailsa Peron showed five "
           "experienced examiners, without their knowing it, prints they had themselves matched years before, with "
           "the context that these were the Madrid misidentification. <bookmark mark='c'/> Four of the five changed "
           "their conclusion. <bookmark mark='d'/> Later studies found the effect mostly on difficult prints. "
           "Context fills in where the data are ambiguous, as Part 14's priors do.", tag=published_tag(r"Dror, \ Charlton \& P\'eron (2006)"))

    def reviews(self):
        board_section(self, [
            ("helix shield_check", r"2009", AUTH),
            ("flask ruler", r"2016", MODEL),
            ("!eye mask", r"the blind spot", GOOD),
            (r"hand reject 1\%", r"error rates", PERSON),
        ], narration="Forensic science has been reviewed. <bookmark mark='a'/> In 2009 the US National Research Council "
           "concluded that, apart from DNA, few forensic methods had been shown to identify a single source "
           "reliably. <bookmark mark='b'/> In 2016 the President's science advisers asked for error rates measured in "
           "black-box studies, examiner by examiner. <bookmark mark='c'/> Examiners surveyed in 2017 mostly agreed that bias "
           "affects forensic judgement, and mostly denied that it affected their own. That's the bias blind spot, "
           "which is why training alone isn't enough. <bookmark mark='d'/> And black-box studies have found low but real false-positive rates "
           "for fingerprints, and higher ones for some other methods.")

    def lsu(self):
        board_section(self, [
            ("hand magnifier > person", r"study the trace first, then the suspect's", WHITE),
            ("quill swap ?", r"write down every change of mind", MODEL),
            ("!speech barrier", r"keep the detective's hunch out", GOOD),
            ("exam mask folder", r"secret tests, hidden in real casework", PERSON),
        ], narration="The remedy is the one psychology gave medicine: blinding. <bookmark mark='a'/> Itiel Dror and colleagues "
           "proposed linear sequential unmasking: examine and document the crime-scene trace first, before seeing "
           "the suspect's sample. <bookmark mark='b'/> Then compare, and record any change of mind with its reason. "
           "The order stops the suspect's print from guiding what is seen in the smudge. <bookmark mark='c'/> A case "
           "manager filters what reaches the examiner: no confession, no detective's hunch, only what the comparison "
           "needs. <bookmark mark='d'/> And blind proficiency tests, slipped into casework, measure the error rate "
           "the court should hear.")
