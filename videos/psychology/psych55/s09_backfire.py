from __future__ import annotations

from videos.psychology.psych55.common import *  # noqa: F403


class Backfire(VoiceoverScene):
    def construct(self):
        card_section(self, 8, r"When nudges backfire", r"Can a well-meant message make things worse?")
        self.signs()
        self.norms()

    def signs(self):
        board_section(self, [
            ("toll_road billboard 1669", r"road deaths, on a highway sign", WHITE),
            ("billboard > crash", r"crashes rose just past the signs", AUTH),
            ("billboard brain car", r"the message took the driver's attention", MODEL),
            ("speech eye hourglass", r"every message costs attention", YOU),
        ], narration="Can a well-meant message make things worse? <bookmark mark='a'/> Texas displayed the year's road death "
           "toll on motorway message boards, one week each month. <bookmark mark='b'/> In 2022 Jonathan Hall and "
           "Joshua Madsen found that crashes rose in the stretches after the signs, in the weeks they showed the "
           "toll, and more when the number was larger. <bookmark mark='c'/> Their reading: the message distracted "
           "drivers, a load on attention at the wrong moment. That's Part 18. <bookmark mark='d'/> A message is also "
           "a stimulus. It costs attention whether or not it persuades.", tag=published_tag(r"Hall \& Madsen (2022)"))

    def norms(self):
        board_section(self, [
            ("house bulb growth_line", r"the boomerang", AUTH),
            ("house star", r"the fix", GOOD),
            ("p10/8 mask", r"the wrong norm", PERSON),
            ("hand stop_sign person", r"reactance", MODEL),
        ], narration="Norms can license the wrong behaviour. <bookmark mark='a'/> In the energy studies of Wesley Schultz and "
           "colleagues, households told they used less than their neighbours began to use more. "
           "<bookmark mark='b'/> The fix was a smiley face for the efficient: an injunctive norm, approval, on top of "
           "the descriptive one. <bookmark mark='c'/> A message that many people evade taxes tells people evasion is "
           "normal. <bookmark mark='d'/> And pressure that feels like control invites doing the opposite. "
           "Psychologists call it reactance.", tag=published_tag(r"Schultz et al.\ (2007)"))
