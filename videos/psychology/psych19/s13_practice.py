from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych19.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.design()
        self.readback()
        self.testing()

    def card(self):
        card = chapter_card(12, r"In practice: \ forms, \ read-backs, \ tests",
                            r"Where does a four-item limit cost time, \ money or lives?", lit=(), part=PART,
                            scale=("person", "culture"), marr=("what",))
        with self.voiceover("Chapter twelve. In practice: forms, read-backs, tests."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def design(self):
        with self.voiceover(
            "A limit of about four chunks shows up all over design. <bookmark mark='a'/> Sixteen digits in a row are "
            "beyond anyone's span. In groups of four they are four chunks of four, which is why card numbers, phone "
            "numbers and one-time passcodes are printed in groups. <bookmark mark='b'/> Forms that make you carry a "
            "code or a reference number from one screen to another are asking for a working-memory feat; show it "
            "where it has to be typed. <bookmark mark='c'/> Miller's seven is often quoted as a limit on the length "
            "of menus. That's a misreading: a menu is in front of you, and the limit is on what has to be held "
            "without it. <bookmark mark='d'/> Interruptions are expensive for the same reason. They evict whatever "
            "you were holding, and getting back to the task means rebuilding it. <bookmark mark='e'/> And in "
            "teaching, cognitive load theory designs lessons around the workspace, for instance with worked "
            "examples that leave room for learning. Part 54 examines how well that holds up."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("tiles"), D.blueprint(), h=2.6, w=3.6, buff=0.7), r"designing for a small workspace"),
                B.Panel(B.pair(D.pay_card(2.6), B.say_("4242 \\ 1310 \\ 5507 \\ 0028", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"sixteen digits become four chunks"),
                B.Panel(B.then(B.pair(D.web_page(2.4)), B.pair(D.web_page(2.4))), r"don't make people carry a code across screens"),
                B.Panel(B.pair(B.say_(r"7", "#B79CFF"), B.pic("clipboard"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"the menu rule is a misreading: menus stay in view"),
                B.Panel(B.then(B.pair(B.pic("bell_ring")), B.pair(B.crossed(B.pic("brain")))), r"an interruption empties the workspace"),
                B.Panel(B.pair(D.schoolhouse(), B.pic("light_bulb"), h=2.6, w=3.6, buff=0.7), r"worked examples leave room to learn"),
            ])
        self.clear_scene()

    def readback(self):
        with self.voiceover(
            "Aviation learned this the hard way. <bookmark mark='a'/> An air traffic clearance can carry three or "
            "four numbers, an altitude, a heading, a frequency, heard once over a noisy radio, which is right at the "
            "limit. <bookmark mark='b'/> So the pilot reads it back, putting their memory where the controller can "
            "check it; the controller listening for errors is the hear-back. <bookmark mark='c'/> A classic error is "
            "substitution: a number from the previous clearance, or from another aircraft's, which is exactly a swap "
            "error, the right value bound to the wrong slot. <bookmark mark='d'/> Checklists, and clearances sent "
            "as text, move the load from memory to paper or a screen. <bookmark mark='e'/> Hospitals adopted the "
            "same logic for verbal orders and critical test results: say it back. Part 51 takes up this kind of "
            "design in general."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.plane(3.4), B.pic("speech"), h=2.6, w=3.6, buff=0.7), r"aviation learned it the hard way"),
                B.Panel(B.pair(D.headset(2.0), B.say_(r"240", "#FF7A7A"), B.say_(r"35", "#FF7A7A"), B.say_(r"118", "#FF7A7A"), h=1.9, w=2.4), r"three or four numbers, heard once"),
                B.Panel(B.pair(B.pic("speech"), B.pic("repeat"), B.pic("speech"), h=2.2, w=3.0, buff=0.6), r"say it back, where it can be checked"),
                B.Panel(B.pic("shuffle"), r"the classic error: right number, wrong slot"),
                B.Panel(B.pair(B.pic("clipboard"), D.phone(2.0), h=2.6, w=3.6, buff=0.7), r"checklists move the load to paper"),
                B.Panel(B.pair(D.hospital(2.6), B.pic("speech"), h=2.6, w=3.6, buff=0.7), r"hospitals borrowed it: say it back"),
            ])
        self.clear_scene()

    def testing(self):
        with self.voiceover(
            "Spans are also measurements of people. <bookmark mark='a'/> Digit span, forwards and backwards, is part "
            "of the Wechsler intelligence scales, and of many neuropsychological batteries. <bookmark mark='b'/> "
            "Backwards span is harder, because the digits must be held and reordered: a small complex span. "
            "<bookmark mark='c'/> Spans grow through childhood, peak in early adulthood, and decline slowly after "
            "that, which Part 31 examines. <bookmark mark='d'/> Low working-memory scores are common in ADHD and in "
            "many learning difficulties, Part 41. <bookmark mark='e'/> But a span score is not a pure measure of "
            "capacity: as this part has shown, speed of speech, strategy, knowledge of the material and effort all "
            "enter it. <bookmark mark='f'/> And a score that ranks people reliably can be a poor one for detecting "
            "change within a person, a problem Part 59 calls the reliability paradox."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(B.pic("ruler"), D.person(2.4), h=2.6, w=3.6, buff=0.7), r"spans measure people, too"),
                B.Panel(B.pair(B.pic("clipboard"), B.say_(r"$7\ 2\ 9$", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"part of the Wechsler scales"),
                B.Panel(B.then(B.pair(B.say_(r"$7\ 2\ 9$", "#4CD98A")), B.pair(B.say_(r"$9\ 2\ 7$", "#4CD98A"))), r"backwards is harder: hold it, and turn it"),
                B.Panel(B.pair(B.pic("laffer"), B.pic("cradle"), h=2.6, w=3.6, buff=0.7), r"up through childhood, down slowly later"),
                B.Panel(B.pair(B.pic("decay"), D.schoolhouse(), h=2.6, w=3.6, buff=0.7), r"often low in ADHD and learning difficulties"),
                B.Panel(B.pair(B.pic("speech"), B.pic("clock"), D.book(1.8), h=2.2, w=3.0, buff=0.6), r"but speed, strategy and knowledge count too"),
                B.Panel(B.pair(B.pic("hist"), B.crossed(B.pic("growth_line")), h=2.6, w=3.6, buff=0.7), r"good for ranking people, poor for change"),
            ])
        self.clear_scene()
