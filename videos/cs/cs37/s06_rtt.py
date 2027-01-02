from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs37.common import (ACKC, DATA, HEAD, KERN, LAM, NO, PART, SEG, YES, axes, grid_table, load,
                                   seq_diagram, trace)


class Rtt(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.samples()
        self.estimators()

    def way_in(self):
        with self.voiceover(
            "One of your friends always answers within a minute. After ten, you wonder if your message got lost. "
            "<bookmark mark='a'/> Another takes anything from an hour to two days. Ten minutes means nothing. "
            "<bookmark mark='b'/> You learnt those limits from how long each friend usually takes, and how much "
            "it varies. <bookmark mark='c'/> A computer has to learn the same about a road it can't see."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("phone + clock"), r"usually within a minute"),
                B.Panel(picture("phone + calendar"), r"an hour, or two days"),
                B.Panel(B.row(VGroup(*[Dot(RIGHT * x, radius=0.13, color='#4CD98A') for x in (0, .18, .3, .45, .2)]), B.say_('vs', WHITE, 60), VGroup(*[Dot(RIGHT * x, radius=0.13, color='#FFD166') for x in (0, .9, 1.5, 2.7, 3.8)]), buff=0.9), r"how long, and how scattered"),
                B.Panel(picture("laptop > ?"), r"a road it can't see"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Timers that learn", r"How long should a sender wait before resending?", lit=(1981, 1988), extra=((1981, r"RFC 793: \ $\beta \cdot$ SRTT"),
                                                     (1987, r"Karn and Partridge"), (1988, r"Jacobson and Karels")), part=PART, said="Chapter five. Timers that learn.")

    def samples(self):
        r = load("rtt")
        head = label(r"Round trips are not constant", font_size=36).to_edge(UP, buff=0.3)
        pts = r["samples"]
        t0 = pts[0][0]
        g = axes([0, 40, 5], [0, 0.4, 0.1], x_length=10.5, y_length=4.2, x_label=r"seconds",
                 y_label=r"measured round trip", xticks=range(0, 41, 5), yticks=(0.1, 0.2, 0.3, 0.4),
                 fy=lambda v: f"{v * 1000:.0f} ms").move_to(DOWN * 0.4)
        ax = g.ax
        dots = VGroup(*[Dot(ax.c2p(t, y), radius=0.03, color=SEG) for t, y in pts])
        base = DashedLine(ax.c2p(0, 0.108), ax.c2p(40, 0.108), color=GREY_B, dash_length=0.1)
        bl = label(r"propagation: \ 108 ms", font_size=17, color=GREY_B).next_to(ax.c2p(40, 0.108), DOWN,
                                                                               buff=0.08).shift(LEFT * 1.1)
        foot = label(rf"one flow among six sharing a 20 Mb/s bottleneck: \ {r['n'] + 1} samples from "
                     rf"{r['min'] * 1000:.0f} to {r['max'] * 1000:.0f} ms", font_size=20, color=GREY_A).to_edge(
            DOWN, buff=0.25)
        with self.voiceover(
            "A sender that retransmits must decide how long to wait. Too short, and it resends packets that were "
            "only delayed, adding traffic to a network that is already slow. Too long, and every loss costs a long "
            "silence. <bookmark mark='a'/> The right wait depends on the round trip, and the round trip is not a "
            "constant. Here is one flow from San Francisco to Frankfurt, sharing a bottleneck with five others that "
            "join over time. Its round trips start at the hundred and eight milliseconds of light in fibre and "
            "climb, as queues build, past three hundred. The timer must learn this, from samples, as it goes."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g), Create(base), FadeIn(bl))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.004), run_time=3)
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()
        _ = t0

    def estimators(self):
        self.ask(r"Round trips vary a lot. \\ A good timeout waits...", [r"a fixed multiple of the mean",
                 r"the mean plus four deviations"], 1,
                 say="Round-trip times vary a lot from packet to packet. How long should a retransmission timer wait?",
                 reveal="The smoothed mean plus four times the mean deviation: Jacobson and Karels.")
        r = load("rtt")
        head = label(r"Two estimators", font_size=36).to_edge(UP, buff=0.3)
        eqs = VGroup(
            MathTex(r"\text{RFC 793:}\quad \text{SRTT} \leftarrow \tfrac78\,\text{SRTT} + \tfrac18 R, \qquad "
                    r"\text{RTO} = \beta\cdot\text{SRTT}", font_size=30, color=KERN),
            MathTex(r"\text{Jacobson:}\quad \text{RTTVAR} \leftarrow \tfrac34\,\text{RTTVAR} + \tfrac14 |\text{SRTT} "
                    r"- R|, \qquad \text{RTO} = \text{SRTT} + 4\,\text{RTTVAR}", font_size=30, color=YES),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).next_to(head, DOWN, buff=0.3)
        for e in eqs:
            if e.width > 12.8:
                e.width = 12.8
        pts = r["samples"]
        g = axes([0, 40, 10], [0, 0.8, 0.2], x_length=7.2, y_length=3.4, x_label=r"seconds",
                 xticks=range(0, 41, 10), yticks=(0.2, 0.4, 0.6, 0.8), fy=lambda v: f"{v * 1000:.0f} ms").move_to(
            [-2.6, -1.6, 0])
        ax = g.ax
        dots = VGroup(*[Dot(ax.c2p(t, y), radius=0.025, color=SEG) for t, y in pts])
        ts = [p[0] for p in pts[1:]]
        tr2 = trace(ax, list(zip(ts, r["rfc793_2.0"]["trace"])), KERN, width=2)
        trj = trace(ax, list(zip(ts, r["jacobson"]["trace"])), YES, width=2)
        rows = [[r"$\beta = 1.3$", f"{r['rfc793_1.3']['spurious']}", f"{r['rfc793_1.3']['mean'] * 1000:.0f} ms"],
                [r"$\beta = 2$", f"{r['rfc793_2.0']['spurious']}", f"{r['rfc793_2.0']['mean'] * 1000:.0f} ms"],
                [r"Jacobson", f"{r['jacobson']['spurious']}", f"{r['jacobson']['mean'] * 1000:.0f} ms"]]
        tab = grid_table([r"timer", r"would fire early", r"mean wait"], rows, widths=[1.8, 2.2, 1.8], row_h=0.42,
                         font_size=19, mono_cols=())
        tab.move_to([3.9, -0.9, 0])
        for k, c in ((1, NO), (2, KERN), (3, YES)):
            for j in range(3):
                tab.cells[k][j].set_color(c)
        foot = wrapped_label(rf"mean round trip {r['mean_rtt'] * 1000:.0f} ms. \ A fixed multiple is either "
                             r"trigger-happy or slow; \ tracking the \textit{variation} is both safe and quick", 5.6,
                             font_size=19, color=WHITE).move_to([3.9, -2.6, 0])
        with self.voiceover(
            
            "The first TCP kept a running average of the round trips, and waited a fixed multiple of it, called "
            "beta, between one point three and two. <bookmark mark='a'/> In 1988 Van Jacobson and Mike Karels "
            "also tracked how far each sample strays from that average. They waited the average plus four of "
            "those deviations. <bookmark mark='b'/> Here are both timers on our samples. Twice the average stays "
            "far above them, all the time. Jacobson's hugs them when they're steady, and opens up when they "
            "swing. <bookmark mark='c'/> Now count the samples that arrived after the timer would have fired. "
            "Each is a needless retransmission. With beta at one point three there are fifteen. With beta at two "
            "there are none, but it waits almost half a second, on average, before it repairs a real loss. "
            "Jacobson's timer fires early once, and waits a third less. Measuring the variation makes a timer "
            "both safe and quick, and every TCP today still does it this way."
        ) as vo:
            self.play(FadeIn(head), FadeIn(eqs[0]))
            vo.wait_until("a")
            self.play(FadeIn(eqs[1]))
            vo.wait_until("b")
            self.play(FadeIn(g), FadeIn(dots))
            self.play(Create(tr2), run_time=1.5)
            self.play(Create(trj), run_time=1.5)
            vo.wait_until("c")
            self.play(FadeIn(tab), FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()



_ = (DATA, HEAD, LAM)
