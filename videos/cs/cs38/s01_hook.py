from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs38.common import (DATA, HEAD, KERN, NO, PART, ROLEC, YES, load, role_strip)


class Hook(WatchScene):
    def construct(self):
        self.balance()
        self.storm()
        self.paradox()
        self.title(PART)

    def balance(self):
        with self.voiceover(
            "Five computers each keep a copy of your bank balance. <bookmark mark='a'/> One of them stops "
            "answering. Has it died, or is it only slow? You can't tell. <bookmark mark='b'/> Now the line "
            "between them is cut, and there are two groups, each sure that the other one is gone. <bookmark "
            "mark='c'/> If both of them let you take out your money, you can spend it twice. If neither does, you "
            "can't spend it at all. <bookmark mark='d'/> So how do machines that can fail at any moment agree on "
            "anything? Let's build five of them, and do our worst."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("server_rack*5"), r"five copies of your balance"),
                B.Panel(picture("!server_rack or hourglass"), r"dead, or only slow?"),
                B.Panel(picture("server_rack*2 > cable_cut > server_rack*3"), r"each side thinks the other is gone"),
                B.Panel(picture("wallet + wallet"), r"spend the same money twice?"),
                B.Panel(picture("server_rack*5 > ?"), r"how can they agree?"),
            ])
        self.clear_scene()

    def storm(self):
        h = load("hook")
        head = label(r"Five Pebbles, \ one log", font_size=36).to_edge(UP, buff=0.3)
        T = 9.0
        x0, W = -4.6, 10.6
        strips = VGroup()
        names = VGroup()
        for i in range(5):
            y = 1.6 - i * 0.62
            strips.add(role_strip(h["timeline"], i, T, width=W, h=0.36, x0=x0, y=y))
            names.add(label(rf"Pebble {i + 1}", font_size=19, color=GREY_A).move_to([x0 - 0.8, y, 0]))
        axis = Line([x0, -1.55, 0], [x0 + W, -1.55, 0], color=GREY_D, stroke_width=1.5)
        ticks = VGroup(*[label(f"{s} s", font_size=15, color=GREY_B).move_to([x0 + s / T * W, -1.8, 0])
                         for s in range(0, 10, 1)])
        marks = VGroup()
        for t, kind, kw in h["events"]:
            if kind in ("crash", "partition", "heal", "restart"):
                x = x0 + t / T * W
                c = {"crash": NO, "partition": KERN, "heal": YES, "restart": DATA}[kind]
                marks.add(DashedLine([x, 1.95, 0], [x, -1.45, 0], color=c, stroke_width=1.5, dash_length=0.06))
                txt = {"crash": r"crash", "partition": r"partition", "heal": r"heal", "restart": r"restart"}[kind]
                marks.add(label(txt, font_size=15, color=c).move_to([x, 2.15, 0]))
        leg = VGroup(*[VGroup(Square(0.22, stroke_width=0, fill_color=ROLEC[r], fill_opacity=0.85),
                              label(r, font_size=17, color=GREY_A)).arrange(RIGHT, buff=0.1)
                       for r in ("leader", "candidate", "follower", "down")]).arrange(RIGHT, buff=0.5).move_to(
            [0, -2.4, 0])
        c = h["campaign"]
        foot = label(rf"this run: \ {h['committed']} commands committed, \ {h['terms']} terms, \ "
                     rf"{h['violations']} violations. \ 1{{,}}000 random storms: \ "
                     rf"{c['violating_runs']} violations", font_size=21, color=YES).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Five Pebbles keep one log of commands between them, a replicated log, and agree on every entry. One "
            "of them leads; the others follow. <bookmark mark='a'/> Here are nine seconds of their lives, while we "
            "do our worst. At one and a half seconds we crash the leader. Within a fifth of a second the others "
            "notice, hold an election, and a new leader carries on. <bookmark mark='b'/> At three seconds we cut "
            "the network in two: two Pebbles on one side, three on the other, one of the three already down. "
            "Neither side has a majority, so neither can commit anything, and the candidates on one side call "
            "election after election, in vain. <bookmark mark='c'/> We heal the network, restart the dead, crash "
            "another leader. Every time, the survivors agree. <bookmark mark='d'/> In this run they commit two "
            "hundred and thirty-six commands through fifteen terms of leadership, and every check we know of "
            "passes. We ran a thousand random storms like it. Not one broke the agreement."
        ) as vo:
            self.play(FadeIn(head), FadeIn(names), Create(axis), FadeIn(ticks), FadeIn(leg))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(s) for s in strips], lag_ratio=0.1), run_time=3)
            vo.wait_until("b")
            self.play(FadeIn(marks))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.5)
        self.clear_scene()

    def paradox(self):
        def pebbles(states, h=1.7, gap=0.5):
            # a row of machines: "y" up, "n" crashed, "?" unknown, "l" the leader
            out = VGroup()
            for s in states:
                m = D.laptop(1.7, screen={"y": YES, "n": GREY_D, "?": GREY_C, "l": HEAD, "d": DATA}[s])
                out.add(VGroup(m, pix.cross(0.9).move_to(m)) if s == "n" else m)
            return out.arrange(RIGHT, buff=gap)
        with self.voiceover(
            "And yet there is a theorem that says this is impossible. <bookmark mark='a'/> Leslie Lamport once "
            "defined a distributed system as one in which the failure of a computer you did not even know existed "
            "can render your own computer unusable. <bookmark mark='b'/> In 1985 Michael Fischer, Nancy Lynch and "
            "Michael Paterson proved that no deterministic protocol can guarantee that machines agree on even a "
            "single bit, if messages can be delayed without limit and even one machine may crash. "
            "<bookmark mark='c'/> The five Pebbles agree anyway. So what did they give up? That is the story of "
            "this part."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pebbles("yyyyy"), buff=0), r"five machines agree; a theorem says they can't", HEAD),
                B.Panel(B.row(pebbles("y"), B.arrow(), D.server_rack(2.4), B.arrow(), B.pic("explosion", 2.2), buff=0.6), r"a computer you never knew existed takes yours down", GREY_A),
                B.Panel(B.row(B.pic("hourglass", 2.2), label("+", font_size=110), pebbles("n"), label("=", font_size=110), pix.cross(1.5), buff=0.6), r"FLP, 1985: any delay, one crash, no guarantee", NO),
                B.Panel(B.row(pebbles("yyyyy").scale(0.8), label("?", font_size=170, color=HEAD), buff=0.6), r"so what did they give up?", YES),
            ])
        self.clear_scene()
