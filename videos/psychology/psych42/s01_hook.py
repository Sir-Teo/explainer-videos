from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych42.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.care()
        self.eysenck()
        self.answer()
        self.question()
        self.part()

    def care(self):
        card = care_card().move_to([0, 0, 0])
        with self.voiceover(
            "Before we start. This part is about whether therapy works, and it touches on trauma and self-harm. "
            "<bookmark mark='a'/> It's education, not diagnosis or treatment. If any of it touches your own life, "
            "talk to a doctor, a counsellor, or someone you trust. <bookmark mark='b'/> If you're in danger now, call "
            "your local emergency number. In the United States you can call or text nine eight eight. In the UK and "
            "Ireland, Samaritans are on one one six, one two three. And find a helpline dot com lists free, "
            "confidential lines in other countries."
        ) as vo:
            self.play(FadeIn(card.box), FadeIn(card.head))
            vo.wait_until("a")
            self.play(FadeIn(card.body))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows], lag_ratio=0.6), run_time=3.0)
        self.wait(1.5)
        self.clear_scene()

    def eysenck(self):
        head = heading(r"Two thirds recover anyway")
        A = axes([0.3, 3.7], [0, 100], x_length=5.0, y_length=3.0, xticks=None, yticks=[0, 50, 100],
                 yfmt=lambda v: f"{v:.0f}\\%", ylabel=r"improved", center=[-3.4, 0.5, 0], font_size=13)
        b = bars(A.ax, [1, 2, 3], [44, 64, 72], [SYMP, PERSON, GREY_B], width=0.6)
        names = VGroup(*[wrapped_label(t, 1.5, 13, c).next_to(A.ax.c2p(x, 0), DOWN, buff=0.15) for x, t, c in
                         ((1, r"psychoanalysis", SYMP), (2, r"eclectic therapy", PERSON),
                          (3, r"custodial care, \ no therapy", GREY_B))])
        rows = rows_of([
            (r"Eysenck, \ 1952: \ he gathered the outcome reports of the day for neurotic patients", WHITE),
            (r"about two thirds improved within two years with eclectic therapy, \ and about as many in custodial care "
             r"with no therapy at all", PERSON),
            (r"his conclusion: \ the studies failed to show that psychotherapy helps", AUTH),
            (r"the challenge stood for 25 years: \ answering it needed controls, \ and a way to add up studies", YOU),
        ], 6.0, 20, 0.4).move_to([3.4, -0.2, 0])
        tag = historical_tag(r"Eysenck (1952)")
        with self.voiceover(
            "In 1952 the psychologist Hans Eysenck threw down a challenge. <bookmark mark='a'/> He gathered the "
            "outcome reports of the day for neurotic patients, people with anxiety and depression. "
            "<bookmark mark='b'/> About two thirds improved within two years with eclectic therapy. And about as many "
            "improved in custodial care, with no therapy at all. <bookmark mark='c'/> His conclusion: the studies "
            "failed to show that psychotherapy helps. <bookmark mark='d'/> The challenge stood for twenty-five years. "
            "Answering it needed proper control groups, and a way to add up many studies."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(names))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]), LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in b], lag_ratio=0.4))
            for m, r in zip("cd", rows[2:]):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def answer(self):
        with self.voiceover(
            "The answer came in 1977. <bookmark mark='a'/> Mary Lee Smith and Gene Glass pooled three hundred and "
            "seventy-five controlled studies with a new method, meta-analysis, and found the average treated client "
            "better off than about three quarters of untreated ones. <bookmark mark='b'/> Then came the harder "
            "questions. Better than what? Through which ingredient? And how much of the published effect is real? "
            "<bookmark mark='c'/> Eysenck's deeper point survives. People improve anyway, and only a control group "
            "can say how much of the improvement therapy caused."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(B.pic("two_docs"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"the answer came in 1977"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"375", "#FF7A7A")), r"studies", size=40), B.pic("bell_shift"), B.say_(r"$75\%$", "#FF7A7A"), buff=0.9), r"the average client beat three in four untreated"),
                B.Panel(B.pair(B.pic("two_docs"), B.say_("?", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"better than what? through what? how much is real?"),
                B.Panel(B.pair(B.pic("growth_line"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"people improve anyway: hence control groups"),
            ])
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks how you would know that talking to someone helped. <bookmark mark='a'/> It starts "
            "with the trial: randomization, and the choice of control. <bookmark mark='b'/> Then meta-analysis, the "
            "dodo bird, and the alliance between client and therapist. <bookmark mark='c'/> Then the therapies, "
            "medication, and the published effect against the real one. <bookmark mark='d'/> And finally clinical "
            "significance, treatments that harm, and how much therapy is enough."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("speech"), D.person(2.4), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"how would you know talking helped?"),
                B.Panel(B.pair(B.pic("dice"), B.pic("two_crowds"), h=2.6, w=3.6, buff=0.7), r"the trial, and its control"),
                B.Panel(B.pair(B.pic("forest"), B.pic("two_chairs"), h=2.6, w=3.6, buff=0.7), r"the evidence, and the alliance"),
                B.Panel(B.pair(D.pill_bottle(2.2), B.say_(r"or", "#B79CFF"), B.pic("speech"), h=2.2, w=3.0, buff=0.6), r"the therapies, and medication"),
                B.Panel(B.pair(D.scales(), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"harm, and how much is enough"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 42", font_size=34, color=GREY_B), label(r"Does Therapy Work?", font_size=56))
        title_art("psych42", head, 0.25)
        with self.voiceover(
            "This is Part 42 of Psychology, Built: does therapy work?"
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
