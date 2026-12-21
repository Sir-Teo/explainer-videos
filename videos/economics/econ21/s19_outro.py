from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ21.common import *  # noqa: F403

PROBLEMS = [
    r"Replication: \ with $Y = A K^{\alpha} L^{1-\alpha}$, \ show that doubling $K$ and $L$ doubles $Y$, \ that "
    r"doubling $A$ too quadruples it, \ and that paying $K$ and $L$ their marginal products uses up all of $Y$.",
    r"AK: \ with $Y = AK$ and $\dot K = sY - \delta K$, \ find the growth rate, \ and show that a permanent rise in "
    r"$s$ raises growth for ever.",
    r"Romer: \ derive $L_Y = r/(\alpha\delta)$ from the researcher's arbitrage, \ and the balanced growth rate "
    r"$g = (\alpha\delta L - \rho)/(\alpha + \theta)$.",
    r"The ladder: \ with research $n$, \ arrival rate $\lambda n$ and steps $\gamma$, \ show that expected log "
    r"productivity grows at $\lambda n \ln\gamma$, \ and solve for the market's $n$.",
    r"Semi-endogenous growth: \ with $\dot A = \theta S^{\lambda} A^{\phi}$ and $S$ growing at $n$, \ show that on a "
    r"balanced path $g_A = \lambda n / (1 - \phi)$.",
    r"Misallocation: \ with $\ln \text{TFPR}$ normal with variance $v$, \ independent of $\ln A$, \ show that "
    r"$\ln(Y_{\text{eff}}/Y) = \sigma v / 2$ in the one-factor model.",
    r"Settler mortality: \ with the first stage $-0.61$ and the reduced form $-0.57$, \ compute the 2SLS estimate, "
    r"\ and state the exclusion restriction it needs.",
    r"$\bigstar$ \ Directed technical change: \ with $N_H/N_L \propto (H/L)^{\sigma - 1}$, \ derive the long-run "
    r"response of the skill premium to $H/L$, \ and the condition for it to slope up.",
]


class Outro(VoiceoverScene):
    def construct(self):
        self.answer()
        self.recap()
        self.problems()
        self.references()
        self.next_part()

    def answer(self):
        q = wrapped_label(ASK, 12.0, 42, E.ACCENT).move_to(UP * 2.2)
        a = wrapped_label(r"From ideas, \ which unlike capital can be used by everyone at once, \ and so do not run "
                          r"into diminishing returns: \ the labour cost of light fell 45{,}000-fold in two centuries. \ "
                          r"Markets do too little research, \ ideas get harder to find, \ and they spread slowly. \ "
                          r"Across countries the residual is also how well ideas and resources are used, \ which "
                          r"institutions, \ shaped by history, \ geography and culture, \ largely decide.", 11.6, 27,
                          WHITE)
        a.next_to(q, DOWN, buff=0.55)
        l_ = load("light")
        mini = plane([1800, 1995], [np.log10(0.0001), np.log10(10)], x_length=4.2, y_length=1.4)
        logo = log_path(mini, l_["frontier_years"], l_["frontier"], LIGHT, width=4)
        VGroup(mini, logo).next_to(a, DOWN, buff=0.4)
        with self.voiceover(
            "So: where does the growth that capital cannot explain come from? <bookmark mark='a'/> From ideas, "
            "which unlike capital can be used by everyone at once, and so do not run into diminishing returns: the "
            "labour cost of light fell forty-five thousand times in two centuries. Markets do too little research, "
            "ideas get harder to find, and they spread slowly. And across countries, the residual is also how well "
            "ideas and resources are used, which institutions, shaped by history, geography and culture, largely "
            "decide."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(Create(logo), run_time=1.5)
        self.clear_scene()

    def recap(self):
        l_, r, b, p, j = (load(k) for k in ("light", "romer", "bloom", "plants", "ajr"))
        items = [
            (B.pic("light_bulb", 1.4), rf"{commas(round(l_['ratio_1800_1992'], -3))} times cheaper light", LIGHT),
            (D.book(1.4), r"ideas: use one, and it's still there", IDEA),
            (B.plot((lambda x: 0.1 + 0.8 * x * x, OUTPUT), w=2.2, h=1.4), r"growth without end, on a knife edge", OUTPUT),
            (B.say_(pc(r["g"], 0), RESEARCH, 76), r"a year, and too little research", RESEARCH),
            (B.crossed(D.factory(1.5)), r"the new destroys the old", WEDGE),
            (B.row(label(rf"$\times{b['effort_factor']}$", font_size=52, color=GREY_B), label(rf"$\div{b['productivity_factor']}$", font_size=58, color=HOLD), buff=0.3), r"more researchers, less from each", HOLD),
            (B.say_(r"45", OUTPUT, 84), r"years, from invention to adoption", OUTPUT),
            (B.say_(pc(p["economies"][p["hi"]]["gain"], 0), WEDGE, 76), r"more output, with the widest wedges gone", WEDGE),
            (B.row(label(f"{j['ols']:.2f}", font_size=48, color=GREY_B), B.arrow(0.6), label(f"{j['iv']:.2f}", font_size=54, color=INST), buff=0.15), r"institutions: OLS, then 2SLS", INST),
            (B.row(D.house(1.2), DashedLine(UP * 0.7, DOWN * 0.7, color=INST, stroke_width=5), D.house(0.7), buff=0.25, edge=ORIGIN), r"borders tell the same story", INST),
            (B.pic("two_paths", 1.3), r"invention follows profit", SKILL),
            (D.certificate(1.8, title="PATENT"), r"patents: a dial. and an empty planet?", GREY_A),
        ]
        head = label(r"Part 21, \ in twelve pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part twenty-one in twelve lines. <bookmark mark='r1'/> The labour cost of light fell about forty-five "
            "thousand times between 1800 and 1992. <bookmark mark='r2'/> Ideas are non-rival, which brings increasing returns and needs "
            "monopoly or public money to pay for them. <bookmark mark='r3'/> AK models grow for ever, on a knife edge. <bookmark mark='r4'/> Romer's economy "
            "invents for profit and does too little of it. <bookmark mark='r5'/> Creative destruction can bring too much research or too "
            "little, depending on the size of the steps. <bookmark mark='r6'/> Researchers multiplied twenty-three times while research "
            "productivity fell forty-one times: ideas are getting harder to find. <bookmark mark='r7'/> Countries adopt technologies "
            "forty-five years after their invention, on average. <bookmark mark='r8'/> Misallocation can cost tens of percent of output. "
            "<bookmark mark='r9'/> Settler mortality, as an instrument, says institutions explain most income differences among former "
            "colonies, if it is valid. <bookmark mark='r10'/> Borders tell the same story. <bookmark mark='r11'/> The direction of invention responds to profit. "
            "<bookmark mark='r12'/> And patents, a dial on the return to research, and a planet that may empty."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=46.0, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=20, width=13.0)
        with self.voiceover(
            "The problems. Replication and Euler's theorem; the AK model; Romer's balanced path; the quality "
            "ladder; semi-endogenous growth; Hsieh and Klenow's formula; settler mortality as an instrument; and a "
            "starred problem on directed technical change. Full solutions are in the part's notes."
        ):
            self.play(FadeIn(ps.head), FadeIn(ps.rows[0], shift=UP * 0.1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r) for r in ps.rows[1:]], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"Charles I.\ Jones and Dietrich Vollrath, \emph{Introduction to Economic Growth} (3rd ed., 2013), \ chs.\ 4--6",
             r"Daron Acemoglu, \emph{Introduction to Modern Economic Growth} (2009), \ chs.\ 13--15",
             r"Philippe Aghion and Peter Howitt, \emph{The Economics of Growth} (2009)",
             r"David Warsh, \emph{Knowledge and the Wealth of Nations} (2006); \ Acemoglu and Robinson, \emph{Why "
             r"Nations Fail} (2012)"],
            [r"Nordhaus (1996); \ Arrow (1962); \ Romer (1986, 1990); \ Lucas (1988); \ Aghion and Howitt (1992)",
             r"Jones (1995, 2022); \ Bloom, Jones, Van Reenen and Webb (2020); \ Comin and Hobijn (2010); \ Basu and "
             r"Weil (1998)",
             r"Hsieh and Klenow (2009); \ Bils, Klenow and Ruane (2021)",
             r"Acemoglu, Johnson and Robinson (2001, 2002); \ Albouy (2012); \ Dell (2010); \ Rodrik et al.\ (2004)",
             r"Alsan (2015); \ Nunn and Wantchekon (2011); \ Acemoglu (2002); \ Katz and Murphy (1992)",
             r"Moser (2005); \ Williams (2013); \ Jones and Williams (1998); \ Bloom, Schankerman and Van Reenen (2013)",
             r"Dechezlepr\^etre et al.\ (2023); \ Bloom, Van Reenen and Williams (2019); \ Aghion, Jones and Jones (2019)"])
        with self.voiceover(
            "The reading: Jones and Vollrath for the first pass; Acemoglu's and Aghion and Howitt's books for the "
            "graduate one; and David Warsh's Knowledge and the Wealth of Nations for the story of how the theory was "
            "built. For institutions, Acemoglu and Robinson's Why Nations Fail. Then the papers, from Nordhaus's "
            "lamps to an empty planet."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(1957, r"Milton Friedman", r"people spend out of the income they expect, \ not the income "
                          r"they have this year", color=E.ACCENT, width=10.4, font_size=24)
        nxt = VGroup(label(r"Next: \ Part 22 \ $\cdot$ \ Act V, \ The Long Run", font_size=30, color=GREY_B),
                     label(r"Consumption and Saving", font_size=46),
                     label(r"how do households decide how much to spend today?", font_size=26,
                           color=E.ACCENT)).arrange(DOWN, buff=0.22)
        head = label(r"this part: \ where growth comes from; \ next: \ how households share it across their lives",
                     font_size=26, color=GREY_A).to_edge(UP, buff=0.5)
        hc.next_to(head, DOWN, buff=0.45)
        nxt.next_to(hc, DOWN, buff=0.5)
        with self.voiceover(
            "This part asked where growth comes from. The next asks how households spread what they earn across "
            "their lives. <bookmark mark='a'/> In 1957 Milton Friedman argued that people spend out of the income "
            "they expect, not the income they happen to have this year. <bookmark mark='b'/> Part twenty-two: "
            "consumption and saving."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.2))
        self.wait(9.5)          # the score's close plays here, after the last line, not under it
        self.clear_scene()
