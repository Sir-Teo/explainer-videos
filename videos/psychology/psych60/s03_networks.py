from __future__ import annotations

from videos.psychology.psych60.common import *  # noqa: F403


class Networks(VoiceoverScene):
    def construct(self):
        card_section(self, 2, r"Networks as models of the mind", r"When does a network explain a brain?",
                     scale=("brain",), marr=("how",))
        self.vision()
        self.language()
        self.lesson()

    def vision(self):
        board_section(self, [
            ("photo > neural_net = brain", r"trained on photos, it predicts the visual brain", GOOD),
            ("clipboard robot_head*3", r"many networks, scored on many brains", MODEL),
            ("elephant ? tiles", r"but it sees texture where we see shape", AUTH),
            ("target /= gear", r"predicting isn't sharing a mechanism", PERSON),
        ], narration="When does a network explain a brain? First, vision. <bookmark mark='a'/> In 2016 Daniel Yamins and James "
           "DiCarlo showed that networks trained only to recognize objects predict the responses of neurons along "
           "the ventral stream, Part 14's pathway, better than models built by hand. <bookmark mark='b'/> Benchmarks "
           "now score many networks against many neural and behavioural data sets. <bookmark mark='c'/> But their "
           "errors differ from people's. They weigh texture over shape, and images altered imperceptibly can change "
           "their answer. <bookmark mark='d'/> In 2023 Jeffrey Bowers and colleagues argued that predicting neural "
           "data well isn't evidence of the same mechanism, and that networks should be tested with psychology's "
           "controlled experiments.", tag=published_tag(r"Yamins \& DiCarlo (2016)"))

    def language(self):
        board_section(self, [
            ("book clock robot_head", r"its surprise predicts how long you read", GOOD),
            ("shield_check speech ? brain", r"good grammar isn't good reasoning", MODEL),
            ("cradle << bookshelf", r"a child needs far fewer words", AUTH),
            ("robot_head /= cradle", r"it shows what text can teach, not how we learn", YOU),
        ], narration="Second, language. <bookmark mark='a'/> Part 23 showed that a language model's surprisal predicts reading "
           "times and the N400. <bookmark mark='b'/> Kyle Mahowald and colleagues separate formal competence, "
           "grammar, which models have, from functional competence, reasoning, knowledge and social sense, which is "
           "uneven. <bookmark mark='c'/> And there's a data gap. Children learn language from orders of magnitude "
           "fewer words than models are trained on. <bookmark mark='d'/> So a model can be a good model of what's "
           "learnable from text, and a poor model of how a child learns.")

    def lesson(self):
        board_section(self, [
            ("target /= gear", r"Marr's levels", MODEL),
            ("reject /= reject", r"error patterns", PERSON),
            ("flask wedge", r"controlled tests", GOOD),
            ("robot_head magnifier wrench", r"the payoff", YOU),
        ], narration="So, behaviour matched is not mechanism shared. <bookmark mark='a'/> A network can match people at "
           "Marr's level of what's computed and differ in how it's done, as Part 1 set out. <bookmark mark='b'/> "
           "Compare which items each one gets wrong, not overall accuracy. <bookmark mark='c'/> Use the controlled "
           "tests of the previous parts: minimal pairs, dissociations and illusions. <bookmark mark='d'/> And the "
           "payoff: a network that passes them is a candidate theory you can open and lesion, which brains rarely "
           "allow.")
