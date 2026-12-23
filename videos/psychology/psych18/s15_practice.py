from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych18.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.radiology()
        self.alarms()
        self.screens()

    def card(self):
        card = chapter_card(14, r"In practice: \ alarms, \ radiology, \ roads, \ screens",
                            r"Where does the limit on attention cost lives or money?",
                            lit={2005: r"Wolfe et al.", 2013: r"Drew et al."}, part=PART, scale=("person", "group"),
                            marr=("what",))
        with self.voiceover("Chapter fourteen. In practice: alarms, radiology, roads, screens."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def radiology(self):
        tag = published_tag(archive.WOLFE_2005.cite)
        with self.voiceover(
            "Attention research has direct customers. <bookmark mark='a'/> Radiologists, airport baggage screeners "
            "and pathologists are professional searchers, and their targets are rare. <bookmark mark='b'/> One "
            "well-known error is called satisfaction of search: after finding one abnormality on an image, readers "
            "are more likely to miss a second. It is the search ending too soon, in the terms of guided search. "
            "<bookmark mark='c'/> The prevalence effect is another. Airport screening systems now insert images of "
            "threats into real bag images now and then, which keeps the effective prevalence up and measures "
            "screeners' performance at the same time. <bookmark mark='d'/> Having a second expert read the same "
            "images catches a share of the misses, and so do checklists that force a full search. "
            "<bookmark mark='e'/> Algorithms are increasingly the second reader. They help only if people neither "
            "ignore their prompts nor stop searching once a prompt appears, which is an attention problem too."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.magnifier(), D.briefcase(), h=2.6, w=3.6, buff=0.7), r"searching for a living"),
                B.Panel(B.pair(D.scanner(2.2), D.parcel(1.8), B.say_(r"rare", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"rare targets, and people paid to find them"),
                B.Panel(B.pair(D.magnifier(), B.pic("explosion"), B.crossed(B.pic("explosion")), h=2.2, w=3.0, buff=0.6), r"find one, and you miss the second"),
                B.Panel(B.pair(D.parcel(1.8), B.pic("explosion"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"so fake threats are slipped in, to keep them sharp"),
                B.Panel(B.pair(B.pic("eye"), B.pic("eye"), B.pic("clipboard"), h=2.2, w=3.0, buff=0.6), r"a second reader, and a checklist"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("eye"), h=2.6, w=3.6, buff=0.7), r"an algorithm helps, if you keep looking"),
            ], tag=tag)
        self.clear_scene()

    def alarms(self):
        with self.voiceover(
            "Alarms are the vigilance problem turned round. <bookmark mark='a'/> On a hospital ward, patient monitors "
            "can sound hundreds of alarms a day, and most require no action. <bookmark mark='b'/> Staff learn, "
            "correctly, that an alarm usually means nothing, and respond more slowly or silence it: alarm fatigue, "
            "which patient-safety bodies have listed among the leading hazards of medical technology. "
            "<bookmark mark='c'/> It's the criterion from chapter eleven, set by the base rate, and the rare true "
            "alarm pays for it. <bookmark mark='d'/> The fixes are design: fewer and smarter alarms, distinct sounds "
            "for distinct levels of urgency, and short delays so that brief blips which correct themselves never "
            "sound. <bookmark mark='e'/> Aviation and process control learned this first. In a cockpit every warning "
            "competes for the same limited channel, so warnings are ranked, and the most urgent silences the rest."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("bell_ring"), B.pic("bell_ring"), B.pic("bell_ring"), h=2.2, w=3.0, buff=0.6), r"alarms that aren't heard"),
                B.Panel(B.row(D.hospital(2.6), B.named(B.pair(B.say_(r"100s", "#FF7A7A")), r"a day", size=40), buff=0.9), r"most require no action"),
                B.Panel(B.then(B.pair(B.pic("bell_ring")), B.pair(B.crossed(B.pic("ear")))), r"staff learn, correctly, to ignore them"),
                B.Panel(B.pair(B.pic("bell_ring"), B.pic("explosion"), h=2.6, w=3.6, buff=0.7), r"and the rare true alarm pays for it"),
                B.Panel(B.pair(B.crossed(B.pic("bell_ring")), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"fewer, distinct, and a short delay"),
                B.Panel(B.pair(D.plane(3.4), B.pic("steps"), B.pic("bell_ring"), h=2.2, w=3.0, buff=0.6), r"in a cockpit, the urgent silences the rest"),
            ])
        self.clear_scene()

    def screens(self):
        tag = published_tag(archive.STRAYER_2001.cite)
        with self.voiceover(
            "Two more places. <bookmark mark='a'/> On the road, many laws ban holding a phone while driving and allow "
            "hands-free calls, but the evidence says the cost is in the conversation. <bookmark mark='b'/> Car "
            "makers now test touchscreens and voice assistants for how long they take the eyes off the road and the "
            "mind off driving. <bookmark mark='c'/> On screens, attention is the product being sold. An online display "
            "ad is counted as viewable, by an industry standard, if half its pixels are on screen for one second. "
            "<bookmark mark='d'/> Being on screen is not the same as being attended, as eye-tracking and recall "
            "studies show, and buyers increasingly pay for measures of attention rather than exposure. "
            "<bookmark mark='e'/> Designing for attention, and designing to capture it against people's own "
            "interests, return in Part 52."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.car(2.6), D.phone(2.0), h=2.6, w=3.6, buff=0.7), r"two more places"),
                B.Panel(B.pair(B.pic("speech"), D.car(2.6), h=2.6, w=3.6, buff=0.7), r"the cost is in the conversation, not the hand"),
                B.Panel(B.pair(D.car(2.4), D.phone(2.0), B.pic("clock"), h=2.2, w=3.0, buff=0.6), r"makers now time your eyes off the road"),
                B.Panel(B.row(D.web_page(2.6), B.named(B.pair(B.say_(r"$50\%$", "#B79CFF")), r"on screen", size=40), B.named(B.pair(B.say_(r"$1\,\mathrm{s}$", "#B79CFF")), r"to count", size=40), buff=0.9), r"on screens, attention is the product"),
                B.Panel(B.pair(D.web_page(2.6), B.say_(r"$\neq$", "#FF9F43"), B.pic("eye"), h=2.2, w=3.0, buff=0.6), r"on screen isn't seen"),
                B.Panel(B.pair(D.phone(2.2), D.scales(), h=2.6, w=3.6, buff=0.7), r"designing for people, or against them?"),
            ], tag=tag)
        self.clear_scene()
