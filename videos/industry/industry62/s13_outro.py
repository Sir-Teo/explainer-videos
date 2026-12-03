from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("a few hundred thousand people analyse companies; who pays them differs", CASH),
                 ("the craft: filings, data, people, a model, a forecast, a score", NEW),
                 ("public data and the filings together beat either alone", BOTH),
                 ("the law protects digging, not leaks", DEAD),
                 ("machines speed the work; the rules of evidence matter more", CORE)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for m in g:
            fit(m)
        beat(self,
             "So who is paid to understand industries, and how do they do it? <bookmark mark='a'/> A few hundred thousand "
             "people in America analyse companies for banks and funds, with many more consultants and researchers beside "
             "them, told apart mostly by who pays them. <bookmark mark='b'/> They share one craft: read the filings and the "
             "public data, talk to the people around the company, build a model, write down a forecast, and score it. "
             "<bookmark mark='c'/> On The Home Depot, public data and the filings together beat either alone. "
             "<bookmark mark='d'/> The law protects the digging, not the leak. <bookmark mark='e'/> And machines make the "
             "work faster, which makes the rules of evidence matter more.",
             base=[head("One craft")], steps=list(g))

    def numbers(self):
        U, S = R["run"], R["run"]["scores"]
        c1 = stat_cards([(f"{S['drift']['mae']:.1f}%", f"average miss, the data and the filings, {S['drift']['n']} quarters", BOTH),
                         (f"{S['naive']['mae']:.1f}%", "the filings alone", NAIVE),
                         (f"${get('gs62.total'):.1f}bn", "the 2003 research settlement", CASH)], y=1.1, size=30, span=12.4)
        c2 = stat_cards([(f"{100 * R['scoring']['coverage']:.0f}%", "how often an '80%' range held", DEAD),
                         (f"{R['scoring']['n_ours']}", "our own calls, due from 2027", NEW)], y=-1.3, size=30, span=9.0)
        src = source("the Works; SEC press release 2003-54; explainer/industry/calls.py", size=12)
        beat(self,
             f"Five numbers from this film. <bookmark mark='a'/> {S['drift']['mae']:.1f} per cent: the average miss of a "
             f"forecast built from public data and the filings together, <bookmark mark='b'/> against "
             f"{S['naive']['mae']:.1f} from the filings alone. <bookmark mark='c'/> About {get('gs62.total'):.1f} billion "
             f"dollars: what ten firms paid in 2003 for research bent by banking. <bookmark mark='d'/> "
             f"{100 * R['scoring']['coverage']:.0f} per cent: how often an eighty per cent range really held. "
             f"<bookmark mark='e'/> And {R['scoring']['n_ours']}: our own calls, waiting to be scored.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = VGroup(*[draw.folder(1.1, color=c) for c in (NEW, CORE, CASH, LIVE)]).arrange_in_grid(2, 2, buff=0.25)
        a.move_to([-4.3, 0.4, 0])
        b = draw.slide(2.8, title="Strong, durable growth").move_to([0.0, 0.4, 0])
        c = draw.magnifier(0.7).move_to([4.3, 0.4, 0])
        nxt = tx("Next: Part 63, Due Diligence", 26, NEW, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("Now give the same craft a deadline. <bookmark mark='a'/> A company is for sale, and its "
                            "owners' bankers open a data room: folders of accounts, contracts and customer lists. "
                            "<bookmark mark='b'/> They hand the buyer a presentation in which every chart rises to the "
                            "right. <bookmark mark='c'/> The buyer has about six weeks to decide what the company is worth, "
                            "and to find what the presentation leaves out. Where would you look first? Next time: due "
                            "diligence.") as vo:
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in a], lag_ratio=0.25), run_time=1.2)
            vo.wait_until("b")
            self.play(FadeIn(b, shift=UP * 0.2), run_time=1.0)
            vo.wait_until("c")
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
