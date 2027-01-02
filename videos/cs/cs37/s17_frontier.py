from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs37.common import (CCC, CCN, DATA, HEAD, KERN, LAM, NO, PART, YES, axes, grid_table, load, trace)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.theorem()

    def way_in(self):
        with self.voiceover(
            "Two careful drivers want to join a busy road. Each pulls out when it looks quiet enough. <bookmark "
            "mark='a'/> One has rain on the windscreen, and every smear looks like a car. So that one waits, and "
            "waits. <bookmark mark='b'/> They're following the same rule. <bookmark mark='c'/> Yet one gets away "
            "at once, and the other hardly moves. Is there a rule that's fair to both?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("car + car"), r"two careful drivers"),
                B.Panel(picture("car + rain"), r"every smear looks like a car"),
                B.Panel(picture("car = car"), r"the same rule for both"),
                B.Panel(picture("car > ?"), r"yet one hardly moves"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ can congestion control be fair?", r"Is there an algorithm that is fast, low-delay and fair on every path?", lit=(2013, 2023), extra=((2013, r"Winstein and Balakrishnan: \ Remy"),
                                   (2021, r"Arun et al.: \ verifying CCAs"),
                                   (2022, r"Arun, Alizadeh \\ and Balakrishnan: \\ starvation"),
                                   (2023, r"L4S: \ RFC 9330")), part=PART, said="Chapter sixteen. Frontier: can congestion control be fair?")

    def theorem(self):
        self.ask(r"Delay-based congestion control, noisy delays. \\ Can it guarantee fairness?", [r"yes", r"no"], 1,
                 say="Modern algorithms react to delay, and delays are noisy. Can such an algorithm guarantee fairness?",
                 reveal="No: a 2022 theorem shows it must starve someone, or keep long queues.")
        with self.voiceover(
            
            "Half a century after the alternating bit, congestion control still has open questions, and in 2022 "
            "it got an impossibility theorem. <bookmark mark='a'/> To keep queues short, modern algorithms react "
            "to delay and don't wait for loss. Once things settle, each keeps the queueing delay inside some "
            "small range. <bookmark mark='b'/> But some delay has nothing to do with congestion. It's the rain on "
            "the windscreen. Wi-Fi and mobile links deliver ACKs in batches. Schedulers hold packets back. "
            "<bookmark mark='c'/> Venkat Arun, Mohammad Alizadeh and Hari Balakrishnan proved this: if such delay "
            "can exceed the range an algorithm settles into, there's a network in which one of two flows gets an "
            "arbitrarily small share. <bookmark mark='d'/> The reason is simple to state. A flow can't tell its "
            "own queue from a delay whose cause it can't see. Add a little noise to its path, and it thinks the "
            "link is busier than it is, and yields. <bookmark mark='e'/> Low delay, full use of the link, and "
            "fairness despite jitter: you can choose two."
        ) as vo:
            B.storyboard(self, vo, ["a", "But some delay", "c", "The reason is", "Add a little noise", "e"], [
                B.Panel(B.pair(D.server_rack(2.2), B.say_(r"?", "#5AC8FA"), D.server_rack(2.2), h=2.2, w=3.0, buff=0.6), r"fifty years on, still open"),
                B.Panel(B.then(B.pair(B.pic("clock")), B.pair(pix.over(*[pix.box(" ", "#5BA8FF", 20, 2.2, 0.55) for _ in range(3)], buff=0.12))), r"listen for delay, not for loss"),
                B.Panel(B.pair(D.cell_tower(2.4), B.pic("clock"), B.say_(r"?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"but Wi-Fi is late for its own reasons"),
                B.Panel(B.bars([(95, r"95", r"one flow", "#B79CFF"), (5, r"5", r"the other", "#FF9F43")], width=1.5, buff=1.6, size=48), r"so one can starve (schematic)"),
                B.Panel(B.pair(B.pic("clock"), B.say_(r"$=$", "#FF9F43"), B.say_(r"?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"your own queue, or someone's Wi-Fi?"),
                B.Panel(B.pair(D.person(2.2), B.pic("hand"), h=2.6, w=3.6, buff=0.7), r"a noisy path looks busy, so it gives way"),
                B.Panel(B.pair(pix.box("low delay", "#5AC8FA", 40), pix.box("full use", "#4CD98A", 40), pix.box("fairness", "#FF9F43", 40), h=2.2, w=3.0, buff=0.6), r"choose two"),
            ])
        self.clear_scene()




_ = (DATA, grid_table)
