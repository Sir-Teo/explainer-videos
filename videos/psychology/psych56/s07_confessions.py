from __future__ import annotations

from videos.psychology.psych56.common import *  # noqa: F403


class Confessions(VoiceoverScene):
    def construct(self):
        card_section(self, 6, r"False confessions", r"Why would an innocent person confess?")
        self.alt()
        self.tactics()
        self.peace()

    def alt(self):
        board_section(self, [
            ("laptop !hand", r"``don't press that key''. it crashes", WHITE),
            ("quill 2/3", r"two in three sign for what they didn't do", AUTH),
            ("speech bolt quill", r"add a false witness, and nearly all sign", PERSON),
            ("speech > brain ?", r"pressure changes words, and even memory", MODEL),
        ], narration="Why would an innocent person confess? <bookmark mark='a'/> In 1996 Saul Kassin and Katherine Kiechel had "
           "students type letters, warned that pressing the ALT key would crash the computer. It crashed, and they "
           "were accused. <bookmark mark='b'/> None had pressed it. Asked to sign a confession, about two thirds "
           "signed. <bookmark mark='c'/> When a confederate said she'd seen them press it, false evidence, and the "
           "pace was fast, nearly all signed, and some came to believe it. <bookmark mark='d'/> A laboratory "
           "confession costs nothing. The point is the mechanism: false evidence and pressure change what people "
           "say, and sometimes what they remember.", tag=published_tag(r"Kassin \& Kiechel (1996)"))

    def tactics(self):
        board_section(self, [
            ("clock person door", r"isolation and time", AUTH),
            ("!folder mask", r"the false evidence ploy", PERSON),
            ("speech heart mask", r"minimization", MODEL),
            ("person cloud_head", r"the vulnerable", SYMP),
            ("quill > p10 gavel", r"the jury", GOOD),
        ], narration="How does interrogation produce false confessions? <bookmark mark='a'/> Isolation and time: confessions in "
           "the exoneration cases followed long interrogations. <bookmark mark='b'/> The false evidence ploy: lying "
           "about evidence is legal in some countries, including the United States, and it shifts the suspect's "
           "sense of what is hopeless. <bookmark mark='c'/> Minimization: suggesting leniency without promising it, "
           "like anyone would have done it. <bookmark mark='d'/> Young people and those with intellectual disability "
           "confess falsely more often. <bookmark mark='e'/> And then the jury: a confession weighs with jurors more "
           "than almost any other evidence, even when they're told it was coerced.", tag=published_tag(r"Kassin et al.\ (2010)"))

    def peace(self):
        board_section(self, [
            ("capitol cassette", r"England and Wales", MODEL),
            ("speech ear /= gavel", r"PEACE", GOOD),
            ("shield_check > !reject", r"the evidence", PERSON),
            ("tv ear", r"recording", AUTH),
        ], narration="What's the alternative? <bookmark mark='a'/> After false confessions in the nineteen seventies and "
           "eighties, police in England and Wales adopted the PEACE model in the early nineteen nineties, with "
           "interviews recorded. <bookmark mark='b'/> PEACE stands for preparation and planning, engage and explain, "
           "account, closure, and evaluate. The aim is information, not a confession. <bookmark mark='c'/> In 2014 "
           "Christian Meissner and colleagues reviewed the experiments: information-gathering interviews kept true "
           "confessions and reduced false ones, compared with accusatory methods. <bookmark mark='d'/> And a full "
           "recording lets a court see what was said to the suspect, not only what the suspect said.")
