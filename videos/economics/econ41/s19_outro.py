from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ41.common import *  # noqa: F403

PROBLEMS = [
    r"Laffer: \ revenue is $t(1 - t)^e$. \ Find the revenue-maximizing rate for $e$ = 0.5, \ and the revenue lost by "
    r"setting the rate 10 points above it.",
    r"Incidence: \ demand elasticity 0.5, \ supply elasticity 1. \ What share of a small tax do buyers bear? \ And if "
    r"supply were perfectly elastic?",
    r"The triangle: \ with the same elasticities, \ use Harberger's formula for the deadweight loss of a 10\% and a "
    r"30\% tax, \ per unit of spending.",
    r"Ramsey: \ two independent goods with elasticities 0.5 and 2. \ If the first is taxed at 20\%, \ what does "
    r"Ramsey's rule set for the second?",
    r"The top rate: \ $a$ = 1.5. \ Find the top rate for $e$ = 0.2 and 0.5, \ with $g$ = 0 and with $g$ = 0.3.",
    r"Bunching: \ a kink at 50 where the rate rises from 20\% to 40\%; \ the excess mass is 3.5 (thousand). \ What "
    r"elasticity does Saez's formula give?",
    r"Evasion: \ in Allingham and Sandmo's model with risk neutrality, \ when is it optimal to declare everything? "
    r"\ (audit probability $p$, \ fine $\theta$)",
    r"$\bigstar$ \ Derive the top rate: \ show that a small increase $d\tau$ yields $(1 - g)(z_m - \bar z)d\tau - "
    r"\tau e z_m d\tau/(1-\tau)$ per top earner, \ and solve for $\tau^{*}$.",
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
        a = wrapped_label(r"Whoever cannot escape it: \ workers bear much of a tax on mobile capital, \ and buyers "
                          r"bear taxes they do not see. \ The top rate that raises the most is $1/(1 + ae)$: \ about "
                          r"seventy percent if top incomes respond weakly, \ forty if they respond strongly, \ and how "
                          r"strongly depends partly on the tax law itself.", 11.6, 25, WHITE)
        a.next_to(q, DOWN, buff=0.5)
        F = load("film")
        mini = plane([1913, 2025], [0, 100], x_length=4.2, y_length=1.3)
        logo = path(mini, F["t"], F["v"], RATE, 2.4, smooth=False).next_to(a, DOWN, buff=0.35)
        with self.voiceover(
            "So: who really pays a tax, and how high should the top rate be? <bookmark mark='a'/> Whoever cannot "
            "escape it: workers bear much of a tax on mobile capital, and buyers bear the taxes they do not see. The "
            "top rate that raises the most is one over one plus a times e: about seventy percent if top incomes "
            "respond weakly, forty if they respond strongly; and how strongly they respond depends partly on the tax "
            "law itself."
        ) as vo:
            self.play(FadeIn(q, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=2)
            self.play(Create(logo), run_time=1.5)
        self.clear_scene()

    def recap(self):
        N, H, Tr, P, R, M, E_ = (load(x) for x in ("napkin", "harberger", "triangle", "top", "ramsey", "mirrlees", "eti"))
        O = H["open"]
        items = [
            (B.plot((lambda x: 0.1 + 3.2 * x * (1 - x), REVENUE), w=2.4, h=1.4), r"Laffer's curve is right; its top moves", REVENUE),
            (D.person(1.5, color=WORKER), r"it lands on who can't escape", WORKER),
            (B.plot((lambda x: 0.95 * x * x, LOSS), w=2.4, h=1.4), r"the cost grows with the square", LOSS),
            (B.say_(rf"{100 * P['rates']['0.25']:.0f}\%", TOP, 80), r"the top rate, from three numbers", TOP),
            (D.bottle(1.4), r"Ramsey: tax what you can't skip", GOODS[0]),
            (B.pic("eye_crossed", 1.3), r"it sees income, not ability", WORKER),
            (B.row(B.arrow(0.9), D.coin(0.35), buff=0.2), r"one small reform finds it", TOP),
            (B.plot((lambda x: 0.25 + 2.4 * (x - 0.5) ** 2, RATE), w=2.4, h=1.4), r"the schedule is a U", RATE),
            (D.magnifier(0.65), r"read from reforms, and bunching", RATE),
            (D.price_tag("wage?", 1.7), r"much of it is relabelling", WORKER),
            (B.row(B.pic("eye_crossed", 0.9), D.plane(1.2), buff=0.2), r"unseen taxes, travelling profits", CAPITAL),
            (D.folder(1.4), r"we pay because someone reports", GAIN),
        ]
        head = label(r"Part 41, \ in twelve pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part forty-one in twelve lines. <bookmark mark='r1'/> The Laffer curve is right, and where its top lies "
            "depends on the elasticity. <bookmark mark='r2'/> A tax falls on whoever cannot escape it, so workers bear much of a tax on "
            "mobile capital. <bookmark mark='r3'/> A tax's cost grows with the square of its rate. <bookmark mark='r4'/> Three numbers set the top rate. "
            "<bookmark mark='r5'/> Ramsey's rule taxes what people cannot avoid buying, though fairness and production efficiency qualify "
            "it. <bookmark mark='r6'/> Mirrlees showed that the income tax is limited by what the government can see. <bookmark mark='r7'/> One small reform "
            "derives the top rate, <bookmark mark='r8'/> and the whole schedule is shaped like a U, with work subsidies at the bottom. "
            "<bookmark mark='r9'/> The elasticity is measured from reforms and bunching, <bookmark mark='r10'/> and much of it is relabelling that tax design can "
            "shut down. <bookmark mark='r11'/> People ignore taxes they do not see; profits move to havens; the case against taxing capital "
            "has weakened. <bookmark mark='r12'/> And third-party reporting, not fear of audits, is why most people pay."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, run_time=44.0, vo=vo, marks=["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12"])
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=19, width=13.0)
        with self.voiceover(
            "The problems. A Laffer curve; incidence; the triangle; Ramsey's rule; the top rate; bunching; evasion; "
            "and a starred derivation of the top rate. Full solutions are in the part's notes."
        ):
            self.play(FadeIn(ps.head), FadeIn(ps.rows[0], shift=UP * 0.1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r) for r in ps.rows[1:]], lag_ratio=0.4), run_time=6)
        self.wait(4)
        self.clear_scene()

    def references(self):
        rc = reference_card(
            [r"Bernard Salani\'e, \emph{The Economics of Taxation} (2nd edition, 2011)",
             r"Joel Slemrod and Jon Bakija, \emph{Taxing Ourselves} (5th edition, 2017)",
             r"Peter Diamond and Emmanuel Saez, \ `The Case for a Progressive Tax', \ \emph{JEP} (2011)",
             r"Jonathan Gruber, \emph{Public Finance and Public Policy}, \ chapters 18--25"],
            [r"Ramsey (1927); \ Harberger (1962); \ Mirrlees (1971); \ Diamond and Mirrlees (1971)",
             r"Allingham and Sandmo (1972); \ Atkinson and Stiglitz (1976); \ Judd (1985); \ Chamley (1986)",
             r"Feldstein (1995); \ Diamond (1998); \ Saez (2001, \ 2002, \ 2010); \ Gruber and Saez (2002)",
             r"Chetty, \ Looney and Kroft (2009); \ Kleven et al.\ (2011); \ Saez, \ Slemrod and Giertz (2012)",
             r"Kleven and Waseem (2013); \ Kleven, \ Landais and Saez (2013); \ Zucman (2013)",
             r"Piketty, \ Saez and Stantcheva (2014); \ Fuest, \ Peichl and Siegloch (2018); \ Straub and Werning "
             r"(2020)"])
        with self.voiceover(
            "The reading: Bernard Salanie's The Economics of Taxation for the theory; Slemrod and Bakija's Taxing "
            "Ourselves for the practice; Diamond and Saez's case for a progressive tax; and Gruber's textbook "
            "chapters. Then the papers, from Ramsey to the global minimum tax."
        ):
            self.play(FadeIn(rc))
        self.wait(1.5)
        self.clear_scene()

    def next_part(self):
        hc = history_card(2008, r"Oregon", r"has money to add about 10,000 adults to Medicaid, \ and 90,000 people who "
                          r"want in: \ it holds a lottery", color=E.ACCENT, width=10.4, font_size=24)
        nxt = VGroup(label(r"Next: \ Part 42 \ $\cdot$ \ Act VIII, \ Work and the State", font_size=30, color=GREY_B),
                     label(r"Social Insurance", font_size=46),
                     label(r"what should the state insure, \ and how generously?", font_size=24,
                           color=E.ACCENT)).arrange(DOWN, buff=0.22)
        head = label(r"from what taxes take \ to what the state gives back", font_size=26, color=GREY_A).to_edge(
            UP, buff=0.5)
        VGroup(hc, nxt).arrange(DOWN, buff=0.6).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            "This part asked what taxes take, and from whom. The next asks what the state gives back. "
            "<bookmark mark='a'/> In 2008 the state of Oregon had money to add about ten thousand adults to Medicaid, "
            "and ninety thousand people who wanted in. It held a lottery, and for the first time in decades there was "
            "a randomized experiment on what health insurance does. <bookmark mark='b'/> Part forty-two: social "
            "insurance. What should the state insure, and how generously?"
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.2))
        self.wait(1.0)
        self.clear_scene()
