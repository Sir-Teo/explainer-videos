from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs38.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, box, grid_table, load, seq_diagram)


class Generals(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.partial()
        self.generals()
        self.proof()

    def way_in(self):
        with self.voiceover(
            "You text a friend: are you still coming? Nothing comes back. <bookmark mark='a'/> Perhaps the phone "
            "is flat. Perhaps they're driving. Perhaps they answered, and it got lost. <bookmark mark='b'/> From "
            "where you sit, all of those look the same. <bookmark mark='c'/> You still have to decide whether to "
            "leave the house. A computer waiting for another computer is stuck in just that spot, all day long."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("phone > ?"), r"are you still coming?"),
                B.Panel(B.row(B.pic('battery', 1.9) if 0 else D.battery(1.6), D.car(1.5), B.crossed(B.pic('envelope', 1.8)), buff=1.0), r"flat, driving, or lost"),
                B.Panel(picture("phone = phone"), r"they all look like silence"),
                B.Panel(picture("p1 > door"), r"go, or wait?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Partial failure", r"Can two parties agree over a link that loses messages?", lit=(1975, 1978), extra=((1975, r"Akkoyunlu et al.: \ the problem"),
                                                     (1978, r"Gray: \ the two generals")), part=PART, said="Chapter one. Partial failure.")

    def partial(self):
        head = label(r"Three things one computer never faces", font_size=36).to_edge(UP, buff=0.3)
        items = VGroup(
            VGroup(box(3.2, 0.8, r"partial failure", NO, font_size=22),
                   wrapped_label(r"some machines crash while others run on; \ a single computer either works or "
                                 r"does not", 8.2, font_size=21, color=WHITE)).arrange(RIGHT, buff=0.5),
            VGroup(box(3.2, 0.8, r"no global clock", KERN, font_size=22),
                   wrapped_label(r"each machine's clock drifts \ (typically 10 to 100 parts per million: \ up to "
                                 r"8 s a day); \ ``at the same time'' has no meaning to check", 8.2, font_size=21,
                                 color=WHITE)).arrange(RIGHT, buff=0.5),
            VGroup(box(3.2, 0.8, r"asynchrony", DATA, font_size=22),
                   wrapped_label(r"a message may take any time to arrive; \ a slow machine and a dead one look "
                                 r"exactly the same from outside", 8.2, font_size=21, color=WHITE)).arrange(
                RIGHT, buff=0.5),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).next_to(head, DOWN, buff=0.6)
        foot = wrapped_label(r"every protocol in this part is a way of living with these three, \ and every "
                             r"impossibility theorem is one of them, \ made precise", 12.4, font_size=22,
                             color=YES).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "A program on a single computer never has to think about three things. <bookmark mark='a'/> Partial "
            "failure: some machines crash while the rest carry on, and have to decide what to do without them. "
            "<bookmark mark='b'/> No shared clock: every machine's clock drifts, by seconds a day, so two "
            "machines can't even agree what time it is. <bookmark mark='c'/> And no limit on waiting: a message "
            "can take any time to arrive. That's called asynchrony. <bookmark mark='d'/> Everything we build here "
            "is a way of living with these three facts, and every impossibility theorem is one of them, stated "
            "precisely."
        ) as vo:
            self.play(FadeIn(head))
            for mk, it in zip("abc", items):
                vo.wait_until(mk)
                self.play(FadeIn(it, shift=RIGHT * 0.15))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()

    def generals(self):
        self.ask(r"Messengers may be captured. \\ Can the generals ever be \emph{certain} they both attack?",
                 [r"yes, with enough messengers", r"no, never"], 1,
                 say="Any messenger may be captured. With enough messengers, can the two generals ever be certain they will both attack?",
                 reveal="Never. Likely, yes; certain, no.")
        g = load("generals")
        head = label(r"The two generals", font_size=36).to_edge(UP, buff=0.3)
        ev = [(0.0, 1.0, r"attack at dawn", True, DATA), (1.0, 2.0, r"agreed", False, YES),
              (2.0, 3.0, r"got your ``agreed''", True, DATA), (3.0, None, r"got your ``got''", False, YES)]
        sd = seq_diagram(ev, t_max=3.8, height=4.4, gap=5.0, names=(r"general A", r"general B")).move_to(
            [-3.3, -0.5, 0])
        side = VGroup(
            wrapped_label(r"two armies on two hills must attack together or not at all; \ messengers cross a valley "
                          r"where any one may be captured", 5.4, font_size=20, color=WHITE),
            wrapped_label(r"every message needs an acknowledgement, \ and so does every acknowledgement", 5.4,
                          font_size=20, color=KERN),
            wrapped_label(r"the last messenger is always the one whose loss leaves its sender unsure", 5.4,
                          font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.5, 0.9, 0])
        rows = [[f"{r['loss']:.0%}".replace("%", r"\%"), f"{r['confidence'] * 100:g}\\%", f"{r['messengers']}"]
                for r in g["rows"]]
        tab = grid_table([r"capture", r"to be this sure", r"messengers"], rows, widths=[1.5, 2.2, 1.7], row_h=0.36,
                         font_size=18, mono_cols=())
        tab.move_to([3.5, -2.0, 0])
        with self.voiceover(
            "Jim Gray told the problem as a story in 1978. Two generals camp on two hills with an enemy in the "
            "valley between. Together they can win; alone, either is destroyed. They can communicate only by "
            "messenger, and any messenger may be captured. <bookmark mark='a'/> General A sends: attack at dawn. "
            "But A cannot attack until it knows B got the message, so B must reply. Then B cannot attack until it "
            "knows its reply arrived, so A must acknowledge the reply. <bookmark mark='b'/> And so on, for ever. "
            "<bookmark mark='c'/> Whatever the last message is, its sender does not know whether it arrived. "
            "<bookmark mark='d'/> Sending many messengers makes success likely: with one in ten captured, six "
            "messengers make it a millionth of a chance that all are lost. But likely is not certain, and the "
            "theorem says certain is impossible."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sd[:4]), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(FadeIn(sd.arrows[0]), FadeIn(sd.arrows[1]), FadeIn(side[1]))
            vo.wait_until("b")
            self.play(FadeIn(sd.arrows[2]))
            vo.wait_until("c")
            self.play(FadeIn(sd.arrows[3]), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(tab))
        self.wait(0.4)
        self.clear_scene()

    def proof(self):
        def msgs(n, lost=False):
            # two generals and the messages between them, one under another
            a, b = D.person(2.4, HEAD).move_to(LEFT * 4), D.person(2.4, DATA).move_to(RIGHT * 4)
            g = VGroup()
            for k in range(n):
                s = 1 if k % 2 == 0 else -1
                last = lost and k == n - 1
                ar = Arrow(LEFT * 2.7 * s, RIGHT * 2.7 * s, buff=0, stroke_width=9, color=NO if last else [HEAD, DATA][k % 2]).shift(UP * (1.35 - 0.9 * k))
                g.add(VGroup(ar, pix.cross(0.7).move_to(ar)) if last else ar)
            return VGroup(a, b, g)
        with self.voiceover(
            
            "Here is the proof, and it's short. <bookmark mark='a'/> Suppose some set of rules does guarantee it: "
            "both attack, or neither does. <bookmark mark='b'/> Of all the ways the two can end up attacking, "
            "take the one that needs the fewest messages. Call that number k. <bookmark mark='c'/> Now lose the "
            "last message. Its sender sees exactly what it saw before, so it still attacks. The guarantee then "
            "says the receiver must attack too. But that makes k minus one messages, fewer than the fewest. "
            "<bookmark mark='d'/> The only way out is k equal to zero, and with no messages at all, neither "
            "general can know the other's plan. <bookmark mark='e'/> So no message can ever be the one that makes "
            "it certain. Real systems, like the TCP that carries the web, settle for likely, and use timeouts for "
            "the rest."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.castle(2.2, HEAD), B.pic("dice", 1.6), D.castle(2.2, DATA), buff=1.2), r"why no protocol can work", HEAD),
                B.Panel(B.row(D.person(2.4, HEAD), pix.over(pix.tick(1.1), pix.cross(0.9), buff=0.6), D.person(2.4, DATA), buff=1.3), r"suppose: both attack, or neither, always", HEAD),
                B.Panel(msgs(4), r"take the run with the fewest messages: $k$", WHITE),
                B.Panel(msgs(4, lost=True), r"lose the last: its sender cannot tell", KERN),
                B.Panel(B.row(pix.math(r"k \to k-1 \to \cdots \to 0", NO, 120), buff=0), r"so no messages at all: and then nobody knows", NO),
                B.Panel(B.row(D.laptop(2.4), B.named(B.pic("clock", 2.0), r"timeout", HEAD, 48), D.laptop(2.4), buff=1.0), r"TCP settles for likely, and a timeout", YES),
            ])
        self.clear_scene()


_ = (LAM, YES)
