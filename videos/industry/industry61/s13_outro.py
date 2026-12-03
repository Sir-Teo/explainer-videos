from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("the same furnace sits inside different rule books", NEW),
                 ("money, workers, entry and the state shape what gets built", CASH),
                 ("cheap capital and no exit build capacity, not profit", JP),
                 ("states can build industries on purpose; the cost is harder to judge", KR),
                 ("incomes converge; institutions do not", OLD)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "Back to the letter in Pittsburgh. Why would an American president hold a share in a steel company, and why "
             "does the same industry look so different from one country to the next? <bookmark mark='a'/> Because the same "
             "furnace sits inside different rule books, and a rule book can travel. <bookmark mark='b'/> Where the money "
             "comes from, how workers are treated, who may build and what the state wants decide what gets built, at what "
             "price, and who carries the slumps. <bookmark mark='c'/> Cheap capital and no exit build capacity rather than "
             "profit. <bookmark mark='d'/> States can build industries on purpose, as Korea's did; whether it was worth "
             "the cost is harder to judge. <bookmark mark='e'/> And while incomes converge, the rule books do not. Even "
             "America, it turns out, keeps a page of someone else's.",
             base=[head("Same furnace, different countries")], steps=list(g))

    def numbers(self):
        H, C = R["hook"], R["converge"]
        c1 = stat_cards([(f"{H['share25']:.0f}%", "of the world's steel made in China, 2025", CN),
                         (f"{get('de61.montan')}", "seats on a German steel company's board, five of them workers'", DE)],
                        y=1.1, size=30, span=10.0)
        c2 = stat_cards([(f"{C['korea']['r90']:.0f}% → {C['korea']['r25']:.0f}%", "Korea's income against America's, 1990 → 2025", KR),
                         (f"{get('x61.golden'):.0f}", "golden share in U. S. Steel, held by the American government", US)],
                        y=-1.3, size=30, span=10.0)
        src = source("worldsteel; Montan-Mitbestimmungsgesetz; World Bank; U. S. Steel, Form 8-K of 18 June 2025", size=12)
        beat(self,
             "Four things to keep. <bookmark mark='a'/> More than half the world's steel is made in one country. "
             "<bookmark mark='b'/> On a German steel company's board, the workers' side has as many seats as the owners'. "
             "<bookmark mark='c'/> Korea, whose state founded its steelmaker, went from a third of America's income to "
             "almost three-quarters. <bookmark mark='d'/> And America's government now holds one share in U. S. Steel, "
             "and with it a say.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.blast_furnace(2.2).move_to([-4.2, 0.2, 0])
        b = draw.research_report(1.6, rating="?").move_to([0.2, 0.3, 0])
        c = draw.magnifier(0.7).move_to([3.8, 0.4, 0])
        nxt = tx("Next: Act XI, The Job. Part 62, The Analyst", 26, NEW, bold=True).move_to([0, -2.7, 0])
        fit(nxt)
        with self.voiceover("One last question from Pittsburgh. Nippon Steel offered fifty-five dollars a share for U. S. "
                            "Steel. Was that too much? Someone at the buyer had to decide, and someone on the other side, "
                            "and thousands of investors in between, each with a model of what a steel company is worth. "
                            "People are paid to understand industries well enough to put a price on them and to say what "
                            "next quarter will bring. Who are they, how do they actually work, and are they any good at it? "
                            "Next time, the last act begins, with the analyst."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
