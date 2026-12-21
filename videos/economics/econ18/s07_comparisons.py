from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ18.common import *  # noqa: F403


class Comparisons(VoiceoverScene):
    def construct(self):
        card(self, 6, r"Comparing people: \ Sen's enlargement", r"If we can say who is worse off, \ or who gains more, "
             r"\ does Arrow's wall come down?", "Chapter six. Comparing people: Sen's enlargement.",
             lit={1932: r"Robbins", 1970: r"Sen", 1977: r"d'Aspremont and Gevers"}, scale=("person", "nation"),
             horizon=("a decade",))
        self.robbins()
        self.grid()

    def robbins(self):
        tag = published_tag(r"Robbins, \emph{An Essay on the Nature and Significance of Economic Science} (1932); \ "
                            r"Sen, \emph{Collective Choice and Social Welfare} (1970)", corner=DR, font_size=16)
        def ballot(order, h=2.6):
            slip = RoundedRectangle(width=1.5, height=0.62 * len(order) + 0.3, corner_radius=0.08, stroke_width=0, fill_color="#EEF1F6", fill_opacity=1)
            rows = VGroup(*[VGroup(RoundedRectangle(width=1.2, height=0.5, corner_radius=0.08, stroke_width=0, fill_color=VOTE[o], fill_opacity=1),
                                   label(o, font_size=34, color=BLACK)) for o in order]).arrange(DOWN, buff=0.12)
            g = VGroup(slip, rows.move_to(slip))
            return g.scale(h / g.height)
        
        def chip(o, h=1.3):
            return B.note_(o, VOTE[o], 80, 1.3).set(height=h)
        with self.voiceover(
            "The third way out asks for more information. <bookmark mark='a'/> Arrow's rules used only rankings: who "
            "prefers what, but not by how much, and not who is better off than whom. <bookmark mark='b'/> That was "
            "deliberate. In 1932 Lionel Robbins had argued that comparing one person's satisfaction with another's "
            "is not science, and a generation of economists agreed. <bookmark mark='c'/> But every judgment that a "
            "policy helps the poor more than it hurts the rich makes exactly such a comparison. "
            "<bookmark mark='d'/> Amartya Sen argued from 1970 that the impossibility comes from the poverty of the "
            "information allowed, not from democracy itself."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.magnifier(1.3), D.scales(2.8), buff=1.0), r"the third way out: more information", E.ACCENT),
                B.Panel(B.row(ballot("ABC", 2.8), B.crossed(B.bars([(3, "", "", WELF), (1, "", "", RAWLS)], width=1.0, buff=0.4)), buff=1.4), r"Arrow's rules knew who prefers what, not how much", RULE),
                B.Panel(B.row(D.person(2.4, color=GREY_B), B.bubble(r"that isn't science", GREY_B, 50), label(r"1932", font_size=90, color=GREY_B), buff=0.5), r"Lionel Robbins, on comparing two people", GREY_A),
                B.Panel(B.row(B.named(D.person(1.8, color=RAWLS), r"helps the poor more", RAWLS, 40), D.scales(2.6), B.named(D.person(2.4, color=MONEY), r"than it hurts the rich", MONEY, 40), buff=0.9), r"yet every policy makes that comparison", MONEY),
                B.Panel(B.row(D.person(2.6, color=WELF), B.bubble(r"the information is poor, not democracy", WELF, 46), buff=0.4), r"Amartya Sen, from 1970", WELF),
            ], tag=tag)
        self.clear_scene()

    def grid(self):
        head = label(r"what we may compare, \ and the rules it allows", font_size=28, color=E.ACCENT).to_edge(UP,
                                                                                                   buff=0.35)
        cells = [
            (r"only rankings", r"Arrow: \\ a dictator", CYCLE),
            (r"who is worse off \\ (levels)", r"Rawls: \\ help the worst-off first", RAWLS),
            (r"who gains more \\ (units)", r"Bentham: \\ maximize the sum", HARS),
            (r"levels and units", r"a family between: \\ Atkinson, \ chapter seven", WELF),
        ]
        cards = VGroup()
        for i, (k, v, c) in enumerate(cells):
            box = RoundedRectangle(width=5.6, height=1.9, corner_radius=0.15, stroke_color=c, stroke_width=3)
            t = VGroup(label(k, font_size=22, color=GREY_A), label(v, font_size=25, color=c)).arrange(DOWN, buff=0.18)
            t.move_to(box)
            cards.add(VGroup(box, t))
        cards.arrange_in_grid(2, 2, buff=0.4).next_to(head, DOWN, buff=0.45)
        foot = label(r"add comparability, \ keep Arrow's other conditions, \ and the rules that survive are these",
                     font_size=22, color=GREY_A).to_edge(DOWN, buff=0.45)
        tag = published_tag(r"Hammond, Econometrica 44(4) (1976); \ d'Aspremont and Gevers, RES 44(2) (1977)",
                            corner=DR, font_size=12)
        with self.voiceover(
            "In the 1970s, several economists worked out what each kind of comparison allows. "
            "<bookmark mark='a'/> With only rankings, Arrow's conditions leave a dictator. <bookmark mark='b'/> If "
            "we may say who is worse off, the conditions allow Rawls's rule: improve the lot of the worst-off "
            "first. <bookmark mark='c'/> If we may say who gains more, they allow Bentham's: maximize the sum. "
            "<bookmark mark='d'/> With both, a whole family between them opens up, which chapter seven measures. "
            "Peter Hammond, Claude d'Aspremont and Louis Gevers proved versions of these results. The choice of rule "
            "is then a choice of how to compare people, which is an ethical choice, made openly."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for mk, c in zip("abcd", cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
            self.play(FadeIn(foot))
        self.clear_scene()
