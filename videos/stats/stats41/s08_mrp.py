from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.stats.stats41.common import *  # noqa: F403


class MRP(StatsScene):
    def construct(self):
        self.card()
        self.ask("An Xbox poll, mostly young men. After MRP, its election forecast was...",
                 ["wildly off", "close to the result"], 1,
                 say="In 2012, Xbox players answered a daily election poll. The respondents were overwhelmingly "
                     "young men. After multilevel regression and poststratification, how good was its forecast?",
                 reveal="Close to the result, comparable with the leading poll averages. Model each cell, then "
                        "reweight to the electorate: a terrible sample, rescued by a model.")
        self.xbox()
        self.idea()
        self.model()
        self.sample()
        self.result()
        self.regions()
        self.yougov()
        self.limits()
        self.cousins()
        self.board()
        self.answer()

    def card(self):
        self.chapter(7, r"MRP", r"Multilevel regression and poststratification", lit=(1997, 2015), part=PART, said="Chapter seven. Multilevel regression and poststratification.")

    def xbox(self):
        with self.voiceover(
            "<bookmark mark='a'/> In 2012, players of Microsoft's Xbox game console could answer a daily poll on the "
            "US presidential election. <bookmark mark='b'/> The respondents were ninety-three percent men and two "
            "thirds aged eighteen to twenty-nine, and the raw numbers favoured Romney. <bookmark mark='c'/> Wei Wang,"
            " David Rothschild, Sharad Goel and Andrew Gelman showed that multilevel regression and "
            "poststratification turned this into a forecast as accurate as the major polls. <bookmark mark='d'/> A "
            "highly selected sample whose predictions improved under that modelling strategy; this does not guarantee"
            " that arbitrary selection can be repaired."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.controller(2.4), B.pic("speech"), B.say_(r"2012", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"a poll on a games console"),
                B.Panel(B.row(B.named(B.pair(B.donut(0.93, "#5AC8FA", says=r"93\%")), r"men", size=40), B.named(B.pair(B.donut(0.667, "#FF9F43", says="2/3")), r"aged 18 to 29", size=40), buff=0.9), r"hardly the voters"),
                B.Panel(B.then(B.pair(D.controller(2.4)), B.pair(D.calculator(1.8)), B.pair(B.pic("target"))), r"reweighted: as good as the big polls"),
                B.Panel(B.pair(B.pic("funnel"), B.say_("?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"it needn't always work"),
            ])
        self.clear_scene()

    def idea(self):
        rows = [
            cmath(r"\text{cells } c", r":", r"\text{age} \times \text{sex} \times \text{region} \times \text{income}", font_size=30),
            cmath(r"\hat\theta_c", r":", r"\text{the opinion in cell } c, \ \text{from a model}", font_size=30),
            cmath(r"\hat\theta", r"=", r"\textstyle\sum_c N_c\, \hat\theta_c \big/ \textstyle\sum_c N_c", font_size=32),
            cmath(r"\text{assumption}", r":", r"\text{within a cell, \ respondents are like everyone else}", font_size=30),
        ]
        rows[2][-1].set_color(MIC)
        whys = [why(r"Part 18's strata"), why(r"too many cells to average"), why(r"poststratify with census counts"),
                why(r"MAR, \ given the cells")]
        with self.voiceover(
            "<bookmark mark='a'/> The idea. Divide the population into cells by the variables that drive both "
            "participation and opinion. <bookmark mark='b'/> Estimate the opinion in each cell. With hundreds of cells, "
            "many have few or no respondents, so a raw average per cell is useless; a model is needed. <bookmark "
            "mark='c'/> Then weight each cell's estimate by its size in the population, from a census: Part eighteen's "
            "poststratification. <bookmark mark='d'/> The assumption is missing at random given the cells: within a cell, "
            "those who answer are like those who do not."
        ) as vo:
            heading = label('Poststratification requires suitable cells and population counts', font_size=36).move_to([0,3.3,0])
            if heading.width > 12.5: heading.width = 12.5
            self.play(FadeIn(heading))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def model(self):
        rows = [
            cmath(r"\text{logit}\, P(y_i = 1)", r"=", r"\alpha_0 + \alpha^{\text{age}}_{a[i]} + \alpha^{\text{sex}}_{s[i]} + \alpha^{\text{reg}}_{r[i]} + \alpha^{\text{inc}}_{k[i]}", font_size=28),
            cmath(r"\alpha^{\text{reg}}_r", r"\sim", r"N(0, \tau_{\text{reg}}^2), \ \ \text{etc.}", font_size=30),
            cmath(r"\text{small cells}", r":", r"\text{pulled toward what similar cells say}", font_size=30),
            cmath(r"\tau", r":", r"\text{estimated: \ how different the groups really are}", font_size=30),
        ]
        rows[1][-1].set_color(MIC)
        whys = [why(r"Gelman \& Little (1997)"), why(r"random effects"), why(r"Part 25's partial pooling"), why(r"from the data")]
        with self.voiceover(
            "<bookmark mark='a'/> Andrew Gelman and Thomas Little's model of 1997 is a logistic regression with an effect "
            "for each age group, sex, region and income group, <bookmark mark='b'/> each set of effects drawn from a normal "
            "distribution with its own spread. <bookmark mark='c'/> Small cells borrow strength from similar ones, Part "
            "twenty-five's partial pooling, <bookmark mark='d'/> and the spreads, estimated from the data, decide how much."
        ) as vo:
            heading = label('Partial pooling depends on model structure and estimated spreads', font_size=36).move_to([0,3.3,0])
            if heading.width > 12.5: heading.width = 12.5
            self.play(FadeIn(heading))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def sample(self):
        d = load("mrp")
        c = d["comp"]
        rows = [[r"the World's opt-in poll \ (3,000)", r"sample", r"adult population"],
                [r"aged under 30", f"{100 * c['sample_young']:.0f}\\%", f"{100 * c['pop_young']:.0f}\\%"],
                [r"men", f"{100 * c['sample_male']:.0f}\\%", f"{100 * c['pop_male']:.0f}\\%"],
                [r"support for Blue", f"{100 * d['raw']:.1f}\\%", f"{100 * d['truth']:.1f}\\%"]]
        tab = table_rows(rows, font_size=28, col_buff=1.2, row_buff=0.36, colors=[GREY_A, None, None, MNC]).move_to([0, 0.8, 0])
        foot = label(r"joining depends on age, \ sex, \ region and income, \ which also predict the vote", font_size=24, color=GREY_A).move_to([0, -1.6, 0])
        with self.voiceover(
            "<bookmark mark='a'/> The World holds an election in which " + say(100 * d["truth"], 1) + " percent of adults "
            "support the challenger, Blue. An online poll invites anyone to join; three thousand do. <bookmark mark='b'/> "
            "Twice as many are under thirty as in the population, and two thirds are men. <bookmark mark='c'/> The raw poll "
            "puts Blue at " + say(100 * d["raw"], 1) + " percent, four points too high, because the young, the men and the "
            "well-off who join lean Blue."
        ) as vo:
            self.add(poll_tag())
            vo.wait_until("a")
            self.play(FadeIn(tab[0]), FadeIn(foot))
            vo.wait_until("b")
            self.play(FadeIn(tab[1]), FadeIn(tab[2]))
            vo.wait_until("c")
            self.play(FadeIn(tab[3]))
        self.clear_scene()

    def result(self):
        d = load("mrp")
        t = d["truth"]
        A = axes([0.35, 0.45], [0, 3.5], x_length=8.0, y_length=3.6, xlabel=r"support for Blue", ylabel=r"",
                 xticks=[0.35, 0.375, 0.4, 0.425, 0.45], yticks=[], xfmt=lambda v: f"{v:.3f}", center=[0.8, 0.2, 0])
        ax = A.ax
        truth = DashedLine(ax.c2p(t, 0), ax.c2p(t, 3.5), color=TRUEC, stroke_width=2.5)
        items = [(r"raw poll", d["raw"], (d["raw"] - 1.645 * d["raw_se"], d["raw"] + 1.645 * d["raw_se"]), MNC),
                 (r"raked weights", d["raked"], None, IPWC),
                 (r"MRP", d["mrp"], tuple(d["mrp_ci"]), MIC)]
        marks = VGroup()
        for k, (nm, v, ci, col) in enumerate(items):
            yv = 2.8 - k * 1.0
            g = VGroup(Dot(ax.c2p(v, yv), radius=0.1, color=col), label(nm, font_size=24, color=col).next_to(ax.c2p(0.35, yv), LEFT, buff=0.25))
            if ci:
                g.add(Line(ax.c2p(ci[0], yv), ax.c2p(ci[1], yv), color=col, stroke_width=5))
            marks.add(g)
        with self.voiceover(
            "<bookmark mark='a'/> Against the truth, in gold. <bookmark mark='b'/> The raw poll is " + say(100 * d["raw"], 1)
            + " percent, with a confident interval that misses. <bookmark mark='c'/> Raking the weights to the population's "
            "age, sex, region and income margins brings it to " + say(100 * d["raked"], 1) + ". <bookmark mark='d'/> MRP, with "
            "six age groups, two sexes, ten regions and five income groups, gives " + say(100 * d["mrp"], 1) + " percent, about six tenths of a percentage point above the truth, and this approximate ninety percent "
            "interval contains the target in this run. It uses a normal approximation at the posterior mode, "
            "conditional on fitted group spreads."
        ) as vo:
            self.add(poll_tag())
            vo.wait_until("a")
            self.play(FadeIn(A), Create(truth))
            for k, m_ in enumerate("bcd"):
                vo.wait_until(m_)
                self.play(FadeIn(marks[k]))
        self.clear_scene()

    def regions(self):
        d = load("mrp")["by_region"]
        tr = np.asarray(d["truth"], float)
        raw = np.array([np.nan if v is None else v for v in d["raw"]], float)
        mr = np.asarray(d["mrp"], float)
        A = axes([0.25, 0.55], [0.25, 0.55], x_length=4.6, y_length=4.6, xlabel=r"true support, \ by region", ylabel=r"estimate",
                 xticks=[0.3, 0.4, 0.5], yticks=[0.3, 0.4, 0.5], xfmt=lambda v: f"{v:.1f}", yfmt=lambda v: f"{v:.1f}", center=[-3.2, 0.0, 0])
        ax = A.ax
        diag = DashedLine(ax.c2p(0.25, 0.25), ax.c2p(0.55, 0.55), color=GREY_B, stroke_width=2)
        s_raw = scatter(ax, tr, raw, MNC, 0.08)
        s_mrp = scatter(ax, tr, mr, MIC, 0.08)
        r1 = float(np.sqrt(np.nanmean((raw - tr) ** 2)))
        r2 = float(np.sqrt(np.mean((mr - tr) ** 2)))
        side = fit_rows(VGroup(
            label(r"the ten regions", font_size=22),
            label(rf"orange: \ raw regional shares \ (RMSE {100 * r1:.1f} points)", font_size=22, color=MNC),
            label(rf"green: \ MRP \ (RMSE {100 * r2:.1f} points)", font_size=22, color=MIC),
            label(rf"region sizes in the poll: \ {min(d['n'])} to {max(d['n'])}", font_size=22, color=GREY_A),
            label(r"partial pooling and composition adjustment; gains depend on the model", font_size=22, color=TAUC),
        ), 5.0, 0.42, [3.6, 0.3, 0])
        with self.voiceover(
            "<bookmark mark='a'/> MRP is also used for small areas. The ten regions, true support against estimate. "
            "<bookmark mark='b'/> The raw regional shares mostly sit above the diagonal, with a root mean squared "
            "error of " + say(100 * r1, 1)
            + " percentage points, because each region's joiners are skewed the same way. <bookmark mark='c'/> MRP "
            "removes that shared skew, with a root mean squared error of " + say(100 * r2, 1) + ". <bookmark mark='d'/> The gain is modest, because some regions had only sixty respondents, and the "
            "model pools group effects while adjusting for cell composition, while the World's regions differ for "
            "reasons no census variable explains. <bookmark mark='e'/> Small-area estimates improve most when "
            "area-level predictors, such as past votes, explain the differences between areas; with them, MRP has "
            "estimated opinion in every US state and British constituency from national polls."
        ) as vo:
            self.add(poll_tag())
            vo.wait_until("a")
            self.play(FadeIn(A), Create(diag), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(s_raw), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(s_mrp), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def limits(self):
        with self.voiceover(
            "<bookmark mark='a'/> The limits. MRP corrects only for what defines the cells. <bookmark mark='b'/> If "
            "those who join an online poll differ from those who do not even within a cell, for example by political "
            "interest, nothing in the model can see it. <bookmark mark='c'/> It needs population counts for every "
            "cell, the joint table, which censuses do not always publish. <bookmark mark='d'/> And honest intervals "
            "must carry all the model's uncertainty, including the spreads of the group effects. Our teaching "
            "intervals fix those spreads at their grid-selected estimates and omit that source of uncertainty."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("tiles"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"it fixes only what makes the cells"),
                B.Panel(B.pair(D.person(2.2), B.say_(r"$\neq$", "#FF7A7A"), D.person(2.2), h=2.2, w=3.0, buff=0.6), r"and people differ inside a cell"),
                B.Panel(B.pair(D.capitol(2.4), B.table_(2.4, 1.8), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"it needs a full count of every cell"),
                B.Panel(B.pair(B.pic("bell"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"and honest, wider intervals"),
            ])
        self.clear_scene()

    def board(self):
        rows = board_rows("opt-in", "MRP")
        text = (
            "<bookmark mark='a'/> The Board, over two hundred opt-in polls of fifteen hundred. The raw share's "
            "interval almost never covers the truth. <bookmark mark='b'/> MRP's covers far more often, but still "
            "short of ninety percent: its interval fixes group spreads, the normal approximation is imperfect, and "
            "coarse cells leave residual selection. This simulation does not isolate each contribution to "
            "undercoverage. The worked poll and Board now use the same factor structure, including age-by-sex "
            "effects, and the same grid for the group spreads. A huge improvement, and still not a promise kept."
        )
        show_board(self, rows, text, [("a", [0]), ("b", [1])])

    def yougov(self):
        with self.voiceover(
            "<bookmark mark='a'/> MRP entered public life in Britain in 2017, when the polling firm YouGov published "
            "constituency-by-constituency estimates from a model of this kind. <bookmark mark='b'/> Most polls expected a "
            "large Conservative majority; the model suggested a hung parliament, <bookmark mark='c'/> which is what "
            "happened. <bookmark mark='d'/> It has missed in other elections. MRP is a model, and its accuracy depends on "
            "the cells capturing who answers."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("map_dots"), D.capitol(2.4), B.say_(r"2017", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"seat by seat, in Britain"),
                B.Panel(B.pair(B.people(5, "#FF7A7A"), B.tower(), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"other polls: a big majority"),
                B.Panel(B.pair(D.scales(), h=3.2, w=6.0), r"the model: nobody wins outright"),
                B.Panel(B.pair(B.pic("shield_check"), B.say_(r"$\ldots$", "#B79CFF"), B.pic("outage"), h=2.2, w=3.0, buff=0.6), r"right then, wrong elsewhere"),
            ])
        self.clear_scene()

    def cousins(self):
        with self.voiceover(
            "<bookmark mark='a'/> MRP belongs to a larger family, small-area estimation, which we met in Part twenty-five with "
            "Fay and Herriot's model. <bookmark mark='b'/> Area-level models shrink each area's direct survey estimate "
            "toward a regression on area characteristics. <bookmark mark='c'/> Unit-level models, like MRP, predict every "
            "person in the population and add them up. <bookmark mark='d'/> Both trade a little bias for a lot of "
            "variance, and both need intervals that carry the model's uncertainty."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("tiles"), B.pic("tiles"), h=2.6, w=3.6, buff=0.7), r"a family: small-area estimation"),
                B.Panel(B.pair(B.pic("shrink"), B.pic("map_dots"), h=2.6, w=3.6, buff=0.7), r"pull each area toward its neighbours"),
                B.Panel(B.then(B.pair(D.person(2.2)), B.pair(B.people(5, "#4CD98A"))), r"or predict everyone, and add up"),
                B.Panel(B.pair(D.scales(), B.pic("bell"), h=2.6, w=3.6, buff=0.7), r"a little bias for much less noise"),
            ])
        self.clear_scene()

