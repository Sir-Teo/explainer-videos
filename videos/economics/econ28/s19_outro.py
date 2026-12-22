from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ28.common import *  # noqa: F403

PROBLEMS = [
    r"Phillips: \ from $\dot w + 0.900 = 9.638\,u^{-1.394}$, \ find the unemployment rate at which wages are "
    r"stable, \ and the slope there.",
    r"Acceleration: \ with $\pi_t = \pi_{t-1} - \beta(u_t - u^*)$, \ show that holding $u$ one point below $u^*$ "
    r"raises inflation by $\beta$ every year.",
    r"Adaptive expectations: \ show that $\pi^e_{t+1} = \lambda \sum_k (1-\lambda)^k \pi_{t-k}$; \ what is the mean "
    r"lag?",
    r"Lucas's islands: \ with $p_i = m + z_i$, \ derive $\mathbb{E}[z_i \mid p_i] = \theta p_i$ with $\theta = "
    r"\sigma_z^2/(\sigma_z^2 + \sigma_m^2)$.",
    r"The critique: \ fit $y = a + c\pi$ under a 2\% rule; \ why does it fail at 6\%? \ What \emph{is} stable?",
    r"Barro--Gordon: \ derive discretionary inflation $\lambda b k$, \ and show society's loss is higher than "
    r"under the rule $\pi = 0$.",
    r"Sacrifice: \ output is 2\%, 4\%, 3\%, 1\% below potential over four years while inflation falls from 9\% to "
    r"4\%; \ find the ratio.",
    r"$\bigstar$ \ Rogoff: \ with supply shocks of variance $\sigma^2$, \ find the banker's weight $w$ that minimizes "
    r"society's loss, \ and show $0 < w < \lambda$.",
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
        q = wrapped_label(ASK, 12.0, 42, E.ACCENT).move_to(UP * 2.2)
        a = wrapped_label(r"Only for a while, \ and only by surprise. \ Unemployment falls below its natural rate "
                          r"only while inflation runs ahead of what people expect, \ and expectations catch up, \ so "
                          r"a permanent gain would take ever faster inflation. \ Bringing inflation down costs output "
                          r"unless the central bank is believed, \ which is why central banks are now independent, "
                          r"\ with targets, \ and judged by whether expectations stay anchored.", 11.6, 26, WHITE)
        a.next_to(q, DOWN, buff=0.55)
        u = load("us")
        ys = np.array(u["years"])
        k = (ys >= 1960) & (ys <= 1983)
        mini = plane([2, 11], [0, 15], x_length=4.2, y_length=1.4)
        logo = VMobject(stroke_color=INFL, stroke_width=3).set_points_as_corners(
            [mini.ax.c2p(x, y) for x, y in zip(np.array(u["unemployment"])[k], np.array(u["inflation"])[k])])
        logo.next_to(a, DOWN, buff=0.4)
        with self.voiceover(
            "So: can a country buy lower unemployment with higher inflation? <bookmark mark='a'/> Only for a while, "
            "and only by surprise. Unemployment falls below its natural rate only while inflation runs ahead of "
            "what people expect, and expectations catch up, so a lasting gain would take ever faster inflation. "
            "Bringing inflation down costs output, unless the central bank is believed. That is why central banks "
            "are now independent, with targets, and judged above all by whether expectations stay anchored."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(Create(logo), run_time=1.5)
        self.clear_scene()

    def recap(self):
        u, A, I, C, B_, V, F = (load(x) for x in ("us", "accelerate", "islands", "critique", "bg", "volcker", "flat"))
        items = [
            (B.row(B.say_(rf"{u['u1975']:.1f}\%", UNEMP, 60), B.say_(rf"{u['pi1975']:.0f}\%", INFL, 60), buff=0.3), r"unemployment and inflation, 1975", INFL),
            (B.plot((lambda x: 0.1 + 0.8 * (1 - x) ** 2.2, WAGE), w=3.0, h=1.5), r"the menu", WAGE),
            (B.bars([(6, r"6\%", r"1973", EXPECT), (11, r"11\%", r"1974", EXPECT)], height=1.4, buff=0.7), r"outran everyone", EXPECT),
            (B.say_(rf"$+{A['fast']['step']}$ a year", OUTPUT, 62), r"held below the natural rate", OUTPUT),
            (B.pic("repeat", 1.7), r"loops that start higher", INFL),
            (B.bars([(v, "", "", EXPECT) for v in (1, 1.6, 1.3, 2)], height=1.4, width=0.4, buff=0.15), r"looking back: wrong one way", EXPECT),
            (B.pic("dice", 1.6), r"rational: no pattern in the errors", SURPRISE),
            (B.bars([(I["calm"]["slope"], f"{I['calm']['slope']:.2f}", r"calm", WAGE), (I["wild"]["slope"], f"{I['wild']['slope']:.2f}", r"wild", GREY_B)], height=1.3, buff=0.7), r"output's response to money", WAGE),
            (B.say_(rf"{B_['game']['pi_discretion']:.0f}\%", CB, 84), r"inflation, and nothing for it", CB),
            (B.say_(rf"{V['sac_ratio']:.1f}", CB, 84), r"Volcker: point-years of output per point", CB),
            (B.plot((lambda x: 0.15 + 0.7 * max(0, 0.35 - x) / 0.35, INFL), w=3.0, h=1.5), r"flat, then bent in 2021", INFL),
            (B.pic("gauge_face", 1.6), r"two dials, two forecasts scored", OUTPUT),
        ]
        head = label(r"Part 28, \ in twelve pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part twenty-eight in twelve lines. <bookmark mark='a'/> Friedman said the trade-off would vanish, and "
            "within a decade it had. Phillips's curve became Samuelson and Solow's menu. You forecast 1973, and the "
            "1970s outran everyone looking back. Holding unemployment below its natural rate makes inflation "
            "accelerate. The Great Inflation moved in loops that started higher each time. Adaptive forecasts made "
            "errors that ran one way for years; rational expectations rule that out. On Lucas's islands, output "
            "responds less when money is wild, and an estimated trade-off vanishes when policy changes. A central "
            "bank that cannot commit ends up with inflation and nothing for it. Volcker's cure cost about two "
            "point-years of output per point, and conservative bankers, independence and targets were built to "
            "make the cure unnecessary. The curve flattened, then bent in 2021. And two dials, persistence, two "
            "forecasts scored, and what surveys show."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            B.mosaic(self, items, run_time=46.0)
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=20, width=13.0)
        with self.voiceover(
            "The problems. Phillips's curve; acceleration; adaptive expectations as a weighted average of the past; "
            "Lucas's signal extraction; the critique; Barro and Gordon's inflation bias; a sacrifice ratio; and a "
            "starred problem on Rogoff's conservative banker. Full solutions are in the part's notes."
        ):
            self.play(FadeIn(ps.head), FadeIn(ps.rows[0], shift=UP * 0.1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r) for r in ps.rows[1:]], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"David Romer, \emph{Advanced Macroeconomics} (5th ed., 2019), \ chs.\ 6 and 12",
             r"Thomas Sargent, \emph{The Conquest of American Inflation} (1999)",
             r"Olivier Blanchard, \emph{Macroeconomics} (8th ed., 2021), \ chs.\ 8--9",
             r"Robert Lucas, \emph{Studies in Business-Cycle Theory} (1981)"],
            [r"Phillips (1958); \ Samuelson and Solow (1960); \ Phelps (1967); \ Friedman (1968); \ Muth (1961)",
             r"Lucas (1972, 1973, 1976); \ Sargent and Wallace (1975); \ Kydland and Prescott (1977)",
             r"Barro and Gordon (1983); \ Rogoff (1985); \ Alesina and Summers (1993); \ Ball (1994)",
             r"Hazell, \ Herre\~no, \ Nakamura and Steinsson (2022); \ Bernanke and Blanchard (2023)",
             r"Benigno and Eggertsson (2023); \ Coibion, \ Gorodnichenko and Kumar (2018); \ Weber et al.\ (2022)"])
        with self.voiceover(
            "The reading: David Romer's Advanced Macroeconomics, the graduate text this part follows; Thomas "
            "Sargent's Conquest of American Inflation, on how policymakers learned; Blanchard's chapters on the "
            "Phillips curve; and Lucas's collected papers. Then the papers, from Phillips to the surveys of today."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(1982, r"Kydland and Prescott", r"they take the growth model, \ add random shocks to "
                          r"technology, \ and claim that the result looks like the American business cycle",
                          color=E.ACCENT, width=10.4, font_size=24)
        nxt = VGroup(label(r"Next: \ Part 29 \ $\cdot$ \ Act VI, \ Money and the Cycle", font_size=30, color=GREY_B),
                     label(r"The Cycle as Equilibrium", font_size=46),
                     label(r"could booms and slumps be an economy's best response to shocks?", font_size=26,
                           color=E.ACCENT)).arrange(DOWN, buff=0.22)
        head = label(r"this part: \ expectations; \ next: \ a cycle built from them", font_size=26,
                     color=GREY_A).to_edge(UP, buff=0.5)
        VGroup(hc, nxt).arrange(DOWN, buff=0.6).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            "This part put expectations at the centre. The next builds a whole business cycle on them. "
            "<bookmark mark='a'/> In 1982, Finn Kydland and Edward Prescott took the growth model, added random "
            "shocks to technology, and claimed that the result looked like the American business cycle. If they "
            "were right, recessions were not failures at all. <bookmark mark='b'/> Part twenty-nine: the cycle as "
            "equilibrium. Could booms and slumps be an economy's best response to shocks it cannot avoid?"
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.2))
        self.wait(1.0)
        self.clear_scene()
