from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ38.common import *  # noqa: F403

PROBLEMS = [
    r"Difference in differences: \ New Jersey's restaurants went from 20.44 to 21.03 employees, \ Pennsylvania's "
    r"from 23.33 to 21.17. \ Find the effect, \ and say what it assumes.",
    r"Slutsky: \ at a high wage the Marshallian elasticity is $-0.11$ and the income effect $-0.40$. \ Find the "
    r"Hicksian elasticity.",
    r"The textbook floor: \ with a demand elasticity of 0.5, \ how much does employment fall when a minimum is set "
    r"19\% above the market wage?",
    r"Monopsony: \ with a labour supply elasticity of 3 facing the firm, \ how far below the value of the marginal "
    r"worker is the wage? \ With 10?",
    r"Mincer: \ with a return of 0.09, \ how much more does someone with four more years of school earn?",
    r"Ability bias: \ least squares gives 0.075; \ adding IQ gives 0.056, \ with 0.0055 per IQ point, \ and IQ is 3.5 "
    r"points higher per year of school. \ Check the omitted-variable formula.",
    r"The Wald estimator: \ near a college, \ 13.53 years of school and log wage 6.311; \ far, \ 12.70 and 6.156. "
    r"\ Estimate the return.",
    r"$\bigstar$ \ Heckman: \ for jointly normal errors, \ derive $E[\varepsilon \mid v > -Z\gamma] = "
    r"\sigma_{\varepsilon v}\,\phi(Z\gamma)/\Phi(Z\gamma)$.",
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
        a = wrapped_label(r"Wages are set by the value of what people produce, \ their skills, \ which schooling "
                          r"raises by six to fifteen percent a year, \ and their choices about how much and where to "
                          r"work; \ but employers often have some power to set pay. \ When the law sets a moderate "
                          r"minimum, \ jobs barely fall; \ how high it can go before they do is still being "
                          r"measured.", 11.6, 25, WHITE)
        a.next_to(q, DOWN, buff=0.5)
        F = load("film")
        mini = plane([1938, 2025], [0, 16], x_length=4.2, y_length=1.3)
        logo = path(mini, F["t"], F["v"], WAGE, 2.4, smooth=False).next_to(a, DOWN, buff=0.35)
        with self.voiceover(
            "So: what sets a wage, and what happens when the law sets it instead? <bookmark mark='a'/> Wages are set "
            "by the value of what people produce, by their skills, which a year of school raises by six to fifteen "
            "percent, and by their own choices about how much and where to work. But employers often have some power "
            "to set pay. When the law sets a moderate minimum, jobs barely fall; how high it can go before they do is "
            "still being measured."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(Create(logo), run_time=1.5)
        self.clear_scene()

    def recap(self):
        C, S, M, P, B_, Mi, Ro, F = (load(x) for x in ("ck", "supply", "market", "monopsony", "border", "mincer", "roy", "film"))
        D_ = tables.CDLZ_2019.data
        items = [
            (D.burger(1.2), rf"${C['did']:+.2f}$ workers per restaurant", NJ),
            (B.plot((lambda x: 0.1 + 2.6 * x * (1.15 - x), SUPPLY), w=2.4, h=1.4), rf"hours bend back above \${S['peak']:.0f}", SUPPLY),
            (D.car(2.0, color=NJ), r"cabbies work more when it pays", WHITE),
            (B.say_(rf"${100 * M['drop19']:.0f}\%$", DEMAND, 76), r"jobs, says the textbook", DEMAND),
            (D.magnifier(0.65), r"the border design: none lost", NJ),
            (B.say_(rf"{D_['events']}", WAGE, 76), r"rises studied: few jobs lost", WAGE),
            (D.factory(1.5), r"a wage-setter can hire more", MCL),
            (B.row(label(rf"${B_['competitive']['mean_did']:+.2f}$", font_size=48, color=DEMAND), label(r"or", font_size=32), label(rf"${B_['monopsony']['mean_did']:+.2f}$", font_size=48, color=MCL), buff=0.2), r"one design tells two worlds apart", E.ACCENT),
            (B.say_(rf"{100 * Mi['b'][1]:.1f}\%", SCHOOL, 76), r"more pay for a year of school", SCHOOL),
            (B.pic("eye_crossed", 1.3), r"we don't see the other job", FISH),
            (B.row(label(rf"{Ro['naive']:.2f}", font_size=52, color=GREY_B), B.arrow(0.8), label(rf"{Ro['corrected']:.2f}", font_size=58, color=FISH), buff=0.2), rf"Heckman's repair; the truth is {Ro['truth']:.2f}", FISH),
            (D.sailboat(1.5), r"it depends whom you count", BOAT),
        ]
        head = label(r"Part 38, \ in twelve pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part thirty-eight in twelve lines. <bookmark mark='r1'/> New Jersey's higher minimum did not cost its "
            "restaurants jobs. <bookmark mark='r2'/> People supply labour according to substitution and income effects, with three "
            "elasticities for three questions, <bookmark mark='r3'/> and cab drivers, given the chance, work more when it pays. <bookmark mark='r4'/> The "
            "competitive textbook predicts losses from a floor; <bookmark mark='r5'/> the border design found none, <bookmark mark='r6'/> and bunching across "
            "many increases found few, though Seattle's high minimum cut hours. <bookmark mark='r7'/> Monopsony explains why: employers who "
            "set wages can hire more under a minimum, <bookmark mark='r8'/> and on the Island the same design tells the two worlds apart. "
            "<bookmark mark='r9'/> Schooling pays roughly six to fifteen percent a year, by regressions and natural experiments alike. "
            "<bookmark mark='r10'/> Selection hides what people would earn elsewhere, <bookmark mark='r11'/> and Heckman's correction can recover it. <bookmark mark='r12'/> And the "
            "Mariel boatlift, read three ways, shows how much depends on who is counted."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=40.0, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=19, width=13.0)
        with self.voiceover(
            "The problems. The difference in differences; Slutsky's equation; the textbook floor; the monopsony "
            "markdown; Mincer's arithmetic; the omitted-variable formula; the Wald estimator on Card's data; and a "
            "starred derivation of Heckman's correction. Full solutions are in the part's notes."
        ):
            self.play(FadeIn(ps.head), FadeIn(ps.rows[0], shift=UP * 0.1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r) for r in ps.rows[1:]], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"David Card and Alan Krueger, \emph{Myth and Measurement} (1995)",
             r"Alan Manning, \emph{Monopsony in Motion} (2003)",
             r"George Borjas, \emph{Labor Economics}; \ Pierre Cahuc, \ St\'ephane Carcillo and Andr\'e Zylberberg, "
             r"\emph{Labor Economics}",
             r"Jacob Mincer, \emph{Schooling, Experience, and Earnings} (1974)"],
            [r"Robinson (1933); \ Stigler (1946); \ Roy (1951); \ Becker (1964); \ Heckman (1979)",
             r"Card (1990); \ Angrist and Krueger (1991); \ Card and Krueger (1994); \ Card (1995)",
             r"Camerer et al.\ (1997); \ Neumark and Wascher (2000); \ Oreopoulos (2006); \ Chetty et al.\ (2011)",
             r"Farber (2015); \ Borjas (2017); \ Cengiz et al.\ (2019); \ Peri and Yasenov (2019)",
             r"Angrist, \ Caldwell and Hall (2021); \ Sokolova and Sorensen (2021); \ Jardim et al.\ (2022)"])
        with self.voiceover(
            "The reading: Card and Krueger's Myth and Measurement; Alan Manning's Monopsony in Motion; the labour "
            "textbooks of George Borjas and of Cahuc, Carcillo and Zylberberg; and Mincer's book. Then the papers, "
            "from Joan Robinson to Seattle."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(2001, r"Marianne Bertrand and Sendhil Mullainathan", r"answer help-wanted advertisements in "
                          r"Boston and Chicago with invented r\'esum\'es, \ identical but for the name at the top: \ "
                          r"White-sounding names get 50\% more call-backs", color=E.ACCENT, width=10.4, font_size=24)
        nxt = VGroup(label(r"Next: \ Part 39 \ $\cdot$ \ Act VIII, \ Work and the State", font_size=30, color=GREY_B),
                     label(r"The Wage Structure", font_size=46),
                     label(r"why are some people paid so much more than others, \ and how much of the gap is unfair?",
                           font_size=24, color=E.ACCENT)).arrange(DOWN, buff=0.22)
        head = label(r"from what sets a wage \ to why wages differ", font_size=26, color=GREY_A).to_edge(UP, buff=0.5)
        VGroup(hc, nxt).arrange(DOWN, buff=0.6).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            "This part asked what sets a wage. The next asks why wages differ so much. <bookmark mark='a'/> In 2001 "
            "and 2002 Marianne Bertrand and Sendhil Mullainathan answered help-wanted advertisements in Boston and "
            "Chicago with invented résumés, identical except for the name at the top. Résumés with White-sounding "
            "names got fifty percent more calls back. <bookmark mark='b'/> Part thirty-nine: the wage structure. Why "
            "are some people paid so much more than others, and how much of the gap is unfair?"
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.2))
        self.wait(1.0)
        self.clear_scene()
