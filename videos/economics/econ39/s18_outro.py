from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ39.common import *  # noqa: F403

PROBLEMS = [
    r"Call-backs: \ 235 of 2,435 r\'esum\'es with White names, \ 157 of 2,435 with African-American names. \ Find "
    r"each rate, \ their ratio, \ and the number of r\'esum\'es per call-back.",
    r"The canonical model: \ with $\sigma = 1.4$, \ by how much does the college premium fall if relative supply "
    r"rises 10\% and demand does not move?",
    r"The race: \ relative supply grows 2.7\% a year and the premium is flat. \ With $\sigma = 1.41$, \ how fast "
    r"must relative demand be growing?",
    r"Unions: \ least squares gives a premium of 0.182; \ comparing the same men gives 0.080. \ What share of the "
    r"cross-sectional gap is selection, \ and what does the within estimate assume?",
    r"Becker: \ a fifth of workers are in the minority and 30\% of employers have no prejudice. \ What is the "
    r"market gap? \ And if the minority were 40\%?",
    r"Phelps: \ productivity has variance 1 and mean 0 in both groups; \ test noise has variance 0.25 for A and 1 "
    r"for B. \ What is each group's pay at a score of 2?",
    r"Oaxaca-Blinder: \ men average 13.0 years of school, \ women 12.6; \ the return for women is 0.08; \ the gap "
    r"is 0.23. \ How much is `explained' by schooling?",
    r"$\bigstar$ \ AKM: \ show that with $n_j$ movers per firm, \ the plug-in variance of firm effects exceeds the "
    r"true variance by roughly the average sampling variance, \ $\sigma^2_\varepsilon \cdot \overline{2/n_j}$.",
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
        a = wrapped_label(r"Pay differs because skills differ and are rewarded more when technology outruns "
                          r"education, \ because machines took the middle's routine tasks, \ because some firms pay "
                          r"more than others, \ and because some jobs are worse; \ but part of the gap is "
                          r"discrimination, \ which experiments can measure, \ and much of the gender gap opens with "
                          r"children.", 11.6, 25, WHITE)
        a.next_to(q, DOWN, buff=0.5)
        F = load("film")
        mini = plane([1979, 2025], [1.3, 1.9], x_length=4.2, y_length=1.3)
        logo = path(mini, F["t"], F["v"], COLLEGE, 2.4, smooth=False).next_to(a, DOWN, buff=0.35)
        with self.voiceover(
            "So: why are some people paid so much more than others, and how much of the gap is unfair? "
            "<bookmark mark='a'/> Pay differs because skills differ, and skills are rewarded more when technology "
            "outruns education; because machines took over the routine tasks of the middle; because some firms pay "
            "more than others; and because some jobs are worse. But part of the gap is discrimination, which "
            "experiments can measure, and much of the gender gap opens with the first child."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(Create(logo), run_time=1.5)
        self.clear_scene()

    def recap(self):
        R, W, T, Fm, S, U, G = (load(x) for x in ("resume", "wages", "tasks", "firms", "stars", "unions", "gender"))
        items = [
            (B.row(label(rf"{100 * R['white'][0]:.1f}\%", font_size=48, color=WHITE_N), label(r"vs", font_size=32), label(rf"{100 * R['black'][0]:.1f}\%", font_size=48, color=BLACK_N), buff=0.2), r"called back: the name alone", WHITE_N),
            (B.row(label(f"{W['ratio'][0]:.2f}", font_size=50, color=GREY_B), B.arrow(0.7), label(f"{W['ratio'][-1]:.2f}", font_size=56, color=COLLEGE), buff=0.2), r"college pay over school, since 1979", COLLEGE),
            (B.row(D.mortarboard(1.2), label(r"vs", font_size=32), D.gear(0.45), buff=0.25), r"education races technology", DEMAND),
            (B.row(*[Rectangle(width=0.4, height=h, stroke_width=0, fill_color=c, fill_opacity=0.95) for h, c in ((1.2, GAIN), (0.5, LOSS), (0.4, LOSS), (1.3, GAIN))], buff=0.12, edge=DOWN), r"the middle shrank", EMP),
            (B.row(label(f"{T['before']['wM_wL']:.2f}", font_size=50, color=GREY_B), B.arrow(0.7), label(f"{T['after']['wM_wL']:.2f}", font_size=50, color=LOSS), buff=0.2), r"middle pay over low, automated", MIDS),
            (D.robot_arm(1.5), r"robots cost jobs where they came", MACHINE),
            (D.factory(1.5), rf"where you work: {100 * Fm['est']['share_psi']:.0f}\% of it, on the Island", FIRM),
            (D.trophy(1.4), r"superstars pull away", WAGE),
            (B.row(label(f"{U['pooled']:.2f}", font_size=50, color=GREY_B), B.arrow(0.7), label(f"{U['fe']:.2f}", font_size=50, color=UNION), buff=0.2), r"the union premium, same men", UNION),
            (D.flame(1.3), r"risk and rigid hours are paid for", WORKER),
            (B.pic("eye", 1.1), r"bias outlives competition", BLACK_N),
            (B.row(D.person(1.4, color=WOMEN), D.person(0.6, color=WAGE), buff=0.15, edge=DOWN), r"the gap opens with the first child", WOMEN),
        ]
        head = label(r"Part 39, \ in twelve pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part thirty-nine in twelve lines. <bookmark mark='r1'/> Résumés that differed only in the name were "
            "called back half as often again when the name sounded White. <bookmark mark='r2'/> The college premium rose steeply in the "
            "1980s and has stalled since; <bookmark mark='r3'/> the race between education and technology explains much of it, with an "
            "elasticity of substitution between about one and a half and two and a half. <bookmark mark='r4'/> Jobs shrank in the middle "
            "and grew at both ends, <bookmark mark='r5'/> and a model of tasks shows why: machines take routine tasks, and middle-skill "
            "workers are pushed down into simpler work. <bookmark mark='r6'/> Robots cost jobs in exposed towns, once other shocks are held "
            "fixed. "
            "<bookmark mark='r7'/> Where you work matters, and better workers increasingly sort into better-paying firms. <bookmark mark='r8'/> Superstar people "
            "and firms pull away, and labour's share has fallen. <bookmark mark='r9'/> Unions raise and compress pay, but much of their "
            "measured premium is who joins them. <bookmark mark='r10'/> Some pay gaps are prices for risk and rigid hours. <bookmark mark='r11'/> Discrimination "
            "can survive competition when it is statistical or comes from customers, and experiments show it has "
            "not faded. <bookmark mark='r12'/> And the gender gap opens with the first child."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=44.0, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=19, width=13.0)
        with self.voiceover(
            "The problems. Call-back rates and their ratio; the canonical model; the race; selection into unions; "
            "Becker's marginal employer; Phelps's pay lines; an Oaxaca-Blinder split; and a starred derivation of "
            "the limited-mobility bias. Full solutions are in the part's notes."
        ):
            self.play(FadeIn(ps.head), FadeIn(ps.rows[0], shift=UP * 0.1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r) for r in ps.rows[1:]], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"Claudia Goldin and Lawrence Katz, \emph{The Race between Education and Technology} (2008)",
             r"Gary Becker, \emph{The Economics of Discrimination} (1957)",
             r"Claudia Goldin, \emph{Career and Family} (2021)",
             r"David Card, \ `Who Set Your Wage?', \ \emph{AER} (2022)"],
            [r"Rosen (1974, 1981); \ Phelps (1972); \ Arrow (1973); \ Oaxaca (1973); \ Blinder (1973)",
             r"Katz and Murphy (1992); \ Abowd, \ Kramarz and Margolis (1999); \ Goldin and Rouse (2000)",
             r"Autor, \ Levy and Murnane (2003); \ Bertrand and Mullainathan (2004); \ Acemoglu and Autor (2011)",
             r"Autor and Dorn (2013); \ Card, \ Heining and Kline (2013); \ Goldin (2014); \ Mas and Pallais (2017)",
             r"Quillian et al.\ (2017); \ Kleven, \ Landais and S\o{}gaard (2019); \ Acemoglu and Restrepo (2020)",
             r"Autor et al.\ (2020); \ Cullen and Pakzad-Hurson (2023)"])
        with self.voiceover(
            "The reading: Goldin and Katz's The Race between Education and Technology; Becker's The Economics of "
            "Discrimination; Goldin's Career and Family; and David Card's lecture, Who Set Your Wage? Then the "
            "papers, from Rosen's hedonic prices to pay transparency."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(1971, r"Jan Pen", r"imagines everyone in the country marching past in an hour, \ each as "
                          r"tall as their income: \ for most of the hour, \ people who barely reach your waist; \ "
                          r"in the last minutes, \ giants", color=E.ACCENT, width=10.4, font_size=24)
        nxt = VGroup(label(r"Next: \ Part 40 \ $\cdot$ \ Act VIII, \ Work and the State", font_size=30, color=GREY_B),
                     label(r"Inequality and Mobility", font_size=46),
                     label(r"how unequal are incomes and wealth, \ and do children escape where they started?",
                           font_size=24, color=E.ACCENT)).arrange(DOWN, buff=0.22)
        head = label(r"from wages \ to incomes, \ wealth and generations", font_size=26, color=GREY_A).to_edge(
            UP, buff=0.5)
        VGroup(hc, nxt).arrange(DOWN, buff=0.6).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            "This part asked why wages differ. The next widens the lens to incomes, wealth and generations. "
            "<bookmark mark='a'/> In 1971 the Dutch economist Jan Pen asked his readers to imagine everyone in the "
            "country marching past in a single hour, each as tall as their income. For most of the hour you watch "
            "people who barely reach your waist; in the last minutes come giants. <bookmark mark='b'/> Part forty: "
            "inequality and mobility. How unequal are incomes and wealth, and do children escape where they started?"
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.2))
        self.wait(1.0)
        self.clear_scene()
