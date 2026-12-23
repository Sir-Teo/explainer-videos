from __future__ import annotations

from videos.psychology.psych56.common import *  # noqa: F403


class Juries(VoiceoverScene):
    def construct(self):
        card_section(self, 10, r"Juries and judges", r"How are verdicts and sentences reached?",
                     scale=("person", "society"))
        self.story()
        self.hungry()

    def story(self):
        board_section(self, [
            ("puzzle > book", r"the story model", MODEL),
            ("dice anchor gavel", r"anchoring", AUTH),
            ("round_table swap", r"deliberation", PERSON),
            ("!snip brain", r"instructions", SYMP),
        ], narration="How are verdicts and sentences reached? <bookmark mark='a'/> Nancy Pennington and Reid Hastie's story "
           "model: jurors build a story from the evidence, and choose the verdict that fits it best. Evidence "
           "presented in story order persuades more. <bookmark mark='b'/> Anchoring: Birte Englich, Thomas Mussweiler "
           "and Fritz Strack found that experienced judges' sentences moved toward a number from a die they'd thrown "
           "themselves. That's Part 26. <bookmark mark='c'/> Deliberation: groups correct some individual errors, "
           "and amplify others, as in Part 34's group polarization. <bookmark mark='d'/> And jurors told to ignore "
           "evidence often can't.", tag=published_tag(r"Englich, \ Mussweiler \& Strack (2006)"))

    def hungry(self):
        board_section(self, [
            (r"65\% > $\approx\!0$ gavel", r"parole after the break, and before the next", WHITE),
            ("teacup gavel", r"hungry judges? everyone quoted it", PERSON),
            ("!briefcase person hourglass", r"but those without lawyers were heard last", AUTH),
            ("calendar clock", r"long cases wait for the next session", MODEL),
            ("decay ?", r"the drop is real; the cause isn't settled", YOU),
        ], narration="Then there are the hungry judges. <bookmark mark='a'/> In 2011 Shai Danziger, Jonathan Levav and Liora "
           "Avnaim-Pesso reported that Israeli parole boards granted about sixty-five percent of requests after a "
           "food break, falling to near zero just before the next. <bookmark mark='b'/> Read as mental fatigue or "
           "hunger, it became one of psychology's most quoted findings. <bookmark mark='c'/> But Keren "
           "Weinshall-Margel and John Shapard noted that the order of cases wasn't random. Prisoners without lawyers, "
           "who were usually refused, were heard last in each session. <bookmark mark='d'/> And Andreas Glockner's "
           "simulations showed that the boards' practice of ending a session before an expected long case could "
           "produce much of the pattern by itself. <bookmark mark='e'/> The Ledger says contested. The decline is "
           "real in the data, and what causes it is not settled.", tag=published_tag(r"Danziger et al.\ (2011)"))
