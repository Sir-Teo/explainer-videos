from __future__ import annotations

from videos.psychology.psych51.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card_section(self, 14, r"In practice: \ a takeover request, \ designed", r"How would you hand a car back to "
                     r"its driver?", scale=("person", "society"))
        self.where()
        self.design()
        self.timeline()
        self.case()

    def where(self):
        board_section(self, [
            ("plane clipboard", r"aviation", MODEL),
            ("insulin_pen person shield_check", r"medical devices", SYMP),
            ("bell_ring tv", r"control rooms", PERSON),
            ("car eye", r"vehicles", AUTH),
        ], narration="Where does this work get done? <bookmark mark='a'/> In aviation, where certification asks for a "
           "human-factors case for cockpit designs, and incidents are reported without blame and analysed. "
           "<bookmark mark='b'/> In medical devices, where usability standards require testing with real users on the "
           "tasks where a use error could harm. <bookmark mark='c'/> In control rooms for nuclear power, rail and the "
           "grid: alarm management targets, procedure design, and simulator training. <bookmark mark='d'/> And in "
           "vehicles: driver monitoring, takeover requests, and the evidence that drivers of partly automated cars "
           "look away.")

    def design(self):
        board_section(self, [
            ("car toll_road 40", r"40 seconds of road it can handle", WHITE),
            ("!eye car", r"the driver is out of the loop", MODEL),
            ("controller target", r"most in control before time runs out", GOOD),
        ], narration="Here's a worked design. <bookmark mark='a'/> The situation: a level-three car on a motorway. The system "
           "will reach the end of the road it can handle in forty seconds, or it meets a fault now. "
           "<bookmark mark='b'/> What we know: chapter nine's takeover times stretch with reliability, and a driver "
           "out of the loop has lost awareness at levels two and three. <bookmark mark='c'/> The target: most drivers "
           "stable and in control before the budget runs out, measured in a simulator, with a criterion written down "
           "in advance, as Part 43 asked.")

    def timeline(self):
        head = heading(r"A takeover request, \ in four steps")
        steps = [
            (r"early", r"a planned end of automation: \ an advisory at 40 s, \ shown and spoken, \ with the reason",
             GOOD),
            (r"request", r"at about 10 s: \ a sound, \ a seat vibration and a display, \ three channels for Wickens's "
                         r"pools", MODEL),
            (r"check", r"driver monitoring confirms eyes on the road and hands on the wheel before handing over",
             PERSON),
            (r"fallback", r"no response: \ the car slows and stops in the safest lane it can reach, \ hazard lights on",
             AUTH),
        ]
        line = Line([-6.0, 1.2, 0], [6.0, 1.2, 0], color=GREY_B, stroke_width=3)
        ticks, boxes = VGroup(), VGroup()
        xs = np.linspace(-4.6, 4.6, 4)
        for x, (name, what, col) in zip(xs, steps):
            ticks.add(Dot([x, 1.2, 0], radius=0.12, color=col))
            boxes.add(VGroup(word_chip(name, col, 21, width=2.4), wrapped_label(what, 2.8, 17, WHITE))
                      .arrange(DOWN, buff=0.2).next_to([x, 1.2, 0], DOWN, buff=0.35))
        foot = wrapped_label(r"each step is a hypothesis about a person, \ tested in the simulator against the target, "
                             r"\ and again on the road", 12.0, 20, YOU).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "A takeover request, in four steps. <bookmark mark='a'/> Early: for a planned end of automation, an "
            "advisory at forty seconds, shown and spoken, with the reason. <bookmark mark='b'/> The request, at about "
            "ten seconds: a sound, a seat vibration and a display. Three channels, one for each of Wickens's pools. "
            "<bookmark mark='c'/> A check: driver monitoring confirms eyes on the road and hands on the wheel before "
            "the car hands over. <bookmark mark='d'/> And a fallback. If there's no response, the car slows and stops "
            "in the safest lane it can reach, with the hazard lights on. <bookmark mark='e'/> Each step is a "
            "hypothesis about a person, tested in the simulator against the target, and again on the road."
        ) as vo:
            self.play(FadeIn(head), Create(line))
            for m, t, b in zip("abcd", ticks, boxes):
                vo.wait_until(m)
                self.play(FadeIn(t, scale=1.4), FadeIn(b, shift=DOWN * 0.15))
            vo.wait_until("e")
            self.play(FadeIn(foot))
        self.clear_scene()

    def case(self):
        board_section(self, [
            ("person clipboard clock", r"the tasks, and the time for each", WHITE),
            ("stop_sign reject", r"what could go wrong at each step", MODEL),
            ("flask p5 clipboard", r"the tests, failures included", PERSON),
            ("weights ?", r"what risk remains, in numbers", AUTH),
            ("repeat book", r"and a plan to learn, without blame", GOOD),
        ], narration="All of this goes into a safety case. <bookmark mark='a'/> Its human-factors section lists the tasks: what "
           "the person must perceive, decide and do, and in how long. <bookmark mark='b'/> The hazards: for each step, "
           "the slips, lapses and mistakes that could happen there. <bookmark mark='c'/> The evidence: user tests and "
           "simulator studies, with their samples, criteria and failures. <bookmark mark='d'/> The residual risk: what "
           "remains, and why it's acceptable, in numbers where possible. <bookmark mark='e'/> And a plan to learn from "
           "the field, reading incident reports for design, not for blame.")
