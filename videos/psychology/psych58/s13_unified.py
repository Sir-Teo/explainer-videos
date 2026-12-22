from __future__ import annotations

from explainer import storyboard as B
from explainer.industry import draw as D

from videos.psychology.psych58.common import *  # noqa: F403

PRINCIPLES = [
    (r"efficient coding", r"after-effects, \ repulsive biases, \ Laughlin's curve", r"risked, \ held", GOOD),
    (r"normalization", r"gain changes, \ suppression, \ attention effects", r"risked, \ held", GOOD),
    (r"predictive coding", r"separate error neurons, \ suppression of the expected", r"risked, \ mixed", PERSON),
    (r"Bayesian brain", r"cue weights from measured noise", r"risked where priors are measured", PERSON),
    (r"free-energy principle", r"nothing on its own; \ its models predict", r"not risked", AUTH),
]


class Unified(VoiceoverScene):
    def construct(self):
        card_section(self, 12, r"Unified theories", r"What would a theory of everything a mind does have to risk?",
                     scale=("person", "brain"))
        self.newell()
        self.scorecard()

    def newell(self):
        rows_section(self, r"You can't play twenty questions with nature", [
            (r"Newell, \ 1973: \ psychology studies effect after effect, \ each with its own little model, \ and will "
             r"never add up", WHITE),
            (r"his answer: \ unified theories of cognition, \ one architecture that does every task", MODEL),
            (r"ACT-R (Anderson) and Soar (Laird, \ Newell and Rosenbloom): \ decades of models of memory, \ skill and "
             r"problem solving in one system", PERSON),
            (r"the common model of cognition, \ 2017: \ what those architectures agree on", GOOD),
            (r"today's rivals: \ large brain simulations, \ and models trained on many experiments at once (Part 60)",
             YOU),
        ], "What would a theory of everything a mind does have to risk? <bookmark mark='a'/> In 1973 Allen Newell "
           "complained that psychology studies effect after effect, each with its own little model, and will never "
           "add up. You can't play twenty questions with nature and win. <bookmark mark='b'/> His answer was unified "
           "theories of cognition: one architecture that does every task. <bookmark mark='c'/> John Anderson's "
           "ACT-R, and Soar, built by John Laird, Newell and Paul Rosenbloom, have decades of models of memory, skill "
           "and problem solving in one system. <bookmark mark='d'/> In 2017 the common model of cognition set out "
           "what those architectures agree on. <bookmark mark='e'/> Today's rivals are large brain simulations, and "
           "models trained on many experiments at once, which Part 60 takes up.",
           tag=historical_tag(r"Newell (1973)"))

    def scorecard(self):
        with self.voiceover(
            "Here's each principle in this part, and what it risked. <bookmark mark='a'/> Efficient coding predicted "
            "after-effects, repulsive biases and Laughlin's curve before they were measured, and held. "
            "<bookmark mark='b'/> Normalization predicted gain changes, suppression, and attention effects, and held. "
            "<bookmark mark='c'/> Predictive coding predicted separate error neurons and suppression of the expected, "
            "with mixed results. <bookmark mark='d'/> The Bayesian brain risked cue weights from measured noise, and "
            "does well where priors are measured. <bookmark mark='e'/> The free-energy principle risks nothing on its "
            "own. Its models predict. <bookmark mark='f'/> The more a principle explains without measurement, the "
            "less it has risked."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(B.pic("target"), B.pic("clipboard")), r"what did each principle risk?"),
                B.Panel(B.pair(B.pic("transport"), B.pic("shield_check")), r"efficient coding: predicted first, and held"),
                B.Panel(B.pair(D.scales(), B.pic("shield_check")), r"normalization: held"),
                B.Panel(B.pair(B.pic("bell_ring"), B.pic("two_paths")), r"predictive coding: mixed"),
                B.Panel(B.pair(B.pic("bell_shift"), B.pic("shield_check")), r"the Bayesian brain: good where priors are measured"),
                B.Panel(B.crossed(B.pic("dice")), r"free energy: risks nothing on its own"),
                B.Panel(B.pic("lever"), r"explain more, measure less: less at risk"),
            ])
        self.clear_scene()
