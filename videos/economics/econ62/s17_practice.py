from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ62.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 15, r"In practice: \ strategy, \ finance, \ people analytics", r"Where does this economics get "
             r"used, \ and by whom?", "Chapter fifteen. In practice: strategy, finance, people analytics.",
             scale=("firm",), horizon=("a year",))
        self.jobs()
        self.cautions()

    def jobs(self):
        cards = point_cards([
            (r"strategy and operations", r"consultants and in-house teams who find chapter four's practices, \ "
             r"benchmark plants and run the turnaround", MGR, "clipboard"),
            (r"corporate finance", r"valuing projects and acquisitions, \ choosing debt, \ chapter seven and "
             r"chapter thirteen's work", FIN, "calculator"),
            (r"people analytics", r"hiring, \ pay and promotion measured with the firm's own data, \ and tested "
             r"where possible", WORK, "p5"),
            (r"boards and investors", r"setting executive pay, \ watching managers, \ private equity's operating "
             r"partners", OWN, "round_table"),
        ], width=12.6, cols=2, font_size=20, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"where the economics of the firm is used", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Where is this economics used? <bookmark mark='a'/> In strategy and operations, by consultants and "
            "in-house teams who find and install chapter four's practices. <bookmark mark='b'/> In corporate "
            "finance, valuing projects and acquisitions and choosing how much to borrow. <bookmark mark='c'/> In "
            "people analytics: hiring, pay and promotion measured with the firm's own records, and tested where "
            "possible, as Part sixty-one's platforms test their prices. <bookmark mark='d'/> And by boards and "
            "investors who set executive pay and watch managers."
        ) as vo:
            self.play(FadeIn(head))
            for k, mk in enumerate("abcd"):
                vo.wait_until(mk)
                self.play(FadeIn(cards.cards[k], shift=UP * 0.1))
        self.clear_scene()

    def cautions(self):
        with self.voiceover(
            "And three cautions this part teaches. <bookmark mark='a'/> Correlation is not management's effect: "
            "well-run firms are more productive, but more productive firms can also afford to be well run, which "
            "is why chapter four needed an experiment. <bookmark mark='b'/> People respond to what is measured: "
            "piece rates raise what is counted, and promotion by sales picks sellers, not managers. <bookmark "
            "mark='c'/> And ask what was there before: buyouts, conglomerates and merger returns all need a "
            "comparison from before the event."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[B.note_(str(k), E.ACCENT, 110, 2.0) for k in range(1, 4)], buff=0.8), r"three cautions", E.ACCENT),
                B.Panel(B.row(B.named(D.person(1.9, color=MGR), r"well run", MGR, 48), VGroup(B.arrow(1.9), B.arrow(1.9).flip()).arrange(DOWN, buff=0.4), B.named(D.factory(1.9), r"productive", PLANT, 48), buff=0.9), r"1. which came first? it took an experiment", MGR),
                B.Panel(B.row(B.pic("gauge_face", 1.9), B.arrow(), B.many(lambda j: D.parcel(0.6), 6, 3, 0.12), B.crossed(D.person(1.7, color=MGR)), buff=0.8), r"2. you get what you count, not a good manager", WORK),
                B.Panel(B.row(B.named(D.factory(1.8), r"before", GREY_A, 48), B.pic("hourglass", 1.8), B.named(D.factory(1.8), r"after", COST, 48), D.magnifier(0.9), buff=0.8), r"3. what was there before the event?", COST),
            ])
        self.clear_scene()
