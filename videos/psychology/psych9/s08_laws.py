from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.psychology.psych9.common import *  # noqa: F403


class Laws(VoiceoverScene):
    def construct(self):
        self.card()
        self.laws()
        self.puzzle()

    def card(self):
        card = chapter_card(7, r"Three laws and a puzzle", r"If genes are half, what is the other half?",
                            lit={2000: r"three laws"}, part=PART, scale=("person", "group"), marr=("what",))
        with self.voiceover(
            "Chapter seven. Three laws and a puzzle."
        ):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def laws(self):
        pm = archive.POLDERMAN_2015.data
        tag = published_tag(archive.TURKHEIMER_2000.cite + r"; \ " + archive.POLDERMAN_2015.cite)
        with self.voiceover(
            "By the year 2000, twin and adoption studies had piled up so consistently that the "
            "psychologist Eric Turkheimer summed them up as three laws. <bookmark mark='a'/> First: all "
            "human behavioural traits are heritable. Not that genes fix them. That in every population "
            "studied, some of the differences go with genes. <bookmark mark='b'/> Second: the effect of "
            "being raised in the same family is smaller than the effect of genes. <bookmark mark='c'/> "
            "Third: a substantial part of the variation is accounted for by neither. "
            f"<bookmark mark='d'/> In 2015 a team pooled fifty years of twin studies: {pm['traits']:,} "
            "traits, and more than fourteen million pairs of twins. The average heritability was "
            f"{100 * pm['h2']:.0f} percent, and for about two thirds of the traits the simple additive "
            "model was enough. The first law has held. As laws of psychology go, it's one of the best "
            "replicated we have."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"3", "#5AC8FA"), B.pic("helix"), h=2.6, w=3.6, buff=0.7), r"2000: three laws"),
                B.Panel(B.pair(B.pic("helix"), B.people(5, "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"one: every trait is partly heritable"),
                B.Panel(B.pair(D.house(1.6), B.say_(r"$<$", "#4CD98A"), B.pic("helix"), h=2.2, w=3.0, buff=0.6), r"two: the family you're raised in counts less"),
                B.Panel(B.pair(B.pic("dice"), B.say_("?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"three: much comes from neither"),
                B.Panel(B.row(B.named(B.pair(B.say_(rf"{pm['traits']:,}", "#FF9F43")), r"traits", size=40), B.named(B.pair(B.say_(r"14", "#FF9F43")), r"million pairs", size=40), B.named(B.pair(B.say_(rf"{100 * pm['h2']:.0f}\%", "#FF9F43")), r"heritable", size=40), buff=0.9), r"2015: fifty years, pooled"),
            ], tag=tag)
        self.clear_scene()

    def puzzle(self):
        tw = load("twins")
        head = heading(r"The puzzle of the other half")
        ad = VGroup(little_person(0.9, HOME), little_person(0.9, DZC)).arrange(RIGHT, buff=0.12)
        mz = twin_pair(MZC, True, 0.9)
        items = [
            (ad, r"adoptive brothers and sisters", r"one home from infancy, \ no genes in common: \ as adults, hardly more "
                                                    r"alike in personality than strangers", HOME),
            (mz, r"identical twins raised together", rf"the same genes and the same home: \ a correlation of "
                                                      rf"${tw['r_mz']:.2f}$ on the registry, \ so {pct(tw['est_e2'])} of the "
                                                      r"differences have neither cause", MZC),
        ]
        rows = VGroup()
        for i, (icon, name, what, col) in enumerate(items):
            y = 2.0 - 1.45 * i
            icon.move_to([-5.9, y, 0])
            txt = VGroup(label(name, font_size=33, color=col), wrapped_label(what, 10.4, 29, WHITE)).arrange(
                DOWN, aligned_edge=LEFT, buff=0.1)
            txt.move_to([0, y, 0]).align_to(np.array([-4.9, 0, 0]), LEFT)
            rows.add(VGroup(icon, txt))
        rest = rows_of([
            (r"what is in the remainder? \ measurement error; \ experiences brothers and sisters do not share; \ chance in "
             r"how a brain grows. \ Most of it has not been pinned down.", OWN),
            (r"two cautions: \ the studies cover ordinary homes, not neglect or abuse; \ and the home decides your "
             r"language, your religion, and much of your schooling.", P.ACCENT),
        ], 12.4, 30, 0.25).move_to([0, -1.9, 0])
        tag = simulated_tag(r"the twins' numbers: the Pool's registry")
        with self.voiceover(
            "The second and third laws are the surprising ones. <bookmark mark='a'/> Common sense says the "
            "home matters most: the parents you had, their money, their rules, their books. But adoption "
            "studies keep finding that adoptive brothers and sisters, raised in one home from infancy, are "
            "by adulthood hardly more alike in personality than strangers. <bookmark mark='b'/> And "
            "identical twins, with the same genes and the same home, are far from the same person. On "
            f"our registry their correlation is {tw['r_mz']:.2f}, which leaves "
            f"{100 * tw['est_e2']:.0f} percent of the differences with neither cause. "
            "<bookmark mark='c'/> What's in that remainder? Partly the error of the measurement. Partly "
            "experiences that brothers and sisters don't share: a friend, a teacher, an illness. Partly, "
            "it seems, chance in how a brain grows. Most of it has never been pinned down. "
            "<bookmark mark='d'/> Two cautions, before anyone concludes that parents don't matter. These "
            "studies cover the range of homes that get into studies, which rarely includes neglect or "
            "abuse. And a small effect on a personality score isn't a small effect on a life. The home "
            "decides the language you speak and the religion you were taught, and for schooling, as you "
            "saw, the home's share is as large as the genes'."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(rows[0][0]), FadeIn(rows[0][1][0]))
            vo.wait_until("a")
            self.play(FadeIn(rows[0][1][1]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rest[0]))
            vo.wait_until("d")
            self.play(FadeIn(rest[1], shift=UP * 0.1))
        self.clear_scene()
