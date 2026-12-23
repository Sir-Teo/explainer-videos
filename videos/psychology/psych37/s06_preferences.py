from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych37.common import *  # noqa: F403


class Preferences(VoiceoverScene):
    def construct(self):
        self.card()
        self.utility()
        self.population()
        self.limits()

    def card(self):
        card = chapter_card(5, r"Social preferences", r"Can fairness be written as a utility function?",
                            lit={1999: r"Fehr \& Schmidt"}, part=PART, scale=("person",), marr=("what",))
        with self.voiceover("Chapter five. Social preferences."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def utility(self):
        with self.voiceover(
            "Can fairness be written as a utility function? <bookmark mark='a'/> In 1999 Ernst Fehr and Klaus "
            "Schmidt proposed that people care about their own payoff and dislike inequality. "
            "<bookmark mark='b'/> Alpha is how much a person minds earning less than the other. "
            "<bookmark mark='c'/> Beta is how much they mind earning more. <bookmark mark='d'/> A responder offered "
            "a share s of a pie of one accepts when s, minus alpha times the shortfall, one minus two s, is at "
            "least zero. That's when s is at least alpha over one plus two alpha. <bookmark mark='e'/> With alpha "
            "equal to one, any offer below a third is rejected, out of pure arithmetic."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.scales(), B.say_(r"$u$", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"can fairness be a formula?"),
                B.Panel(B.pair(D.coin_stack(4, 0.5), D.scales(), h=2.6, w=3.6, buff=0.7), r"1999: we mind our own share, and the gap"),
                B.Panel(MathTex(r"-\,\alpha\,(\text{other} - \text{mine})", font_size=110, color="#FF7A7A"), r"alpha: minding having less"),
                B.Panel(MathTex(r"-\,\beta\,(\text{mine} - \text{other})", font_size=110, color="#5AC8FA"), r"beta: minding having more"),
                B.Panel(MathTex(r"s \ge \frac{\alpha}{1 + 2\alpha}", font_size=130, color="#4CD98A"), r"the smallest offer worth taking"),
                B.Panel(B.pair(B.donut(0.33, "#48D6C8"), B.crossed(B.pic("hand")), h=2.6, w=3.6, buff=0.7), r"with alpha one: below a third, no deal"),
            ])
        self.clear_scene()

    def population(self):
        d = load("ultimatum")
        head = heading(r"The proposer's problem")
        A = axes([0, 0.5], [0, 1.0], x_length=5.4, y_length=3.4, xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
                 yticks=[0, 0.5, 1.0], xfmt=lambda v: f"{100 * v:.0f}\\%", yfmt=lambda v: f"{v:g}",
                 xlabel=r"offer, \ share of the sum", center=[-3.3, -0.3, 0], font_size=15)
        acc = curve(A.ax, d["offers"], d["accept"], CROWD)
        pay = curve(A.ax, d["offers"], d["payoff"], GOOD)
        best = DashedLine(A.ax.c2p(d["best"], 0), A.ax.c2p(d["best"], 1.0), color=PERSON)
        bl = label(rf"best offer: \ {pct(d['best'])}", font_size=16, color=PERSON).next_to(A.ax.c2p(d["best"], 1.0),
                                                                                         UP, buff=0.08)
        key = legend([(CROWD, r"chance of acceptance"), (GOOD, r"proposer's expected share")], font_size=14).move_to(
            A.ax.c2p(0.14, 0.85))
        rows = rows_of([
            (r"Psyche's responders: \ 30\% care only about money; \ the rest have $\alpha$ between 0.3 and 1.5", WHITE),
            (r"the chance of acceptance rises with the offer", CROWD),
            (r"a proposer who wants only money maximizes (1 $-$ offer) $\times$ (chance of acceptance)", GOOD),
            (rf"the best offer is {pct(d['best'])}: \ a selfish proposer facing fair-minded responders offers about "
             r"what real proposers offer", YOU),
        ], 6.0, 20, 0.36).move_to([3.4, -0.3, 0])
        tag = psyche_tag(r"\texttt{social.ultimatum}")
        with self.voiceover(
            "Now the proposer's problem. <bookmark mark='a'/> Psyche's population of responders: thirty percent "
            "care only about money, and the rest have alphas between point three and one and a half. "
            "<bookmark mark='b'/> The chance an offer is accepted rises with the offer. <bookmark mark='c'/> A "
            "proposer who wants only money maximizes what they keep times the chance of acceptance. "
            f"<bookmark mark='d'/> The best offer is {spct(d['best'])}. A perfectly selfish proposer, facing "
            "fair-minded responders, offers about what real proposers offer. Generous offers needn't mean "
            "generous proposers."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(Create(acc), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(Create(pay), FadeIn(key), FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(Create(best), FadeIn(bl), FadeIn(rows[3]))
        self.clear_scene()

    def limits(self):
        with self.voiceover(
            "The model explains a lot, and strains in places. <bookmark mark='a'/> Inequity aversion accounts for "
            "rejections, and for much of the generosity in ultimatum and public-goods games. "
            "<bookmark mark='b'/> But when Dana, Cain and Dawes let dictators take a little less and leave quietly, "
            "with the other person never told a game had been played, about a third did. Part of fairness is "
            "wanting to look fair. <bookmark mark='c'/> And intentions matter: the same "
            "unequal split is rejected less when a computer chose it than when a person did. "
            "<bookmark mark='d'/> A utility function summarizes choices. It isn't a mechanism, and reputation, "
            "intention and norms all feed into it."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.bridge(3.4), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"where the model strains"),
                B.Panel(B.pair(D.scales(), B.pic("shield_check"), D.coin_stack(4, 0.5), h=2.2, w=3.0, buff=0.6), r"it explains rejections, and gifts"),
                B.Panel(B.then(B.pair(D.coin_stack(3, 0.5)), B.pair(B.pic("door"), B.say_(r"$\frac{1}{3}$", "#4CD98A"))), r"but a third paid to slip away unseen"),
                B.Panel(B.pair(B.pic("robot_head"), B.say_(r"$\neq$", "#B79CFF"), D.person(2.4), h=2.2, w=3.0, buff=0.6), r"the same split hurts less from a computer"),
                B.Panel(B.pair(B.say_(r"$u$", "#FF9F43"), B.say_(r"$\neq$", "#FF9F43"), D.gear(), h=2.2, w=3.0, buff=0.6), r"a summary of choices, not a mechanism"),
            ])
        self.clear_scene()
