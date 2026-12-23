from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ42.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 15, r"In practice: \ actuaries and evaluators", r"Who keeps the promises, and who checks them?",
             "Chapter fifteen. In practice: actuaries and evaluators.", lit={1983: r"the Social Security Amendments"},
             scale=("nation",), horizon=("a decade", "a century"))
        self.who()
        self.arithmetic()
        self.called()

    def who(self):
        with self.voiceover(
            "Who does this for a living? <bookmark mark='a'/> Actuaries project a programme's income and costs far "
            "ahead; Social Security's Office of the Chief Actuary looks seventy-five years out, every year. "
            "<bookmark mark='b'/> Budget offices, like the Congressional Budget Office, score proposals to change "
            "benefits. <bookmark mark='c'/> State agencies run unemployment insurance, and set each employer's tax "
            "by its record of layoffs, so that firms that lay off more pay more. <bookmark mark='d'/> Evaluators, "
            "in government and universities, test programmes before they spread, as RAND and Oregon did. "
            "<bookmark mark='e'/> And insurers' actuaries price the private cover that sits alongside the state's."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.briefcase(2.4), D.umbrella(2.4), buff=1.0), r"who does this for a living?", E.ACCENT),
                B.Panel(B.row(D.calculator(1.8), B.arrow(2.4), B.named(label(r"75", font_size=160, color=PENSION), r"years ahead", PENSION, 46), buff=0.9), r"actuaries, every year", PENSION),
                B.Panel(B.row(D.capitol(2.6), D.folder(2.2), D.price_tag("$ ?", 2.0), buff=0.8), r"budget offices: what would the change cost?", COST),
                B.Panel(B.row(B.named(VGroup(D.factory(2.2), B.coins(1, 0.6)).arrange(RIGHT, buff=0.3), r"few layoffs", GAIN, 44), B.named(VGroup(D.factory(2.2), B.coins(5, 1.8)).arrange(RIGHT, buff=0.3), r"many", LOSS, 44), buff=1.8), r"states: lay off more, pay more tax", UNEMP),
                B.Panel(B.row(B.pic("dice", 2.0), B.pic("clipboard", 2.2), D.magnifier(1.0), buff=0.9), r"evaluators: test it before it spreads", LOTTO),
                B.Panel(B.row(D.umbrella(2.4), D.price_tag("$ ?", 2.2), buff=1.0), r"and insurers price the cover alongside", RISK),
            ])
        self.clear_scene()

    def arithmetic(self):
        P = load("pensions")
        rep = P["rows"][str(P["r2024"])]["replacement"]
        need = 100 * rep / P["r2035"]
        cut = P["rows"][str(P["r2035"])]["replacement"]
        tag = published_tag(tables.PENSIONS.tag + r"; \ computed", corner=DR, font_size=11)
        with self.voiceover(
            "Here is the kind of arithmetic an actuary does, with chapter eight's identity. "
            f"<bookmark mark='a'/> Today, with {P['r2024']:g} workers per beneficiary, a {P['payroll']} percent "
            f"payroll tax pays {say_pct(rep, 0)} of the average wage. <bookmark mark='b'/> If there are "
            f"{P['r2035']:g} workers per beneficiary in 2035 and the benefit is to stay the same, the tax must rise "
            f"to {need:.1f} percent. <bookmark mark='c'/> If the tax is to stay the same, the benefit falls to "
            f"{say_pct(cut, 0)} of the wage. <bookmark mark='d'/> Or some of each, or more workers: a later "
            "retirement age, more immigrants, higher employment. The arithmetic does not choose; it only says that "
            "something must give."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.calculator(2.2), D.person(2.4, color=PENSION), buff=1.0), r"the kind of sum an actuary does", E.ACCENT),
                B.Panel(B.row(B.people(3, WORK, 1.4), B.arrow(), D.person(1.7, color=PENSION), B.named(label(rf"{100 * rep:.0f}\%", font_size=130, color=PENSION), r"of the average wage", GREY_A, 42), buff=0.7), rf"today: {P['r2024']:g} workers each, taxed {P['payroll']}\%", WORK),
                B.Panel(B.bars([(P["payroll"], rf"{P['payroll']}\%", r"the tax now", GREY_B), (need, rf"{need:.1f}\%", r"in 2035", LOSS)], width=1.8, buff=2.8), rf"with {P['r2035']:g} workers: keep the benefit, raise the tax", LOSS),
                B.Panel(B.bars([(100 * rep, rf"{100 * rep:.0f}\%", r"the benefit now", GREY_B), (100 * cut, rf"{100 * cut:.0f}\%", r"in 2035", COST)], width=1.8, buff=2.8), r"or keep the tax, and cut the benefit", COST),
                B.Panel(B.row(*[B.named(m, t, c, 42) for m, t, c in ((B.pic("hourglass", 1.6), r"retire later", PENSION), (D.passport(1.7), r"more immigrants", WORK), (D.briefcase(1.7), r"more in work", GAIN))], buff=1.4), r"or more workers. something must give", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def called(self):
        c = calls.CALLS["ss_1983"]
        S = tables.SS_1983.data
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=21, tall=4.2)
        foot = label(rf"75 years from 1983: \ 2058; \ the trust funds' projected end: \ {S['now']}", font_size=19,
                     color=GREY_A).to_edge(DOWN, buff=0.5)
        tag = published_tag(tables.SS_1983.tag + r"; \ SSA (2025)", corner=DR, font_size=12)
        with self.voiceover(
            "Called it? <bookmark mark='a'/> In 1983, with the trust funds months from running short, Congress "
            "raised payroll taxes sooner, taxed some benefits and raised the retirement age in steps. The reform "
            "was expected to keep Social Security solvent for seventy-five years, with surpluses in the early years "
            "paying for deficits later. <bookmark mark='b'/> Seventy-five years from 1983 is 2058. The trustees and "
            f"the Congressional Budget Office now expect the trust funds to run out in {S['now']}, about a quarter "
            "of a century early. The actuaries had expected annual deficits to begin around 2025; the economy and "
            "the population turned out differently from their assumptions. <bookmark mark='c'/> The verdict: "
            "wrong. Seventy-five-year promises depend on numbers no one can know so far ahead, which is why the "
            "actuaries re-run them every year."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1]), FadeIn(tag))
            vo.wait_until("b")
            self.play(Indicate(cc.right, color=WHITE, scale_factor=1.01), FadeIn(foot))
            vo.wait_until("c")
            self.play(FadeIn(cc.stamp, scale=1.3))
        self.clear_scene()
