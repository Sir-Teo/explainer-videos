from __future__ import annotations

from videos.psychology.psych56.common import *  # noqa: F403


class Children(VoiceoverScene):
    def construct(self):
        card_section(self, 9, r"Children, \ suggestion and implanted memories", r"Can questioning create a memory?",
                     scale=("person", "society"))
        self.daycare()
        self.nichd()
        self.implanted()

    def daycare(self):
        board_section(self, [
            ("cradle speech repeat", r"1980s: the same questions, again and again", WHITE),
            ("!photo brain", r"children came to report what never happened", AUTH),
            ("gift speech p3", r"rewards, and ``the others told us''", PERSON),
            ("gavel !bars_cell", r"most convictions were overturned", MODEL),
            ("heights ?", r"the youngest are the most suggestible", GOOD),
        ], narration="Can questioning create a memory? <bookmark mark='a'/> In the nineteen eighties a series of American "
           "day-care abuse prosecutions rested on children's accounts, produced by repeated, leading interviews. "
           "<bookmark mark='b'/> In Stephen Ceci and Maggie Bruck's experiments, young children asked repeatedly "
           "about events that never happened came to report them, with detail. <bookmark mark='c'/> The interviews in "
           "the cases used exactly the techniques the experiments showed were dangerous: repetition, rewards for "
           "answers, and the other children told us. <bookmark mark='d'/> Most of the convictions were later "
           "overturned. <bookmark mark='e'/> Preschoolers were the most suggestible. Older children and "
           "adults are less so, though not immune.", tag=published_tag(r"Ceci \& Bruck (1995)"))

    def implanted(self):
        board_section(self, [
            ("mall !brain", r"lost in a mall: it never happened", WHITE),
            ("two_chairs brain ?", r"1990s: therapy that searched for memories", AUTH),
            ("speech > photo shield_check", r"suggestion can build a vivid, confident memory", MODEL),
            ("magnifier brain", r"ask how the memory was obtained", YOU),
        ], narration="This led to the memory wars. <bookmark mark='a'/> Part 21 entered the rows: the misinformation effect, "
           "and false memories for whole events, like being lost in a shopping mall as a child. "
           "<bookmark mark='b'/> In the nineteen nineties, therapy that searched for repressed memories of abuse "
           "produced accusations, some later retracted. <bookmark mark='c'/> The research doesn't show that real "
           "abuse is rarely forgotten, or often falsely remembered. It shows that suggestive techniques can create "
           "detailed, confident, false memories. <bookmark mark='d'/> For a court, how a memory was obtained matters "
           "as much as how confident it is. That's chapter four's lesson, again.")

    def nichd(self):
        board_section(self, [
            ("heart speech", r"first rapport, then ``tell me everything''", WHITE),
            ("speech >> options", r"open questions draw longer, truer answers", GOOD),
            ("!repeat !gift", r"no repeats, no rewards", MODEL),
            ("family shield_check", r"asked well, young children can be reliable", PERSON),
        ], narration="So how should a child be interviewed? <bookmark mark='a'/> The NICHD protocol, developed by Michael Lamb "
           "and colleagues, builds rapport, practises telling a neutral event in detail, and then invites free "
           "recall: tell me everything that happened. <bookmark mark='b'/> Open prompts, like tell me more about "
           "that, draw longer and more accurate accounts than yes-or-no and option questions. <bookmark mark='c'/> "
           "No repeated questions, no rewards for answers, and no other children told us. The day-care cases' errors "
           "are removed by design. <bookmark mark='d'/> Field studies of trained interviewers found more information "
           "from open prompts, and young children can give reliable accounts when they're asked this way.")
