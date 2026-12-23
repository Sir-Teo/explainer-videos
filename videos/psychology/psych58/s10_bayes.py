from __future__ import annotations

from videos.psychology.psych58.common import *  # noqa: F403


class Bayes(VoiceoverScene):
    def construct(self):
        card_section(self, 9, r"The Bayesian brain and its critics", r"Optimal against what?")
        self.successes()
        self.critics()
        self.test()

    def successes(self):
        board_section(self, [
            ("eye hand scales", r"sight and touch, weighted by their noise", GOOD),
            ("target hand hist", r"reaching, allowing for your own wobble", MODEL),
            ("cloud car clock", r"in fog, slower is the better guess", PERSON),
            ("ruler target shield_check", r"exact predictions, nothing left to tune", YOU),
        ], narration="Optimal against what? First, where the Bayesian account earned its place. <bookmark mark='a'/> Cue "
           "combination: vision and touch are weighted by their reliabilities, as the optimum requires. That was Marc "
           "Ernst and Martin Banks in 2002, and Part 14. <bookmark mark='b'/> Motor control: people learn the "
           "distribution of perturbations and their own noise, and plan accordingly, as Konrad Kording and Daniel "
           "Wolpert showed. <bookmark mark='c'/> Illusions as optimal guesses: a prior for slow motion explains why "
           "things look slower at low contrast. <bookmark mark='d'/> The strength is quantitative predictions from "
           "measured noise, with no free weights.")

    def critics(self):
        board_section(self, [
            ("book brain ?", r"just-so stories", AUTH),
            ("wrench ?", r"theory or tool", MODEL),
            ("reject target ?", r"suboptimality", PERSON),
            ("ruler shield_check", r"the defence", GOOD),
        ], narration="Now the critics. <bookmark mark='a'/> Jeffrey Bowers and Colin Davis called many Bayesian accounts "
           "just-so stories: with priors and likelihoods chosen after the fact, any behaviour can be called optimal. "
           "<bookmark mark='b'/> Matt Jones and Bradley Love warned against Bayesian fundamentalism, which fits data "
           "without asking how the computation is done. <bookmark mark='c'/> Dobromir Rahnev and Rachel Denison "
           "showed that people are reliably suboptimal in many tasks, and argued the useful question is how. "
           "<bookmark mark='d'/> The defence: used as a model with measured priors, the Bayesian account predicts. "
           "Used as a description of everything, it doesn't.", tag=published_tag(r"Bowers \& Davis (2012)"))

    def test(self):
        board_section(self, [
            ("ruler world", r"measure the prior by itself", WHITE),
            ("ruler random_walk", r"measure the noise by itself", MODEL),
            ("!dice target", r"then predict, with nothing left to fit", GOOD),
            ("robot_head vs robot_head", r"against a rival, not against nothing", PERSON),
        ], narration="So how do you keep it honest? <bookmark mark='a'/> Measure the prior independently: from the "
           "environment's statistics, like Laughlin's fly, or from training. <bookmark mark='b'/> Measure the noise "
           "independently, from discrimination thresholds. <bookmark mark='c'/> Then predict a new task with no "
           "parameters left to fit. <bookmark mark='d'/> And compare against a named alternative, not against no "
           "model at all. That's Part 48's model comparison.")
