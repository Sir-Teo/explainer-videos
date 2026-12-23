from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych36.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.hiring()
        self.testing()
        self.algorithms()

    def card(self):
        card = chapter_card(13, r"In practice: \ audits and structure", r"What should an organization actually do?",
                            lit=(), part=PART, scale=("group", "society"), marr=("what",))
        with self.voiceover("Chapter thirteen. In practice: audits and structure."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def hiring(self):
        with self.voiceover(
            "What should an organization actually do? <bookmark mark='a'/> Measure outcomes. Audit your own process, "
            "callbacks, offers and promotions by group, the way chapter six measured the market. "
            "<bookmark mark='b'/> Structure decisions: the same questions and scoring for every candidate, as in "
            "Part 53, with criteria fixed before names are seen. <bookmark mark='c'/> Where a name or a photograph "
            "carries no information about the job, hide it. <bookmark mark='d'/> And treat every fix, a training, "
            "a policy or a nudge, as a treatment. Randomize it, and measure behaviour, not just attitudes."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.briefcase(), B.say_(r"?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"what should an employer actually do?"),
                B.Panel(B.pair(B.pic("sieve"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"count who gets through, by group"),
                B.Panel(B.pair(B.pic("clipboard"), B.say_(r"$=$", "#4CD98A"), B.pic("clipboard"), h=2.2, w=3.0, buff=0.6), r"the same questions for everyone"),
                B.Panel(B.pair(B.crossed(B.pic("photo")), B.pic("two_docs"), h=2.6, w=3.6, buff=0.7), r"hide what says nothing about the job"),
                B.Panel(B.pair(D.flask(), B.pic("dice"), h=2.6, w=3.6, buff=0.7), r"and test every fix like a medicine"),
            ])
        self.clear_scene()

    def testing(self):
        head = heading(r"Paired testing")
        a = little_person(1.2, color=IN).move_to([-5.0, 0.8, 0])
        b = little_person(1.2, color=OUTG).move_to([-3.6, 0.8, 0])
        house = VGroup(Polygon([-4.9, -0.4, 0], [-3.7, -0.4, 0], [-4.3, 0.2, 0], color=GREY_B),
                       Rectangle(width=1.0, height=0.8, color=GREY_B).move_to([-4.3, -0.8, 0])).shift(DOWN * 0.6)
        rows = rows_of([
            (r"the audit idea is older than r\'esum\'es: \ pairs of testers matched on everything but group ask about "
             r"the same flat, \ the same loan, \ the same job", WHITE),
            (r"governments and fair-housing groups use paired tests to detect and document discrimination", CROWD),
            (r"what they measure is a difference in treatment, \ with the person held fixed by design", GOOD),
            (r"the limit: \ one pair is an anecdote; \ chapter six's power calculation says how many pairs a "
             r"conclusion needs", YOU),
        ], 6.4, 20, 0.36).move_to([3.0, -0.2, 0])
        with self.voiceover(
            "The same logic runs outside hiring. <bookmark mark='a'/> Pairs of testers, matched on everything but "
            "their group, ask about the same flat, the same loan, the same job. <bookmark mark='b'/> Governments "
            "and fair-housing organizations use paired tests to detect and document discrimination. "
            "<bookmark mark='c'/> What they measure is a difference in treatment, with the person held fixed by "
            "design. <bookmark mark='d'/> The limit is the one from chapter six. One pair is an anecdote, and the "
            "power calculation says how many pairs a conclusion needs."
        ) as vo:
            self.play(FadeIn(head), FadeIn(a), FadeIn(b), FadeIn(house))
            for m, r in zip("abcd", rows):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def algorithms(self):
        with self.voiceover(
            "And the newest employer is software. <bookmark mark='a'/> A model trained on past decisions learns "
            "their patterns, biased ones included. It's chapter eleven's ladder, automated. "
            "<bookmark mark='b'/> But an algorithm can be audited like an employer: send it matched inputs that "
            "differ only in group, and compare the outputs. <bookmark mark='c'/> Unlike a person, it can be tested "
            "on millions of matched cases, and changed by changing a rule. <bookmark mark='d'/> Which definition "
            "of fairness to hold it to is a choice, and the definitions conflict. The statistics series takes that "
            "up."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("robot_head"), D.briefcase(), h=2.6, w=3.6, buff=0.7), r"the newest employer is software"),
                B.Panel(B.then(B.pair(B.pic("two_docs")), B.pair(B.pic("robot_head"))), r"it learns our past, bias included"),
                B.Panel(B.then(B.pair(B.pic("envelope"), B.pic("envelope")), B.pair(B.pic("robot_head"))), r"but you can send it matched pairs"),
                B.Panel(B.pair(B.say_(r"$10^6$", "#B79CFF"), D.gear(), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"millions of tests, and one rule to change"),
                B.Panel(B.pair(D.scales(), B.say_("?", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"which fairness? They conflict"),
            ])
        self.clear_scene()
