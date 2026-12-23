from __future__ import annotations

from videos.psychology.psych61.common import *  # noqa: F403


class Who(VoiceoverScene):
    def construct(self):
        card_section(self, 5, r"Who is sampled", r"A decade after WEIRD, \ who does psychology study?",
                     scale=("society",))
        self.weird()
        self.english()
        self.cog()

    def weird(self):
        board_section(self, [
            ("mortarboard coins_up capitol", r"2010: psychology studied one kind of person", WHITE),
            ("world p10/8", r"ten years on: mostly the same people", AUTH),
            ("muller ? world", r"but even illusions vary across the world", MODEL),
            ("hub coin quill", r"networks, local funding, and saying who", GOOD),
        ], narration="A decade after WEIRD, who does psychology study? <bookmark mark='a'/> In Part 38, Joseph Henrich, Steven "
           "Heine and Ara Norenzayan showed that most participants are Western, educated, industrialized, rich and "
           "democratic. <bookmark mark='b'/> In 2021 Amber Gayle Thalmayer, Cecilia Toscanelli and Jeffrey Arnett found "
           "that in leading journals, samples from the United States and Europe still made up the great majority, "
           "and authors even more so. <bookmark mark='c'/> The cost was Part 38's: illusions and fairness games "
           "varied across societies. <bookmark mark='d'/> The remedies are global networks, funding for local labs, "
           "and reporting who was sampled in every paper's abstract.", tag=published_tag(r"Thalmayer, \ Toscanelli \& Arnett (2021)"))

    def english(self):
        board_section(self, [
            ("book speech ab", r"most language studies are of English", WHITE),
            ("ab ?", r"and English is an odd one out", MODEL),
            ("book brain reject ?", r"so claims about reading rest on one language", AUTH),
            ("world speech ?", r"would it hold in the others? nobody asked", YOU),
        ], narration="There's a second default: English. <bookmark mark='a'/> In 2022 Damian Blasi and colleagues showed that "
           "most of cognitive science's work on language and thought uses English speakers. <bookmark mark='b'/> "
           "English is unusual: its spelling, its fixed word order, its few grammatical markers. <bookmark mark='c'/> "
           "Claims about reading, Part 23's subject, and about memory for words and categories rest on that one "
           "language. <bookmark mark='d'/> The test is whether a finding holds in languages unlike English, and often "
           "it has never been asked.", tag=published_tag(r"Blasi et al.\ (2022)"))

    def cog(self):
        board_section(self, [
            ("quill pin", r"say who, where and with what", WHITE),
            ("p10 /= world", r"120 students in one city aren't everyone", MODEL),
            ("pin > flask world", r"then a study elsewhere is a real test", GOOD),
            ("world clipboard", r"to claim more, sample more", YOU),
        ], narration="One remedy is to say whom the finding is about. <bookmark mark='a'/> In 2017 Daniel Simons, Yuichi Shoda "
           "and Stephen Lindsay proposed that every paper end with a statement of the constraints on generality: "
           "which people, stimuli, procedures and settings the authors expect the result to hold for, and why. "
           "<bookmark mark='b'/> A claim about people from a hundred and twenty undergraduates in one city becomes a "
           "claim about them, unless the authors argue further. <bookmark mark='c'/> It turns unstated generality "
           "into a testable prediction. A replication outside the stated range is a test, not a failure. "
           "<bookmark mark='d'/> And it makes sampling a design decision. To claim more, sample more widely, as the "
           "many-labs projects did.")
