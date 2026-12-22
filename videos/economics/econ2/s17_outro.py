from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ2.common import *  # noqa: F403

PROBLEMS = [
    r"A household's value of one more litre of water a day, with $q$ litres already, is $30\,e^{-q/28}$ dollars. \ "
    r"Show that the first 150 litres are worth about \$836 in all, \ while the 150th is worth about 14 cents. \ Which "
    r"of the two numbers does the price of water measure?",
    r"Ana's cups are worth \$4.00, \$2.50, \$1.20 and \$0.40; \ Bo's \$3.00, \$1.50 and \$0.60; \ Chidi's \$5.00 and "
    r"\$2.00. \ Draw the market's demand. \ How many cups are bought at \$1.00, \ and at \$2.25?",
    r"In Part 1's pit the band is \$2.20 to \$2.30. \ Which one card, changed, would narrow it to \$2.20 to \$2.25? \ "
    r"Which would raise it, \ and why can the keenest buyer's card rise as far as you like without moving it?",
    r"On the demand line $Q = 400\,(1 - p/6)$, \ find the elasticity at \$2, \$3 and \$4, \ and the price at which "
    r"buyers spend the most. \ Show that the answer is the price where the elasticity is $-1$.",
    r"With that demand and supply $Q = 400\,(p - 0.5)/4.5$, \ a tax of 40 cents a fish is levied on the fishers. \ "
    r"Find the price buyers pay, \ the price fishers keep, \ and the buyers' share of the tax; \ check it against "
    r"$\varepsilon_S/(\varepsilon_S + |\varepsilon_D|)$, \ and show the answer is the same if the buyers pay the tax.",
    r"On the same lines a cap holds the price at \$2.26. \ Find the shortage, \ the triangle, \ and the extra loss if "
    r"the fish go by lottery among everyone who wants one. \ Why can the lottery cost more than the triangle?",
    r"$\star$ \ Replace the pit's learning sellers with two Q-learning sellers who meet day after day. \ Under what "
    r"conditions does their price stay above the band, \ and what evidence would tell a court it was collusion?",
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
        q = label(ASK, font_size=56, color=E.ACCENT).move_to(UP * 1.6)
        a = wrapped_label(r"Both blades: \ what the last unit is worth to the last buyer, \ and what it costs the last "
                          r"seller. \ Traders who see only their own cards find it, \ if they learn from what they "
                          r"see.", 11.5, 34, WHITE).next_to(q, DOWN, buff=0.6)
        logo = scissors_logo(1.0).next_to(a, DOWN, buff=0.6)
        with self.voiceover(
            "So: what sets a price? <bookmark mark='a'/> Both blades. What the last unit is worth to the last "
            "buyer, and what it costs the last seller. Traders who see only their own cards find that price, as "
            "long as they learn from what they see."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(Create(logo.demand), Create(logo.supply), FadeIn(logo.price))
        self.clear_scene()

    def recap(self):
        pl, a, fr, t, c = (load(k) for k in ("playit", "asym", "frost", "tax", "controls"))
        el = dials.DIALS["elasticity_staples"].estimates
        items = [
            (D.bottle(1.4, WATER), r"water's last litre is worth little", WATER),
            (B.plot((lambda x: 0.9 - 0.75 * x, E.DEMAND), (lambda x: 0.1 + 0.75 * x, E.SUPPLY), w=2.2, h=1.4), r"values and costs, added sideways", E.DEMAND),
            (VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.5, height=0.75, stroke_color=E.ACCENT, stroke_width=3) for _ in range(4)]).arrange(RIGHT, buff=0.12), r"four cards fix the band", E.ACCENT),
            (B.say_(dollars(pl["zip"]["price"]), E.PRED, 66), r"lopsided, and it converged too", E.PRED),
            (B.row(B.pic("dice", 1.0), label(rf"{100 * max(abs(a[n]['zi_miss']) for n in a):.0f}\textcent", font_size=60, color=GREY_A), buff=0.25), r"random traders missed by up to this", GREY_A),
            (B.row(label(rf"${el[0].value:.2f}$", font_size=46, color=GREY_B), B.arrow(0.6), label(rf"${el[1].value:.2f}$", font_size=54, color=E.SUPPLY), buff=0.15), r"petrol: a year, then the long run", E.SUPPLY),
            (B.say_(rf"$\times{fr['ratio_peak_june75']:.1f}$", COFFEE, 76), r"coffee's price, after the frost", COFFEE),
            (Polygon([-0.5, 0.6, 0], [-0.5, -0.6, 0], [0.7, 0, 0], stroke_width=0, fill_color=E.MISS, fill_opacity=0.85), r"stop trade short: lose a triangle", E.CS),
            (D.invoice(1.4), r"a tax: it doesn't matter who hands it over", TAX),
            (B.row(B.pic("lock", 1.0), label(rf"{100 * c['cap']['zip']['efficiency']:.0f}\%", font_size=60, color=CAP), buff=0.2), r"of the gains: the wrong people got it", CAP),
        ]
        head = label(r"Part 2, \ in ten pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part two in ten lines. <bookmark mark='r1'/> A price measures the margin, not the whole, which is why "
            "water is cheap. <bookmark mark='r2'/> Demand is buyers' values added up sideways, and supply is sellers' costs. <bookmark mark='r3'/> Four cards fix "
            "the band: the last traders in and the first ones out. <bookmark mark='r4'/> A lopsided market converged too, which made "
            "Smith's prediction wrong. <bookmark mark='r5'/> But traders with no intelligence missed its price; the rules give the "
            "efficiency, and learning gives the price. <bookmark mark='r6'/> Elasticity grows with time: for petrol, almost nothing "
            "within a year, a third in the long run. <bookmark mark='r7'/> A frost cut the world's coffee crop by a sixth and multiplied "
            "the price more than fivefold. <bookmark mark='r8'/> The competitive quantity makes the largest surplus, and whatever stops "
            "trade short of it loses a triangle. <bookmark mark='r9'/> A tax falls on buyers and sellers the same way whoever hands it "
            "over. <bookmark mark='r10'/> And a price cap loses more than the triangle, because the goods end up with the wrong people."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=34.0, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=21, width=13.0)
        with self.voiceover(
            "The problems. The arithmetic of water and diamonds; three coffee drinkers' demand; the cards that "
            "set the pit's band; elasticity and spending along a line; a tax on the Island's fish, remitted by "
            "either side; the cost of a price cap; and a research problem, marked with a star, on algorithms that "
            "learn to keep prices high. Full solutions are in the part's notes."
        ):
            self.play(FadeIn(ps.head))
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in ps.rows], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"Alfred Marshall, \emph{Principles of Economics} (1890), Book V",
             r"Adam Smith, \emph{The Wealth of Nations} (1776), Book I, ch. 4",
             r"Hal Varian, \emph{Intermediate Microeconomics}, chs 1, 15--16",
             r"N. Gregory Mankiw, \emph{Principles of Economics}, chs 4--8; \ Krugman and Wells, chs 3--5"],
            [r"Smith (1962), \emph{JPE} 70; \ Gode and Sunder (1993), \emph{JPE} 101; \ Cliff and Bruten (1997)",
             r"Dupuit (1844); \ Whately (1832), Lecture IX",
             r"Havranek, Irsova and Janda (2012); \ Chetty, Looney and Kroft (2009), \emph{AER} 99",
             r"Kopczuk, Marion, Muehlegger and Slemrod (2016); \ Diamond, McQuade and Qian (2019), \emph{AER} 109",
             r"Calvano, Calzolari, Denicol\`o and Pastorello (2020), \emph{AER} 110; \ Assad, Clark, Ershov and Xu "
             r"(2024), \emph{JPE} 132"])
        with self.voiceover(
            "The reading for this part: Marshall's fifth book, still clear after more than a century; Smith's "
            "fourth chapter, for the paradox; and the demand and supply chapters of any principles textbook. Then "
            "Vernon Smith's 1962 paper, Gode and Sunder's, and the papers on taxes and rent control. Each is "
            "short, and each changed how economists think about prices."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(1934, r"Simon Kuznets reports to the United States Senate",
                          r"the first estimates of the national income: \ how big is the economy, \ and how much did "
                          r"it shrink?", color=E.ACCENT, width=9.0, font_size=26).move_to(UP * 0.6)
        nxt = VGroup(label(r"Next: \ Part 3", font_size=30, color=GREY_B),
                     label(r"The Measure", font_size=56, color=WHITE),
                     label(r"GDP three ways, \ prices and indices, \ unemployment as a survey", font_size=26,
                           color=GREY_A)).arrange(DOWN, buff=0.15).next_to(hc, DOWN, buff=0.6)
        with self.voiceover(
            "This part's prices were for one good at a time. The next part asks how you add them all up. "
            "<bookmark mark='a'/> In 1934 Simon Kuznets handed the United States Senate the first official "
            "estimates of the country's national income, in the middle of the Depression, when nobody could say how "
            "much the economy had shrunk. <bookmark mark='b'/> Part three: the measure. What GDP counts and leaves "
            "out, how you compare prices across years, and how a country counts its unemployed."
        ) as vo:
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.1))
        self.wait(3.0)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.5)
