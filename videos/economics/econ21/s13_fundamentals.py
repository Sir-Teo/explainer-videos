from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ21.common import *  # noqa: F403


class Fundamentals(VoiceoverScene):
    def construct(self):
        card(self, 11, r"Geography, \ disease and culture", r"Are institutions the deepest cause, \ or do geography, "
             r"disease and culture rival them?", "Chapter eleven. Geography, disease and culture.",
             lit={1997: r"Guns, Germs, and Steel", 2011: r"Nunn and Wantchekon", 2015: r"Alsan"},
             scale=("nation", "world"), horizon=("a century",))
        self.rivals()
        self.verdict()

    def rivals(self):
        cards = point_cards([
            (r"geography", r"Jared Diamond: \ Eurasia's east--west axis \\ let crops and animals spread; \\ Sachs: "
                           r"tropics and distance from the sea", "#D4A373", "compass"),
            (r"disease", r"Marcella Alsan: \ where the tsetse fly \\ thrived, \ Africans kept fewer animals, \\ "
                         r"ploughed less, \ lived less densely", MORT, "bug"),
            (r"culture", r"Nathan Nunn and Leonard Wantchekon: \\ descendants of groups raided hardest \\ by the slave "
                         r"trades trust less today", RESEARCH, "mask"),
            (r"institutions", r"Acemoglu, \ Johnson and Robinson; \\ Rodrik, \ Subramanian and Trebbi \\ (2004): "
                              r"``institutions rule''", INST, "capitol"),
        ], width=12.6, cols=2, font_size=21, fill=5.5).move_to(DOWN * 0.15)
        head = label(r"four fundamental causes, \ each with its best evidence", font_size=28,
                     color=E.ACCENT).to_edge(UP, buff=0.45)
        tag = published_tag(r"Diamond (1997); \ Gallup, Sachs and Mellinger (1999); \ Alsan, AER 105(1) (2015); \ "
                            r"Nunn and Wantchekon, AER 101(7) (2011); \ Rodrik et al., JEG 9(2) (2004)", corner=DR,
                            font_size=11)
        with self.voiceover(
            "Institutions are not the only candidate for the deepest cause. <bookmark mark='a'/> Geography: Jared "
            "Diamond argued that Eurasia's long east-west axis let crops and animals spread across similar "
            "climates, and Jeffrey Sachs and his co-authors that tropical climates and distance from the sea hold "
            "countries back. <bookmark mark='b'/> Disease: Marcella Alsan showed that where the tsetse fly thrived "
            "in Africa, people kept fewer domesticated animals, used the plough less, and lived less densely before "
            "colonization. <bookmark mark='c'/> Culture: Nathan Nunn and Leonard Wantchekon found that people whose "
            "ancestors' groups were raided hardest by the slave trades trust their neighbours and local officials "
            "less today. <bookmark mark='d'/> And institutions, which Dani Rodrik, Arvind Subramanian and Francesco "
            "Trebbi, in a horse race against geography and trade, declared the winner: institutions rule."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def verdict(self):
        with self.voiceover(
            "The honest verdict is that the causes are entangled. <bookmark mark='a'/> Disease decided where "
            "settlers went, and so which institutions they built. <bookmark mark='b'/> The slave trades shaped "
            "trust, and trust shapes institutions. <bookmark mark='c'/> Geography decided which crops and animals "
            "were at hand, and so where the first states rose. <bookmark mark='d'/> A horse race between them needs "
            "a separate instrument for each, and good instruments are scarce. <bookmark mark='e'/> Part forty-seven "
            "comes back to institutions and how they change, and part forty-six to what can be done about poverty "
            "within a generation."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pic("spaghetti", 3.0), r"the causes are entangled", E.ACCENT),
                B.Panel(B.then(B.pic("cell_virus", 1.9), D.person(1.9, color=MORT), D.capitol(2.2)), r"disease chose settlers, who chose the rules", MORT),
                B.Panel(B.then(B.note_(r"the slave trades", GREY_B, 46), B.crossed(B.note_(r"trust", HOLD, 50)), D.capitol(2.2)), r"the slave trades broke trust, which shapes them too", HOLD),
                B.Panel(B.then(D.wheat(2.0), D.cow(2.0), D.castle(2.2)), r"crops and animals decided the first states", LIGHT),
                B.Panel(B.row(B.pic("horse", 2.6), label(r"$\times 3$", font_size=130), label("?", font_size=150, color=HOLD), buff=0.8), r"a fair race needs an instrument for each", GREY_A),
                B.Panel(B.row(B.named(D.capitol(2.2), r"Part 47", GREY_B, 42), B.named(D.house(2.0), r"Part 46", GREY_B, 42), buff=2.2), r"how they change, and what can be done", GREY_B),
            ])
        self.clear_scene()
