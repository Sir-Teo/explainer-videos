from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs38.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.checking()
        self.bounds()
        self.open()

    def card(self):
        self.chapter(11, r"Frontier: \ proving and breaking", r"How do we know a distributed system is correct?", lit=(2013, 2022), extra=((2015, r"Newcombe et al.: \ TLA$^+$ at Amazon"),
                                                     (2015, r"Verdi, \ IronFleet"),
                                                     (2022, r"Lewis-Pye: \ quadratic BFT")), part=PART, said="Chapter eleven. Frontier: proving and breaking.")

    def checking(self):
        self.ask(r"Can a working distributed system be \\ \emph{proved} correct by machine?", [r"not yet",
                 r"yes: Verdi and IronFleet, 2015"], 1,
                 say="Can an implementation of a replicated system be proved correct, machine-checked, all the way down?",
                 reveal="Yes. Verdi and IronFleet did it in 2015.")
        r = load("raft")
        head = label(r"Three ways to be sure", font_size=36).to_edge(UP, buff=0.3)
        rows = VGroup(
            wrapped_label(r"\textbf{model checking a specification}: \ Amazon engineers wrote TLA$^+$ models of "
                          r"S3, \ DynamoDB and others; \ the checker found subtle bugs, \ one needing a 35-step "
                          r"trace, \ that reviews and tests had missed \ (Newcombe et al., 2015; \ Part 54)", 12.4,
                          font_size=23, color=HEAD),
            wrapped_label(r"\textbf{testing the real system}: \ Kyle Kingsbury's Jepsen partitions real databases and "
                          r"checks the histories for linearizability \ (Part 33); \ since 2013 it has found lost writes "
                          r"or stale reads in a long list of products whose documentation promised otherwise", 12.4,
                          font_size=23, color=KERN),
            wrapped_label(r"\textbf{proving the implementation}: \ Verdi \ (Coq) \ and IronFleet \ (Dafny) \ proved "
                          r"Raft and Paxos implementations correct \ (2015): \ thousands of lines of proof per "
                          r"thousand of code", 12.4, font_size=23, color=YES),
            wrapped_label(rf"\textbf{{ours}}: \ random storms found the Figure 8 bug once in 1{{,}}000 runs, \ and the "
                          rf"forgotten vote never; \ one aimed fault found it in "
                          rf"{r['forget-vote targeted']['violating_runs']}", 12.4, font_size=23, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            "How does anyone know a distributed system is correct? There are three answers, and the field uses "
            "all of them. <bookmark mark='a'/> Check a model. Engineers at Amazon wrote specifications of S3, "
            "DynamoDB and other systems in Lamport's TLA plus, and the model checker found bugs that design "
            "reviews and testing had missed, one needing a precise sequence of thirty-five steps. "
            "<bookmark mark='b'/> Test the real thing. Kyle Kingsbury's Jepsen partitions real databases and checks "
            "the histories against linearizability, the property of Part 33, and it has found lost writes and stale "
            "reads in a long list of systems whose documentation promised otherwise. <bookmark mark='c'/> Or prove "
            "the implementation itself. In 2015 the Verdi project, in Coq, and IronFleet, in Dafny, verified "
            "working implementations of Raft and Paxos, at the cost of several lines of proof for every line of "
            "code. <bookmark mark='d'/> Our own campaign shows why the first two are hard: the Figure 8 bug "
            "surfaced once in a thousand random storms, and the forgotten vote never, until one well-aimed fault "
            "exposed it in eighty-seven."
        ) as vo:
            self.play(FadeIn(head))
            for mk, rw in zip("abcd", rows):
                vo.wait_until(mk)
                self.play(FadeIn(rw))
        self.wait(0.4)
        self.clear_scene()

    def bounds(self):
        b = load("byzantine")
        head = label(r"What consensus must cost", font_size=36).to_edge(UP, buff=0.3)
        rows = [[r"crash, \ synchronous", r"$f + 1$ rounds", r"Fischer and Lynch 1982"],
                [r"crash, \ asynchronous, \ deterministic", r"impossible", r"FLP 1985"],
                [r"Byzantine, \ any timing", r"$n \ge 3f + 1$ \ (no signatures)", r"Lamport et al. 1982"],
                [r"Byzantine, \ deterministic", r"$\Omega(n^2)$ messages", r"Dolev and Reischuk 1985"],
                [r"Byzantine, \ partial synchrony", r"$O(n^2)$ worst case, \ matched", r"Lewis-Pye; \ Civit et al. "
                 r"2022"]]
        tab = grid_table([r"setting", r"bound", r"who"], rows, widths=[4.8, 3.8, 3.6], row_h=0.5, font_size=20,
                         mono_cols=())
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        for k, c in ((1, YES), (2, NO), (3, HEAD), (4, KERN), (5, LAM)):
            tab.cells[k][1].set_color(c)
        foot = wrapped_label(rf"HotStuff is linear per leader, \ {b['messages'][-1]['hotstuff']} messages at $n = 100$, "
                             r"\ but a run of faulty leaders makes it quadratic again; \ protocols that are linear "
                             r"when leaders are good \textit{and} optimal when they are not appeared only recently",
                             12.4, font_size=20, color=WHITE).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Fifty years of lower bounds say what agreement must cost. <bookmark mark='a'/> Crash failures with "
            "clocks: f plus one rounds. Without clocks, no deterministic protocol at all. Lying machines: n at "
            "least three f plus one, unless messages are signed. And Danny Dolev and Rüdiger Reischuk proved that "
            "any deterministic Byzantine agreement must, in the worst case, send a number of messages growing as n "
            "squared. Only in 2022 did protocols for partial synchrony match that bound in the worst case. "
            "<bookmark mark='b'/> HotStuff's linear cost per leader is the good case: a run of faulty leaders makes "
            "it quadratic again, and designing protocols that are cheap when things go well and optimal when they "
            "do not is current research."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*tab.cells[k])) for k in range(len(rows) + 1)], lag_ratio=0.3),
                      Create(tab.rule))
            vo.wait_until("b")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()

    def open(self):
        with self.voiceover(
            "Where this leaves the field. <bookmark mark='a'/> Finding bugs efficiently: which fault schedules "
            "expose which bugs? Random search is hopeless for deep ones, and smarter strategies, guided by coverage "
            "or by which messages each result depended on, help in practice, without any theory of how many runs "
            "suffice. <bookmark mark='b'/> Verifying what actually runs: proofs cover protocols, but real systems "
            "add changes of membership, snapshots and storage that silently corrupts data, and the proofs rarely "
            "keep pace with the code. <bookmark mark='c'/> The best achievable combination of latency and message "
            "count for Byzantine agreement. <bookmark mark='d'/> And gray failure: machines that are slow, or fail "
            "only some requests, which defeat every clean model in this part. <bookmark mark='e'/> This part's "
            "research problem asks for a fault-injection strategy that finds all three of our planted Raft bugs in "
            "as few runs as possible."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"where this leaves the field", HEAD),
                B.Panel(B.row(B.many(lambda k: pix.box("", NO if k == 17 else GREY_D, 20, w=0.7, h=0.5), 32, 8, 0.12), D.magnifier(1.0), buff=0.8), r"which faults expose which bugs?", WHITE),
                B.Panel(B.row(B.named(B.pic("seal", 2.0), r"the proof", YES, 50), label(r"$\neq$", font_size=150, color=NO), B.named(B.pic("code_page", 2.2), r"what runs", NO, 50), buff=0.9), r"proofs lag behind the code", YES),
                B.Panel(B.row(B.pic("clock", 2.2), B.row(*[B.arrow(1.0, HEAD) for _ in range(3)], buff=0.15), buff=0.9), r"fewest messages and least delay, together", HEAD),
                B.Panel(B.row(*[D.laptop(2.0, screen=c) for c in (YES, YES, "#8a8f98", YES)], buff=0.6), r"gray failure: not dead, only slow", KERN),
                B.Panel(B.row(*[B.named(pix.box(r"bug", NO, 56), t, GREY_A, 48) for t in ("1", "2", "3")], B.pic("explosion", 2.0), buff=0.7), r"find our three planted bugs, in few runs", LAM),
            ])
        self.clear_scene()


_ = (DATA, NO)
