from __future__ import annotations

from videos.psychology.psych55.common import *  # noqa: F403


class Toolbox(VoiceoverScene):
    def construct(self):
        card_section(self, 3, r"The toolbox", r"What else can be changed besides the default?")
        self.tools()
        self.opower()

    def tools(self):
        board_section(self, [
            (r"90\% = 10\% ?", r"``90\% survive'' or ``10\% die''", MODEL),
            ("price_tag snip lease", r"salience and simplification", GOOD),
            ("phone calendar syringe", r"reminders and planning", PERSON),
            ("lock piggy", r"commitment devices", SYMP),
            ("house = house p5", r"social norms", AUTH),
        ], narration="Defaults are one tool among several. <bookmark mark='a'/> Framing: ninety percent survive against ten "
           "percent die, Part 26's frames, the same fact and a different choice. <bookmark mark='b'/> Salience and "
           "simplification: put the cost in the headline, cut the form to one page. College aid applications "
           "pre-filled from tax data raised enrolment. <bookmark mark='c'/> Reminders and planning prompts: a text "
           "the day before, or asking when and where you'll get your flu shot. <bookmark mark='d'/> Commitment "
           "devices lock in a choice: a savings account you can't touch, or a pledge with a stake. "
           "<bookmark mark='e'/> And social norms, most of your neighbours do this, which are Part 34's descriptive "
           "norms, sent as letters.")

    def opower(self):
        board_section(self, [
            ("envelope house house", r"your energy use, beside your neighbours'", WHITE),
            ("600{,}000 dice", r"600,000 homes: use falls about 2\%", GOOD),
            ("house*6 bulb", r"small in one home, large in millions", MODEL),
            ("star > decay", r"the first towns chosen were the best ones", PERSON),
        ], narration="The best-measured norm nudge is a letter. <bookmark mark='a'/> A utility's mailed report compares each "
           "household's energy use with similar neighbours', with a smiley face for the efficient. "
           "<bookmark mark='b'/> Hunt Allcott found that across about six hundred thousand households in randomized "
           "trials, use fell by about two percent. <bookmark mark='c'/> That's small per home, and cheap. Across "
           "millions of homes it adds up, and part of it persisted after the letters stopped. <bookmark mark='d'/> "
           "The effect was larger for heavy users, and the first sites chosen for the programme showed larger "
           "effects than later ones. That's site selection, a lesson for chapter six.", tag=published_tag(r"Allcott (2011)"))
