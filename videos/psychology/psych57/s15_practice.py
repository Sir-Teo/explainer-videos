from __future__ import annotations

from videos.psychology.psych57.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card_section(self, 14, r"In practice: \ a stepped-care service, \ planned", r"How many therapists does a "
                     r"town need?", scale=("society",))
        self.where()
        self.plan()

    def where(self):
        board_section(self, [
            ("pill_bottle heart person", r"health psychology", MODEL),
            ("hospital brain", r"behavioural medicine", GOOD),
            ("steps calendar", r"service design", PERSON),
            ("phone clipboard lock", r"digital health evaluation", SYMP),
        ], narration="Where is this a job? <bookmark mark='a'/> In health psychology: behaviour change in chronic illness, "
           "adherence, rehabilitation and pain. <bookmark mark='b'/> In behavioural medicine: psychological treatment "
           "inside medical care, for insomnia, diabetes prevention and smoking. <bookmark mark='c'/> In service "
           "design: capacity, waiting and pathways in mental health services. <bookmark mark='d'/> And in digital "
           "health evaluation: trials, engagement data, and privacy review for apps and programmes.")

    def plan(self):
        d = load("care")
        board_section(self, [
            ("100 > steps", r"100 people a week, waiting two weeks at most", WHITE),
            ("book > two_chairs", r"guided self-help first, then therapy", MODEL),
            ("swap calculator", r"start as many as arrive, or the queue grows", PERSON),
            ("hourglass > !hourglass", r"the wait falls below a week", GOOD),
            ("clipboard repeat megaphone", r"measure, act, and publish", YOU),
        ], narration="Here's a worked capacity plan. <bookmark mark='a'/> Demand is a hundred referrals a week, about seventy "
           "percent mild to moderate and thirty severe, and the target is for most people to start treatment within "
           "two weeks. <bookmark mark='b'/> In the flow, everyone starts at the step that suits them: guided "
           "self-help courses of six weeks and therapy of twelve, with about six in ten stepping up. <bookmark mark='c'/> "
           "For capacity, each week's starts must at least match each week's arrivals at each step, or a queue grows "
           "without limit. That means about a hundred self-help starts and about sixty therapy starts a week. "
           "<bookmark mark='d'/> Psyche's check: with a hundred self-help starts and sixty therapy starts, the first wait falls to under a "
           "week, and about three quarters recover within six months. <bookmark mark='e'/> Then measure every session, flag "
           "the off-track, and publish the service's own recovery rates.", tag=psyche_tag(r"\texttt{work.stepped\_care}"))
