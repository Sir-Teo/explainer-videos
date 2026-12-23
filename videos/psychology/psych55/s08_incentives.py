from __future__ import annotations

from videos.psychology.psych55.common import *  # noqa: F403


class Incentives(VoiceoverScene):
    def construct(self):
        card_section(self, 7, r"Incentives", r"Does paying people to change work, \ and does it last?")
        self.smoking()
        self.habits()

    def smoking(self):
        board_section(self, [
            ("bar:1/3", r"paid to quit: three times as many did", WHITE),
            ("wallet lock cigarette_pack", r"bet your own money: few try, many succeed", MODEL),
            ("decay shield_check", r"it fades after the money, but not to zero", PERSON),
            ("coin clock magnifier", r"pay soon, for what you can check", GOOD),
        ], narration="Does paying people to change work, and does it last? <bookmark mark='a'/> In 2009 Kevin Volpp and "
           "colleagues offered employees up to seven hundred and fifty dollars to quit smoking. They quit about three "
           "times as often as those given information alone. <bookmark mark='b'/> In 2015 Scott Halpern and "
           "colleagues compared deposit contracts, with the smoker's own money at stake. Fewer people took them up, "
           "but they worked well for those who did. <bookmark mark='c'/> Abstinence fell after the payments ended, "
           "but a gap persisted. <bookmark mark='d'/> Money works when the behaviour can be checked and the payment "
           "comes soon. That's Part 16's reinforcement, and Part 41's contingency management.", tag=published_tag(r"Volpp et al.\ (2009)"))

    def habits(self):
        board_section(self, [
            ("dumbbell coin calendar", r"paid for eight visits, and some kept going", WHITE),
            ("!coin decay", r"later studies: it mostly stops with the money", AUTH),
            ("calendar*3 repeat", r"habits need months, not one", MODEL),
            ("coin > lock ?", r"so plan how it ends", YOU),
        ], narration="What about exercise? <bookmark mark='a'/> In 2009 Gary Charness and Uri Gneezy paid students to go to the "
           "gym eight times in a month, and they went more afterwards too, mostly those who hadn't gone before. "
           "<bookmark mark='b'/> Later and larger studies found smaller persistence. Most of the extra visits stop "
           "when the money does. <bookmark mark='c'/> Part 52's habits take months, and a month of payment is short. "
           "<bookmark mark='d'/> So the design question is the ending: taper, hand over to a commitment device, or "
           "accept a temporary effect.", tag=published_tag(r"Charness \& Gneezy (2009)"))
