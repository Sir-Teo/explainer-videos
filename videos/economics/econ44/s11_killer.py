from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ44.common import *  # noqa: F403


class Killer(VoiceoverScene):
    def construct(self):
        card(self, 9, r"Killer acquisitions", r"Why buy a rival's project, only to stop it?",
             "Chapter nine. Killer acquisitions.", lit={2021: r"Cunningham, \ Ederer and Ma"},
             scale=("firm",), horizon=("a decade",))
        self.numbers()
        self.evidence()

    def numbers(self):
        K = load("killer")
        tag = published_tag(tables.INNOVATION.tag, corner=DR, font_size=11)
        with self.voiceover(
            f"Here is the logic in numbers. <bookmark mark='a'/> A start-up has a promising drug that would compete "
            f"with an incumbent's best seller. Developing it costs {K['cost']:.0f}. <bookmark mark='b'/> On its own, "
            f"the start-up would earn {K['pi_duo']:.0f} in competition, more than the cost, so it would develop the "
            f"drug. <bookmark mark='c'/> The incumbent earns {K['pi_one']:.0f} today. Owning both drugs, it would "
            f"earn {K['pi_two']:.0f}: the new drug mostly steals its own sales, adding only "
            f"{K['pi_two'] - K['pi_one']:.0f}. <bookmark mark='d'/> So if the incumbent buys the start-up, the "
            "project is shelved. <bookmark mark='e'/> And the incumbent will gladly buy: keeping its monopoly is "
            f"worth up to {K['pay_up_to']:.0f} to it, far more than the project is worth to the start-up. Patients "
            "lose a drug that would have been made."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.vial(1.8), D.factory(2.4), D.gavel(1.8), buff=0.9), r"a killer acquisition, in numbers", E.ACCENT),
                B.Panel(B.row(B.named(D.vial(1.8), r"the start-up's drug", FIRM2, 46), label(rf"costs {K['cost']:.0f}", font_size=110, color=LOSS), buff=1.0), r"it would rival the best seller", FIRM2),
                B.Panel(B.bars([(K["pi_duo"], f"{K['pi_duo']:.0f}", r"it would earn", GAIN), (K["cost"], f"{K['cost']:.0f}", r"it would cost", LOSS)], width=1.8, buff=2.8), r"on its own: worth making", GAIN),
                B.Panel(B.bars([(K["pi_one"], f"{K['pi_one']:.0f}", r"one drug", GREY_B), (K["pi_two"], f"{K['pi_two']:.0f}", r"both drugs", MONO)], width=1.8, buff=2.8), rf"to the incumbent, the second adds only {K['pi_two'] - K['pi_one']:.0f}", MONO),
                B.Panel(B.row(D.factory(2.2), B.arrow(), B.crossed(D.vial(1.8)), B.pic("lock", 1.5), buff=0.8), rf"bought, it's shelved: {K['pi_two'] - K['pi_one']:.0f} won't pay for {K['cost']:.0f}", LOSS),
                B.Panel(B.row(B.bars([(K["pay_up_to"], rf"up to {K['pay_up_to']:.0f}", r"worth to the buyer", MONO), (K["entrant_gain"], f"{K['entrant_gain']:.0f}", r"worth to the maker", FIRM2)], width=1.5, buff=2.6), D.person(2.0, color=LOSS), buff=1.0, edge=DOWN), r"so it buys, and patients lose a drug", LOSS),
            ], tag=tag)
        self.clear_scene()

    def evidence(self):
        cards = point_cards([
            (r"the data", r"thousands of drug \\ projects, \ before and \\ after acquisitions", BUS, "pill_bottle"),
            (r"the finding", r"projects bought by an \\ incumbent with an \\ overlapping drug are \\ markedly less "
                             r"likely \\ to be developed", LOSS, "decay"),
            (r"the signs", r"many such deals fall \\ just below the size \\ that must be reported \\ to the "
                           r"agencies", FIRM1, "ruler"),
            (r"for policy", r"review of small deals, \\ and of what the \\ target was working on", GAIN, "clipboard"),
        ], width=12.8, cols=4, font_size=17, fill=5.3).move_to(DOWN * 0.1)
        head = label(r"Cunningham, \ Ederer and Ma \ (2021)", font_size=28, color=E.ACCENT).to_edge(UP, buff=0.6)
        tag = published_tag(tables.INNOVATION.tag, corner=DR, font_size=11)
        with self.voiceover(
            "Colleen Cunningham, Florian Ederer and Song Ma went looking for this in pharmaceuticals. "
            "<bookmark mark='a'/> They followed thousands of drug projects before and after their developers were "
            "acquired. <bookmark mark='b'/> Projects bought by an incumbent that already sold an overlapping drug "
            "were markedly less likely to be developed further than other acquired projects. "
            "<bookmark mark='c'/> And such deals cluster just below the size at which a merger must be reported to "
            "the American agencies, where they escape review. <bookmark mark='d'/> The policy question that "
            "followed is whether small deals, and what the target was working on, deserve a closer look."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
