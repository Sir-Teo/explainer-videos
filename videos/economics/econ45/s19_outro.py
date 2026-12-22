from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ45.common import *  # noqa: F403

PROBLEMS = [
    r"The gym: \ a monthly fee of \$70 and 4.3 visits a month. \ What does a visit cost? \ How many visits a month "
    r"would make the fee cheaper than a pass at \$10 a visit?",
    r"Present bias: \ with $\beta$ = 0.7 and $\delta$ = 1, \ compare \$100 today with \$110 tomorrow, \ and the same "
    r"pair a year away. \ Below what $\beta$ does today's \$100 win?",
    r"O'Donoghue and Rabin: \ costs 3, \ 5, \ 8, \ 13 over four weeks. \ Find when the naif and the sophisticate act "
    r"with $\beta$ = 1/2, \ then with $\beta$ = 0.7.",
    r"The mug: \ owner and buyer both value a mug at \$4; \ losses over goods count 2$\times$, \ over money "
    r"1$\times$. \ Find the ask and the bid. \ Can they trade?",
    r"Left digits: \ within a band, \ price falls \$40 per 1,000 miles; \ at each 10,000 it drops a further \$170. "
    r"\ Estimate $\theta$.",
    r"Commitment: \ 30\% of those offered take the account, \ and the offer raises average savings by 11. \ What is "
    r"the effect on a taker, \ and what does it assume?",
    r"Fehr and Schmidt: \ a responder with $\alpha$ = 1 \ and a proposer with $\beta$ = 0.6. \ Find the smallest "
    r"acceptable share and the proposer's offer.",
    r"$\bigstar$ \ Selection: \ estimates are published with probability 1 if $z \ge 1.96$, \ $\gamma$ otherwise. "
    r"\ Write the density of a published estimate, \ and show the published mean exceeds $\mu$ when $\gamma < 1$.",
]


class Outro(VoiceoverScene):
    def construct(self):
        self.answer()
        self.recap()
        self.problems()
        self.references()
        self.next_part()
        end_screen(self)

    def answer(self):
        q = wrapped_label(ASK, 12.0, 40, E.ACCENT).move_to(UP * 2.2)
        a = wrapped_label(r"Choices become predictable in new ways: \ people overweight now, \ code outcomes as gains "
                          r"and losses, \ attend to little, \ and care about others. \ Markets cure some of this and "
                          r"feed on the rest, \ and welfare must be read where choices agree.", 11.6, 25, WHITE)
        a.next_to(q, DOWN, buff=0.5)
        F = load("film")
        mini = plane([1959, 2026.5], [0, 1], x_length=4.2, y_length=1.3)
        v = np.array(F["v"])
        v = (v - v.min()) / (v.max() - v.min())
        logo = path(mini, F["t"], v, GYM, 2.4, smooth=False).next_to(a, DOWN, buff=0.35)
        with self.voiceover(
            "So: what changes in economics when people are not the agents of Part five? <bookmark mark='a'/> "
            "Choices become predictable in new ways. People overweight the present, judge outcomes as gains and "
            "losses from a reference point, attend to a few things, and care about others. Markets cure some of "
            "this, where people learn fast, and feed on the rest. And welfare can no longer be read from any single "
            "choice, only from where choices agree."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(Create(logo), run_time=1.5)
        self.clear_scene()

    def recap(self):
        G, M, Co, K, S, N, U = (load(x) for x in ("gym", "mugs", "condos", "contract", "seed", "enrol", "social"))
        T = tables.NUDGES_2022.data
        items = [
            (B.row(label(rf"{G['forecast']:.1f}", font_size=60, color=PLAN), B.arrow(0.8), label(rf"{G['visits']:.1f}", font_size=60, color=GYM), buff=0.2), r"gym visits: forecast, and made", GYM),
            (B.say_(rf"$\times{M['loss']['ratio']:.1f}$", SELL, 80), r"what owners ask, against bids", SELL),
            (B.pic("clock", 1.4), r"just under a round time", PLAN),
            (D.house(1.4), rf"a loss lifts the price: {Co['lower']:.2f} to {Co['upper']:.2f}", SELL),
            (B.pic("two_paths", 1.3), r"plans reverse; some bind themselves", NAIF),
            (B.say_(rf"$-$\${-K['naif_monopoly']['p']:.2f}", FIRM, 72), r"a visit, priced below cost", FIRM),
            (B.row(B.pic("lock", 1.2), label(rf"{100 * S['take_up']:.0f}\%", font_size=60, color=SOPH), buff=0.25), r"take a lock on their savings", SOPH),
            (B.row(label(rf"{100 * N['opt_in_naif']['participation'][11]:.0f}\%", font_size=50, color=GREY_B), label(r"vs", font_size=32), label(rf"{100 * N['auto_naif']['participation'][11]:.0f}\%", font_size=58, color=NUDGE), buff=0.2), r"enrolled: opt in, or opt out", NUDGE),
            (D.price_tag("$ 9.99", 1.8), r"hidden fees, left digits", BUY),
            (B.donut(U["reject_20"], GAIN, r=0.72), r"would reject a fifth", GAIN),
            (B.row(label(rf"{T['academic_effect']}", font_size=60, color=GREY_B), B.arrow(0.8), label(rf"{T['unit_effect']}", font_size=52, color=NUDGE), buff=0.2), r"points: as published, in full", NUDGE),
            (B.people(5, LOSS, 0.8), r"each over-reacts; the average, under", LOSS),
        ]
        head = label(r"Part 45, \ in twelve pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part forty-five in twelve lines. <bookmark mark='r1'/> Gym members forecast their visits as if they "
            "were Part five's agents, and pay for the difference. <bookmark mark='r2'/> Owners ask about twice what buyers bid, and too "
            "few mugs change hands. <bookmark mark='r3'/> Runners bunch under round times and golfers try harder for par. <bookmark mark='r4'/> Sellers facing "
            "a loss ask more, and two regressions bracket by how much. <bookmark mark='r5'/> Present bias makes plans reverse; naifs "
            "put things off, and sophisticates bind themselves. <bookmark mark='r6'/> A gym prices visits below cost for present-biased "
            "members. <bookmark mark='r7'/> Commitment is demanded, mostly by those who know their bias. <bookmark mark='r8'/> Defaults decide for people who "
            "put off deciding. <bookmark mark='r9'/> Shrouded fees survive competition, and left digits leave steps in prices. <bookmark mark='r10'/> Fairness "
            "rejects low offers and makes proposers generous. <bookmark mark='r11'/> Published nudges look six times bigger than nudges in "
            "full, and a model of the filter undoes most of it. <bookmark mark='r12'/> And forecasters over-react one by one while their "
            "average under-reacts."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=44.0, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=19, width=13.0)
        with self.voiceover(
            "The problems. The price of a gym visit; a preference reversal; naifs and sophisticates; the mug; "
            "left-digit bias from a step and a slope; the effect on takers of a commitment account; fairness in the "
            "ultimatum game; and a starred derivation of why a filtered literature overstates. Full solutions are in "
            "the part's notes."
        ):
            self.play(FadeIn(ps.head), FadeIn(ps.rows[0], shift=UP * 0.1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r) for r in ps.rows[1:]], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"Richard Thaler, \emph{Misbehaving: \ The Making of Behavioral Economics} (2015)",
             r"Daniel Kahneman, \emph{Thinking, \ Fast and Slow} (2011)",
             r"Sanjit Dhami, \emph{The Foundations of Behavioral Economic Analysis} (2016)",
             r"Bernheim, \ DellaVigna and Laibson (eds.), \emph{Handbook of Behavioral Economics} (2018--19)"],
            [r"Kahneman and Tversky (1979); \ Thaler (1980); \ Kahneman, \ Knetsch and Thaler (1990)",
             r"Laibson (1997); \ O'Donoghue and Rabin (1999); \ Fehr and Schmidt (1999); \ Madrian and Shea (2001)",
             r"Genesove and Mayer (2001); \ List (2003); \ Thaler and Benartzi (2004); \ Sims (2003)",
             r"DellaVigna and Malmendier (2004, \ 2006); \ Ashraf, \ Karlan and Yin (2006); \ Gabaix and Laibson "
             r"(2006)",
             r"DellaVigna (2009); \ Bernheim and Rangel (2009); \ Pope and Schweitzer (2011); \ DellaVigna and Linos "
             r"(2022)"])
        with self.voiceover(
            "The reading: Richard Thaler's Misbehaving, a history of the field by one of its founders; Daniel "
            "Kahneman's Thinking, Fast and Slow; Sanjit Dhami's graduate text; and the Handbook of Behavioral "
            "Economics, edited by Douglas Bernheim, Stefano DellaVigna and David Laibson. Then the papers, from "
            "prospect theory to nudges at scale."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(2010, r"Cohen and Dupas", r"report a randomized price of insecticide-treated bed nets at 20 "
                          r"Kenyan prenatal clinics: \ small prices cut take-up sharply, \ and those who paid were no "
                          r"more likely to use a net", color=E.ACCENT, width=10.4, font_size=24)
        nxt = VGroup(label(r"Next: \ Part 46 \ $\cdot$ \ Act IX, \ The Fields", font_size=30, color=GREY_B),
                     label(r"Development", font_size=46),
                     label(r"why do the poor stay poor, \ and what actually helps?", font_size=24,
                           color=E.ACCENT)).arrange(DOWN, buff=0.22)
        head = label(r"from biased choices \ to choices made in poverty", font_size=26,
                     color=GREY_A).to_edge(UP, buff=0.5)
        VGroup(hc, nxt).arrange(DOWN, buff=0.6).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            "Next time, the economics of development. <bookmark mark='a'/> A bed net treated with insecticide costs "
            "a few dollars and prevents malaria. Should it be given away, or sold cheaply so that only people who "
            "value it take one? Jessica Cohen and Pascaline Dupas randomized the price at twenty prenatal clinics "
            "in Kenya. Even "
            "small prices cut take-up sharply, and those who paid were no more likely to use their nets. "
            "<bookmark mark='b'/> Part forty-six asks why the poor stay poor, and what actually helps."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.1))
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.1))
        self.wait(1.0)
