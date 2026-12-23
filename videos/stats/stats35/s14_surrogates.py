from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from explainer.stats import museum
from videos.stats.stats35.common import *  # noqa: F403


class Surrogates(StatsScene):
    def construct(self):
        self.card()
        self.ask("CAST: two drugs suppressed post-infarction arrhythmias. Mortality...",
                 ["fell", "rose"], 1,
                 say="The Cardiac Arrhythmia Suppression Trial: encainide and flecainide suppressed the irregular "
                     "heartbeats that predict death after a heart attack. What happened to mortality?",
                 reveal="It rose: more than twice as many deaths on the drugs as on placebo. Fixing a surrogate "
                        "isn't the same as helping the patient.")
        self.why_()
        self.cast()
        self.prentice_()
        self.world()
        self.table()
        self.lessons()
        self.answer()

    def card(self):
        self.chapter(13, r"Surrogates", r"When the endpoint you measure is not the one you care about", lit=(1989,), part=PART, said="Chapter thirteen. Surrogate endpoints.")

    def why_(self):
        with self.voiceover(
            "<bookmark mark='a'/> The outcomes that matter, strokes, heart attacks, deaths, take years and thousands of "
            "patients to count. <bookmark mark='b'/> Blood pressure, cholesterol, tumour size and viral load change within "
            "weeks. <bookmark mark='c'/> A surrogate endpoint is such an early measurement, standing in for the outcome that "
            "matters, so that trials can be smaller and faster. <bookmark mark='d'/> The hope is that a drug that improves "
            "the surrogate improves the outcome."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("heart"), B.pic("hourglass"), B.say_(r"1000s", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"deaths take years to count"),
                B.Panel(B.pair(D.stethoscope(2.0), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"blood pressure moves in weeks"),
                B.Panel(B.then(B.pair(D.stethoscope(2.0)), B.pair(B.pic("heart"), B.say_("?", "#4CD98A"))), r"a stand-in for what matters"),
                B.Panel(B.pair(B.pic("crystal"), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"the hope: fix one, fix the other"),
            ])
        self.clear_scene()

    def cast(self):
        c = museum.CAST
        tl = timeline(lit=(1989,)).to_edge(UP, buff=0.35)
        hc = history_card(1989, r"The Cardiac Arrhythmia Suppression Trial (CAST)",
                          r"After a heart attack, \ irregular heartbeats predict sudden death. \ Encainide and flecainide "
                          r"suppress the irregular beats, \ the surrogate, \ superbly, \ and were widely prescribed. \ CAST "
                          r"randomized patients whose arrhythmias the drugs had suppressed to drug or placebo",
                          color=MISSC, width=11.0, font_size=22, pic="heart").move_to([0, 0.8, 0])
        rows = fit_rows(VGroup(
            label(rf"deaths: \ {c['deaths_drug']} on the drugs \ vs \ {c['deaths_placebo']} on placebo \ ({c['n']:,} patients, \ 10 months)", font_size=24, color=MISSC),
            label(r"the surrogate improved; \ the patients died", font_size=24, color=TAUC),
        ), 12.0, 0.35, [0, -1.8, 0])
        with self.voiceover(
            "<bookmark mark='a'/> The cautionary tale is the Cardiac Arrhythmia Suppression Trial. After a heart attack, "
            "patients with frequent irregular heartbeats are more likely to die suddenly. The drugs encainide and flecainide "
            "suppressed those irregular beats superbly, and were widely prescribed on that basis. CAST randomized patients "
            "whose arrhythmias the drugs had suppressed to continue them or to switch to placebo. <bookmark mark='b'/> The "
            "trial was stopped early: after an average of ten months, sixty-three of the patients on the drugs had died, "
            "against twenty-six on placebo. <bookmark mark='c'/> The surrogate improved, and the patients died."
        ) as vo:
            self.play(FadeIn(tl))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(rows[0]))
            vo.wait_until("c")
            self.play(FadeIn(rows[1]))
        self.clear_scene()

    def prentice_(self):
        rows = [
            cmath(r"\text{first}", r":", r"\text{the treatment changes the surrogate } S", font_size=30),
            cmath(r"\text{second}", r":", r"S \text{ predicts the outcome } Y", font_size=30),
            cmath(r"\text{third}", r":", r"\text{given } S, \text{ the treatment tells us nothing more about } Y", font_size=30),
            cmath(r"\text{a regression residual association}", r"\Rightarrow", r"\text{does not alone identify the causal mechanism}", font_size=30),
        ]
        rows[2][-1].set_color(TAUC)
        whys = [why(r"Prentice (1989)"), why(r"the reason it was chosen"), why(r"statistical condition, \ not a mediation proof"),
                why(r"CAST's drugs: \ pro-arrhythmic")]
        with self.voiceover(
            "<bookmark mark='a'/> Ross Prentice set out criteria in 1989, the year CAST's first results appeared. "
            "First, the treatment must change the surrogate. <bookmark mark='b'/> Second, the surrogate must predict "
            "the outcome. <bookmark mark='c'/> Third, and crucially, once the surrogate is known, the treatment must "
            "tell us nothing more about the outcome: this is a statistical conditional-independence requirement. It "
            "is not by itself an identified causal mediation statement. <bookmark mark='d'/> Failure can reflect "
            "another pathway, confounding after conditioning on the surrogate, or model misspecification. Encainide "
            "and flecainide, it turned out, could themselves provoke fatal arrhythmias."
        ) as vo:
            intro=label('Statistical surrogacy conditions do not identify mediation',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def world(self):
        tag = trial_tag()
        with self.voiceover(
            "<bookmark mark='a'/> Two invented drugs for the World's patients, each lowering twelve-week pressure by about "
            "eight points. <bookmark mark='b'/> A patient's five-year risk of stroke rises with their twelve-week pressure. "
            "<bookmark mark='c'/> Drug A acts only through pressure. <bookmark mark='d'/> Drug B has, in addition, an "
            "off-target harm, as CAST's drugs did."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.named(B.pair(D.pill_bottle(2.2)), r"A", size=40), B.named(B.pair(D.pill_bottle(2.2)), r"B", size=40), B.named(B.pair(B.say_(r"-8", "#5AC8FA")), r"points each", size=40), buff=0.9), r"two invented drugs"),
                B.Panel(B.then(B.pair(D.stethoscope(2.0)), B.pair(B.pic("brain"))), r"higher pressure, more strokes"),
                B.Panel(B.then(B.named(B.pair(D.pill_bottle(2.2)), r"A", size=40), B.pair(D.stethoscope(2.0)), B.pair(B.pic("brain"))), r"A works through pressure alone"),
                B.Panel(B.then(B.named(B.pair(D.pill_bottle(2.2)), r"B", size=40), B.pair(B.pic("explosion")), B.pair(B.pic("brain"))), r"B does harm by another road"),
            ], tag=tag)
        self.clear_scene()

    def table(self):
        d = load("surrogate")
        A, B = d["A"], d["B"]
        rows = [[r"", r"drug A", r"drug B"],
                [r"pressure change (surrogate)", rf"{A['s_diff']:.1f}", rf"{B['s_diff']:.1f}"],
                [r"stroke: \ drug vs control", rf"{100 * A['risk_t']:.1f}\% \ vs \ {100 * A['risk_c']:.1f}\%", rf"{100 * B['risk_t']:.1f}\% \ vs \ {100 * B['risk_c']:.1f}\%"],
                [r"linear diagnostic 1: \ $t$ for drug on $S$", rf"{A['prentice']['z_on_s'][1]:.1f}", rf"{B['prentice']['z_on_s'][1]:.1f}"],
                [r"linear diagnostic 2: \ $t$ for $S$ on $Y$", rf"{A['prentice']['s_on_y'][1]:.1f}", rf"{B['prentice']['s_on_y'][1]:.1f}"],
                [r"linear diagnostic 3: \ $t$ for drug, \ given $S$", rf"{A['prentice']['z_given_s'][1]:.2f}", rf"{B['prentice']['z_given_s'][1]:.1f}"]]
        tab = table_rows(rows, font_size=26, col_buff=0.8, row_buff=0.28, colors=[GREY_A, Y0C, TAUC, None, None, MISSC]).move_to([0, 0.6, 0])
        with self.voiceover(
            "<bookmark mark='a'/> A trial of each, with stroke counted. <bookmark mark='b'/> The surrogate cannot tell them "
            "apart: both lower pressure by about eight points. <bookmark mark='c'/> The outcome can: drug A cuts strokes from "
            + say(100 * A["risk_c"], 1) + " to " + say(100 * A["risk_t"], 1) + " percent; drug B raises them, from "
            + say(100 * B["risk_c"], 1) + " to " + say(100 * B["risk_t"], 1) + ". <bookmark mark='d'/> These linear-regression diagnostics are inspired by Prentice's conditions, rather"
            " than complete tests of them. Drug B retains a strong treatment coefficient after pressure adjustment. "
            "Drug A's small coefficient does not prove conditional independence. We know their mechanisms because we "
            "specified this toy model."
        ) as vo:
            self.add(trial_tag())
            self.play(FadeIn(tab[0]))
            vo.wait_until("b")
            self.play(FadeIn(tab[1]))
            vo.wait_until("c")
            self.play(FadeIn(tab[2]))
            vo.wait_until("d")
            self.play(FadeIn(tab[3]), FadeIn(tab[4]), FadeIn(tab[5]))
        self.clear_scene()

    def lessons(self):
        with self.voiceover(
            "<bookmark mark='a'/> The lesson is that a surrogate is valid for a mechanism, not for every drug that "
            "moves it. <bookmark mark='b'/> Thomas Fleming and David DeMets, in a 1996 paper titled Surrogate end "
            "points in clinical trials: are we being misled?, collected the failures. <bookmark mark='c'/> Modern "
            "validation uses meta-analyses of many trials, asking whether the effects on the surrogate predict the "
            "effects on the outcome across drugs, as in Marc Buyse and colleagues' work of 2000. <bookmark mark='d'/>"
            " Prentice's conditional-independence criterion and causal mediation are distinct. A causal "
            "interpretation needs additional assumptions, because the surrogate itself is not randomized; Part 36 "
            "develops that point."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.gear(), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"valid for a mechanism, not every drug"),
                B.Panel(B.pair(D.book(1.8), B.pic("outage"), h=2.6, w=3.6, buff=0.7), r"1996: a collection of failures"),
                B.Panel(B.pair(B.pic("forest"), B.pic("links"), h=2.6, w=3.6, buff=0.7), r"check it across many trials"),
                B.Panel(B.pair(B.pic("causal_graph"), B.say_("?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"the surrogate itself wasn't randomized"),
            ])
        self.clear_scene()
