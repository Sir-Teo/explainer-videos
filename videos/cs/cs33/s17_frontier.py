from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs33.common import (HEAD, LAM, NO, PART, YES, curve, fit_right, grid_table, load, num)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.lincost()
        self.weak()
        self.waitfree()

    def way_in(self):
        with self.voiceover(
            "After a party, a detective asks each guest when they arrived, when they left, and what was on the "
            "table. <bookmark mark='a'/> Is there one order of events that fits every answer? <bookmark "
            "mark='b'/> With five guests you can try every order. With ten, there are over three million. "
            "<bookmark mark='c'/> Checking programs that run at the same time is that kind of puzzle."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("magnifier + p10"), r"who did what, and when?"),
                B.Panel(picture("clipboard*4 > ?"), r"one story that fits them all?"),
                B.Panel(B.row(B.say_(r'120', '#4CD98A', 120), B.arrow(), B.say_(r'3,628,800', '#FF7A7A', 120), buff=0.7), r"five guests, then ten"),
                B.Panel(picture("laptop + hourglass"), r"some puzzles grow too fast"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ checking concurrent programs", r"What is still unsolved?", lit=(1997, 2010, 2011), extra=((1997, r"Gibbons and Korach"), (2010, r"Atig et al.: \ TSO"),
                                                           (2011, r"Attiya et al.: \ laws of order")), part=PART, said="Chapter sixteen. The frontier: checking concurrent programs.")

    def lincost(self):
        d = load("frontier")
        head = label(r"Checking linearizability is hard", font_size=34).to_edge(UP, buff=0.3)
        lin = d["lin"]
        ax = Axes(x_range=[0, 85, 20], y_range=[0, 6, 1], x_length=6.0, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=1.1).shift(DOWN * 0.3)
        xt = VGroup(*[label(str(x), font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (20, 40, 60, 80)])
        yt = VGroup(*[MathTex(rf"10^{{{k}}}", font_size=18, color=GREY_B).next_to(ax.c2p(0, k), LEFT, buff=0.08)
                      for k in range(0, 7)])
        xl = label(r"operations in the history \ (4 threads, \ a queue)", font_size=17, color=GREY_A).next_to(
            xt, DOWN, buff=0.1)
        yl = label(r"search steps \ (log)", font_size=17, color=GREY_A).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        med = curve(ax, [r["ops"] for r in lin], [math.log10(max(1, r["median"])) for r in lin], YES)
        mx = curve(ax, [r["ops"] for r in lin], [math.log10(max(1, r["max"])) for r in lin], NO)
        cap = DashedLine(ax.c2p(0, math.log10(d["cap"])), ax.c2p(85, math.log10(d["cap"])), color=GREY_B,
                         stroke_width=1.5)
        k1 = label(r"median of 20", font_size=16, color=YES).next_to(ax.c2p(70, math.log10(lin[-2]["median"])),
                                                                      DOWN, buff=0.1)
        k2 = label(r"worst of 20 \ (capped)", font_size=16, color=NO).next_to(cap, UP, buff=0.05).align_to(cap, LEFT)
        k2.shift(RIGHT * 0.8)
        notes = VGroup(
            flush(r"Gibbons and Korach \ (1997): \\ \textbf{NP-complete} in general", font_size=20, color=NO),
            flush(r"tractable cases: \ a fixed number of \\ threads; \ queues and stacks with \\ distinct values "
                  r"\ (Bouajjani et al. 2015)", font_size=20, color=YES),
            flush(r"in practice: \ Knossos, \ Porcupine \\ (Jepsen's database testers) \ split \\ histories "
                  r"by key and time", font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.7).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            "The first frontier is checking. <bookmark mark='a'/> Our linearizability checker's search grows quickly "
            "with the length of the history. The median stays modest, but the worst of twenty random queue histories "
            "hits our limit of three hundred thousand steps by sixty operations. <bookmark mark='b'/> This is not a "
            "weakness of our code. Gibbons and Korach proved in 1997 that deciding linearizability is NP-complete. "
            "<bookmark mark='c'/> There are tractable special cases. With a fixed number of threads it is polynomial, "
            "and for queues and stacks whose values are all distinct, Bouajjani and his colleagues showed that a few "
            "small bad patterns explain every violation. <bookmark mark='d'/> The testers used on real databases, "
            "Knossos and Porcupine, survive by splitting a history by key and by time."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(Create(med), Create(mx), Create(cap), FadeIn(k1), FadeIn(k2), run_time=2.0)
            for mk, n_ in zip("bcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def weak(self):
        self.ask(r"Peterson, two rounds: under $1500$ states. \\ With store buffers, about...", [r"the same",
                 r"$40$ times more"], 1,
                 say="Two rounds of Peterson's algorithm have under fifteen hundred states. Add store buffers. How many now?",
                 reveal="About forty times more: sixty-one thousand.")
        t = load("tso")
        head = label(r"Verifying programs on weak memory", font_size=34).to_edge(UP, buff=0.3)
        rows = []
        for model in ("sc", "tso", "pso"):
            r = next(x for x in t["rows"] if x["alg"] == "Peterson" and x["model"] == model and x["fence"] == "False")
            rows.append([model.upper(), num(r["states"]), r"safe" if r["ok"] else r"broken"])
        tab = grid_table([r"model", r"states, \ Peterson, \ 2 rounds", r"result"], rows, widths=[1.8, 4.4, 2.2],
                         row_h=0.5, font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.45)
        for i, r in enumerate(rows):
            tab.cells[i + 1][2].set_color(YES if r[2] == "safe" else NO)
        lines = VGroup(
            label(r"store buffers multiply the states: \ 1{,}487 under SC, \ 61{,}051 under PSO", font_size=21,
                  color=WHITE),
            label(r"unbounded buffers: \ reachability under TSO is decidable but non-primitive-recursive \ (Atig et "
                  r"al. 2010); \ for Power and Arm, \ harder still", font_size=21, color=NO),
            label(r"the tools: \ stateless model checking with partial-order reduction \ (Flanagan and Godefroid "
                  r"2005), \ GenMC, \ herd7", font_size=21, color=HEAD),
            label(r"and the gap: \ checking a full kernel, \ or a lock-free library, \ on Arm's real model", font_size=21,
                  color=LAM),
        ).arrange(DOWN, buff=0.16).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "The second frontier is the store buffers. <bookmark mark='a'/> They multiply the work. Two rounds of "
            "Peterson's lock have under fifteen hundred states when instructions take turns, and sixty-one "
            "thousand on the loosest of our three machines. <bookmark mark='b'/> With buffers of any size, it was "
            "proved in 2010 that checking can be done in principle, for machines like x86, but at a cost beyond "
            "any tower of exponentials. For Power and Arm it's harder still. <bookmark mark='c'/> So practical "
            "tools skip orders that make no difference. The best, such as GenMC, now handle the rules of C and C "
            "plus plus. <bookmark mark='d'/> Checking a whole kernel, or a whole lock-free library, on Arm's real "
            "rules is still out of reach."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()

    def waitfree(self):
        with self.voiceover(
            
            "The third frontier is what the strongest promises cost. <bookmark mark='a'/> It was proved in 2011 "
            "that for sets, queues and counters that are linearizable, some operation always needs an expensive "
            "fence or atomic instruction. So the cost we saw in chapter five is a law. <bookmark mark='b'/> "
            "Wait-free structures were long thought too slow to use. Then Kogan and Petrank gave them a fast "
            "lane, and a slow lane that only a starving thread takes. <bookmark mark='c'/> Herlihy showed that "
            "anything can be made wait-free, but his method costs more with every thread. <bookmark mark='d'/> "
            "And even random testing can come with a promise. One scheduler gives threads random priorities. For "
            "a bug that needs d things in a certain order, you can work out in advance its chance of finding it."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("seal", 2.4), D.price_tag("$$$", 2.6, NO), buff=1.0), r"what do the strongest promises cost?", HEAD),
                B.Panel(B.row(*[pix.box(t, LAM, 56) for t in (r"set", r"queue", r"counter")], B.arrow(), pix.box(r"fence", NO, 64), buff=0.5), r"2011: some fence is always needed. It is a law", NO),
                B.Panel(B.row(B.named(B.arrow(3.0, YES), r"fast path", YES, 56), B.named(B.arrow(3.0, HEAD), r"slow, but never starving", HEAD, 56), buff=1.2), r"wait-free, and quick after all", YES),
                B.Panel(B.row(pix.box(r"any object", LAM, 64), B.arrow(), pix.box(r"wait-free", YES, 64), B.pic("steps", 2.2), buff=0.6), r"anything can be; it costs more with every thread", LAM),
                B.Panel(B.row(B.pic("dice", 2.0), B.arrow(), D.magnifier(1.0), pix.math(r"\ge \frac{1}{n\,k^{d-1}}", HEAD, 110), buff=0.6), r"random schedules, with a known chance of finding the bug", HEAD),
            ])
        self.clear_scene()
