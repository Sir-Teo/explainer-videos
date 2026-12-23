from __future__ import annotations

from videos.psychology.psych55.common import *  # noqa: F403


class Persuasion(VoiceoverScene):
    def construct(self):
        card_section(self, 9, r"Persuasion at scale", r"How much do campaigns and ads change minds?", scale=("society",))
        self.campaigns()
        self.ads()

    def campaigns(self):
        board_section(self, [
            ("door speech ballot", r"49 field experiments on campaign contact", WHITE),
            ("speech > 0", r"persuasion in general elections: about zero", AUTH),
            ("calendar decay ballot", r"early effects are gone by election day", MODEL),
            ("p5 ballot >> swap", r"easier to get a vote cast than changed", PERSON),
        ], narration="How much do campaigns change minds? <bookmark mark='a'/> In 2018 Joshua Kalla and David Broockman pooled "
           "forty-nine field experiments on campaign contact in American elections. <bookmark mark='b'/> In general "
           "elections, the average persuasion effect of canvassing, mail and calls was essentially zero. "
           "<bookmark mark='c'/> Effects appeared early in a campaign and vanished by election day, or appeared where "
           "candidates took unusual positions. <bookmark mark='d'/> Turnout is easier to move than choice, and "
           "preferences in a polarized election are hard to shift.", tag=published_tag(r"Kalla \& Broockman (2018)"))

    def ads(self):
        board_section(self, [
            ("tv waves_match ?", r"too much noise in sales to tell", WHITE),
            ("p15 ?", r"you'd need millions of people", MODEL),
            ("magnifier !coin links", r"they'd have clicked the free link", AUTH),
            ("!growth_line coin", r"most claimed returns were never measurable", YOU),
        ], narration="And advertising? <bookmark mark='a'/> In 2015 Randall Lewis and Justin Rao analysed twenty-five large "
           "online advertising experiments. The effect on sales was so small relative to the noise in sales that most "
           "were nearly impossible to measure. <bookmark mark='b'/> A campaign that pays for itself may need millions "
           "of people per arm to show it. <bookmark mark='c'/> And search ads for a famous brand mostly reached "
           "people who'd have clicked the free link anyway, as Thomas Blake, Chris Nosko and Steven Tadelis found. "
           "<bookmark mark='d'/> It's Part 4's power analysis, applied to marketing. Most claimed returns were never "
           "measurable.", tag=published_tag(r"Lewis \& Rao (2015)"))
