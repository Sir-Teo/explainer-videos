from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs38.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.checking()
        self.bounds()
        self.open()

    def way_in(self):
        with self.voiceover(
            "Your car makes a strange noise. At the garage, of course, it purrs. <bookmark mark='a'/> The "
            "mechanic drives round the block ten times, and hears nothing. <bookmark mark='b'/> It turns out the "
            "noise needs a cold morning, a full tank and a left turn, all at once. <bookmark mark='c'/> The worst "
            "faults in a group of computers hide like that. How would you ever find them all?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("car + wrench"), r"at the garage, it purrs"),
                B.Panel(picture("car > repeat"), r"ten times round the block"),
                B.Panel(B.row(B.pic('thermometer', 2.3), B.pic('fuel_pump', 2.3), B.arrow().rotate(PI), buff=1.1), r"cold, full, and turning left"),
                B.Panel(picture("bug + magnifier"), r"where else does one hide?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Frontier: \ proving and breaking", r"How do we know a distributed system is correct?", lit=(2013, 2022), extra=((2015, r"Newcombe et al.: \ TLA$^+$ at Amazon"),
                                                     (2015, r"Verdi, \ IronFleet"),
                                                     (2022, r"Lewis-Pye: \ quadratic BFT")), part=PART, said="Chapter eleven. Frontier: proving and breaking.")

    def checking(self):
        self.ask(r"Can a working distributed system be \\ \emph{proved} correct by machine?", [r"not yet",
                 r"yes: Verdi and IronFleet, 2015"], 1,
                 say="Can an implementation of a replicated system be proved correct, machine-checked, all the way down?",
                 reveal="Yes. Verdi and IronFleet did it in 2015.")
        with self.voiceover(
            
            
            
            "There are three ways to look for a fault like that, and people use all of them. <bookmark mark='a'/> "
            "Check a model. Engineers at Amazon described S3, DynamoDB and other systems in a language called TLA "
            "plus, and let a program search through what could happen. It found bugs that reviews and tests had "
            "missed. One needed thirty-five steps in exactly the right order. <bookmark mark='b'/> Test the real "
            "thing. Kyle Kingsbury's Jepsen cuts the network under real databases and checks what they answer. It "
            "has found lost writes and stale reads in a long list of systems whose documentation promised "
            "otherwise. <bookmark mark='c'/> Or prove the program itself. In 2015 the Verdi and IronFleet "
            "projects verified working versions of Raft and Paxos, with several lines of proof for every line of "
            "code. <bookmark mark='d'/> Our own tests show why the first two are hard. The Figure 8 bug surfaced "
            "once in a thousand random storms. The forgotten vote never did, until we aimed one fault well, and "
            "eighty-seven runs exposed it."
        ) as vo:
            B.storyboard(self, vo, ["a", "It found bugs that reviews", "b", "c", "d", "The forgotten vote never did"], [
                B.Panel(B.pair(D.server_rack(2.2), D.server_rack(2.2), B.say_(r"?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"how would anyone know it's right?"),
                B.Panel(B.pair(D.blueprint(2.4), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"one: check a model"),
                B.Panel(B.named(B.pair(B.say_(r"35", "#4CD98A"), h=2.9, w=5.0), r"steps to one bug", size=40), r"what no review had seen"),
                B.Panel(B.pair(B.pic("cable_cut"), D.server_rack(2.2), h=2.6, w=3.6, buff=0.7), r"two: cut the wires and watch"),
                B.Panel(B.pair(D.book(1.8), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"three: prove the code itself"),
                B.Panel(B.row(D.storm(2.2), B.named(B.pair(B.say_(r"1", "#48D6C8")), r"in 1,000 storms", size=40), buff=0.9), r"our Figure 8 bug"),
                B.Panel(B.row(B.pic("target"), B.named(B.pair(B.say_(r"87", "#FF7AC6")), r"runs, aimed well", size=40), buff=0.9), r"the forgotten vote: never, then found"),
            ])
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
