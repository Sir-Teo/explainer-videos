from __future__ import annotations

from videos.psychology.psych53.common import *  # noqa: F403


class Pay(VoiceoverScene):
    def construct(self):
        card_section(self, 11, r"Pay, \ and what money crowds out", r"Does paying for performance get performance?")
        self.safelite()
        self.daycare()

    def safelite(self):
        board_section(self, [
            ("car clock > note_bill", r"from paid by the hour to paid by the windshield", WHITE),
            ("bar:100/144", r"output per worker up 44\%", GOOD),
            ("person bolt = p5 swap", r"half worked harder, half were new faces", MODEL),
            ("coins_up ? star", r"count what's easy, lose what isn't", PERSON),
        ], narration="Does paying for performance get performance? <bookmark mark='a'/> In the nineteen nineties an American "
           "auto-glass company moved its installers from hourly wages to pay per windshield, with a guaranteed "
           "minimum. <bookmark mark='b'/> Edward Lazear analysed the company's records. Output per worker rose by "
           "about forty-four percent. <bookmark mark='c'/> About half came from the same workers working harder, and "
           "about half from who joined and who stayed. Incentives sort people as well as move them. "
           "<bookmark mark='d'/> Where output is easy to count and quality easy to check, piece rates work. Where "
           "it isn't, they reward the wrong things.", tag=published_tag(r"Lazear (2000)"))

    def daycare(self):
        board_section(self, [
            ("schoolhouse clock coin", r"a small fine for late parents", WHITE),
            ("clock > coins_up", r"and lateness doubled", AUTH),
            ("!coin clock", r"take it away: still late", PERSON),
            ("heart > price_tag", r"the fine became a price", MODEL),
            ("1 flask ?", r"one famous study, not repeated at scale", YOU),
        ], narration="Money can also crowd out what it replaces. <bookmark mark='a'/> In Israel in the late nineteen nineties, "
           "ten daycare centres were studied, and six of them introduced a small fine for parents who picked up their "
           "children late. <bookmark mark='b'/> Late pick-ups didn't fall. They rose, to roughly twice the earlier "
           "level. <bookmark mark='c'/> And when the fine was removed, lateness stayed high. <bookmark mark='d'/> Uri "
           "Gneezy and Aldo Rustichini's reading: the fine turned a social obligation into a price, and a cheap one. "
           "Money crowded out the norm. <bookmark mark='e'/> It's one striking field experiment, widely cited, and "
           "not replicated at scale. The Ledger says so.", tag=published_tag(r"Gneezy \& Rustichini (2000)"))
