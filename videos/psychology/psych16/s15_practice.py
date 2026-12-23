from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych16.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.exposure()
        self.training()
        self.cm()
        self.loot()

    def card(self):
        card = chapter_card(14, r"In practice: \ therapy, \ training and games",
                            r"Where does the science of conditioning earn its keep?",
                            lit={1991: r"contingency management", 2018: r"loot boxes"}, part=PART,
                            scale=("person", "group"), marr=("what",))
        with self.voiceover("Chapter fourteen. In practice: therapy, training and games."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def exposure(self):
        with self.voiceover(
            "The most important use of conditioning is in treating fear. <bookmark mark='a'/> A phobia, or the fear "
            "after a trauma, behaves like a conditioned response: a cue predicts danger, and avoiding the cue keeps "
            "the prediction from ever being tested. <bookmark mark='b'/> Exposure therapy is extinction. The patient "
            "meets the feared cue, again and again, and the feared outcome doesn't come. The prediction error does the "
            "work. <bookmark mark='c'/> It's among the best-supported treatments for anxiety disorders, and Parts 40 "
            "and 42 weigh the evidence. <bookmark mark='d'/> But chapter eight applies to patients too. Extinction is "
            "tied to its context, and fear treated in a clinic can return at home, or months later. "
            "<bookmark mark='e'/> So modern exposure is designed around Bouton's results: practice in many places, "
            "at different times, with varied cues, and arrange sessions to violate the patient's predictions as "
            "strongly as possible, rather than simply to bring the fear down."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("heart"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"the most important use: treating fear"),
                B.Panel(B.then(B.pair(B.pic("explosion")), B.pair(B.crossed(D.person(2.4)))), r"avoid it, and the fear is never tested"),
                B.Panel(B.then(B.pair(D.person(2.4)), B.pair(B.pic("explosion"), B.pic("repeat"))), r"meet it again and again, and nothing happens"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"among the best-supported treatments"),
                B.Panel(B.pair(D.stethoscope(2.0), B.say_(r"$\neq$", "#FF9F43"), D.house(1.6), h=2.2, w=3.0, buff=0.6), r"calm in the clinic, afraid at home"),
                B.Panel(B.pair(B.pic("world"), B.pic("calendar"), B.pic("shuffle"), h=2.2, w=3.0, buff=0.6), r"so practise in many places and times"),
            ])
        self.clear_scene()

    def training(self):
        with self.voiceover(
            "Skinner's methods are everywhere animals are trained. <bookmark mark='a'/> A clicker is a conditioned "
            "reinforcer: a sound paired with food until the sound itself rewards, and unlike food it can be "
            "delivered at the exact instant of the right movement. <bookmark mark='b'/> Shaping by successive "
            "approximation trains dolphins, guide dogs and laboratory monkeys. <bookmark mark='c'/> Trainers have "
            "largely moved from punishment to reward, partly because punishment teaches a lesson nobody intended: "
            "fear of the trainer. <bookmark mark='d'/> People were trained too. In the 1960s some psychiatric wards "
            "ran token economies, paying patients in tokens, exchangeable for privileges, for dressing, cleaning and "
            "work. <bookmark mark='e'/> Behaviour on the ward changed, often a great deal. It often didn't last after "
            "discharge, where nobody paid tokens, and the practice raised hard questions about consent that helped "
            "shape today's rules for patients' rights."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("dog"), D.trophy(2.0), h=2.6, w=3.6, buff=0.7), r"wherever animals are trained"),
                B.Panel(B.pair(B.pic("speaker"), B.say_(r"$=$", "#FF7A7A"), D.burger(1.8), h=2.2, w=3.0, buff=0.6), r"a click: a reward at the exact instant"),
                B.Panel(B.pair(B.pic("steps"), B.pic("fish"), B.pic("dog"), h=2.2, w=3.0, buff=0.6), r"small steps, closer and closer"),
                B.Panel(B.pair(B.crossed(B.pic("shock")), D.burger(1.8), h=2.6, w=3.6, buff=0.7), r"punishment teaches fear of the trainer"),
                B.Panel(B.pair(D.hospital(2.6), D.coin_stack(3, 0.3), h=2.6, w=3.6, buff=0.7), r"the 1960s: wards that paid in tokens"),
                B.Panel(B.pair(B.pic("decay"), D.scales(), h=2.6, w=3.6, buff=0.7), r"it faded outside, and raised hard questions"),
            ])
        self.clear_scene()

    def cm(self):
        tag = published_tag(archive.PRENDERGAST_2006.cite)
        with self.voiceover(
            "The plainest application of the law of effect is in treating addiction. <bookmark mark='a'/> In "
            "contingency management, a urine test free of the drug earns a reward: a voucher, or a draw from a bowl "
            "of prizes, given at once, every time. <bookmark mark='b'/> A 2006 meta-analysis of forty-seven "
            "comparisons found an average effect of about point four standard deviations, and larger for cocaine and "
            "opiates. <bookmark mark='c'/> The effects fade after the rewards stop: for prize-based programmes, about "
            "point four six at the end of treatment, a third of a standard deviation three months later, and nothing "
            "detectable at six. Extinction, again. <bookmark mark='d'/> For stimulants such as cocaine and "
            "methamphetamine, where no medicine works well, it's among the strongest treatments there are, and among "
            "the least used, because paying people not to take drugs strikes many as wrong."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.trophy(2.0), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"the plainest use of the law of effect"),
                B.Panel(B.then(B.pair(D.vial(1.8), B.pic("shield_check")), B.pair(D.trophy(1.8))), r"a clean test, a reward, at once"),
                B.Panel(B.row(B.pic("forest"), B.named(B.pair(B.say_(r"0.4", "#4CD98A")), r"standard deviations", size=40), buff=0.9), r"47 comparisons: a real average effect"),
                B.Panel(B.bars([(0.46, r"0.46", r"at the end", "#B79CFF"), (0.33, r"0.33", r"three months", "#FF9F43"), (0, r"0", r"six months", "#48D6C8")], width=1.5, buff=1.6, size=48), r"it fades when the rewards stop"),
                B.Panel(B.pair(D.scales(), B.say_("?", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"among the strongest, and least used"),
            ], tag=tag)
        self.clear_scene()

    def loot(self):
        tag = published_tag(archive.ZENDLE_CAIRNS_2018.cite)
        with self.voiceover(
            "And conditioning is used on all of us. <bookmark mark='a'/> In many video games you can pay for a loot "
            "box: a random prize, usually ordinary, now and then rare. <bookmark mark='b'/> That's a variable-ratio "
            "schedule, the one that in chapter three produced the highest and most persistent responding. "
            "<bookmark mark='c'/> The boxes open with sounds, lights and near-misses, conditioned reinforcers paired "
            "with winning, as in a slot machine. <bookmark mark='d'/> In 2018 David Zendle and Paul Cairns surveyed "
            "over seven thousand gamers. The more people spent on loot boxes, the more severe their problem gambling, "
            "a link much stronger than for other spending in games. <bookmark mark='e'/> A survey can't say whether "
            "the boxes cause gambling problems or attract people who already have them. Some countries now treat "
            "paid loot boxes as gambling. How products are designed around minds is Part 52."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.controller(2.4), D.person(2.4), h=2.6, w=3.6, buff=0.7), r"conditioning, used on all of us"),
                B.Panel(B.then(B.pair(D.coin_stack(3, 0.3)), B.pair(D.parcel(1.8, "#B79CFF"), B.say_("?", "#FF7A7A"))), r"pay for a random prize"),
                B.Panel(B.pair(B.pic("lever"), B.pic("dice"), h=2.6, w=3.6, buff=0.7), r"the schedule that hooks hardest"),
                B.Panel(B.pair(B.pic("bell_ring"), B.pic("light_bulb"), D.chip_stack(), h=2.2, w=3.0, buff=0.6), r"sounds, lights and near-misses"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"$7{,}000+$", "#FF9F43")), r"gamers", size=40), B.pic("scatter"), buff=0.9), r"more loot boxes, more problem gambling"),
                B.Panel(B.pair(B.pic("two_paths"), B.say_("?", "#48D6C8"), D.gavel(), h=2.2, w=3.0, buff=0.6), r"cause or attraction? some countries act"),
            ], tag=tag)
        self.clear_scene()
