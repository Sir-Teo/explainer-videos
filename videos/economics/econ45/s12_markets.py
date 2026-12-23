from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ45.common import *  # noqa: F403


class Markets(VoiceoverScene):
    def construct(self):
        card(self, 10, r"Do markets cure it?", r"Does competition remove biases, or feed on them?",
             "Chapter ten. Do markets cure it?",
             lit={1997: r"Shleifer and Vishny", 2004: r"DellaVigna and Malmendier", 2006: r"Gabaix and Laibson"},
             scale=("market",), horizon=("a year",))
        self.three()
        self.ledger()
        self.verdict()

    def three(self):
        cards = point_cards([
            (r"learning", r"people who trade \\ often learn: \\ the dealers of \\ chapter three", GAIN, "two_trends"),
            (r"arbitrage", r"the rational profit \\ from others' errors, \\ and push prices back", PLAN, "swap"),
            (r"selection", r"biased firms \\ lose money \\ and leave", SOPH, "sieve"),
            (r"but", r"each has limits, \\ and firms can \\ profit from biases \\ that remain", LOSS, "scales"),
        ], width=12.8, cols=4, font_size=18, fill=5.3).move_to(DOWN * 0.2)
        head = label(r"three reasons to hope markets cure biases", font_size=28, color=E.ACCENT).to_edge(UP, buff=0.6)
        tag = published_tag(tables.WELFARE_45.tag, corner=DR, font_size=11)
        with self.voiceover(
            "An old reply to behavioural economics is that markets will fix it. There are three versions. "
            "<bookmark mark='a'/> Learning: people who trade often learn, like the experienced card dealers of "
            "chapter three. <bookmark mark='b'/> Arbitrage: rational traders profit from others' mistakes and, by "
            "doing so, push prices back to where they belong. <bookmark mark='c'/> Selection: biased firms make "
            "losses and leave. <bookmark mark='d'/> Each has limits. Learning needs frequent decisions with clear "
            "feedback, which pensions, mortgages and health plans do not give. Andrei Shleifer and Robert Vishny "
            "showed that arbitrage needs capital and patience, and can be too risky to finish the job. And "
            "selection works on firms, not on their customers, whose biases a firm may profit from."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(cards.cards[0], shift=UP * 0.1))
            for mk, c in zip("bcd", cards.cards[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def ledger(self):
        tag = island_tag(corner=DR, font_size=16)
        with self.voiceover(
            "The Island's markets give a mixed ledger. <bookmark mark='a'/> Where people trade the same good "
            "often, experience cures the endowment effect. <bookmark mark='b'/> A monopoly gym designs its contract "
            "around naive members and leaves them worse off for joining. <bookmark mark='c'/> Competition between "
            "gyms passes the money back through lower fees, though the contract is still shaped around the bias. "
            "<bookmark mark='d'/> Competition between printer makers does not stop the shroud. It turns it into a "
            "transfer from the inattentive to the attentive. <bookmark mark='e'/> And honesty does not pay, the "
            "curse of debiasing. Markets cure some biases and feed on others; which, depends on how often people "
            "decide, how fast they learn, and whether a firm gains by teaching them."
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.pair(B.pic("repeat"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"trade often, and the mistake fades"),
                B.Panel(B.pair(B.pic("dumbbell"), B.pic("mask"), h=2.6, w=3.6, buff=0.7), r"the gym earns from those who overestimate themselves"),
                B.Panel(B.pair(D.shop(2.4), D.shop(2.4), B.coins(), h=2.2, w=3.0, buff=0.6), r"rivals hand the money back"),
                B.Panel(B.pair(D.shop(2.4), D.shop(2.4), B.pic("mask"), h=2.2, w=3.0, buff=0.6), r"but the hidden price stays hidden"),
                B.Panel(B.pair(B.crossed(B.pic("megaphone")), h=3.2, w=6.0), r"and telling the truth doesn't pay"),
            ], tag=tag)
        self.clear_scene()

    def verdict(self):
        steps = flow_chain([(r"the bias", NAIF), (r"a firm designs \\ for it", FIRM), (r"competition \\ "
                                                                                       r"shares the spoils", SOPH),
                            (r"the bias \\ remains", LOSS)],
                           notes=[r"present bias, \\ inattention, \\ loss aversion", r"fees, \ add-ons, \\ defaults, \ "
                                  r"renewals", r"lower base prices, \\ not better choices", r"a case for \\ policy?"],
                           box_w=2.7, font_size=20, note_size=16,
                           pics=["brain", "dumbbell", "pie", "brain"]).move_to(UP * 0.4)
        foot = label(r"the question of chapter eleven: \ if not markets, \ who, \ and by what standard?",
                     font_size=21, color=E.ACCENT).to_edge(DOWN, buff=0.9)
        tag = published_tag(tables.PRESENT_BIAS.tag, corner=DR, font_size=11)
        with self.voiceover(
            "The general pattern. <bookmark mark='a'/> A bias creates a profit opportunity. A firm designs its "
            "prices, add-ons, defaults and automatic renewals around it. <bookmark mark='b'/> Competition does not "
            "remove the design; it competes away the profit, often through a lower headline price. "
            "<bookmark mark='c'/> And the bias remains. That is not proof that policy can do better, but it is why "
            "the next question matters: if the market will not fix it, should anyone, and by what standard of "
            "better off?"
        ) as vo:
            self.play(FadeIn(tag), FadeIn(steps.boxes[0]), FadeIn(steps.notes[0]))
            vo.wait_until("a")
            self.play(GrowArrow(steps.arrows[0]), FadeIn(steps.boxes[1]), FadeIn(steps.notes[1]))
            vo.wait_until("b")
            self.play(GrowArrow(steps.arrows[1]), FadeIn(steps.boxes[2]), FadeIn(steps.notes[2]))
            vo.wait_until("c")
            self.play(GrowArrow(steps.arrows[2]), FadeIn(steps.boxes[3]), FadeIn(steps.notes[3]), FadeIn(foot))
        self.clear_scene()
