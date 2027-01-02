from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs38.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, box, grid_table, load)


class Paxos(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.protocol()
        self.invariant()
        self.duel()
        self.multi()

    def way_in(self):
        with self.voiceover(
            "A club has five members, who are rarely all in the room. Their rule is that nothing is decided "
            "unless three agree. <bookmark mark='a'/> On Monday, three of them choose the club's name. <bookmark "
            "mark='b'/> On Tuesday a different three turn up. But with only five members, somebody must have been "
            "there both times. <bookmark mark='c'/> And that one person can say: wait, we already have a name."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.people(5, '#5AC8FA', 1.6, 5, None), r"three must agree"),
                B.Panel(B.row(B.people(5, '#FFD166', 1.6, 5, [0, 1, 2]), buff=0), r"Monday: a name is chosen"),
                B.Panel(B.row(B.people(5, '#5AC8FA', 1.6, 5, [2, 3, 4]), buff=0), r"Tuesday: one was there before"),
                B.Panel(picture("p1 > speech"), r"wait, we have a name"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Paxos", r"How do you choose one value when proposers and acceptors can fail?", lit=(1989, 2001), extra=((1989, r"Lamport: \ The Part-Time Parliament"),
                                                     (1988, r"Oki and Liskov: \ Viewstamped Replication"),
                                                     (2001, r"Paxos Made Simple")), part=PART, said="Chapter six. Paxos.")

    def protocol(self):
        head = label(r"Two phases, \ numbered ballots", font_size=36).to_edge(UP, buff=0.3)
        P = box(2.2, 0.8, r"proposer", DATA, font_size=22).move_to([-5.0, 0.4, 0])
        accs = VGroup(*[box(1.6, 0.6, rf"acceptor {i + 1}", LAM, font_size=18) for i in range(5)]).arrange(
            DOWN, buff=0.18).move_to([0.2, 0.0, 0])
        arr = VGroup(*[Arrow(P.get_right(), a.get_left(), buff=0.1, color=GREY_B, stroke_width=1.8) for a in accs])
        steps = VGroup(
            wrapped_label(r"\textbf{1a prepare}$(b)$: \ ``I want to propose with ballot $b$''", 4.8, font_size=19,
                          color=DATA),
            wrapped_label(r"\textbf{1b promise}: \ ``I will ignore ballots below $b$; \ here is the highest-ballot "
                          r"value I have accepted, \ if any''", 4.8, font_size=19, color=LAM),
            wrapped_label(r"\textbf{2a accept}$(b, v)$: \ with promises from a majority, \ $v$ is the value of the "
                          r"highest ballot reported, \ or the proposer's own if none", 4.8, font_size=19,
                          color=HEAD),
            wrapped_label(r"\textbf{2b accepted}: \ unless it promised a higher ballot. \ $v$ is \textbf{chosen} "
                          r"once a majority accept it in the same ballot", 4.8, font_size=19, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([4.5, -0.2, 0])
        with self.voiceover(
            
            "In 1989 Leslie Lamport wrote Paxos up as the tale of a parliament on an imaginary Greek island. It "
            "baffled readers so well that the paper took nine years to appear. Here it is plainly. Some processes "
            "propose values, and five others, the acceptors, vote. <bookmark mark='a'/> Phase one. A proposer "
            "picks a ballot number higher than any it has used, and asks every acceptor to prepare. <bookmark "
            "mark='b'/> An acceptor that hasn't promised a higher ballot promises to ignore all lower ones. It "
            "also reports the last proposal it accepted, if there was one. <bookmark mark='c'/> With promises "
            "from a majority, phase two begins. If anything was reported, the proposer must propose the value "
            "with the highest ballot. Only if nothing was reported may it propose its own. <bookmark mark='d'/> "
            "Acceptors say yes, unless they've promised a higher ballot since. And once a majority have accepted "
            "a value in the same ballot, it is chosen."
        ) as vo:
            self.play(FadeIn(head), FadeIn(P), FadeIn(accs), Create(arr))
            for mk, s in zip("abcd", steps):
                vo.wait_until(mk)
                self.play(FadeIn(s))
        self.wait(0.4)
        self.clear_scene()

    def invariant(self):
        def quorums():
            dots = VGroup(*[Circle(radius=0.45, stroke_width=0, fill_color=HEAD if k == 2 else GREY_B, fill_opacity=1) for k in range(5)]).arrange(RIGHT, buff=0.6)
            a, b = [Ellipse(width=4.2, height=2.3, stroke_width=7, color=c).move_to(VGroup(*dots[i:i + 3])) for c, i in ((YES, 0), (DATA, 2))]
            return VGroup(dots, a, b)
        with self.voiceover(
            "Safety is a short induction. <bookmark mark='a'/> Suppose v was chosen in ballot b. We show every "
            "accept request with a larger ballot carries v. <bookmark mark='b'/> Take such a ballot, b prime. Its "
            "proposer collected promises from some majority, and the majority that accepted v in ballot b overlaps "
            "it, because any two majorities of five acceptors share at least one. <bookmark mark='c'/> That shared "
            "acceptor reported having accepted something in ballot b or later, so the highest ballot reported to "
            "the proposer lies between b and b prime, and by the induction its value is v. The proposer is forced "
            "to propose v. <bookmark mark='d'/> So whatever happens later, and however messages are delayed, no "
            "other value can ever be chosen. The proof uses no timing assumption at all; the intersection of "
            "majorities does all the work."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.box("$v$", YES, 100, w=1.9, h=1.9), pix.box("$w$", NO, 100, w=1.9, h=1.9), pix.cross(1.2), buff=0.9), r"why only one value is ever chosen", HEAD),
                B.Panel(B.row(B.named(pix.box("$v$", YES, 80, w=1.6, h=1.6), r"ballot $b$", GREY_A, 52), B.arrow(1.4), B.named(pix.box("$v$", YES, 80, w=1.6, h=1.6), r"any later $b'$", GREY_A, 52), buff=0.8), r"claim: every later ballot carries $v$", HEAD),
                B.Panel(quorums(), r"two majorities of five always share one", WHITE),
                B.Panel(pix.math(r"b \;\le\; c \;<\; b' \;\Rightarrow\; v", KERN, 150), r"the shared one reports $v$: it must be proposed", KERN),
                B.Panel(B.row(quorums().scale(0.7), pix.tick(1.3), B.crossed(B.pic("clock", 2.0)), buff=0.7), r"no clock in the proof: overlap does it all", YES),
            ])
        self.clear_scene()

    def duel(self):
        self.ask(r"Two Paxos proposers keep pre-empting each other. \\ Paxos...", [r"chooses two values",
                 r"may never decide, but stays safe"], 1,
                 say="Two Paxos proposers keep pre-empting each other with higher ballots. What happens?",
                 reveal="Nothing is decided, possibly for ever. But no two values are ever chosen.")
        p = load("paxos")
        head = label(r"Duelling proposers", font_size=36).to_edge(UP, buff=0.3)
        rows = []
        for P in (1, 2, 3, 4):
            a = next(r for r in p["rows"] if r["proposers"] == P and r["backoff"])
            b = next(r for r in p["rows"] if r["proposers"] == P and not r["backoff"])
            rows.append([f"{P}", f"{b['attempts']:.1f}", f"{b['time_ms']:.0f} ms", f"{a['attempts']:.1f}",
                         f"{a['time_ms']:.0f} ms"])
        tab = grid_table([r"proposers", r"ballots, \ retry at once", r"to choose", r"ballots, \ random backoff",
                          r"to choose"], rows, widths=[1.8, 2.8, 1.8, 2.8, 1.8], row_h=0.42, font_size=20,
                         mono_cols=())
        tab.next_to(head, DOWN, buff=0.6).set_x(0)
        for k in range(1, 5):
            tab.cells[k][1].set_color(NO)
            tab.cells[k][2].set_color(NO)
            tab.cells[k][3].set_color(YES)
            tab.cells[k][4].set_color(YES)
        lines = VGroup(
            wrapped_label(r"A's prepare is overtaken by B's higher ballot; \ A, \ refused, \ prepares higher still, \ "
                          r"and refuses B's accepts in turn: \ a livelock FLP permits", 12.4, font_size=21,
                          color=WHITE),
            wrapped_label(r"in 400 runs each, \ with 5\% loss: \ safety held every time; \ only progress suffered", 12.4,
                          font_size=21, color=HEAD),
            wrapped_label(r"the cure is to elect a \textbf{distinguished proposer}, \ a leader \ --- \ which needs "
                          r"timeouts, \ and so partial synchrony", 12.4, font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, DOWN, buff=0.5)
        with self.voiceover(
            "Paxos is always safe, but it need not make progress. <bookmark mark='a'/> Two proposers can duel: A "
            "prepares ballot one, B prepares ballot two before A's accepts arrive, so A's accepts are refused; A "
            "prepares ballot three, which refuses B's accepts; and so on. We ran it four hundred times with one to "
            "four proposers, five percent loss, and proposers that retry the instant they are refused. With four, "
            "a value took thirty-four ballots on average. With a random pause before retrying, about four. "
            "<bookmark mark='b'/> Safety held in every run; only progress suffered, which is exactly the freedom "
            "FLP leaves. <bookmark mark='c'/> The real cure is to elect one distinguished proposer, a leader, and "
            "electing a leader needs timeouts, so it relies on the network eventually behaving."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
        self.wait(0.4)
        self.clear_scene()

    def multi(self):
        head = label(r"Multi-Paxos: \ a log of decisions", font_size=36).to_edge(UP, buff=0.3)
        slots = VGroup(*[VGroup(Square(0.8, stroke_color=YES if i < 5 else GREY_C, stroke_width=2,
                                       fill_color=YES, fill_opacity=0.25 if i < 5 else 0),
                                label(t, font_size=21, color=YES if i < 5 else GREY_B))
                         for i, t in enumerate(["put x", "put y", "del x", "put z", "get y", "", "", ""])]).arrange(
            RIGHT, buff=0.08).next_to(head, DOWN, buff=0.6)
        sl = label(r"one Paxos instance per log slot", font_size=22, color=GREY_A).next_to(slots, DOWN, buff=0.15)
        lines = VGroup(
            wrapped_label(r"a stable leader runs phase 1 \textbf{once} for all future slots, \ then each command "
                          r"costs one round trip: \ accept, \ accepted", 12.4, font_size=25, color=WHITE),
            wrapped_label(r"in production: \ Google's Chubby lock service \ (2006) \ and Spanner \ (Part 39); \ "
                          r"Viewstamped Replication \ (1988) \ found the same protocol independently", 12.4,
                          font_size=25, color=LAM),
            wrapped_label(r"``Paxos Made Live'' \ (2007): \ the paper is a page; \ the system took years, \ with disk "
                          r"corruption, \ leases, \ snapshots and membership changes left to the implementer", 12.4,
                          font_size=25, color=KERN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(sl, DOWN, buff=0.5)
        with self.voiceover(
            "One decision is not a system. Multi-Paxos runs one instance per slot of a log. "
            "<bookmark mark='a'/> A stable leader runs phase one once, for all future slots at once, and from then "
            "on each command costs a single round trip to a majority. <bookmark mark='b'/> Google built its Chubby "
            "lock service on this, and later Spanner. Brian Oki and Barbara Liskov's viewstamped replication, of "
            "1988, is essentially the same protocol, found independently. <bookmark mark='c'/> But the engineers "
            "who built Chubby wrote that the gap between the paper and a working system was enormous: disk "
            "corruption, leases, snapshots, changing the set of machines, all left as exercises. Raft was designed "
            "to close that gap."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(s) for s in slots], lag_ratio=0.1), FadeIn(sl))
            for mk, l in zip("abc", lines):
                vo.wait_until(mk)
                self.play(FadeIn(l))
        self.wait(0.4)
        self.clear_scene()
        self.checkpoint(
            [(r"How does FLP get sidestepped?", r"Randomness, failure detectors, or eventual synchrony"),
             (r"Why is Paxos safe?", r"Any two majorities intersect")],
            narration="Checkpoint. How do real systems get around FLP? And why is Paxos always safe?",
            answers_narration="By flipping coins, by failure detectors, or by assuming the network eventually behaves. And "
                              "because any two majorities share a member.")


_ = (NO,)
