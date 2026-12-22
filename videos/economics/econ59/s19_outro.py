from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ59.common import *  # noqa: F403

PROBLEMS = [
    r"Critical diversion: \ for two symmetric firms with linear demand, \ each pricing to maximize profit, \ show "
    r"that a joint rise of $X$ pays iff $D > X/(X + M)$. \ Evaluate it for $M = 0.4$ and $X = 5\%$.",
    r"A firm with 30\% of a market buys one with 4\%. \ Find $\Delta$HHI, \ and say which of the 1982, \ 2010 and "
    r"2023 presumptions it triggers when the post-merger HHI is 1,600.".replace(",", "{,}"),
    r"Pricing pressure: \ from the merged firm's first-order condition, \ show that the merger acts like a rise of "
    r"$D_{AB}(p_B - c_B)$ in $A$'s marginal cost; \ find the GUPPI when $D_{AB} = 0.3$, \ $p_B - c_B = \$20$, \ "
    r"$p_A = \$100$.",
    r"Pass-through: \ show that a monopolist with linear demand passes on half of a cost change, \ and one with "
    r"constant elasticity $\varepsilon > 1$ passes on $\varepsilon/(\varepsilon - 1)$ of it.",
    r"A cartel's price is \$120 for 24 months against a but-for price of \$100, \ on sales of 50,000 units a month. "
    r"\ Find the overcharge, \ the damages and the American treble damages.".replace(",", "{,}"),
    r"$\bigstar$ \ The bargaining model: \ with weight $w$, \ show that the fee rises by $w \times$ departure "
    r"$\times$ share to the integrated rival $\times$ its margin, \ and find the departure rate at which the "
    r"rivals' extra costs equal the integrated distributor's saving.",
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
        q = wrapped_label(ASK, 12.0, 38, E.ACCENT).move_to(UP * 2.4)
        a = wrapped_label(r"As a prediction, \ argued before someone who is not an economist. \ The law asks whether "
                          r"competition may be substantially lessened; \ economics answers with a market, \ "
                          r"diversion, \ margins, \ pass-through and a model. \ What survives cross-examination is "
                          r"evidence that does not depend on one specification, \ one curve or one input, \ and "
                          r"predictions that retrospectives later confirm.", 11.6, 26, WHITE)
        a.next_to(q, DOWN, buff=0.5)
        T = load("towns")
        logo = island_map(T, width=4.4, height=2.2, radius=0.045).next_to(a, DOWN, buff=0.4)
        with self.voiceover(
            "So: how is economics used to decide a merger, and what survives cross-examination? <bookmark mark='a'/> "
            "It is used as a prediction, argued before someone who is not an economist. The law asks whether "
            "competition may be substantially lessened, and economics answers with a market, diversion ratios, "
            "margins, pass-through and a model. What survives cross-examination is evidence that does not hang on "
            "one specification, one demand curve or one input, and predictions that retrospectives later confirm."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(FadeIn(logo.coast), LaggedStart(*[FadeIn(d) for d in logo.dots], lag_ratio=0.05),
                      run_time=6.0)
        self.clear_scene()

    def recap(self):
        T, P_, U, F, Ef, C, R, A = (load(x) for x in ("towns", "playit", "upp", "forms", "efficiency", "cartel", "retro", "agency"))
        pairs = P_["pairs"]
        G = load("regression")
        items = [
            (D.gavel(1.4), r"a prediction, argued in court", GOV),
            (B.say_(rf"$+{T['lone_premium']:.0f}\%$", ALDER, 76), r"where Alder's alone; rents differ too", ALDER),
            (B.row(label(rf"{100 * pairs[0]['D']:.0f}\%", font_size=54, color=BIRCH), label(r"$>$", font_size=44), label(rf"{100 * pairs[0]['critical']:.0f}\%", font_size=54, color=GREY_B), buff=0.2), r"diversion beats critical: one market", BIRCH),
            (D.magnifier(0.65), r"the smallest set worth cornering", CEDAR),
            (B.pic("two_paths", 1.3), r"the lines moved; the economics didn't", GOV),
            (B.say_(rf"{100 * U['products']['Alder']['guppi']:.1f}\%", SIM, 76), r"diversion, times margin", SIM),
            (B.row(label(rf"$+{F['rise'][0]:.1f}\%$", font_size=46, color=GREY_B), label(r"to", font_size=32), label(rf"$+{F['rise'][3]:.1f}\%$", font_size=54, color=CARTEL), buff=0.2), r"one data set, four demand curves", CARTEL),
            (B.donut(Ef["pass_through"]["merged"][0], SAVE, r=0.72), r"passed on, once merged", SAVE),
            (D.tv(1.6), r"vertical: one input decides", BIRCH),
            (B.say_(rf"{100 * C['estimate']:.1f}\%", CARTEL, 76), r"the cartel's overcharge", CARTEL),
            (B.say_(rf"{G['mv_min']:.0f}--{G['mv_max']:.0f}\%", DEF, 72), r"in every version of the regression", DEF),
            (B.row(label(rf"$+{A['mean_predicted']:.1f}\%$", font_size=46, color=GREY_B), B.arrow(0.7), label(rf"$+{R['estimate']:.1f}\%$", font_size=52, color=WORK), buff=0.15), r"predicted, and then what happened", WORK),
        ]
        head = label(r"Part 59, \ in twelve pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part fifty-nine in twelve lines. <bookmark mark='r1'/> The law asks for a prediction. <bookmark "
            "mark='r2'/> Raw price maps mix competition with costs. <bookmark mark='r3'/> A pair is one market when "
            "diversion beats X over X plus M, and high margins make markets narrow. <bookmark mark='r4'/> The "
            "market is the smallest set a monopolist could raise prices in, tested at prices not already raised. "
            "<bookmark mark='r5'/> The guidelines' lines moved; the economics did not. <bookmark mark='r6'/> "
            "Pricing pressure is diversion times the partner's margin. <bookmark mark='r7'/> The shape of demand "
            "can triple a simulated price rise. <bookmark mark='r8'/> Merged firms pass on less of a saving than "
            "independent ones. <bookmark mark='r9'/> In a vertical merger, the bargaining model's most sensitive "
            "input decides. <bookmark mark='r10'/> Overcharges come from before-during-after regressions. "
            "<bookmark mark='r11'/> A regression in court must survive every reasonable alternative. <bookmark "
            "mark='r12'/> And retrospectives score the tools."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=0.8, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=20, width=13.0)
        with self.voiceover(
            "The problems: the critical diversion, derived; a merger against three sets of guidelines; pricing "
            "pressure from the first-order condition; pass-through under two demand curves; a cartel's damages; "
            "and a starred problem on the vertical bargaining model. Full solutions are in the part's notes."
        ):
            self.play(FadeIn(ps.head), FadeIn(ps.rows[0], shift=UP * 0.1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r) for r in ps.rows[1:]], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"Peter Davis and Eliana Garc\'es, \emph{Quantitative Techniques for Competition and Antitrust "
             r"Analysis} (2010)",
             r"John Kwoka, \emph{Mergers, Merger Control, and Remedies} (2015)",
             r"The U.S. Merger Guidelines (2010, \ 2023); \ the European Commission's horizontal merger guidelines "
             r"(2004)"],
            [r"Harris and Simons (1989); \ Werden (1996); \ Crooke, \ Froeb, \ Tschantz and Werden (1999)",
             r"Katz and Shapiro (2003); \ Ashenfelter et al.\ (2006); \ Abrantes-Metz et al.\ (2006); \ Whinston "
             r"(2007)",
             r"Farrell and Shapiro (2010); \ Ashenfelter and Hosken (2010); \ Cooper et al.\ (2019)",
             r"Prager and Schmitt (2021); \ Shapiro (2021) on AT\&T; \ Krueger and Ashenfelter (2022); \ "
             r"Brot-Goldberg et al.\ (2024)"])
        with self.voiceover(
            "The reading: Davis and Garcés's book of quantitative techniques, the working manual of the trade; "
            "Kwoka on mergers and remedies; and the guidelines themselves, American and European. Then the papers, "
            "from Harris and Simons's critical loss to the hospital studies."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(1985, r"American Airlines against People Express", r"a no-frills airline undercuts "
                          r"everyone; \ American answers with software: \ sell the seats that would fly empty at the "
                          r"low fare, \ and protect the rest for late bookers", color=E.ACCENT, width=10.4,
                          font_size=23)
        nxt = VGroup(label(r"Next: \ Part 60 \ $\cdot$ \ Act XI, \ Economics at Work", font_size=30, color=GREY_B),
                     label(r"The Price", font_size=46),
                     label(r"how do firms really set prices?", font_size=24, color=E.ACCENT)).arrange(DOWN,
                                                                                                    buff=0.22)
        head = label(r"from judging prices in court to setting them", font_size=26, color=GREY_A).to_edge(
            UP, buff=0.5)
        steps_ = VGroup(*[VGroup(RoundedRectangle(width=2.9, height=0.9, corner_radius=0.12, stroke_color=c_,
                                                  stroke_width=2.0), label(t_, font_size=18, color=c_))
                          for t_, c_ in ((r"willingness to pay", ALDER), (r"price experiments", SIM),
                                         (r"revenue management", BIRCH), (r"dynamic pricing", CEDAR))])
        for s_ in steps_:
            s_[1].move_to(s_[0])
        steps_.arrange(RIGHT, buff=0.3)
        VGroup(hc, steps_, nxt).arrange(DOWN, buff=0.45).next_to(head, DOWN, buff=0.4)
        with self.voiceover(
            "Next time, from judging prices in court to setting them. <bookmark mark='a'/> In 1985 People Express, "
            "a no-frills airline, was undercutting everyone, and American Airlines could not match its fares on "
            "every seat. American's answer was software: sell the seats that would have flown empty at the low "
            "fare, and protect the rest for travellers who book late. <bookmark mark='b'/> Measuring willingness to "
            "pay, price experiments, revenue management and dynamic pricing. <bookmark mark='c'/> Part sixty: the "
            "price."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.1))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(s_) for s_ in steps_], lag_ratio=0.4), run_time=2.0)
            vo.wait_until("c")
            self.play(FadeIn(nxt, shift=UP * 0.1))
        self.wait(1.0)
