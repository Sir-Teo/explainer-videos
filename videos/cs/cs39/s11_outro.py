from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs39.common import (BG, DATA, HEAD, KERN, LAM, NO, PART, YES)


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
        head = label(rf"Part {PART}: \ Scale", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            "What we built in this part. The datacenter as one computer, and what its distances cost. Replicas, "
            "their lag, and quorums whose overlap buys fresh reads, with the staleness of sloppier quorums "
            "measured. The hierarchy of consistency models, CAP stated precisely, and CRDTs, whose merges cannot "
            "conflict. A hash ring that moves almost no keys, and Chord's fingers. Two-phase commit, which can "
            "block for ever, and Spanner, which waits out its clock uncertainty. The Job as MapReduce on sixteen "
            "Pebbles, surviving a crash. And the tail: one slow server in a hundred, hedged requests, two choices, "
            "and failures that feed themselves."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (B.pic("venn"), r"quorums", HEAD),
                (B.pic("deal"), r"CRDTs converge", YES),
                (B.pic("ring"), r"keys moved, \ consistent hashing", LAM),
                (B.row(B.pic("world", 1.8), B.pic("clock", 1.6), buff=0.35), r"Spanner's commit wait", KERN),
                (B.row(D.book(1.9), B.arrow(0.9), B.many(lambda k: D.server_rack(1.0), 6, 3), buff=0.35), r"re-execution, \ not replication", DATA),
                (B.row(D.server_rack(1.8), D.server_rack(1.8), D.server_rack(1.8), B.pic("hourglass", 1.8), buff=0.3), r"the tail at scale", NO),
            ], cols=3, vo=vo, marks=["quorums whose", "CRDTs whose", "A hash", "and Spanner", "The Job", "And the tail"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Why hedge requests?", r"A second copy cuts the tail"),
             (r"What is a metastable failure?", r"Overload that sustains itself after the trigger")],
            narration="Last checkpoint. Why hedge a request? And what is a metastable failure?",
            answers_narration="A second copy after the ninety-fifth percentile cuts the tail for a few percent more load. And "
                              "an overload, such as retries, that keeps itself going after its trigger is gone.")

    def payoffs(self):
        card = payoff_card([
            (r"CRDTs in version control and local-first apps", [41, 42]),
            (r"latency budgets across a call graph; \ the tail again", [43, 47]),
            (r"streams, \ watermarks, \ exactly-once; \ MPP shuffles", [46]),
            (r"sharding, \ hot keys, \ replicas and fencing in system design", [48, 49]),
            (r"load shedding, \ retry budgets, \ hedging in production", [50]),
        ], font_size=23)
        with self.voiceover(
            "Where this comes back. CRDTs return in version control and in local-first web apps, Parts 41 and 42. "
            "The tail returns as latency budgets across a graph of services and in search engines. Part 46 builds "
            "streams with watermarks and exactly-once state, and query engines that shuffle like MapReduce. Parts "
            "48 and 49 design real systems with sharding, hot keys and fencing tokens. And Part 50 keeps them "
            "running, with the load shedding and retry budgets that cure metastable failures."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"consistency", r"a product decision: \ which anomalies may users see? \ default to strong, \ relax "
                             r"where measured"),
            (r"stores", r"Cassandra and DynamoDB \ (quorums), \ Spanner and CockroachDB \ (consensus and clocks), \ "
                        r"Redis Cluster \ (hash slots)"),
            (r"batch and streams", r"Spark, \ Flink, \ Beam: \ MapReduce's model with memory and watermarks"),
            (r"the tail", r"measure the 99th percentile, \ not the mean; \ hedge idempotent reads; \ two choices "
                          r"in the balancer"),
            (r"retries", r"deadlines, \ exponential backoff with jitter, \ retry budgets, \ and dropping expired "
                         r"work"),
        ])
        with self.voiceover(
            "In practice. Treat consistency as a product decision: which anomalies may a user see? Start strong and "
            "relax only where you have measured the cost. Cassandra and DynamoDB use quorums; Spanner and "
            "CockroachDB use consensus and clocks; Redis Cluster splits keys into hash slots. Spark, Flink and "
            "Beam are MapReduce's model with memory and watermarks. Watch the ninety-ninth percentile, not the "
            "mean, hedge reads that are safe to repeat, and let the load balancer use two choices. And give every "
            "request a deadline: back off with jitter, budget your retries, and throw away work nobody is waiting "
            "for."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Prove that if $R + W > N$, \ every read quorum meets every write quorum, \ and give a run with "
            r"$R + W \le N$ that returns a stale value.",
            r"Prove that a state-based CRDT whose merge is the join of a semilattice converges: \ replicas that have "
            r"received the same updates are equal, \ in any order, \ with repeats.",
            r"Show that adding an $(n+1)$th node to a consistent-hashing ring moves $1/(n+1)$ of the keys in "
            r"expectation, \ and that $h(k) \bmod n$ moves a fraction $n/(n+1)$.",
            r"Show that two-phase commit blocks if the coordinator crashes after one participant votes yes, \ and "
            r"explain why Spanner's commit wait of $2\varepsilon$ makes timestamps respect real time.",
            r"\textit{Build.} \ Let our MapReduce survive the master's crash: \ log its task table, \ restart it "
            r"mid-Job, \ and show the answer is unchanged.",
            r"$\bigstar$ \textit{Research.} \ Design a retry and admission policy for our metastable simulator that "
            r"provably recovers from any finite spike, \ while keeping hedging's tail benefit; \ test it against "
            r"adversarial spikes.",
        ], font_size=22)
        with self.voiceover(
            "Six problems, with full solutions in the part's notes. Pause on any of them. The fifth is a build "
            "problem: our MapReduce survives any worker's crash, but not its master's. Make it survive that too, "
            "and show that the answer does not change. The last, marked with a star, is a research problem: a retry policy that "
            "provably recovers from any finite spike, without giving up what hedging bought."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "That ends Act Seven, Many Machines. Next time, Part 40 opens Act Eight, Building Software, with "
            "software engineering: <bookmark mark='a'/> Parnas' information hiding, contracts and subtyping, <bookmark mark='b'/> testing and flaky tests, "
            "<bookmark mark='c'/> Brooks' and Conway's laws, <bookmark mark='d'/> and the dependency graph of the very repository that built this series, "
            "measured."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("blocks_tower", 2.6), D.wrench(2.0), buff=1.0), r"next: Act VIII, Building Software", HEAD),
                B.Panel(B.row(*[VGroup(b := pix.box("", KERN, 40, w=2.2, h=2.2), B.pic("lock", 1.1).move_to(b)) for _ in range(3)], buff=0.6), r"modules that keep secrets", YES),
                B.Panel(B.row(pix.tick(1.1), pix.tick(1.1), pix.cross(1.0), pix.tick(1.1), pix.math("?", HEAD, 150), buff=0.6), r"tests, and tests that change their minds", NO),
                B.Panel(B.row(B.people(3, DATA, h=1.6), B.arrow(), B.people(9, DATA, h=0.9, cols=3), B.arrow(), B.pic("hourglass", 2.0), buff=0.5), r"Brooks: more people, later still", NO),
                B.Panel(B.row(B.pic("graph", 2.8), buff=0), r"and this course's own code, measured", LAM),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Kleppmann, \textit{Designing Data-Intensive Applications}; \ Barroso, H\"olzle and Ranganathan, "
             r"\textit{The Datacenter as a Computer}",
             r"Saltzer and Kaashoek, \textit{Principles of Computer System Design}; \ van Steen and Tanenbaum, "
             r"\textit{Distributed Systems}"],
            [r"DeCandia et al. \ (2007); \ Bailis et al. \ (2012, 2014); \ Gilbert and Lynch \ (2002); \ Shapiro et "
             r"al. \ (2011)",
             r"Karger et al. \ (1997); \ Stoica et al. \ (2001); \ Corbett et al. \ (2012); \ Dean and Ghemawat \ "
             r"(2004)",
             r"Zaharia et al. \ (2012); \ Akidau et al. \ (2015); \ Burrows \ (2006); \ Hunt et al. \ (2010)",
             r"Dean and Barroso \ (2013); \ Huang et al. \ (2017, 2022); \ Mahajan et al. \ (2011); \ Hellerstein "
             r"and Alvaro \ (2019)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(2.0)


_ = (NO, YES)
