from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs38.common import (BG, DATA, HEAD, KERN, LAM, NO, PART, YES)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        head = label(rf"Part {PART}: \ Agreement", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            "What we built in this part. The two generals, who cannot be certain. Causality instead of time, with "
            "Lamport's clocks and vector clocks, and snapshots of a system that never stops. Consensus in f plus "
            "one rounds when time is kept, and FLP's proof that it cannot be guaranteed when it is not. Coins, "
            "failure detectors and partial synchrony as the ways around. Paxos and Raft, safe because majorities "
            "intersect, and our Raft surviving a thousand storms while its broken twins did not. And traitors: "
            "three f plus one, PBFT, HotStuff, and Nakamoto's chain of work."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (B.row(B.pic("clock", 1.7), B.arrow(0.9), B.pic("clock", 1.7), buff=0.35), r"vector clocks", LAM),
                (B.pic("round_table"), r"rounds, \ with clocks", YES),
                (B.row(pix.box("0", NO, 100), pix.math("?", NO, 150), pix.box("1", NO, 100), buff=0.35), r"FLP", NO),
                (B.pic("raft"), r"Paxos and Raft", HEAD),
                (B.row(D.castle(2.0), B.people(4, h=1.3, lit=(3,), color="#FF7A7A", other="#C9D3E0"), buff=0.35), r"Byzantine generals", KERN),
                (B.pic("links"), r"Nakamoto", DATA),
            ], cols=3, vo=vo, marks=["Lamport's clocks", "Consensus in", "FLP's proof", "Paxos and", "And traitors", "Nakamoto's chain"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"When is a Raft entry committed?", r"Stored on a majority by its own term's leader"),
             (r"Why $3f + 1$ for Byzantine faults?", r"Quorums of $2f + 1$ must share an honest member")],
            narration="Last checkpoint. When is a Raft entry committed? And why do Byzantine faults need three f plus one machines?",
            answers_narration="When the leader of its term has stored it on a majority. And so that any two quorums of two f "
                              "plus one share an honest machine.")

    def payoffs(self):
        card = payoff_card([
            (r"replication, \ quorums, \ two-phase commit, \ CAP and Spanner's clocks", [39]),
            (r"MapReduce on sixteen Pebbles, \ one of which crashes", [39]),
            (r"Kubernetes, \ built on etcd's Raft", [45]),
            (r"exactly-once streams: \ Chandy-Lamport checkpoints", [46]),
            (r"TLA$^+$ and proofs of distributed protocols", [54]),
        ], font_size=23)
        with self.voiceover(
            "Where this comes back. Part 39 replicates data at scale: quorums, two-phase commit, the CAP theorem, "
            "Spanner's atomic clocks, and the Job itself on sixteen Pebbles, one of which crashes. Part 45's "
            "Kubernetes keeps its state in etcd, which is Raft. Part 46's stream processors checkpoint with "
            "Chandy and Lamport's snapshots. And Part 54 returns to TLA plus and proofs."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"don't build it", r"use etcd, \ ZooKeeper or Consul for leader election, \ locks and configuration"),
            (r"cluster size", r"3 or 5 voters, \ not 4: \ an even number tolerates no more failures"),
            (r"timeouts", r"election timeout $\gg$ round trip; \ randomize it; \ watch for GC pauses"),
            (r"fencing", r"a lock or lease needs a fencing token, \ checked by the resource, \ or a paused holder "
                         r"wakes and writes"),
            (r"testing", r"inject faults: \ partitions, \ crashes at chosen moments, \ clock skew; \ check "
                         r"histories"),
        ])
        with self.voiceover(
            "In practice. Do not write your own consensus: use etcd, ZooKeeper or Consul for leader election, "
            "locks and configuration. Run three or five voters, never four, since four tolerate no more failures "
            "than three. Make election timeouts much longer than a round trip, randomize them, and beware of "
            "garbage-collection pauses. Give every lock a fencing token that the protected resource checks, or a "
            "paused holder will wake up and write. And test with injected faults, aimed at the moments that "
            "matter."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Prove that vector clocks characterize causality: \ $a \to b$ iff $V(a) < V(b)$.",
            r"Prove that FloodSet with $f + 1$ rounds solves consensus with up to $f$ crashes, \ and give a run "
            r"defeating it in $f$ rounds for $n = 4$, $f = 2$.",
            r"Prove Paxos's invariant: \ if $v$ is chosen in ballot $b$, \ every accept request with ballot "
            r"$b' > b$ carries $v$.",
            r"Show that OM(1) fails for three generals and one traitor, \ and that no protocol can succeed, \ by "
            r"the indistinguishability argument.",
            r"\textit{Build.} \ Add Raft's membership change \ (joint consensus, \ or one server at a time) \ to our "
            r"Raft, \ and extend the checker to cover it.",
            r"$\bigstar$ \textit{Research.} \ Design a fault-injection strategy that exposes all three planted bugs "
            r"in our Raft in as few runs as possible; \ argue why it should work for bugs you have not seen.",
        ], font_size=22)
        with self.voiceover(
            "Six problems, with full solutions in the part's notes. Pause on any of them. The fifth is a build "
            "problem: add membership changes to our Raft, the part every real deployment needs, and extend the "
            "checker to cover them. The last, marked with a star, is a research problem: find a way of injecting "
            "faults that exposes all three of our planted bugs quickly, and argue that it would find bugs you have "
            "not planted."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time, Part 39: Distributed systems, scale. <bookmark mark='a'/> Replication and quorums, two-phase commit and why it "
            "can block for ever, <bookmark mark='b'/> the CAP theorem stated precisely, <bookmark mark='c'/> and Spanner, which buys consistency with atomic "
            "clocks. <bookmark mark='d'/> And the Job runs on sixteen Pebbles, one of which crashes in the middle: ledger row fifteen."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(D.rack_row(7, 2.6), r"next: Part 39, distributed systems at scale", HEAD),
                B.Panel(B.row(pix.box(r"commit?", HEAD, 56), B.arrow(), D.laptop(1.9), D.laptop(1.9), B.pic("hourglass", 1.9), buff=0.5), r"two-phase commit, and why it can block", HEAD),
                B.Panel(B.row(*[pix.box(t, c, 90, w=1.8, h=1.8) for t, c in (("C", DATA), ("A", YES), ("P", NO))], buff=0.7), r"the CAP theorem, precisely", NO),
                B.Panel(B.row(B.pic("clock", 2.6), D.satellite(2.4), buff=1.0), r"Spanner: consistency from atomic clocks", YES),
                B.Panel(B.many(lambda k: VGroup(D.laptop(1.0), *([pix.cross(0.6)] if k == 10 else [])), 16, 8, 0.25), r"sixteen Pebbles, and one of them crashes", LAM),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Lynch, \textit{Distributed Algorithms}; \ Attiya and Welch, \textit{Distributed Computing}",
             r"Cachin, Guerraoui and Rodrigues, \textit{Reliable and Secure Distributed Programming}",
             r"van Steen and Tanenbaum, \textit{Distributed Systems}; \ Kleppmann, \textit{Designing Data-Intensive "
             r"Applications}, \ ch. 8--9"],
            [r"Lamport \ (1978, 1998, 2001); \ Chandy and Lamport \ (1985); \ Fischer, Lynch and Paterson \ (1985)",
             r"Dwork, Lynch and Stockmeyer \ (1988); \ Ben-Or \ (1983); \ Chandra and Toueg \ (1996); \ Schneider \ "
             r"(1990)",
             r"Ongaro and Ousterhout \ (2014); \ Lamport, Shostak and Pease \ (1982); \ Castro and Liskov \ (1999); "
             r"\ Yin et al. \ (2019)",
             r"Nakamoto \ (2008); \ Rosenfeld \ (2014); \ Eyal and Sirer \ (2014); \ Newcombe et al. \ (2015)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(2.0)


_ = (NO, YES)
