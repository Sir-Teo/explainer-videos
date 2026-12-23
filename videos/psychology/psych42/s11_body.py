from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych42.common import *  # noqa: F403


class Body(VoiceoverScene):
    def construct(self):
        self.card()
        self.lobotomy()
        self.ect()

    def card(self):
        card = chapter_card(10, r"The body treatments", r"A Nobel Prize, \ and a treatment rehabilitated",
                            lit={1938: r"Cerletti \& Bini", 1949: r"Moniz"}, part=PART, scale=("brain", "person"),
                            marr=("what",))
        with self.voiceover("Chapter ten. The body treatments."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def lobotomy(self):
        tag = historical_tag(r"Moniz (1936)")
        with self.voiceover(
            "The body treatments have a darker history. <bookmark mark='a'/> In 1935 the neurologist Egas Moniz in "
            "Lisbon began cutting connections to the frontal lobes of psychiatric patients. <bookmark mark='b'/> In "
            "1949 he received the Nobel Prize in medicine for it. <bookmark mark='c'/> In the United States, Walter "
            "Freeman spread a quick version done through the eye socket, sometimes in an office, and tens of "
            "thousands of operations followed. <bookmark mark='d'/> Chlorpromazine, from Part 41, and growing "
            "evidence of harm ended it. <bookmark mark='e'/> It was judged by clinicians' impressions, with no "
            "controls. A treatment that blunted people was counted as calming them."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.hospital(2.4), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"a darker history"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"1935", "#FF7A7A")), r"Egas Moniz", size=40), B.pair(B.pic("brain"), h=2.3, w=3.2), buff=0.9), r"cutting connections in the frontal lobes"),
                B.Panel(B.pair(B.pic("seal"), B.say_(r"1949", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"and a Nobel Prize for it"),
                B.Panel(B.people(10, "#9AA3B2", cols=5), r"tens of thousands followed"),
                B.Panel(B.pair(D.tablet(1.1), B.crossed(B.pic("seal")), h=2.6, w=3.6, buff=0.7), r"a drug, and the evidence, ended it"),
                B.Panel(B.pair(B.pic("eye"), B.crossed(B.pic("ruler")), h=2.6, w=3.6, buff=0.7), r"judged by impressions, with no controls"),
            ], tag=tag)
        self.clear_scene()

    def ect(self):
        tag = historical_tag(r"Cerletti \& Bini (1938)")
        with self.voiceover(
            "Electroconvulsive therapy went the other way. <bookmark mark='a'/> In 1938 Ugo Cerletti and Lucio Bini in "
            "Rome induced a seizure with an electric current to treat psychosis. <bookmark mark='b'/> Early ECT was "
            "given without anaesthesia, sometimes as punishment, and its image never recovered. "
            "<bookmark mark='c'/> Modern ECT is given under general anaesthesia with a muscle relaxant. For severe "
            "depression it does better than simulated ECT, in which only the anaesthetic is given. "
            "<bookmark mark='d'/> Its cost is memory loss, mostly around the treatment period. It's a choice for "
            "severe illness that hasn't responded to other treatment."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.hospital(2.6), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"ECT, then and now"),
                B.Panel(B.pair(B.say_(r"1938", "#FF7A7A"), D.hospital(2.6), h=2.6, w=3.6, buff=0.7), r"a seizure, to treat psychosis"),
                B.Panel(D.book(1.8), r"the early years left a dark image"),
                B.Panel(B.pair(D.bed(2.6), D.iv_drip(2.4), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"now: asleep, relaxed, and better than a sham"),
                B.Panel(B.pair(B.pic("brain"), B.pic("calendar"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"its cost: some memory"),
            ], tag=tag)
        self.clear_scene()
