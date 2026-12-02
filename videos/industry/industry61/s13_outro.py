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
             "So why does the same industry look so different from one country to the next? <bookmark mark='a'/> Because "
             "the same furnace sits inside different rule books. <bookmark mark='b'/> Where the money comes from, how workers "
             "are treated, who may build and what the state wants decide what gets built, and who carries the slumps. "
             "<bookmark mark='c'/> Cheap capital and no exit build capacity rather than profit. <bookmark mark='d'/> States "
             "can build industries on purpose, as Korea's did; whether it was worth the cost is harder to judge. "
             "<bookmark mark='e'/> And while incomes converge, the rule books do not.",
             base=[head("Same furnace, different countries")], steps=list(g))

    def numbers(self):
        H, C = R["hook"], R["converge"]
        c1 = stat_cards([(f"{H['share25']:.0f}%", "of the world's steel made in China, 2025", CN),
                         (f"{H['india25']:.0f}m", "tonnes made in India, second in the world", IN),
                         (f"{get('de61.montan')}", "seats on a German steel company's board, five of them workers'", DE)],
                        y=1.1, size=30, span=12.4)
        c2 = stat_cards([(f"{C['korea']['r90']:.0f}% → {C['korea']['r25']:.0f}%", "Korea's income against America's, 1990 → 2025", KR),
                         (bn(get("x61.ev"), 1), "what Nippon Steel paid for U. S. Steel, with debt", JP)], y=-1.3, size=30, span=10.0)
        src = source("worldsteel; World Bank; Montan-Mitbestimmungsgesetz; Nippon Steel and U. S. Steel", size=12)
        beat(self,
             f"Five numbers to keep. <bookmark mark='a'/> {H['share25']:.0f} per cent of the world's steel made in China. "
             f"<bookmark mark='b'/> {H['india25']:.0f} million tonnes made in India, now second. <bookmark mark='c'/> Eleven "
             "seats on a German steel company's board, five of them chosen by the workers' side. <bookmark mark='d'/> Korea's "
             f"income, from {C['korea']['r90']:.0f} to {C['korea']['r25']:.0f} per cent of America's. <bookmark mark='e'/> And "
             f"{get('x61.ev'):.1f} billion dollars for U. S. Steel, from Japan.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.blast_furnace(2.2).move_to([-4.0, 0.2, 0])
        b = draw.coil(0.8).move_to([0, -0.1, 0])
        c = draw.ibeam(1.6).move_to([4.0, 0.0, 0])
        nxt = tx("Next: Act XI, The Job. Part 62, The Analyst", 26, NEW, bold=True).move_to([0, -2.7, 0])
        fit(nxt)
        with self.voiceover("A blast furnace, a coil and a beam: the same steel everywhere, made under different rules. Next, "
                            "the last act begins: the jobs of the people who study industries, starting with the analyst."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
