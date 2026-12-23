from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ63.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ supply-chain and systemic risk", r"Who maps these networks, \ and what do "
             r"they do with the map?", "Chapter fourteen. In practice: supply-chain and systemic risk.",
             scale=("firm", "nation"), horizon=("a year",))
        self.jobs()
        self.cautions()

    def jobs(self):
        cards = point_cards([
            (r"supply-chain risk", r"mapping suppliers beyond the first tier; \ a second source or a stock of the "
             r"specific parts, \ chapter six's lesson", SEED, "magnifier"),
            (r"systemic risk", r"central banks and supervisors: \ who owes whom, \ stress tests that let losses "
             r"travel, \ the clearing houses of chapter eight", BANK, "bank_building"),
            (r"seeding and targeting", r"public-health campaigns, \ marketing and microfinance: \ whom to tell "
             r"first, \ chapter ten", PEOPLE, "syringe"),
            (r"planning and policy", r"input-output tables for disasters, \ sanctions and choke points: \ which "
             r"input nobody can replace", LINK, "table"),
        ], width=12.6, cols=2, font_size=20, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"where network economics is used", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Where is this used? <bookmark mark='a'/> In supply-chain risk. After 2011, manufacturers that had "
            "known only their direct suppliers began mapping the suppliers behind them, and for specific parts "
            "they keep a second source or a stock, which is chapter six's lesson. <bookmark mark='b'/> In systemic "
            "risk: central banks and supervisors collect who owes whom, run stress tests in which losses travel "
            "between banks, and oversee the clearing houses at the centre of the derivatives network. <bookmark "
            "mark='c'/> In seeding: public-health campaigns, marketing and microfinance choose whom to tell first. "
            "<bookmark mark='d'/> And in policy: governments use input-output tables to plan for disasters, and, "
            "as Part sixty-six will show, to find the inputs their rivals cannot replace."
        ) as vo:
            self.play(FadeIn(head))
            for k, mk in enumerate("abcd"):
                vo.wait_until(mk)
                self.play(FadeIn(cards.cards[k], shift=UP * 0.1))
        self.clear_scene()

    def cautions(self):
        with self.voiceover(
            "And three cautions this part teaches. <bookmark mark='a'/> Sales first: to a first approximation, a "
            "sector matters by its sales, however central it looks in a picture of the network. <bookmark "
            "mark='b'/> Then ask what cannot be replaced: a large shock to an essential input costs more than its "
            "sales, and more the longer the chain cannot adjust. <bookmark mark='c'/> And linked is not "
            "contagious. Friends, banks and trading partners resemble each other for many reasons; showing that "
            "something travels along the links takes a design: a disaster, a randomized suggestion, a natural "
            "experiment."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[B.note_(str(k), E.ACCENT, 110, 2.0) for k in range(1, 4)], buff=0.8), r"three cautions", E.ACCENT),
                B.Panel(B.row(B.named(B.coins(8, 2.4), r"its sales", GDP, 48), label(r"not", font_size=64), B.named(Dot(radius=0.4, color=NODE), r"its place on the map", GREY_A, 48), buff=1.0), r"1. sales first", GDP),
                B.Panel(B.row(D.gear(0.95), B.crossed(D.gear(0.95).set_opacity(0.45)), B.pic("hourglass", 1.8), B.coins(9, 2.6, color=COST), buff=0.8), r"2. then: what can't be replaced, and for how long?", COST),
                B.Panel(B.row(B.people(3, PEOPLE, 1.4), label(r"$\neq$", font_size=130), B.pic("cell_virus", 1.7), B.pic("dice", 1.5), buff=0.8), r"3. linked isn't contagious. show it by design", PEOPLE),
            ])
        self.clear_scene()
