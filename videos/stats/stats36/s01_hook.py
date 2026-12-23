from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.stats.stats36.common import *  # noqa: F403


class Hook(StatsScene):
    def construct(self):
        self.story()
        self.experiment()
        self.swap()
        self.table()
        self.verdict()
        self.question()
        self.title(PART)

    def story(self):
        tl = timeline(lit=(1986,)).to_edge(UP, buff=0.35)
        hc = history_card(1986, r"Robert LaLonde, \ \emph{Evaluating the Econometric Evaluations of Training Programs}",
                          r"The National Supported Work Demonstration had randomized disadvantaged workers into a job-training "
                          r"programme. \ LaLonde threw away the experiment's control group, \ replaced it with men from national "
                          r"surveys, \ and asked the econometric methods of the day to recover the experimental answer",
                          color=Y1C, width=11.2, font_size=22, pic="briefcase").move_to([0, 0.9, 0])
        rows = fit_rows(VGroup(
            label(r"if the methods work, \ they should agree with the experiment", font_size=24),
            label(r"they did not: \ estimates scattered widely, \ some far from the experimental estimate, \ some of the wrong sign", font_size=24, color=MISSC),
        ), 12.0, 0.35, [0, -1.7, 0])
        with self.voiceover(
            "<bookmark mark='a'/> In 1986 the economist Robert LaLonde, fresh from his doctorate at Princeton, "
            "published one of the most influential tests in social science. The National Supported Work Demonstration"
            " of the mid-1970s had randomly assigned disadvantaged workers, many of them ex-offenders and former "
            "addicts, either to a programme of subsidized work experience or to a control group. LaLonde kept the "
            "programme's participants, threw away the randomized controls, and replaced them with men drawn from "
            "national surveys. Then he asked the econometric methods of the day to recover the experimental answer. "
            "<bookmark mark='b'/> If the methods targeted the same effect under valid assumptions, their estimates "
            "should be compatible with the experiment's sampling uncertainty. <bookmark mark='c'/> They did not. The "
            "estimates scattered widely, many far from the experimental benchmark and some with the wrong sign, and "
            "the specification tests of the time could not tell the good ones from the bad."
        ) as vo:
            self.play(FadeIn(tl))
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(rows[0]))
            vo.wait_until("c")
            self.play(FadeIn(rows[1]))
        self.clear_scene()

    def experiment(self):
        d = load("lalonde")
        tag = nsw_tag()
        with self.voiceover(
            "<bookmark mark='a'/> The data have been reanalysed ever since. In the subsample that Rajeev Dehejia and "
            "Sadek Wahba used in 1999, one hundred and eighty-five men took part in the programme and two hundred and"
            " sixty were randomized controls. <bookmark mark='b'/> The outcome is earnings in 1978, after the "
            "programme. <bookmark mark='c'/> The experiment says the programme raised earnings by about one thousand "
            "eight hundred dollars, with a wide interval. <bookmark mark='d'/> This noisy experimental estimate "
            "provides a valuable benchmark; it is not the exact treatment effect."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.named(B.pair(B.say_(r"185", "#5AC8FA")), r"trainees", size=40), B.named(B.pair(B.say_(r"260", "#5AC8FA")), r"controls", size=40), B.pic("dice"), buff=0.9), r"a jobs programme, tossed by coin"),
                B.Panel(B.pair(D.coin_stack(5, 0.5), B.say_(r"1978", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"what they earned afterwards"),
                B.Panel(B.pair(B.say_(r"+\$1{,}800", "#4CD98A"), B.pic("bell"), h=2.6, w=3.6, buff=0.7), r"the coin's answer, with a wide interval"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"a yardstick, not the exact truth"),
            ], tag=tag)
        self.clear_scene()

    def swap(self):
        d = load("lalonde")
        mn = d["means"]
        rows = [[r"", r"trainees", r"randomized controls", r"PSID men"]]
        for k, nm, f in (("age", r"age", "{:.1f}"), ("black", r"black", "{:.2f}"), ("married", r"married", "{:.2f}"),
                         ("re74", r"earnings 1974", "\\${:,.0f}"), ("re75", r"earnings 1975", "\\${:,.0f}")):
            rows.append([nm, f.format(mn[k]["treated"]), f.format(mn[k]["exp_control"]), f.format(mn[k]["psid"])])
        tab = table_rows(rows, font_size=26, col_buff=0.8, row_buff=0.28, colors=[GREY_A, None, None, None, None, None]).move_to([0, 0.8, 0])
        foot = fit_rows(VGroup(
            label(rf"now replace the controls with {d['n']['psid']} men from the Panel Study of Income Dynamics", font_size=24),
            label(r"randomization made the first two columns alike; \ nothing makes the third", font_size=24, color=MISSC),
        ), 12.4, 0.35, [0, -1.9, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Following LaLonde's comparison strategy, replace the randomized controls with the "
            "four hundred and twenty-nine comparison men in the MatchIt teaching data from the Panel Study of Income "
            "Dynamics, a national household survey. <bookmark mark='b'/> The trainees and the randomized controls "
            "look alike, because a coin divided them. <bookmark mark='c'/> The survey men do not. They are older, far"
            " more likely to be married, much less likely to be black, and in 1974 earned more than twice as much. "
            "Nothing made them comparable."
        ) as vo:
            self.add(nsw_tag())
            vo.wait_until("a")
            self.play(FadeIn(tab[0]), FadeIn(foot[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r[:3]) for r in tab[1:]], lag_ratio=0.2))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(r[3]) for r in tab[1:]], lag_ratio=0.2), FadeIn(foot[1]))
        self.clear_scene()

    def table(self):
        d = load("lalonde")
        with self.voiceover(
            "<bookmark mark='a'/> The experiment: plus one thousand eight hundred dollars. <bookmark mark='b'/> Comparing the "
            "trainees with the survey men directly: minus six hundred and thirty-five. The programme appears to hurt. "
            "<bookmark mark='c'/> Adjusting by regression for age, education, race, marriage and past earnings brings the "
            "estimate to about fifteen hundred, much closer. <bookmark mark='d'/> But as we will see in chapter fifteen, "
            "other methods that sound equally reasonable give anything from four hundred to seventeen hundred dollars. "
            "Without the experiment, how would we know which to believe?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.bars([(1800, r"\$1800", r"the experiment", "#5AC8FA")], width=1.5, buff=1.6, size=48), r"the trainees earned more"),
                B.Panel(B.pair(B.say_(r"$+\$1{,}800$", "#FF7A7A"), B.say_(r"$-\$635$", "#FF7A7A"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"next to survey men, training seems to hurt"),
                B.Panel(B.bars([(1800, r"\$1800", r"the experiment", "#4CD98A"), (1500, r"\$1500", r"adjusted", "#B79CFF")], width=1.5, buff=1.6, size=48), r"adjusted by regression: much closer"),
                B.Panel(B.pair(B.say_(r"\$400", "#B79CFF"), B.say_("?", "#B79CFF"), B.say_(r"\$1{,}700", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"other sensible methods: anything in between"),
            ])
        self.clear_scene()

    def verdict(self):
        with self.voiceover(
            "<bookmark mark='a'/> In 1999, Dehejia and Wahba showed that propensity-score methods, the subject of chapter "
            "seven, come close to the experimental answer on their subsample. <bookmark mark='b'/> In 2005, Jeffrey Smith and "
            "Petra Todd replied that they do so only on that particular subsample, and only with some specifications. "
            "<bookmark mark='c'/> The debate turned into a lesson that this part tries to teach: what decides whether "
            "observational causal inference works is not the cleverness of the method but the assumptions it rests on, and "
            "whether the data contain comparable people at all."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(B.pic("target"), D.book(1.8), B.say_(r"1999", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"one method comes close"),
                B.Panel(B.pair(B.crossed(B.pic("target")), D.book(1.8), B.say_(r"2005", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"but only on that subsample"),
                B.Panel(B.pair(B.crossed(D.gear()), B.pic("lock"), B.people(5, "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"not a clever method: assumptions, and comparable people"),
            ])
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "<bookmark mark='a'/> Most causal questions can never be put to a coin: whether smoking causes cancer, whether "
            "schooling raises earnings, whether a policy worked, why a war began. <bookmark mark='b'/> So what must we assume "
            "to learn about causes from observation? <bookmark mark='c'/> How do we adjust, and for what? <bookmark "
            "mark='d'/> And how wrong might we be?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.cigarette_pack(1.6), D.schoolhouse(), D.capitol(2.2), B.pic("army_tank"), h=1.9, w=2.4), r"no coin can settle these"),
                B.Panel(B.pair(B.pic("eye"), B.pic("lock"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"what must we assume?"),
                B.Panel(B.pair(B.pic("lever"), B.say_("?", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"what do we adjust for?"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("outage"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"and how wrong might we be?"),
            ])
        self.clear_scene()
