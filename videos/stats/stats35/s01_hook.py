from __future__ import annotations

from explainer import storyboard as B
from explainer.industry import draw as D

from explainer.stats import museum
from videos.stats.stats35.common import *  # noqa: F403


class Hook(StatsScene):
    def construct(self):
        self.story()
        self.designs()
        self.table()
        self.why()
        self.blind()
        self.question()
        self.title(PART)

    def story(self):
        tl = timeline(lit=(1954,)).to_edge(UP, buff=0.35)
        hc = history_card(1954, r"Thomas Francis Jr. \ and the Poliomyelitis Vaccine Evaluation Center",
                          r"Jonas Salk's killed-virus vaccine is tested on nearly two million American schoolchildren, "
                          r"the `polio pioneers': \ the largest public-health experiment ever run. \ Two designs are used "
                          r"side by side, \ in different parts of the country", color=Y1C, width=11.0,
                          font_size=23, pic="syringe").move_to([0, 0.9, 0])
        rows = fit_rows(VGroup(
            label(r"polio struck tens of thousands of children a year; \ 1952: \ over 57,000 cases in the US", font_size=24),
            label(r"a rare disease with huge swings from year to year: \ a before-and-after comparison would be confounded by calendar time", font_size=24, color=MISSC),
        ), 12.0, 0.35, [0, -1.7, 0])
        with self.voiceover(
            "<bookmark mark='a'/> In the spring of 1954, the United States ran the largest public-health experiment "
            "in its history. Jonas Salk had made a killed-virus polio vaccine, and nearly two million schoolchildren,"
            " the polio pioneers, took part in testing it, under the direction of Thomas Francis at the University of"
            " Michigan. <bookmark mark='b'/> Polio was terrifying: in 1952 the country had over fifty-seven thousand "
            "cases, many of them children left paralysed. <bookmark mark='c'/> But it was also rare and erratic, with"
            " epidemics that came and went from year to year, so a drop in cases after vaccination would not by "
            "itself identify a vaccine effect. The vaccine had to be tested against a control group in the same year."
            " The question was how to choose the controls."
        ) as vo:
            self.play(FadeIn(tl))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(rows[0]))
            vo.wait_until("c")
            self.play(FadeIn(rows[1]))
        self.clear_scene()

    def designs(self):
        with self.voiceover(
            "<bookmark mark='a'/> The National Foundation for Infantile Paralysis, which had funded the vaccine, proposed "
            "an observed-control design: vaccinate the second-graders whose parents consented, and compare them with the "
            "first- and third-graders, who were not offered the vaccine. No placebo, and the doctors diagnosing polio would "
            "know who had been vaccinated. <bookmark mark='b'/> Francis, and many state health officers, insisted on a "
            "randomized design instead. Among children whose parents consented, a random draw decided who got the vaccine "
            "and who got an injection of salt water that looked identical, and neither the families nor the diagnosing "
            "doctors knew which was which. The compromise was to run both: the observed-control design in some states, "
            "the randomized one in others."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.pair(D.schoolhouse(), B.people(8, h=1.0, cols=4)), r"offer it to one class, compare the next: no placebo"),
                B.Panel(B.pair(B.pic("shuffle"), B.pic("shield_check")), r"draw lots: vaccine or salt water, and nobody knows"),
            ])
        self.clear_scene()

    def table(self):
        rows = [[r"design", r"group", r"children", r"paralytic polio per 100,000"]]
        cols = [GREY_A]
        for name, key, c in ((r"randomized", "randomized", BANDC), (r"observed control", "nfip", MISSC)):
            for k, (g, n, r) in enumerate(museum.SALK[key]):
                rows.append([name if k == 0 else "", g, rf"$\approx$ {n:,}", rf"{r}"])
                cols.append(c if k < 2 else GREY_B)
        tab = table_rows(rows, font_size=24, col_buff=0.6, row_buff=0.25, colors=cols).move_to([0, 0.7, 0])
        foot = fit_rows(VGroup(
            label(r"randomized: \ $71 - 28 = 43$ per 100,000", font_size=24, color=BANDC),
            label(r"observed control: \ $54 - 25 = 29$ per 100,000: \ a third smaller", font_size=24, color=MISSC),
        ), 12.4, 0.3, [0, -2.2, 0])
        with self.voiceover(
            "<bookmark mark='a'/> The results, as Paul Meier summarized them in 1972, in cases of paralytic polio per"
            " hundred thousand children. <bookmark mark='b'/> In the randomized areas: twenty-eight among the "
            "vaccinated, seventy-one among the placebo group, and forty-six among the children whose parents refused."
            " In the observed-control areas: twenty-five among vaccinated second-graders, fifty-four among the first-"
            " and third-grade controls, and forty-four among second-graders who did not consent. <bookmark mark='c'/>"
            " The randomized comparison estimates forty-three paralytic cases prevented per hundred thousand. The "
            "textbook sample sizes shown here are rounded. <bookmark mark='d'/> The observed-control comparison shows"
            " only twenty-nine. The observed-control risk difference is about a third smaller. These were different "
            "areas, so that gap alone does not identify the exact selection bias."
        ) as vo:
            self.add(historical_tag(r"Francis (1955); \ Meier (1972)"))
            vo.wait_until("a")
            self.play(FadeIn(tab[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r) for r in tab[1:]], lag_ratio=0.3), run_time=3.0)
            vo.wait_until("c")
            self.play(FadeIn(foot[0]))
            vo.wait_until("d")
            self.play(FadeIn(foot[1]))
        self.clear_scene()

    def why(self):
        with self.voiceover(
            "<bookmark mark='a'/> Why the difference? Consent was not random. The families who volunteered their "
            "children were, on average, wealthier and better educated. <bookmark mark='b'/> And polio was, "
            "paradoxically, a disease of hygiene: children from cleaner homes met the virus later in childhood, "
            "without their mothers' antibodies, and suffered worse infections. <bookmark mark='c'/> So the vaccinated"
            " second-graders were drawn from the families most at risk, while their controls included everyone. The "
            "comparison mixed the vaccine's effect with the difference between the kinds of family. <bookmark "
            "mark='d'/> The randomized areas illustrate the selection problem: children whose parents refused had "
            "forty-six cases per hundred thousand, far fewer than the seventy-one among the consenting children who "
            "got placebo."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.house(1.6), D.coin_stack(5, 0.5), B.pic("quill"), h=2.2, w=3.0, buff=0.6), r"who says yes? wealthier families"),
                B.Panel(B.pair(D.soap(1.8), B.pic("cradle"), B.pic("cell_virus"), h=2.2, w=3.0, buff=0.6), r"clean homes met polio later, and worse"),
                B.Panel(B.row(B.named(B.pair(D.house(1.4)), r"at most risk", size=40), B.say_(r"$\neq$", "#4CD98A"), B.named(B.pair(B.people(5, "#4CD98A")), r"everyone", size=40), buff=0.9), r"two different kinds of family"),
                B.Panel(B.bars([(46, r"46", r"refused", "#B79CFF"), (71, r"71", r"said yes: placebo", "#FF9F43")], width=1.5, buff=1.6, size=48), r"cases per 100,000, and neither had the vaccine"),
            ])
        self.clear_scene()

    def blind(self):
        with self.voiceover(
            "<bookmark mark='a'/> There was a second problem. Many cases of polio were mild, and the diagnosis was a "
            "judgement. <bookmark mark='b'/> A doctor who knew that a child had been vaccinated might be readier to call "
            "the same symptoms something else. <bookmark mark='c'/> The placebo, and the blinding of families and doctors, "
            "closed that path as well. <bookmark mark='d'/> On the twelfth of April 1955, Francis announced the result: the "
            "vaccine was safe, effective and potent. The randomized half of the trial is the part that statisticians still "
            "cite."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.stethoscope(2.2), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"mild polio was a judgement call"),
                B.Panel(B.then(B.pair(D.vial(2.0)), B.pair(D.stethoscope(2.0), B.pic("mask"))), r"knowing who had the vaccine bends it"),
                B.Panel(B.pair(B.pic("eye_crossed"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"so nobody was told"),
                B.Panel(B.pair(B.say_(r"1955", "#B79CFF"), D.newspaper(2.4), h=2.6, w=3.6, buff=0.7), r"safe, effective, and potent"),
            ])
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "<bookmark mark='a'/> But what does it mean to say the vaccine prevented forty-three cases per hundred "
            "thousand? <bookmark mark='b'/> It means: compared with what would have happened to the same children without "
            "it. <bookmark mark='c'/> That comparison can never be observed; each child was either vaccinated or not. "
            "<bookmark mark='d'/> Randomization lets us estimate it anyway. This part makes that precise, with the language "
            "of potential outcomes, and then follows experiments into the places where they become difficult."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("shield_check"), B.say_(r"43", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"prevented 43: compared with what?"),
                B.Panel(B.pair(B.pic("two_paths"), B.pic("cradle"), h=2.6, w=3.6, buff=0.7), r"with the same children, without it"),
                B.Panel(B.pair(B.pic("cradle"), B.crossed(B.pic("two_paths")), h=2.6, w=3.6, buff=0.7), r"but each child lives only one of them"),
                B.Panel(B.pair(B.pic("dice"), D.scales(), h=2.6, w=3.6, buff=0.7), r"a coin lets us estimate it anyway"),
            ])
        self.clear_scene()
