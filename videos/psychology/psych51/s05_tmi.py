from __future__ import annotations

from videos.psychology.psych51.common import *  # noqa: F403


class Tmi(VoiceoverScene):
    def construct(self):
        card_section(self, 4, r"A light that told the wrong story", r"What did the operators see?", marr=("how",))
        self.story()
        self.lessons()

    def story(self):
        board_section(self, [
            ("reactor tap", r"a valve opened, and stuck open", WHITE),
            ("!light_bulb /= !tap", r"light out: told to close, not closed", AUTH),
            ("gauge_face > !drop", r"so they cut the cooling water", PERSON),
            ("bell_ring*6 flame", r"hundreds of alarms, and a melting core", AUTH),
            ("magnifier > gauge_face", r"they did what the panel told them", YOU),
        ], narration="Here's what design-induced error looks like at scale. <bookmark mark='a'/> In 1979, at Three Mile Island, a "
           "relief valve in a nuclear plant's cooling circuit opened as designed, and then stuck open. "
           "<bookmark mark='b'/> A light on the panel went out. It showed that the valve had been commanded to close, "
           "not that it had closed. <bookmark mark='c'/> Believing the valve shut, and reading a rising level in the "
           "pressurizer as too much water, the operators cut back the emergency cooling. <bookmark mark='d'/> "
           "Hundreds of alarms sounded in the first minutes, and the core partly melted. <bookmark mark='e'/> The "
           "investigations found that the operators had done what their displays and their training implied.")

    def lessons(self):
        board_section(self, [
            ("tap eye", r"show what it does, not what it was told", GOOD),
            ("bell_ring > bell_ring*4", r"rank them: the first cause first", MODEL),
            ("!book controller", r"practise what no procedure covers", PERSON),
            ("capitol clipboard", r"reviewed before it is licensed", SYMP),
        ], narration="What changed afterwards? <bookmark mark='a'/> Show the state: display what a component is actually doing, "
           "measured, not what it was told to do. <bookmark mark='b'/> Prioritize alarms: rank them, group them, and "
           "suppress the consequences, so the first cause stays visible. <bookmark mark='c'/> Train for the "
           "unexpected, with simulator time on failures the procedures don't cover. <bookmark mark='d'/> And human "
           "factors by law: control-room design reviews became part of licensing.")
