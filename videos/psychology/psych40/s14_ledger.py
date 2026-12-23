from __future__ import annotations

from explainer import storyboard as B

from videos.psychology.psych40.common import *  # noqa: F403

ROWS = [
    ("exposure_efficacy",
     "Eight new rows today. The first: treatments built on exposure reduce anxiety more than control conditions. "
     "<bookmark mark='a'/> The original: Wolpe's systematic desensitization, 1958. <bookmark mark='b'/> The record: a "
     "meta-analysis of placebo-controlled trials, and the inhibitory-learning review. <bookmark mark='c'/> Among the "
     "best-supported treatments in psychology. <bookmark mark='d'/> Replicated."),
    ("fear_renewal",
     "The second: extinguished fear returns with a change of context, with time, or after a reminder. "
     "<bookmark mark='a'/> The original: Bouton and Bolles, 1979. <bookmark mark='b'/> The record: a review of animal "
     "and human studies. <bookmark mark='c'/> Extinction is new, context-bound learning. <bookmark mark='d'/> "
     "Replicated."),
    ("learned_helplessness",
     "The third: animals given uncontrollable shock later fail to escape. <bookmark mark='a'/> The original: "
     "Seligman and Maier, 1967. <bookmark mark='b'/> The record: their own 2016 review. <bookmark mark='c'/> The "
     "effect replicates; its explanation was reversed. <bookmark mark='d'/> Replicated."),
    ("attention_bias_modification",
     "The fourth: training attention away from threat reduces anxiety. <bookmark mark='a'/> The original: MacLeod "
     "and colleagues, 2002. <bookmark mark='b'/> The record: a meta-analysis of the trials. <bookmark mark='c'/> Small "
     "effects that vanished after correcting for bias. <bookmark mark='d'/> Failed."),
    ("serotonin_deficit",
     "The fifth: depression is a shortage of serotonin. <bookmark mark='a'/> The original: the monoamine "
     "hypothesis, 1965. <bookmark mark='b'/> The record: the 2022 umbrella review. <bookmark mark='c'/> No consistent "
     "evidence, as stated. <bookmark mark='d'/> Failed."),
    ("antidepressants_placebo",
     "The sixth: antidepressants beat placebo. <bookmark mark='a'/> The original analysis here: Kirsch and "
     "colleagues, 2008. <bookmark mark='b'/> The record: five hundred and twenty-two trials. <bookmark mark='c'/> A "
     "real average effect, and a modest one. <bookmark mark='d'/> Replicated, smaller."),
    ("httlpr_stress",
     "The seventh: stress causes depression more often in carriers of a serotonin gene variant. "
     "<bookmark mark='a'/> The original: Caspi and colleagues, 2003. <bookmark mark='b'/> The record: thirty-eight "
     "thousand people, and the candidate-gene tests of 2019. <bookmark mark='c'/> No interaction. "
     "<bookmark mark='d'/> Failed."),
    ("suicide_prediction",
     "And the eighth: known risk factors predict who will attempt suicide with useful accuracy. "
     "<bookmark mark='a'/> The original test: Pokorny, 1983. <bookmark mark='b'/> The record: fifty years of studies. "
     "<bookmark mark='c'/> Associations are real; individual prediction is poor. <bookmark mark='d'/> Failed."),
]


class Ledger(VoiceoverScene):
    def construct(self):
        self.card()
        for key, text in ROWS:
            self.row(key, text)
        self.tally()

    def card(self):
        card = chapter_card(13, r"The Ledger", r"What happened when today's findings were checked?", lit=(),
                            part=PART, scale=("person",), marr=("what",))
        with self.voiceover("Chapter thirteen. The Ledger."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    @staticmethod
    def _get(key):
        return {f.key: f for f in ledger.rows(part=PART)}[key]

    def row(self, key, text):
        card = ledger_card(self._get(key), width=13.2, font_size=21, fill=7.0)
        with self.voiceover(text) as vo:
            self.play(FadeIn(card.box), FadeIn(card.tag), FadeIn(card.claim))
            vo.wait_until("a")
            self.play(FadeIn(card.original, shift=RIGHT * 0.15))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.record], lag_ratio=0.6),
                      run_time=1.5)
            vo.wait_until("c")
            self.play(FadeIn(card.note))
            vo.wait_until("d")
            self.play(FadeIn(card.status, scale=1.3))
        self.wait(1.0)
        self.clear_scene()

    def tally(self):
        counts = {}
        for f in ledger.rows(part=PART):
            counts[f.status] = counts.get(f.status, 0) + 1
        assert counts == {"replicated": 3, "replicated, smaller": 1, "failed": 4}, counts
        with self.voiceover(
            "The tally. <bookmark mark='a'/> What holds: exposure, the return of fear, helplessness, and a small "
            "advantage of antidepressants over placebo. <bookmark mark='b'/> What failed: attention training, the "
            "serotonin-deficit story, a celebrated gene-by-stress interaction, and predicting suicide from risk "
            "factors. <bookmark mark='c'/> The learning models hold up better than the chemical and genetic stories."
        ) as vo:
            B.storyboard(self, vo, "bc", [
                B.Panel(B.pair(B.pic("door"), B.pic("lever"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"exposure, and control: they hold"),
                B.Panel(B.pair(B.crossed(B.pic("helix")), B.crossed(B.pic("crystal")), h=2.6, w=3.6, buff=0.7), r"chemical stories, and predicting suicide: no"),
                B.Panel(B.pair(B.pic("brain"), B.pic("growth_line"), h=2.6, w=3.6, buff=0.7), r"the learning models last best"),
            ])
        self.clear_scene()
