from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs38.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, box, grid_table, load)


class Models(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.failures()
        self.timing()
        self.consensus()
        self.floodset()
        self.lower_bound()

    def way_in(self):
        with self.voiceover(
            "You sit down to play cards with strangers. <bookmark mark='a'/> Before the first hand, you'd like to "
            "know a few things. Might somebody leave in the middle? <bookmark mark='b'/> How long may a player "
            "think before you give up on them? <bookmark mark='c'/> Might one of them cheat? <bookmark mark='d'/> "
            "Each answer changes what a fair game can promise. It's the same for a group of computers."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("four_cards"), r"cards with strangers"),
                B.Panel(picture("p4/3 > door"), r"may somebody leave?"),
                B.Panel(picture("hourglass > ?"), r"how long do we wait?"),
                B.Panel(B.row(B.pic('eye', 2.2), B.pic('dice', 2.2), buff=1.0), r"may somebody cheat?"),
                B.Panel(picture("scales"), r"what can a fair game promise?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"Models and consensus", r"What exactly must machines agree on, and under what rules?", lit=(1980, 1988), extra=((1982, r"Dolev and Strong"), (1988, r"Dwork, Lynch \\ and "
                                                                                          r"Stockmeyer")), part=PART, said="Chapter four. Models and consensus.")

    def failures(self):
        head = label(r"How machines fail", font_size=36).to_edge(UP, buff=0.3)
        rows = VGroup(
            VGroup(box(2.8, 0.75, r"crash", KERN, font_size=25),
                   wrapped_label(r"stops, \ and sends nothing more; \ the kind failure", 8.6, font_size=24,
                                 color=WHITE)).arrange(RIGHT, buff=0.5),
            VGroup(box(2.8, 0.75, r"crash-recovery", DATA, font_size=25),
                   wrapped_label(r"stops, \ then restarts with what it saved to disk: \ Raft's model", 8.6,
                                 font_size=24, color=WHITE)).arrange(RIGHT, buff=0.5),
            VGroup(box(2.8, 0.75, r"omission", LAM, font_size=25),
                   wrapped_label(r"some messages it sends or should receive are lost", 8.6, font_size=24,
                                 color=WHITE)).arrange(RIGHT, buff=0.5),
            VGroup(box(2.8, 0.75, r"Byzantine", NO, font_size=25),
                   wrapped_label(r"anything at all: \ bugs, \ corrupted memory, \ or an adversary who lies "
                                 r"differently to each listener", 8.6, font_size=24, color=WHITE)).arrange(
                RIGHT, buff=0.5),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(head, DOWN, buff=0.55)
        with self.voiceover(
            "Every result in this part depends on two choices of model. The first is how machines may fail. "
            "<bookmark mark='a'/> A crash: the machine stops and never sends another message. "
            "<bookmark mark='b'/> Crash and recovery: it stops, then restarts with whatever it had saved on disk, "
            "which is the model Raft is designed for. <bookmark mark='c'/> Omission: some of its messages vanish. "
            "<bookmark mark='d'/> And Byzantine failure, named for Lamport's generals: the machine may do "
            "anything at all, including telling different lies to different listeners. A bug, a flipped bit in "
            "memory and a hostile operator all look like this."
        ) as vo:
            self.play(FadeIn(head))
            for mk, r in zip("abcd", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.wait(0.4)
        self.clear_scene()

    def timing(self):
        self.wrong_idea(r"a timeout tells you a machine is dead",
                        r"a timeout can't tell dead from slow",
                        narration="A tempting rule: if a machine doesn't answer within a timeout, it has crashed.",
                        right_narration="In an asynchronous network, a slow machine and a dead one look the same. Every "
                                        "protocol in this part has to live with that.")
        self.clear_scene()
        head = label(r"How time behaves", font_size=36).to_edge(UP, buff=0.3)
        rows = [[r"synchronous", r"known bounds on message delay and on relative speed", r"rounds; \ timeouts "
                 r"detect failures exactly"],
                [r"asynchronous", r"no bounds at all", r"a slow machine and a dead one are indistinguishable"],
                [r"partially synchronous", r"bounds exist but are unknown, \ or hold only after some unknown time",
                 r"the Internet, \ on a good day"]]
        tab = grid_table([r"model", r"assumption", r"what it means"], rows, widths=[3.0, 5.0, 4.4], row_h=0.8,
                         font_size=22, mono_cols=())
        tab.next_to(head, DOWN, buff=0.6).set_x(0)
        for k, c in ((1, YES), (2, NO), (3, HEAD)):
            tab.cells[k][0].set_color(c)
        fd = wrapped_label(r"\textbf{failure detectors} \ (Chandra and Toueg, 1996): \ each machine has an oracle "
                           r"that suspects others, \ sometimes wrongly. \ The weakest that makes consensus possible, "
                           r"\ $\Diamond W$, \ only has to stop suspecting \textit{some} correct machine "
                           r"\textit{eventually}.", 12.4, font_size=22, color=LAM).next_to(tab, DOWN, buff=0.8)
        with self.voiceover(
            
            "The second choice is how time behaves. <bookmark mark='a'/> In a synchronous system, there's a known "
            "limit on how long a message takes and how slow a machine can be. So if a message is missing, "
            "somebody crashed. In an asynchronous system there are no limits, and a slow machine looks exactly "
            "like a dead one. Partial synchrony lies between: there are limits, but you don't know them, or they "
            "only begin to hold at some unknown moment. That's the Internet on a good day. <bookmark mark='b'/> "
            "In practice, timing comes down to a failure detector: something that says, I think that machine is "
            "dead, and may be wrong. Tushar Chandra and Sam Toueg found the weakest one that still makes "
            "agreement possible. All it has to do is, eventually, stop suspecting one correct machine."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(fd))
        self.wait(0.4)
        self.clear_scene()

    def consensus(self):
        with self.voiceover(
            "Now the problem itself. Each process proposes a value, and each correct process must eventually "
            "decide on one. <bookmark mark='a'/> Agreement: no two correct processes decide differently. "
            "<bookmark mark='b'/> Validity: the decision is one of the proposals, so the trivial protocol, always "
            "decide zero, is ruled out. <bookmark mark='c'/> Termination: every correct process does decide. "
            "<bookmark mark='d'/> Solve this for one value and you can solve it for a sequence: the next entry in "
            "a log, the next leader, whether a transaction commits, who holds a lock. Consensus is the core of "
            "every replicated system."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[B.named(D.laptop(1.8), t, HEAD, 60) for t in ("3", "7", "3")], B.arrow(), label("?", font_size=160, color=HEAD), buff=0.6), r"everyone proposes, everyone must decide", HEAD),
                B.Panel(B.row(*[B.named(D.laptop(1.8), "3", YES, 70) for _ in range(3)], pix.tick(1.2), buff=0.7), r"agreement: never two different decisions", YES),
                B.Panel(B.row(pix.cells(("3", "7", "3"), color=DATA, side=1.3, size=64), B.arrow(), pix.box("7", YES, 80, w=1.5, h=1.5), buff=0.8), r"validity: somebody proposed it", DATA),
                B.Panel(B.row(B.pic("clock", 2.4), B.arrow(), pix.box(r"decided", YES, 70), buff=0.8), r"termination: every correct process decides", HEAD),
                B.Panel(pix.cells(("x=1", "y=4", "x=2", "del y", "?"), lit=(4,), color=DATA, side=1.8, size=50), r"one decision gives a log: the core of replication", GREY_A),
            ])
        self.clear_scene()

    def floodset(self):
        self.ask(r"Synchronous rounds, up to $f$ crashes. \\ Rounds needed for consensus:", [r"$1$", r"$f$",
                 r"$f + 1$"], 2,
                 say="Synchronous rounds, and up to f processes may crash. How many rounds does consensus need?",
                 reveal="f plus one, and no fewer, ever.")
        f = load("floodset")
        head = label(r"With a clock: \ $f + 1$ rounds", font_size=36).to_edge(UP, buff=0.3)
        alg = wrapped_label(r"\textbf{FloodSet}: \ each round, \ every process sends everything it has seen to "
                            r"everyone; \ after $r$ rounds decide the smallest value seen. \ A crash may happen "
                            r"\textit{part-way} through a round: \ some get the message, \ some do not.", 12.4,
                            font_size=21, color=WHITE).next_to(head, DOWN, buff=0.4)
        rows = [[f"{r['n']}", f"{r['f']}", f"{r['rounds']}", f"{r['patterns']:,}", r"always" if r["agreement"]
                 else r"\textbf{broken}"] for r in f["rows"]]
        tab = grid_table([r"$n$", r"crashes $f$", r"rounds", r"crash patterns", r"agreement"], rows,
                         widths=[1.0, 1.8, 1.4, 2.4, 2.0], row_h=0.4, font_size=20, mono_cols=())
        tab.next_to(alg, DOWN, buff=0.4).set_x(-2.0)
        for k, r in enumerate(f["rows"], start=1):
            tab.cells[k][4].set_color(YES if r["agreement"] else NO)
        ce = f["rows"][0]["counterexample"]
        cex = wrapped_label(rf"one round, \ inputs {ce['inputs']}: \ $P_0$ crashes after reaching only $P_1$; \ "
                            r"$P_1$ saw 0, \ $P_2$ did not: \ they decide 0 and 1", 3.8, font_size=19,
                            color=NO).move_to([4.5, -0.6, 0])
        with self.voiceover(
            "If time is kept, consensus is easy, given enough rounds. <bookmark mark='a'/> In FloodSet, each "
            "round every process sends every value it has seen to everyone, and after the last round each decides "
            "the smallest value it has seen. The difficulty is a crash part-way through a round, when some "
            "processes get the dying machine's message and others do not. <bookmark mark='b'/> We checked every "
            "crash pattern: who crashes, in which round, and exactly which messages get out first. With f crashes "
            "allowed, f rounds always have a counterexample, and f plus one rounds never do. "
            "<bookmark mark='c'/> Here is the simplest: three processes, one round. Process zero, holding the only "
            "zero, crashes after its message reaches process one but not process two. One decides zero, two "
            "decides one."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(alg))
            vo.wait_until("b")
            self.play(FadeIn(tab))
            vo.wait_until("c")
            self.play(FadeIn(cex))
        self.wait(0.4)
        self.clear_scene()

    def lower_bound(self):
        def rnd(k, bad):
            c = NO if bad else YES
            q = RoundedRectangle(corner_radius=0.16, width=3.2, height=2.6, stroke_width=5, stroke_color=c)
            dots = VGroup(*[Circle(radius=0.3, stroke_width=0, fill_color=GREY_D if bad and j == k - 1 else c, fill_opacity=1) for j in range(3)]).arrange(RIGHT, buff=0.3).move_to(q)
            if bad:
                dots.add(pix.cross(0.55).move_to(dots[k - 1]))
            return VGroup(q, dots, label(rf"round {k}", font_size=46, color=c).next_to(q, UP, buff=0.2))
        with self.voiceover(
            
            "Both halves can be proved. <bookmark mark='a'/> First, why f plus one rounds are enough. There are "
            "at most f crashes, so at least one round has none. In that clean round everybody hears everything "
            "from everybody. From then on all the sets are equal, and everyone picks the same smallest value. "
            "<bookmark mark='b'/> Now, why f rounds are too few. In every round, crash one process just after it "
            "has told a single other. Done carefully, this gives a long chain of runs. At one end everybody "
            "starts with zero, at the other everybody starts with one, and each run looks the same as its "
            "neighbour to some correct process. Yet somewhere along the chain, two neighbours must decide "
            "differently. <bookmark mark='c'/> So even with perfect clocks, surviving f crashes costs f plus one "
            "rounds. And without clocks it gets much worse."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(pix.math(r"f \text{ crashes} \;\Rightarrow\; f + 1 \text{ rounds}", HEAD, 110), r"both halves can be proved", HEAD),
                B.Panel(B.row(*[rnd(k, bad) for k, bad in ((1, True), (2, False), (3, True))], buff=0.7), r"some round is clean: then all sets are equal", YES),
                B.Panel(B.row(pix.mono("000", DATA, 80), B.arrow(), pix.mono("001", GREY_B, 80), B.arrow(), pix.mono("011", GREY_B, 80), B.arrow(), pix.mono("111", NO, 80), buff=0.35), r"in $f$ rounds: look-alike runs, opposite ends", NO),
                B.Panel(B.row(B.pic("clock", 2.4), pix.math(r"f + 1", HEAD, 200), buff=1.0), r"even perfect clocks cost $f + 1$ rounds", HEAD),
            ])
        self.clear_scene()


_ = (KERN,)
