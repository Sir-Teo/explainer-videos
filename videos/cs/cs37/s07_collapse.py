from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs37.common import (CCC, DATA, HEAD, KERN, LAM, NO, PART, SEG, WIN, YES, axes, load, trace)


class Collapse(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.story()
        self.ours()
        self.jacobson()
        self.slow_start()

    def way_in(self):
        with self.voiceover(
            "The office printer is slow today. Your page doesn't come, so you press print again. <bookmark "
            "mark='a'/> So does everybody else. Now half the queue is copies. <bookmark mark='b'/> That makes the "
            "printer slower still, so people press print a third time. <bookmark mark='c'/> It has never worked "
            "harder, and nobody has their page. In 1986, that was the Internet."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.laptop(2.4), B.arrow(), VGroup(Rectangle(width=1.3, height=1.0, stroke_width=0, fill_color='#F4F1E8', fill_opacity=1).shift(UP * 0.9), RoundedRectangle(width=2.6, height=1.2, corner_radius=0.15, stroke_width=0, fill_color='#9AA5B1', fill_opacity=1), Rectangle(width=1.7, height=0.16, stroke_width=0, fill_color='#222B36', fill_opacity=1).shift(DOWN * 0.3), Circle(radius=0.09, stroke_width=0, fill_color='#4CD98A', fill_opacity=1).shift(RIGHT * 1.0 + UP * 0.3)), buff=0.6), r"you press print again"),
                B.Panel(B.row(pix.cells(['A','A','B','B','C','C'], side=1.2, size=56, lit=(1,3,5), hue='#FF7A7A')), r"half the queue is copies"),
                B.Panel(B.row(pix.cells(['A','A','A','B','B','B','C','C','C'], side=1.0, size=48, lit=(1,2,4,5,7,8), hue='#FF7A7A')), r"and then a third time"),
                B.Panel(B.row(VGroup(Rectangle(width=1.3, height=1.0, stroke_width=0, fill_color='#F4F1E8', fill_opacity=1).shift(UP * 0.9), RoundedRectangle(width=2.6, height=1.2, corner_radius=0.15, stroke_width=0, fill_color='#9AA5B1', fill_opacity=1), Rectangle(width=1.7, height=0.16, stroke_width=0, fill_color='#222B36', fill_opacity=1).shift(DOWN * 0.3), Circle(radius=0.09, stroke_width=0, fill_color='#4CD98A', fill_opacity=1).shift(RIGHT * 1.0 + UP * 0.3)), pix.cross(1.0), buff=0.9), r"flat out, and no pages"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Congestion collapse", r"What happens when everyone sends as fast as the receiver "
                            r"allows?", lit=(1984, 1988), extra=((1984, r"Nagle: \ congestion collapse"),
                                                                 (1986, r"October: \ 32 kb/s $\to$ 40 b/s"),
                                                                 (1988, r"Jacobson: \ Congestion Avoidance \\ and "
                                                                        r"Control")), part=PART, said="Chapter six. Congestion collapse.")

    def story(self):
        c = load("collapse")
        h = c["history"]
        head = label(r"October 1986", font_size=36).to_edge(UP, buff=0.3)
        lbl = Dot([-4.0, 1.0, 0], radius=0.12, color=HEAD)
        ucb = Dot([4.0, 1.0, 0], radius=0.12, color=DATA)
        ll = label(r"Lawrence Berkeley Lab", font_size=20, color=HEAD).next_to(lbl, UP, buff=0.12)
        ul = label(r"UC Berkeley", font_size=20, color=DATA).next_to(ucb, UP, buff=0.12)
        link = Line(lbl.get_center(), ucb.get_center(), color=GREY_C, stroke_width=3)
        dist = label(r"400 yards, \ three hops", font_size=18, color=GREY_B).next_to(link, DOWN, buff=0.12)
        before = label(rf"normal: \ {h['before_bps'] // 1000} kb/s", font_size=28, color=YES).move_to([-2.4, -0.8, 0])
        after = label(rf"October 1986: \ {h['after_bps']} b/s", font_size=28, color=NO).move_to([2.4, -0.8, 0])
        ratio = label(r"a thousandfold drop, \ with every link busy", font_size=24, color=WHITE).move_to([0, -1.8, 0])
        why = wrapped_label(r"every TCP sent a full window as fast as the receiver allowed; \ queues overflowed; \ "
                            r"timers, \ blind to queueing, \ fired; \ the links filled with \textbf{copies} of "
                            r"packets that were not lost", 12.4, font_size=21, color=KERN).to_edge(DOWN, buff=0.4)
        packets = VGroup(*[Square(0.26, stroke_width=0, fill_color=DATA, fill_opacity=1).move_to([-3.6 + 0.4235 * k, 1.0, 0])
                           for k in range(18)])
        first, rest = packets[::3], VGroup(*[p for k, p in enumerate(packets) if k % 3])
        with self.voiceover(
            "Back to Berkeley. In October 1986, the link between the Lawrence Berkeley Laboratory and the University of California "
            "at Berkeley, four hundred yards and three routers apart, normally carried thirty-two kilobits a "
            "second. <bookmark mark='a'/> Then, for days, it carried forty bits a second. A thousandfold drop, and "
            "the links were not idle: they were completely busy. <bookmark mark='b'/> Every TCP of the time sent a "
            "full window as fast as the receiver allowed, with no thought for the network in between. Queues in the "
            "routers overflowed and dropped packets. Retransmission timers, which did not account for time spent "
            "waiting in queues, fired for packets that were only delayed. And the links filled with copies of "
            "packets that had not been lost, each one making the queues longer and the next timeouts more likely. "
            "John Nagle had predicted this, and named it, two years earlier: congestion collapse."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lbl), FadeIn(ucb), FadeIn(ll), FadeIn(ul), Create(link), FadeIn(dist))
            self.play(FadeIn(before))
            vo.wait_until("a")
            self.play(FadeIn(after), FadeIn(ratio))
            vo.wait_until("b")
            self.play(FadeIn(why), LaggedStart(*[FadeIn(p, shift=RIGHT * 0.3) for p in first], lag_ratio=0.2))
            vo.wait_until("Queues in the routers")
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in rest], lag_ratio=0.12), run_time=2.0)
            vo.wait_until("And the links filled")
            self.play(LaggedStart(*[p.animate.set_fill(NO) for p in rest], lag_ratio=0.12), run_time=2.0)
        self.wait(0.4)
        self.clear_scene()

    def ours(self):
        self.ask(r"Four senders retransmit on timeouts, never backing off. \\ As load grows, goodput...",
                 [r"levels off", r"collapses"], 1,
                 say="Four senders share a link and retransmit on every timeout, without ever slowing down. As load grows, what happens to useful throughput?",
                 reveal="It collapses: the link fills with copies of packets that will be dropped.")
        c = load("collapse")
        head = label(r"1986 in miniature", font_size=36).to_edge(UP, buff=0.3)
        rows = c["rows"]
        g = axes([2, 8, 1], [0, 2.1, 0.5], x_length=7.4, y_length=4.0, x_label=r"total window offered \ (packets, "
                 r"log scale)", y_label=r"goodput: \ new data delivered, \ Mb/s",
                 xticks=range(3, 8), yticks=(0.5, 1.0, 1.5, 2.0), fx=lambda v: f"{2 ** int(v)}",
                 fy=lambda v: f"{v:.1f}").move_to([-2.4, -0.5, 0])
        ax = g.ax
        X = [math.log2(r["offered"]) for r in rows]
        fx = VGroup(trace(ax, [(x, r["fixed"]) for x, r in zip(X, rows)], NO, width=3.2),
                    *[Dot(ax.c2p(x, r["fixed"]), radius=0.06, color=NO) for x, r in zip(X, rows)])
        rn = VGroup(trace(ax, [(x, r["reno"]) for x, r in zip(X, rows)], CCC["reno"], width=3.2),
                    *[Dot(ax.c2p(x, r["reno"]), radius=0.06, color=CCC["reno"]) for x, r in zip(X, rows)])
        limit = c["pipe"] * (1 + (c["rto"] - 0.1) / 0.1)       # queueing beyond this outlasts the timer
        pl = DashedLine(ax.c2p(math.log2(limit), 0), ax.c2p(math.log2(limit), 2.05), color=GREY_B, dash_length=0.1)
        pll = label(r"queueing delay $>$ timer $-$ RTT", font_size=16, color=GREY_B).next_to(pl, UP, buff=0.05)
        cliff = next(r for r in rows if r["fixed"] < 1.5 and r["offered"] > 24)
        side = VGroup(
            wrapped_label(r"four flows share a 2 Mb/s link: \ 100 ms round trips, \ a 30-packet queue", 5.0,
                          font_size=19, color=GREY_A),
            wrapped_label(r"\textbf{1986 TCP}: \ a fixed window, \ a fixed timer of 200 ms, \ resend everything on "
                          r"timeout", 5.0, font_size=19, color=NO),
            wrapped_label(rf"past the cliff, \ goodput falls to {cliff['fixed']:.2f} Mb/s while the link stays "
                          rf"{cliff['fixed_util'] * 100:.1f}\% busy: \ {cliff['fixed_retx']:,} retransmissions in a "
                          rf"minute", 5.0, font_size=19, color=WHITE),
            wrapped_label(rf"\textbf{{Jacobson's TCP}} \ (Reno): \ {rows[-1]['reno']:.2f} Mb/s at every load", 5.0,
                          font_size=19, color=CCC["reno"]),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24).move_to([4.3, -0.3, 0])
        with self.voiceover(
            
            "We can make it happen. Four flows share a two-megabit link, with round trips of a hundred "
            "milliseconds and a queue of thirty packets. <bookmark mark='a'/> Each runs a TCP of 1986. The window "
            "is fixed, the timer is fixed at two hundred milliseconds, and on a timeout it resends everything "
            "outstanding. We raise the window and measure goodput: the new data that gets through. <bookmark "
            "mark='b'/> At first, goodput rises with the window. Then packets start to wait in the queue for "
            "longer than the timer allows. The timers fire, and copies join the queue behind the originals. "
            "<bookmark mark='c'/> Goodput falls off a cliff, to a little over one megabit. The link is almost "
            "perfectly busy, and the senders make eleven thousand retransmissions a minute, most of them for "
            "packets that were never lost. We lose half, not a thousandfold, because we have one hop and not "
            "three, and a gentler timer. <bookmark mark='d'/> Now give each sender Jacobson's TCP. Goodput is one "
            "point nine four megabits at every load: the whole link, minus headers."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(FadeIn(side[1]))
            vo.wait_until("b")
            self.play(Create(pl), FadeIn(pll))
            self.play(Create(fx), run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(Create(rn), FadeIn(side[3]))
        self.wait(0.4)
        self.clear_scene()

    def jacobson(self):
        self.wrong_idea(r"a lost packet means a bad link",
                        r"on the Internet, a loss almost always \\ means a full queue: congestion",
                        narration="A natural reading: when a packet is lost, the link must be noisy.",
                        right_narration="Wired links almost never corrupt packets. A loss almost always means a queue "
                                        "overflowed. Jacobson's insight was to treat every loss as a signal to slow down.")
        self.clear_scene()
        head = label(r"Jacobson's principle: \ conservation of packets", font_size=34).to_edge(UP, buff=0.3)
        pipe = RoundedRectangle(width=9.0, height=1.0, corner_radius=0.5, stroke_color=GREY_C, stroke_width=2)
        pipe.move_to([0, 1.5, 0])
        pk = VGroup(*[Square(0.4, stroke_width=0, fill_color=SEG, fill_opacity=0.85) for _ in range(9)])
        for i, p in enumerate(pk):
            p.move_to(pipe.get_left() + RIGHT * (0.6 + i * 0.97))
        pl = label(r"in equilibrium: \ a new packet enters only when an old one leaves", font_size=21,
                   color=WHITE).next_to(pipe, DOWN, buff=0.2)
        rules = VGroup(
            wrapped_label(r"\textbf{ACK clocking}: \ each ACK means a packet left the network, \ so send one more: \ "
                          r"the sender's pace becomes the bottleneck's", 12.4, font_size=21, color=YES),
            wrapped_label(r"\textbf{a better timer}: \ SRTT $+ 4$ RTTVAR, \ and Karn's backoff, \ so packets are "
                          r"not resent while they are only waiting", 12.4, font_size=21, color=LAM),
            wrapped_label(r"\textbf{a congestion window} \ \texttt{cwnd}: \ in flight $\le \min(\texttt{cwnd}, "
                          r"\text{receiver's window})$; \ a loss means a queue overflowed, \ so \textbf{halve} it; "
                          r"\ otherwise add one packet per round trip", 12.4, font_size=21, color=WIN),
            wrapped_label(r"\textbf{slow start}: \ reach equilibrium quickly, \ doubling from one packet", 12.4,
                          font_size=21, color=KERN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(pl, DOWN, buff=0.45)
        with self.voiceover(
            
            "Van Jacobson, at the Berkeley lab, and Mike Karels found the cause and published the cure in 1988. "
            "The idea is conservation. <bookmark mark='a'/> Once a connection is running smoothly, it should put "
            "a new packet in only when an old one has left. <bookmark mark='b'/> An ACK is the evidence that one "
            "has left, so each ACK releases one new packet. ACKs come back at the rate the bottleneck delivers, "
            "so the sender falls into step with it. <bookmark mark='c'/> That breaks if you resend packets that "
            "are still on their way: hence the timer of the last chapter. <bookmark mark='d'/> And how much "
            "should be in flight? A new variable, the congestion window, limits it. Where links are reliable, a "
            "lost packet almost always means that some queue overflowed. So a loss halves the window, and each "
            "round trip without one adds a packet. <bookmark mark='e'/> Last comes slow start, to get up to speed "
            "in the first place."
        ) as vo:
            self.play(FadeIn(head), Create(pipe))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(p) for p in pk], lag_ratio=0.1), FadeIn(pl))
            vo.wait_until("b")
            self.play(FadeIn(rules[0]))
            self.play(pk.animate.shift(RIGHT * 0.3), run_time=0.8)
            vo.wait_until("c")
            self.play(FadeIn(rules[1]))
            vo.wait_until("d")
            self.play(FadeIn(rules[2]))
            vo.wait_until("e")
            self.play(FadeIn(rules[3]))
        self.wait(0.4)
        self.clear_scene()

    def slow_start(self):
        s = load("sawtooth")
        head = label(r"Slow start, \ then the sawtooth", font_size=36).to_edge(UP, buff=0.3)
        g = axes([0, 20, 2], [0, 340, 80], x_length=10.5, y_length=4.2, x_label=r"seconds",
                 y_label=r"congestion window \ (packets)", xticks=range(0, 21, 2), yticks=(80, 160, 240, 320)).move_to(
            DOWN * 0.4)
        ax = g.ax
        tr = trace(ax, s["trace"], CCC["reno"], width=2.8, x_max=20)
        bdp = DashedLine(ax.c2p(0, s["bdp"]), ax.c2p(20, s["bdp"]), color=GREY_B, dash_length=0.1)
        full = DashedLine(ax.c2p(0, s["bdp"] + s["buffer"]), ax.c2p(20, s["bdp"] + s["buffer"]), color=NO,
                          dash_length=0.1)
        bl = label(r"the pipe: \ 83 packets", font_size=17, color=GREY_B).next_to(ax.c2p(20, s["bdp"]), DOWN,
                                                                                buff=0.06).shift(LEFT * 1.2)
        fl = label(r"pipe + buffer: \ a packet is dropped", font_size=17, color=NO).next_to(
            ax.c2p(20, s["bdp"] + s["buffer"]), UP, buff=0.06).shift(LEFT * 1.8)
        notes = VGroup(
            label(r"slow start: \ $+1$ per ACK, \ so the window \textbf{doubles} each round trip", font_size=19,
                  color=KERN),
            label(r"congestion avoidance: \ $+1/\texttt{cwnd}$ per ACK, \ so $+1$ per round trip; \ halve on loss",
                  font_size=19, color=CCC["reno"]),
            label(r"fast retransmit: \ three later ACKs mean a loss, \ no timeout needed", font_size=19,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(DOWN, buff=0.15)
        with self.voiceover(
            "Here is our Reno, alone on a ten-megabit link with a hundred-millisecond round trip, and a buffer as "
            "large as the pipe. <bookmark mark='a'/> Slow start is not slow: every ACK adds one packet to the "
            "window, so the window doubles each round trip, one, two, four, eight, until a queue overflows. "
            "<bookmark mark='b'/> From then on, congestion avoidance. Each ACK adds one over the window, so the "
            "window grows by one packet per round trip, a straight line, until the buffer overflows again and the "
            "window halves. <bookmark mark='c'/> And Reno does not wait for a timer: when three later packets have "
            "been acknowledged and one has not, that one is presumed lost, and is resent at once. This is the "
            "sawtooth, the heartbeat of the Internet since 1990. With a buffer of one pipe, the halving never "
            "empties the link: utilization is ninety-nine percent."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g), Create(bdp), Create(full), FadeIn(bl), FadeIn(fl))
            vo.wait_until("a")
            self.play(Create(tr), run_time=6, rate_func=linear)
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.4)
        self.clear_scene()


_ = (HEAD, YES)
