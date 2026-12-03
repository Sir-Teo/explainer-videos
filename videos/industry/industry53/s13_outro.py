from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("its costs are people; its partners keep what is left", ASSOC),
                 ("profit per partner = margin x rate x utilization x leverage", PARTNER),
                 ("up or out: many hired, few promoted, a large prize", TRAINEE),
                 ("the people who could leave own the firm", PROFIT),
                 ("and whoever sets the price keeps the saving from software", CLIENT)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "Back to the partners finding out what their year was worth. So how does a firm with no assets but its people make its partners rich? <bookmark mark='a'/> Its costs are people "
             "and their desks, and its partners keep what is left. <bookmark mark='b'/> Their profit is margin, times rate, times "
             "utilization, times leverage: how many busy people each partner commands. <bookmark mark='c'/> It hires many, "
             "promotes few, and the large prize keeps the juniors running. <bookmark mark='d'/> The people who could walk out own "
             "it, and bear its swings. <bookmark mark='e'/> And as software takes over the juniors' work, whoever sets the price "
             "keeps the saving.",
             base=[head("A partnership of people")], steps=list(g))

    def numbers(self):
        H, F, A, C = R["hook"], R["fee"], R["audit"], R["called"]
        c1 = stat_cards([(f"£{H['per_member']:.2f}m", "average profit per member, Clifford Chance", PARTNER),
                         (f"{F['leverage']:.1f}", "lawyers per partner there", ASSOC),
                         (f"{A['big_share']:.0f}%", "of $1bn+ US companies audited by the Big Four", AUDIT)], y=1.1, size=30, span=12.4)
        c2 = stat_cards([(f"{R['levers']['legal96']:.1f}x", "lawyers' prices since 1996", CLIENT),
                         (f"{C['para25'] / 1000:.0f}k", "paralegals in 2025, a '94%' job", TRAINEE)], y=-1.3, size=30, span=9.6)
        src = source("Clifford Chance LLP accounts; PCAOB Form AP; BLS via FRED; BLS OEWS; Frey and Osborne (2013)", size=12)
        beat(self,
             f"Five numbers to keep. <bookmark mark='a'/> {H['per_member']:.2f} million pounds a year for the average member of "
             f"a top law firm, <bookmark mark='b'/> with about {F['leverage']:.0f} lawyers below each partner. "
             f"<bookmark mark='c'/> {A['big_share']:.0f} per cent of America's billion-dollar companies audited by four networks. "
             f"<bookmark mark='d'/> Lawyers' prices up {R['levers']['legal96']:.1f} times since 1996. <bookmark mark='e'/> And "
             f"{C['para25'] / 1000:.0f} thousand paralegals, in a job once given a ninety-four per cent chance of being automated.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.briefcase(2.2).move_to([-4.2, 0.3, 0])
        b = draw.scales(2.2).move_to([0, 0.4, 0])
        c = draw.billing_clock(2.0, fraction=0.1).move_to([4.2, 0.3, 0])
        nxt = tx("Next: Part 54, Outsourcing and Staffing", 26, STOCK, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("A briefcase, the scales and the clock: judgement sold by the hour. Next time, the firms that sell "
                            "other people's hours across borders and by the week: outsourcing and staffing."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
