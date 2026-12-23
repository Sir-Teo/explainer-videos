from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych41.common import *  # noqa: F403

ROWS = [
    ("hollow_mask_schizophrenia",
     "Eight new rows today. The first: people with schizophrenia are fooled less often by the hollow mask. "
     "<bookmark mark='a'/> The original: Emrich, 1989. <bookmark mark='b'/> The record: two later studies, one with "
     "brain imaging. <bookmark mark='c'/> Replicated, in small samples; a large preregistered test is still missing. "
     "<bookmark mark='d'/> Replicated."),
    ("antipsychotic_efficacy",
     "The second: antipsychotics reduce positive symptoms and prevent relapse better than placebo. "
     "<bookmark mark='a'/> The original: Delay and Deniker, 1952. <bookmark mark='b'/> The record: meta-analyses of "
     "relapse prevention and of sixty years of trials. <bookmark mark='c'/> A real effect, with real costs. "
     "<bookmark mark='d'/> Replicated."),
    ("strong_prior_hallucinations",
     "The third: voice hearers weight priors more, and so hear conditioned tones more often. <bookmark mark='a'/> "
     "The original: Powers, Mathys and Corlett, 2017. <bookmark mark='b'/> The record: a follow-up by the same group. "
     "<bookmark mark='c'/> Few independent tests, and an open question about what the model predicts uniquely. "
     "<bookmark mark='d'/> Contested."),
    ("rat_park",
     "The fourth: rats in a social colony drink far less morphine than rats alone. <bookmark mark='a'/> The original: "
     "Alexander and colleagues, 1978. <bookmark mark='b'/> The record: a replication that found little difference. "
     "<bookmark mark='c'/> Told more often than tested. <bookmark mark='d'/> Contested."),
    ("contingency_management",
     "The fifth: paying for drug-free samples increases abstinence. <bookmark mark='a'/> The original: Higgins and "
     "colleagues, 1991. <bookmark mark='b'/> The record: a meta-analysis of the trials. <bookmark mark='c'/> It works "
     "while the incentives last. <bookmark mark='d'/> Replicated."),
    ("vaccines_autism",
     "The sixth: the measles, mumps and rubella vaccine causes autism. <bookmark mark='a'/> The original: Wakefield "
     "and colleagues, 1998. <bookmark mark='b'/> The record: the retraction, and a cohort of six hundred and "
     "fifty-seven thousand children. <bookmark mark='c'/> Misconduct, and no association. <bookmark mark='d'/> "
     "Retracted."),
    ("facilitated_communication",
     "The seventh: facilitated typing lets non-speaking autistic people communicate. <bookmark mark='a'/> The "
     "original: Biklen, 1990. <bookmark mark='b'/> The record: controlled tests, and a review. <bookmark mark='c'/> "
     "The messages came from the facilitators. <bookmark mark='d'/> Failed."),
    ("adhd_stimulants",
     "And the eighth: stimulants reduce ADHD symptoms more than behavioural treatment alone. <bookmark mark='a'/> "
     "The original: the MTA trial, 1999. <bookmark mark='b'/> The record: its three-year follow-up, and a network "
     "meta-analysis of short-term trials. <bookmark mark='c'/> Short-term benefit holds; the long-term advantage "
     "faded. <bookmark mark='d'/> Replicated, smaller."),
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
        assert counts == {"replicated": 3, "contested": 2, "retracted": 1, "failed": 1, "replicated, smaller": 1}, counts
        with self.voiceover(
            "The tally. <bookmark mark='a'/> What holds: the hollow-mask difference, antipsychotics, contingency "
            "management, and stimulants in the short term. <bookmark mark='b'/> What's argued: hallucinations as "
            "strong priors, and Rat Park. <bookmark mark='c'/> What fell: the vaccine fraud, and facilitated "
            "communication, both settled by plain controlled tests."
        ) as vo:
            B.storyboard(self, vo, "bc", [
                B.Panel(B.pair(B.pic("hollow_mask"), D.tablet(1.1), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"the mask, the medicines, the vouchers: they hold"),
                B.Panel(B.pair(B.pic("speaker"), B.say_(r"?", "#FF7A7A"), B.pic("rat"), h=2.2, w=3.0, buff=0.6), r"voices as beliefs, and Rat Park: argued"),
                B.Panel(B.pair(B.crossed(B.pic("syringe")), B.crossed(B.pic("hand")), h=2.6, w=3.6, buff=0.7), r"the vaccine fraud fell to plain tests"),
            ])
        self.clear_scene()
