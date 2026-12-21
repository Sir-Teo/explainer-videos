from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ13.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ selection on moral hazard, \ and the end of pooling", r"What if people choose "
             r"insurance by how much they'll use it, \ and what if insurers come to know more than we do?",
             "Chapter fifteen. Frontier: selection on moral hazard, and the end of pooling.",
             lit={2013: r"selection on moral hazard"}, scale=("person", "market", "world"), horizon=("a year",
                                                                                                    "a decade"))
        self.moral()
        self.pooling()
        self.open()

    def moral(self):
        tag = published_tag(r"Einav, Finkelstein, Ryan, Schrimpf and Cullen, AER 103(1) (2013)", corner=DR, font_size=16)
        with self.voiceover(
            "Two frontiers. The first joins this part to the next. <bookmark mark='a'/> In 2013 Liran Einav, Amy "
            "Finkelstein, Stephen Ryan, Paul Schrimpf and Mark Cullen studied one firm that changed the health plans it "
            "offered to some of its employees but not others. <bookmark mark='b'/> People differ not only in how sick "
            "they are, but in how much more care they use once insured. <bookmark mark='c'/> And they choose their "
            "cover partly on that: selection on moral hazard. <bookmark mark='d'/> In their estimates it mattered "
            "about as much as selection on health risk, and much more than differences in risk aversion. "
            "<bookmark mark='e'/> The consequence: a high-deductible plan saves less than it seems, because the people "
            "who would cut back most when they pay more are exactly those who avoid it."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(*[B.note_(t, E.ACCENT, 90, 1.8) for t in "12"], buff=1.4), r"two frontiers", E.ACCENT),
                B.Panel(B.row(B.tower(2.8), B.pic("two_paths", 2.4), buff=1.0), r"one firm changed the plans for some", GREY_A),
                B.Panel(B.bars([(3, "", r"one person", USED), (3.6, "", r"insured", USED), (3, "", r"another", LEMON), (6, "", r"insured", LEMON)], width=1.2, buff=0.7), r"people differ in how much more care they use (schematic)", USED),
                B.Panel(B.row(D.person(2.4, color=LEMON), B.bubble(r"I'll use it, so I'll buy more", LEMON, 48), buff=0.4), r"and choose their cover partly on that", LEMON),
                B.Panel(B.bars([(3, "", r"health risk", GREY_B), (3, "", r"extra use", LEMON), (0.9, "", r"caution", GREY_B)], width=1.6, buff=1.4), r"it mattered as much as risk itself (schematic)", LEMON),
                B.Panel(B.row(D.price_tag("HIGH", 2.6), B.crossed(D.person(2.2, color=LEMON)), buff=1.1), r"those who'd cut back most avoid the deductible", LOSS),
            ], tag=tag)
        self.clear_scene()

    def pooling(self):
        tag = published_tag(r"Genetic Information Nondiscrimination Act, Pub.\ L.\ 110-233 (2008)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "The second frontier is the end of pooling. <bookmark mark='a'/> Insurance works by pooling: the lucky pay "
            "for the unlucky, because nobody knows in advance which they will be. <bookmark mark='b'/> More data lets "
            "insurers price each person's own risk: driving apps, health records, genetic tests. "
            "<bookmark mark='c'/> The asymmetry of this part can even reverse, so that the insurer, or its algorithm, "
            "knows more about your risk than you do. <bookmark mark='d'/> Taken to its limit, perfect prediction "
            "would end insurance against the risks you are born with: once they are known, they can no longer be "
            "pooled. <bookmark mark='e'/> Some societies have drawn a line. America's Genetic Information "
            "Nondiscrimination Act of 2008 bars health insurers and employers from using genetic information. "
            "<bookmark mark='f'/> Pricing risk by algorithm is Part ten's personalized pricing, applied to risk."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.people(8, POOL, 1.2, 4), B.pic("chain_break", 2.2), buff=1.0), r"the end of pooling?", E.ACCENT),
                B.Panel(B.row(B.people(6, GOOD, 1.2, 3), B.arrow(), D.person(2.4, color=LOSS), buff=0.9), r"the lucky pay for the unlucky, not knowing which", POOL),
                B.Panel(B.row(*[B.named(m, t, GREY_A, 40) for m, t in ((D.phone(2.0), r"driving apps"), (D.folder(2.2), r"health records"), (D.test_tubes(4, 1.6), r"genetic tests"))], buff=1.4), r"more data, a price for each", GREY_A),
                B.Panel(B.row(B.pic("robot_head", 2.4), B.pic("eye", 2.0), D.person(2.4, color=GREY_B), buff=0.8), r"it may know your risk better than you", LOSS),
                B.Panel(B.row(D.person(2.2, color=GREY_B), B.crossed(D.umbrella(2.4)), buff=1.0), r"perfect prediction ends insurance", LOSS),
                B.Panel(B.row(D.capitol(2.6), B.crossed(D.test_tubes(4, 1.7)), label(r"2008", font_size=110, color=POOL), buff=0.8), r"some drew a line: no genetic data", POOL),
                B.Panel(B.row(B.pic("robot_head", 2.2), D.price_tag("$", 2.2), buff=1.0), r"Part 10's personal prices, applied to risk", GREY_B),
            ], tag=tag)
        self.clear_scene()

    def open(self):
        with self.voiceover(
            "Open questions follow. When should a society forbid pricing on what can be seen, "
            "and who should pay for the pool that results? <bookmark mark='b'/> Do the remedies, with their taxes, "
            "mandates and lost choice, cost more than the triangles they close? <bookmark mark='c'/> Could "
            "information design, choosing what a platform reveals and to whom, work better than bans? That is Part "
            "fifty-three. <bookmark mark='d'/> And how should a contract be written when one side cannot see what the "
            "other does? That is the next part."
        ) as vo:
            B.storyboard(self, vo, "bcd", [
                B.Panel(B.row(B.pic("eye", 2.2), B.crossed(D.price_tag("$", 2.2)), B.people(5, POOL, 1.3), buff=0.8), r"when should pricing by sight be banned?", POOL),
                B.Panel(B.row(D.gavel(2.2), D.scales(2.8), Triangle(stroke_width=0, fill_color=LOSS, fill_opacity=0.9).scale(0.8), buff=1.0), r"do remedies cost more than the triangle?", LOSS),
                B.Panel(B.row(D.laptop(2.6), B.pic("mask", 1.9), buff=1.0), r"or choose what to reveal, and to whom? Part 53", SIGNAL),
                B.Panel(B.row(D.person(2.4, color=GOOD), B.pic("eye_crossed", 2.2), D.certificate(2.8, title="CONTRACT"), buff=0.8), r"next: a contract when you can't watch", E.ACCENT),
            ])
        self.clear_scene()
