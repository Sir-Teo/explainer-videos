from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych14.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.solid()
        self.statistics()
        self.molyneux()
        self.infant()
        self.commits()
        self.rivals()

    def card(self):
        card = chapter_card(14, r"Frontier: \ where priors come from", r"Are the visual system's assumptions learned?",
                            lit={1688: r"Molyneux", 2011: r"Held", 2024: r"Vong"}, part=PART, scale=("mind",),
                            marr=("what",))
        with self.voiceover("Chapter fourteen. The frontier: where priors come from."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def solid(self):
        with self.voiceover(
            "Here's where things stand. <bookmark mark='a'/> Solid: images don't determine the scenes that made them, "
            "and perception adds assumptions to close the gap. Many illusions follow from good assumptions used in the "
            "wrong place. Cues are weighted by their reliability, often close to the optimum. And there's a hierarchy "
            "of areas for objects, with regions selective for faces. <bookmark mark='b'/> Argued: where the priors "
            "come from; whether the brain represents probabilities, or merely acts as if it did; how much of seeing "
            "is inference at all; and what deep networks explain. Let's take them in turn."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.pic("two_paths"), r"where things stand"),
                B.Panel(B.row(B.named(B.pair(B.pic("shield_check")), r"solid", size=40), B.pic("eye"), D.scales(), B.pic("brain"), buff=0.9), r"assumptions, weighted cues, a hierarchy"),
                B.Panel(B.row(B.named(B.pair(B.pic("two_chairs")), r"argued", size=40), B.pic("dice"), B.pic("robot_head"), buff=0.9), r"where priors come from; what networks explain"),
            ])
        self.clear_scene()

    def statistics(self):
        with self.voiceover(
            "If priors are summaries of the world, they should match its statistics. <bookmark mark='a'/> In some "
            "cases they've been checked. <bookmark mark='b'/> Measured in photographs of natural scenes, nearby edges "
            "tend to continue smoothly, at about the rates that predict how people group contours: the law of good "
            "continuation, found in the world. <bookmark mark='c'/> In 2006, Alan Stocker and Eero Simoncelli went "
            "the other way, and fitted each observer's speed prior from their own judgments of speed at different "
            "contrasts. It came out peaked at zero, with heavier tails than a normal distribution. "
            "<bookmark mark='d'/> And chapter seven's light-from-above prior moved after an hour or two of training. "
            "<bookmark mark='e'/> What isn't known is the timescale: whether a given prior is learned in a lifetime, "
            "in infancy, or over evolution, and the answer may be different for each."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("world"), B.say_(r"$=$", "#5AC8FA"), B.pic("brain"), B.say_("?", "#5AC8FA"), h=1.9, w=2.4), r"do our priors match the world?"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("world"), h=2.6, w=3.6, buff=0.7), r"sometimes it's been checked"),
                B.Panel(B.pair(D.phone(2.2), B.pic("wave"), h=2.6, w=3.6, buff=0.7), r"in photographs, edges continue smoothly"),
                B.Panel(B.pair(B.pic("bell"), B.say_(r"0", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"each person's own prior: slow is likely"),
                B.Panel(B.pair(D.sun(1.0), B.pic("hourglass"), h=2.6, w=3.6, buff=0.7), r"and it moves after an hour of training"),
                B.Panel(B.pair(B.pic("cradle"), B.say_(r"or", "#48D6C8"), B.pic("helix"), B.say_("?", "#48D6C8"), h=1.9, w=2.4), r"learned in a lifetime, or over evolution?"),
            ])
        self.clear_scene()

    def molyneux(self):
        with self.voiceover(
            "One question about where perception comes from is over three hundred years old. "
            "<bookmark mark='a'/> In 1688, the Irish scientist William Molyneux wrote to the philosopher John Locke. "
            "Suppose a man born blind, who has learned to tell a cube from a sphere by touch, <bookmark mark='b'/> "
            "were suddenly made to see. Could he tell, by sight alone, which was the cube? Locke and Molyneux thought "
            "not. <bookmark mark='c'/> In 2011, Richard Held, Pawan Sinha and colleagues finally asked, with children "
            "in India born with cataracts and treated in Project Prakash. Within two days of surgery, they could see "
            "the shapes clearly, and could match one seen shape to another. <bookmark mark='d'/> But matching a "
            "shape they'd felt to one they saw was near chance. Within days, it was much better. "
            "<bookmark mark='e'/> So some links between the senses must be learned, and are learned quickly. And "
            "recall that the Müller-Lyer illusion was there from the start. Some assumptions seem to need experience; "
            "others don't."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.named(B.pair(B.say_(r"$300+$", "#5AC8FA")), r"years", size=40), B.say_("?", "#5AC8FA"), buff=0.9), r"an old question"),
                B.Panel(B.pair(B.pic("hand"), VGroup(Square(1.5, stroke_width=0, fill_opacity=1, color="#5AC8FA"), Circle(radius=0.8, stroke_width=0, fill_opacity=1, color="#FF9F43")).arrange(RIGHT, buff=0.5), h=2.6, w=3.6, buff=0.7), r"1688: a blind man knows them by touch"),
                B.Panel(B.pair(B.pic("eye"), B.say_("?", "#4CD98A"), VGroup(Square(1.5, stroke_width=0, fill_opacity=1, color="#5AC8FA"), Circle(radius=0.8, stroke_width=0, fill_opacity=1, color="#FF9F43")).arrange(RIGHT, buff=0.5), h=2.2, w=3.0, buff=0.6), r"now he sees: which is which?"),
                B.Panel(B.pair(B.pic("cradle"), B.pic("eye"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"2011: children, two days after surgery"),
                B.Panel(B.then(B.pair(B.pic("hand")), B.pair(B.pic("eye"), B.pic("calendar"))), r"felt to seen: chance, then days later, better"),
                B.Panel(B.pair(B.pic("brain"), B.pic("links"), h=2.6, w=3.6, buff=0.7), r"some links need learning, and learn fast"),
            ])
        self.clear_scene()

    def infant(self):
        head = heading(r"How much can one childhood teach?")
        tag = published_tag(archive.VONG_2024.cite)
        with self.voiceover(
            "A new kind of evidence comes from cameras worn on infants' heads. <bookmark mark='a'/> Some families "
            "have recorded what one child sees and hears, an hour or two a week, for years. "
            "<bookmark mark='b'/> In 2024, Wai Keen Vong, Brenden Lake and colleagues trained a network on sixty-one "
            "hours of video from one child, recorded between six and twenty-five months of age. "
            "<bookmark mark='c'/> That's about one percent of the child's waking hours. From it, the network learned "
            "to link many words to the objects they name, and its visual features carried over to new images. "
            "<bookmark mark='d'/> So a fair amount of what vision knows can be learned from one child's experience, by "
            "a learner with no built-in knowledge of objects. <bookmark mark='e'/> Whether infants actually learn that "
            "way, and what they bring with them, is the subject of Part 30, the infant mind."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("cradle"), B.pic("eye"), h=2.6, w=3.6, buff=0.7), r"how much can one childhood teach?"),
                B.Panel(B.pair(B.pic("cradle"), D.tv(2.4), B.pic("calendar"), h=2.2, w=3.0, buff=0.6), r"a camera on one child's head"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"61", "#4CD98A")), r"hours of video", size=40), B.pic("robot_head"), buff=0.9), r"2024: a network watched it all"),
                B.Panel(B.then(B.pair(B.donut(0.01, "#5AC8FA", says=r"1\%")), B.pair(B.pic("speech"))), r"one percent of waking hours, and words"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("light_bulb"), h=2.6, w=3.6, buff=0.7), r"much can be learned with nothing built in"),
                B.Panel(B.pair(B.pic("cradle"), B.say_("?", "#48D6C8"), h=2.6, w=3.6, buff=0.7), r"do infants learn that way? Part 30"),
            ], tag=tag)
        self.clear_scene()

    def commits(self):
        with self.voiceover(
            "What does calling perception Bayesian commit you to? It depends on the level. "
            "<bookmark mark='a'/> At Marr's first level, it says what the problem is, inference under uncertainty, "
            "and gives a benchmark, the best possible answer, to compare people with. That's uncontroversial, and "
            "useful. <bookmark mark='b'/> At the second level it says much more: that the brain represents whole "
            "probability distributions, not single guesses. Some theorists argue that the noisy firing of populations "
            "of neurons could carry exactly that. Whether it does is open. <bookmark mark='c'/> The critics, Jeffrey "
            "Bowers and Colin Davis among them in 2012, point out that with the prior, the likelihood and the loss "
            "all free to choose, a Bayesian model can be fitted to almost any data after the fact. "
            "<bookmark mark='d'/> The defence is to fix them in advance from separate measurements, as Ernst and Banks "
            "did, so that the model can fail. <bookmark mark='e'/> Part 58 takes the boldest version: the brain as a "
            "machine for prediction, from vision to everything else."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("dice"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"what does ``Bayesian'' commit you to?"),
                B.Panel(B.pair(B.pic("target"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"a benchmark: the best possible answer"),
                B.Panel(B.pair(B.pic("neuron"), B.pic("bell"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"or more: that neurons carry whole distributions"),
                B.Panel(B.pair(D.gear(), B.pic("lever"), B.pic("lever"), B.pic("lever"), h=1.9, w=2.4), r"the critics: it can fit almost anything"),
                B.Panel(B.then(B.pair(B.pic("lock"), B.pic("crystal")), B.pair(D.flask())), r"so fix it in advance, and let it fail"),
                B.Panel(B.then(B.pair(B.pic("brain")), B.pair(B.pic("crystal"))), r"the brain as a prediction machine: Part 58"),
            ])
        self.clear_scene()

    def rivals(self):
        with self.voiceover(
            "A last challenge, to the whole chapter. <bookmark mark='a'/> James Gibson argued, in his book of 1979, "
            "that the inverse problem is an artefact of the laboratory. A single image on one still retina is poor. "
            "But an animal moves, and the light around it changes in structured ways as it does. "
            "<bookmark mark='b'/> The flow of that light specifies the layout of the world, with no need to guess. "
            "<bookmark mark='c'/> And what an animal perceives, he said, isn't geometry but possibilities for action: "
            "a surface to walk on, a gap to pass through, a branch to grasp. He called them affordances, and the word "
            "is now used by designers everywhere. <bookmark mark='d'/> Most researchers now hold both views at once. "
            "There's far more information in the light than a single picture suggests, and inference fills in "
            "wherever that information runs out, which, in a dim room, a blur, a glance or a picture, is often."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("eye"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"is it inference at all?"),
                B.Panel(B.pair(B.crossed(D.phone(2.2)), B.pic("bear"), B.pic("eye"), h=2.2, w=3.0, buff=0.6), r"Gibson: we move, and the light changes"),
                B.Panel(B.then(B.pair(B.pic("wave")), B.pair(B.pic("world"))), r"the flow specifies the world: no guess"),
                B.Panel(B.pair(B.pic("steps"), B.pic("door"), B.pic("hand"), h=2.2, w=3.0, buff=0.6), r"we see what we can do"),
                B.Panel(B.pair(B.pic("eye"), B.say_(r"$+$", "#FF9F43"), B.pic("brain"), h=2.2, w=3.0, buff=0.6), r"most now hold both views"),
            ])
        self.clear_scene()
