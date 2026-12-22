from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ47.common import *  # noqa: F403

PROBLEMS = [
    r"Olson: \ a policy worth $B$ = 100 to a group, \ won with probability $E/(E+1)$. \ Find each member's effort and "
    r"the group's total for $n$ = 4 and $n$ = 25. \ At what size does the group give up?",
    r"Tullock: \ five players compete for a prize of 100. \ Find each one's spending in equilibrium and the share of "
    r"the prize dissipated. \ What if one player's spending counts double?",
    r"Rent seeking: \ a quota raises a price from 2 to 6 on demand $q = 10 - p$. \ Find the triangle and the "
    r"rectangle, \ and the social cost if the rectangle is competed away.",
    r"Agency: \ office is worth $W$ = 0.2 a term, \ rents up to 1, \ $\delta$ = 0.6. \ Find the rents voters must "
    r"tolerate. \ How high must $W$ be for them to tolerate none?",
    r"Close elections: \ explain why a regression discontinuity needs the density of the margin to be smooth at "
    r"zero, \ and what bunching just above zero would mean.",
    r"Persuasion: \ a channel reaches 40\% of homes against 10\%, \ and a party's share is 52\% against 51\%. \ Find "
    r"the persuasion rate.",
    r"The franchise: \ explain why the elite democratizes when crises are rare but not when they are frequent.",
    r"$\bigstar$ \ Two groups lobby with stakes per head $v_s$ and $v_l$ in a Tullock contest. \ Derive the "
    r"efforts and the probability the small group wins.",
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
        a = wrapped_label(r"Because small groups organize and large ones do not; \ because chasing privileges is "
                          r"rewarded; \ because voters cannot watch everything, \ and elites cannot promise. \ What "
                          r"helps is what makes the hidden visible and the powerful accountable: \ audits, \ "
                          r"published accounts, \ elections, \ and rules.", 11.6, 25, WHITE)
        a.next_to(q, DOWN, buff=0.5)
        F = load("film")
        mini = plane([1900, 2025], [0, 1], x_length=4.2, y_length=1.3)
        v = np.array(F["v"])
        v = (v - v.min()) / (v.max() - v.min())
        logo = path(mini, F["t"], v, DEM, 2.4, smooth=False).next_to(a, DOWN, buff=0.35)
        with self.voiceover(
            "So: why do governments so often choose policies that economists can show are wasteful? <bookmark "
            "mark='a'/> Because small groups with a lot at stake organize, and large groups with a little at stake "
            "do not. Because chasing a privilege is rewarded, so resources are spent winning it. Because voters "
            "cannot watch everything their agents do, and elites cannot credibly promise to give up what they hold. "
            "What helps is whatever makes the hidden visible and the powerful accountable: audits, published "
            "accounts, competitive elections, and rules that take the most tempting decisions out of reach."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(Create(logo), run_time=1.5)
        self.clear_scene()

    def recap(self):
        S, K, Tl, Se, Tx = (load(x) for x in ("sugar", "tokens", "tullock", "senate", "tax"))
        items = [
            (B.row(D.magnifier(0.5), D.bridge(1.6), buff=0.2), r"audits work; meetings, little", AUDIT),
            (D.wheat(1.4), rf"sugar: \${S['per_person']:.0f} each, a fortune a farm", FEW),
            (B.row(label(rf"{K['best_payoff']:.0f}", font_size=60, color=GAIN), B.arrow(0.8), label(rf"{K['nash_payoff']:.0f}", font_size=60, color=LOSS), buff=0.2), r"when everyone lobbies", LOBBY),
            (B.say_(rf"{100 * Tl['dissipated'][8]:.0f}\%", LOSS, 76), r"of a prize, spent chasing it", LOSS),
            (B.people(5, VOTER, 0.8, 5, lit=(2,), other=GREY_D), r"parties court the swing", VOTER),
            (B.say_(rf"$+{Se['jump']:.1f}$", VOTER, 76), r"points next time, for winning", VOTER),
            (B.row(D.person(1.3, color=POL), B.coins(3, 1.0), buff=0.2), r"lame ducks take more", POL),
            (D.car(1.9, color=AUDIT), r"even parking tickets measure it", AUDIT),
            (D.certificate(1.8, title="VOTE"), r"a promise you can't take back", ELITE),
            (B.row(label(rf"{Tx['median_poorest']:.0f}\%", font_size=50, color=POOR), label(r"vs", font_size=32), label(rf"{Tx['median_richest']:.0f}\%", font_size=58, color=DEM), buff=0.2), r"of GDP in tax: poor states, rich", DEM),
            (D.storm(1.4), r"rain: poverty breeds conflict", CORRUPT),
            (D.tv(1.7), r"media persuade; elections time things", MANY),
        ]
        head = label(r"Part 47, \ in twelve pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part forty-seven in twelve lines. <bookmark mark='r1'/> Audits cut the money missing from Indonesia's "
            "roads; meetings did little. <bookmark mark='r2'/> America's sugar program costs each consumer a few dollars and pays each "
            "farm a fortune, so it survives. <bookmark mark='r3'/> When tokens can build or lobby, everyone lobbies and everyone is "
            "poorer. <bookmark mark='r4'/> In a contest for a prize, competitors spend nearly all of it. <bookmark mark='r5'/> Parties court swing voters and "
            "organized groups. <bookmark mark='r6'/> In close Senate races, winning is worth about seven points next time. <bookmark mark='r7'/> Politicians "
            "who cannot run again take more. <bookmark mark='r8'/> Corruption can be measured with core samples, share prices, parking "
            "tickets and surveys, each with its own blind spots. <bookmark mark='r9'/> Extending the vote is how an elite makes a promise "
            "it cannot take back. <bookmark mark='r10'/> Poor states collect little tax. <bookmark mark='r11'/> Rain shows that poverty breeds conflict. <bookmark mark='r12'/> And "
            "media persuade, and governments time the economy to elections, unless the decision is delegated."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=40.0, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=19, width=13.0)
        with self.voiceover(
            "The problems. Olson's group effort; Tullock's contest; the triangle and the rectangle; the threshold "
            "of the agency model; what a regression discontinuity at a close election assumes; a persuasion rate; "
            "the franchise; and a starred derivation of the contest between a small and a large group. Full "
            "solutions are in the part's notes."
        ):
            self.play(FadeIn(ps.head), FadeIn(ps.rows[0], shift=UP * 0.1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r) for r in ps.rows[1:]], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"Mancur Olson, \emph{The Logic of Collective Action} (1965)",
             r"Torsten Persson and Guido Tabellini, \emph{Political Economics} (2000)",
             r"Daron Acemoglu and James Robinson, \emph{Economic Origins of Dictatorship and Democracy} (2006)",
             r"Timothy Besley and Torsten Persson, \emph{Pillars of Prosperity} (2011)"],
            [r"Tullock (1967); \ Stigler (1971); \ Barro (1973); \ Krueger (1974); \ Nordhaus (1975)",
             r"Ferejohn (1986); \ Grossman and Helpman (1994); \ Goldberg and Maggi (1999); \ Fisman (2001)",
             r"Lee, \ Moretti and Butler (2004); \ Reinikka and Svensson (2004); \ Miguel et al. (2004)",
             r"Olken (2007); \ Fisman and Miguel (2007); \ DellaVigna and Kaplan (2007); \ Lee (2008)",
             r"Ferraz and Finan (2011); \ Cattaneo et al. (2015); \ Acemoglu et al. (2019); \ Funke et al. (2023)"])
        with self.voiceover(
            "The reading: Mancur Olson's Logic of Collective Action; Torsten Persson and Guido Tabellini's graduate "
            "text, Political Economics; Daron Acemoglu and James Robinson's Economic Origins of Dictatorship and "
            "Democracy; and Timothy Besley and Torsten Persson's Pillars of Prosperity. Then the papers, from "
            "Tullock's rectangle to the economics of populism."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(1980, r"Simon and Ehrlich", r"bet on the prices of five metals over ten years; \ in 1990 "
                          r"Ehrlich mails Simon a cheque for \$576.07, \ though over many other decades he would have "
                          r"won", color=E.ACCENT, width=10.4, font_size=24)
        nxt = VGroup(label(r"Next: \ Part 48 \ $\cdot$ \ Act IX, \ The Fields", font_size=30, color=GREY_B),
                     label(r"Environment and Climate", font_size=46),
                     label(r"what is a tonne of carbon dioxide worth, \ and what does the answer turn on?",
                           font_size=24, color=E.ACCENT)).arrange(DOWN, buff=0.22)
        head = label(r"from failures of government \ to failures of markets the size of the planet", font_size=26,
                     color=GREY_A).to_edge(UP, buff=0.5)
        VGroup(hc, nxt).arrange(DOWN, buff=0.6).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            "Next time, the environment and the climate. <bookmark mark='a'/> In 1980 the economist Julian Simon "
            "offered the biologist Paul Ehrlich a bet: pick any raw materials, and in ten years their real prices "
            "will be lower. Ehrlich picked five metals. In 1990 he mailed Simon a cheque for five hundred and "
            "seventy-six dollars and seven cents, though over many other ten-year spans he would have won. "
            "<bookmark mark='b'/> Part forty-eight asks what a tonne of carbon dioxide is worth, and what the "
            "answer turns on."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.1))
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.1))
        self.wait(1.0)
