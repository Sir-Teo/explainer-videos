from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ56.common import *  # noqa: F403

COLUMNS = [
    ("micro", r"Micro", [
        r"1. \ kinks: \ bunching as evidence on elasticities \ (Saez 2010; \ Kleven 2016)",
        r"2. \ externalities: \ valuing the harm, \ as with the social cost of carbon \ (Part 48)",
        r"3. \ reserves: \ tested in online ad auctions by field experiment \ (Ostrovsky and Schwarz)",
        r"4. \ screening in many dimensions: \ no simple solution \ (Rochet and Chon\'e 1998)",
    ]),
    ("macro", r"Macro", [
        r"5. \ taxing capital: \ the zero long-run tax revisited \ (Straub and Werning 2020)",
        r"6. \ benefits: \ the best path over a spell \ (Kolsrud, \ Landais, \ Nilsson and Spinnewijn 2018)",
        r"7. \ discretion: \ credibility, \ forward guidance and the zero bound \ (Parts 30, \ 31)",
        r"8. \ precaution: \ HANK and monetary transmission \ (Kaplan, \ Moll and Violante 2018)",
    ]),
    ("metrics", r"Econometrics", [
        r"9. \ instruments: \ weak-instrument-robust inference \ (Andrews, \ Stock and Sun 2019)",
        r"10. \ Euler equations: \ still rejected on real returns \ (Part 23)",
        r"11. \ timing: \ heterogeneous effects and parallel trends \ (Roth et al.\ 2023)",
        r"12. \ the long run: \ do hours fall after a technology shock? \ (Gal\'i 1999; \ Christiano, \ "
        r"Eichenbaum and Vigfusson 2004)",
    ]),
]


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 14, r"Frontier: \ where each problem is still open", r"Which of tonight's answers are still "
             r"being argued about?", "Chapter fourteen. Frontier: where each problem is still open.",
             lit={2018: r"Kaplan, \ Moll and Violante", 2020: r"Straub and Werning", 2023: r"Roth et al."},
             scale=("person", "nation"), horizon=("a decade",))
        self.open_()

    def open_(self):
        tag = published_tag(r"Saez, \ AEJ: Policy (2010); \ Rochet and Chon\'e, \ Econometrica (1998); \ Straub "
                            r"and Werning, \ AER (2020); \ Kolsrud et al., \ AER (2018); \ Kaplan, \ Moll and "
                            r"Violante, \ AER (2018); \ Roth et al., \ J. Econometrics (2023)", corner=DR,
                            font_size=11)
        MICRO_, MACRO_, METRICS_ = "#7EC8F5", "#F2A65A", "#C9A0FF"
        with self.voiceover(
            "Every question tonight had a clean answer. Every one of them also opens onto a live research "
            "question. <bookmark mark='a'/> In micro: kinks became a way to measure behaviour, by counting who "
            "bunches at them, the method of Emmanuel Saez and Henrik Kleven. <bookmark mark='d'/> Valuing an externality is the hard "
            "part in practice, as with the social cost of carbon. <bookmark mark='e'/> Reserve prices have been tested by field "
            "experiment in online advertising auctions. <bookmark mark='f'/> And screening when buyers differ in more than one way has "
            "no simple solution: Jean-Charles Rochet and Philippe Choné showed why. <bookmark mark='b'/> In macro: "
            "Ludwig Straub and Iván Werning showed that the famous result that capital should go untaxed in the "
            "long run fails in some of the very models that produced it. <bookmark mark='g'/> Camille Landais and coauthors estimated "
            "how benefits should change over a spell, using Swedish data. <bookmark mark='h'/> Commitment is the whole subject of "
            "forward guidance. <bookmark mark='i'/> And the Aiyagari household is now the core of heterogeneous-agent New Keynesian "
            "models, after Greg Kaplan, Benjamin Moll and Giovanni Violante. <bookmark mark='c'/> In "
            "econometrics: inference with weak instruments; <bookmark mark='j'/> Euler equations that real returns still reject; <bookmark mark='k'/> a "
            "whole literature on staggered timing, surveyed by Jonathan Roth and coauthors; <bookmark mark='l'/> and the old argument "
            "over whether hours fall after a technology shock, which turned on exactly the long-run restriction "
            "of question twelve."
        ) as vo:
            B.storyboard(self, vo, "adefbghicjkl", [
                B.Panel(B.row(B.pic("exam", 2.2), B.arrow(), D.book(2.3), label("?", font_size=170, color=E.ACCENT), buff=0.8), r"every clean answer opens a live question", E.ACCENT),
                B.Panel(B.row(VGroup(Line(LEFT * 2.4 + DOWN * 1.1, ORIGIN, color=GREY_B, stroke_width=6), Line(ORIGIN, RIGHT * 2.4 + UP * 0.35, color=GREY_B, stroke_width=6), *[Dot([x, y, 0], radius=0.11, color=MICRO_) for x, y in ((0, 0.15), (-0.2, 0.32), (0.2, 0.34), (0, 0.5), (-0.15, 0.68), (0.17, 0.7), (0, 0.88), (-1.6, -0.5), (1.6, 0.45))]).scale(1.2)), r"kinks: count who bunches, and you've measured behaviour", MICRO_),
                B.Panel(B.row(D.coal_plant(2.4), D.price_tag("$ ?", 2.0), buff=1.0), r"an externality: the hard part is its price", MICRO_),
                B.Panel(B.row(D.gavel(2.0), D.laptop(2.5), D.flask(1.8), buff=0.9), r"reserves: tested in online ad auctions", MICRO_),
                B.Panel(B.row(B.people(3, MICRO_, 1.5), B.pic("maze", 2.0), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"buyers who differ in two ways: no simple menu", MICRO_),
                B.Panel(B.row(D.factory(2.2), B.crossed(D.invoice(2.0)), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"never tax capital? it fails in some of the same models", MACRO_),
                B.Panel(B.row(B.pic("clock", 1.8), B.plot((lambda x: 0.8 - 0.25 * x, MACRO_), w=3.6, h=2.2), label("?", font_size=160, color=E.ACCENT), buff=0.8), r"benefits over a spell, from Swedish data (schematic)", MACRO_),
                B.Panel(B.row(D.bank_building(2.3), B.bubble(r"we promise\dots", MACRO_, 60), buff=0.7), r"commitment: that's forward guidance", MACRO_),
                B.Panel(B.row(*[VGroup(D.house(s)) for s in (0.8, 1.2, 1.8, 2.5)], buff=0.6, edge=DOWN), r"many households, not one: at the core of new models", MACRO_),
                B.Panel(B.row(B.crossed(D.wrench(2.0)), B.pic("gauge_face", 2.0), buff=1.0), r"weak instruments: what can still be said?", METRICS_),
                B.Panel(B.row(MathTex(r"u'(c_t) = \beta R\,u'(c_{t+1})", font_size=100, color=METRICS_), B.pic("scatter", 1.9), buff=0.9), r"Euler equations, which real returns still reject", METRICS_),
                B.Panel(VGroup(*[Rectangle(width=w, height=0.42, stroke_width=0, fill_color=METRICS_, fill_opacity=0.9) for w in (5.6, 4.2, 2.8, 1.4)]).arrange(DOWN, buff=0.2, aligned_edge=RIGHT), r"staggered timing: a whole literature", METRICS_),
                B.Panel(B.row(B.pic("light_bulb", 1.8), B.arrow(), B.pic("clock", 1.8), B.arrow(1.5, LOSS).rotate(-PI / 2), label("?", font_size=160, color=E.ACCENT), buff=0.7), r"after better technology, do hours fall?", METRICS_),
            ], tag=tag)
        self.clear_scene()
