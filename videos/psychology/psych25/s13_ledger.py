from __future__ import annotations

from explainer import storyboard as B

from videos.psychology.psych25.common import *  # noqa: F403


class Ledger(VoiceoverScene):
    def construct(self):
        self.card()
        self.row_fitts()
        self.row_bound()
        self.row_errors()
        self.row_lip()
        self.row_stop()
        self.tally()

    def card(self):
        card = chapter_card(12, r"The Ledger", r"What happened when today's findings were checked?", lit=(),
                            part=PART, scale=("mind",), marr=("what",))
        with self.voiceover("Chapter twelve. The Ledger."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    @staticmethod
    def _row(key):
        return {f.key: f for f in ledger.rows(part=PART)}[key]

    def _show(self, card, vo, marks="abcd"):
        self.play(FadeIn(card.box), FadeIn(card.tag), FadeIn(card.claim))
        vo.wait_until(marks[0])
        self.play(FadeIn(card.original, shift=RIGHT * 0.15))
        vo.wait_until(marks[1])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.record], lag_ratio=0.6), run_time=1.5)
        vo.wait_until(marks[2])
        self.play(FadeIn(card.note))
        vo.wait_until(marks[3])
        self.play(FadeIn(card.status, scale=1.3))

    def row_fitts(self):
        card = ledger_card(self._row("fitts_law"), width=13.2, font_size=24, fill=7.0)
        with self.voiceover(
            "Five rows today; Hick's law already has its row, from Part 1. The first: the time of an aimed movement grows with the logarithm of twice the distance over the "
            "width. <bookmark mark='a'/> The original: Fitts, 1954, with the tapping plates. <bookmark mark='b'/> "
            "The record: Fitts and Peterson's single movements in 1964, and decades of pointing studies with hands, "
            "feet, mice and fingers, summarized by Scott MacKenzie and colleagues. <bookmark mark='c'/> One of the "
            "most reliable laws in psychology, and an international standard for testing pointing devices. "
            "<bookmark mark='d'/> Replicated."
        ) as vo:
            self._show(card, vo)
        self.wait(1.0)
        self.clear_scene()

    def row_bound(self):
        card = ledger_card(self._row("speed_bound"), width=13.2, font_size=24, fill=7.0)
        with self.voiceover(
            "The second: instructions to be fast or accurate act on the diffusion model's bound. "
            "<bookmark mark='a'/> The original: Ratcliff and Rouder, 1998. <bookmark mark='b'/> The record: Voss "
            "and colleagues' four manipulations in 2004, Wagenmakers and colleagues' seventeen people in 2008, "
            "refitted in this part, and Rae and colleagues in 2014, who found the drift moving too. "
            "<bookmark mark='c'/> The bound moves every time; it isn't the only thing that moves. "
            "<bookmark mark='d'/> Replicated."
        ) as vo:
            self._show(card, vo)
        self.wait(1.0)
        self.clear_scene()

    def row_errors(self):
        card = ledger_card(self._row("fast_slow_errors"), width=13.2, font_size=24, fill=7.0)
        with self.voiceover(
            "The third: errors are faster than correct answers when speed is stressed, and slower when accuracy is. "
            "<bookmark mark='a'/> The original: Ratcliff and Rouder, 1998. <bookmark mark='b'/> The record: the "
            "seventeen people refitted in this part, thirteen with fast errors under speed and fourteen with slow "
            "errors under accuracy, and Ratcliff and McKoon's review of two-choice tasks in 2008. "
            "<bookmark mark='c'/> A regular pattern that four numbers can't produce, and the full model can. "
            "<bookmark mark='d'/> Replicated."
        ) as vo:
            self._show(card, vo)
        self.wait(1.0)
        self.clear_scene()

    def row_lip(self):
        card = ledger_card(self._row("lip_ramping"), width=13.2, font_size=24, fill=7.0)
        with self.voiceover(
            "The fourth: single neurons in LIP accumulate evidence, ramping to a bound. <bookmark mark='a'/> The "
            "original: Roitman and Shadlen, 2002. <bookmark mark='b'/> The record: Latimer and colleagues' steps in "
            "2015, Shadlen and colleagues' reply in 2016, and Steinemann and colleagues' population recordings in "
            "2024. <bookmark mark='c'/> The population looks like diffusion; whether single neurons ramp or step is "
            "unsettled. <bookmark mark='d'/> Contested."
        ) as vo:
            self._show(card, vo)
        self.wait(1.0)
        self.clear_scene()

    def row_stop(self):
        card = ledger_card(self._row("stop_race"), width=13.2, font_size=24, fill=7.0)
        with self.voiceover(
            "And the fifth: stopping is a race between independent go and stop processes, from which the stop time "
            "can be read. <bookmark mark='a'/> The original: Logan and Cowan, 1984. <bookmark mark='b'/> The "
            "record: Verbruggen and colleagues' consensus guide in 2019, and Bissett and colleagues in 2021, who "
            "found independence badly violated at short delays. <bookmark mark='c'/> The race predicts the "
            "inhibition function well; its central assumption fails where the delays are short. "
            "<bookmark mark='d'/> Contested."
        ) as vo:
            self._show(card, vo)
        self.wait(1.0)
        self.clear_scene()

    def tally(self):
        counts = {}
        for f in ledger.rows(part=PART):
            counts[f.status] = counts.get(f.status, 0) + 1
        assert counts == {"replicated": 3, "contested": 2}
        with self.voiceover(
            "The tally. <bookmark mark='a'/> Three rows replicated: the old laws of choice and movement time hold, "
            "seventy years on. <bookmark mark='b'/> The diffusion model's parameters mostly mean what they claim, "
            "and where they don't, the exceptions have been measured. <bookmark mark='c'/> What's contested lies "
            "where models meet neurons, and where assumptions meet data: whether single neurons ramp or step, and "
            "whether going and stopping really race independently."
        ) as vo:
            B.storyboard(self, vo, "bc", [
                B.Panel(B.pair(B.pic("shield_check"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"the old laws of speed still hold"),
                B.Panel(B.pair(B.pic("gauge_face"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"the model's dials mostly mean what they say"),
                B.Panel(B.pair(B.pic("latent"), B.say_(r"?", "#4CD98A"), B.pic("neuron"), h=2.2, w=3.0, buff=0.6), r"argued: where models meet neurons"),
            ])
        self.clear_scene()
