from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs41.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, code_block)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.structured()
        self.correct()
        self.agents()
        self.open()

    def way_in(self):
        with self.voiceover(
            "Two people are fixing the plan for the same party. <bookmark mark='a'/> One moves it from Saturday "
            "to Sunday. <bookmark mark='b'/> The other, who hasn't seen that, adds a line further down: collect "
            "the cake on Saturday. <bookmark mark='c'/> The two changes are on different lines, so nothing "
            "clashes, and both go in. The cake arrives a day too early. Could a machine ever notice?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("p2 > calendar"), r"one plan, two people"),
                B.Panel(B.row(B.crossed(B.say_(r'Sat', '#FF7A7A', 130)), B.arrow(), B.say_(r'Sun', '#4CD98A', 150), buff=0.8), r"the party moves to Sunday"),
                B.Panel(B.row(B.pic('gift', 1.9) if 0 else B.pic('cart', 1.9), B.say_(r'cake: Sat', '#FFD166', 120), buff=0.8), r"fetch the cake on Saturday"),
                B.Panel(B.row(B.named(pix.tick(1.3), r'every line', '#C9D1DC', 54), B.named(pix.cross(1.2), r'the plan', '#C9D1DC', 54), buff=1.8), r"merged correctly, and wrong"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Frontier: \ merging and building, \ correctly", r"Can tools understand what they "
                            r"merge and build?", lit=(2011, 2022), extra=((2011, r"Apel et al.: \ semistructured "
                                                                          r"merge"),
                                                                         (2020, r"Mokhov et al.: \ build correctness"),
                                                                         (2022, r"Larsén et al.: \ Spork")), part=PART, said="Chapter eight. Frontier: merging and building, correctly.")

    def structured(self):
        head = label(r"Merging syntax, \ not lines", font_size=36).to_edge(UP, buff=0.3)
        ours = code_block(["import os", "import sys", "import json"], size=17)
        theirs = code_block(["import os", "import re", "import sys"], size=17)
        res = code_block(["import json", "import os", "import re", "import sys"], size=17, color=YES)
        cols = VGroup(VGroup(label(r"ours: \ added \texttt{json} at the end", font_size=18, color=DATA), ours).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12),
            VGroup(label(r"theirs: \ added \texttt{re} in the middle", font_size=18, color=LAM), theirs).arrange(
                DOWN, aligned_edge=LEFT, buff=0.12),
            VGroup(label(r"a structured merge: \ a set of imports", font_size=18, color=YES), res).arrange(
                DOWN, aligned_edge=LEFT, buff=0.12)).arrange(RIGHT, buff=0.8, aligned_edge=UP).next_to(
            head, DOWN, buff=0.5)
        lines = VGroup(
            wrapped_label(r"line-based merge knows nothing of the language: \ it flags independent edits that "
                          r"touch neighbouring lines, \ and silently accepts edits that clash in meaning \ (a renamed "
                          r"function and a new call to the old name)", 12.4, font_size=21, color=NO),
            wrapped_label(r"\textbf{structured merge} parses each version and merges trees: \ semistructured merge "
                          r"\ (Apel et al., 2011), \ Spork for Java, \ Mergiraf \ (2024) \ for many languages", 12.4,
                          font_size=21, color=YES),
            wrapped_label(r"open: \ merges that are semantically safe \ --- \ the merged program does what both "
                          r"changes intended \ --- \ checked by tests, \ types or proofs", 12.4, font_size=21,
                          color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(cols, DOWN, buff=0.45)
        with self.voiceover(
            
            "Git merges line by line, and lines know nothing about meaning. <bookmark mark='a'/> Two people each "
            "add an import, one in the middle of the list and one at the end. A line-based merge may call that a "
            "conflict, although it's only a list of things to load. <bookmark mark='b'/> The opposite is worse. "
            "One person renames a function, and another adds a call to its old name. That merges without a "
            "murmur, and the program no longer runs. <bookmark mark='c'/> A structured merge reads each version "
            "as code, and merges the structure. Sven Apel and his colleagues proposed it in 2011, and newer tools "
            "such as Mergiraf do it for many languages. <bookmark mark='d'/> The deeper problem is still open: a "
            "merge that is sure to do what both people meant."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(cols[0]), FadeIn(cols[1]))
            vo.wait_until("b")
            self.play(FadeIn(lines[0]))
            vo.wait_until("c")
            self.play(FadeIn(cols[2]), FadeIn(lines[1]))
            vo.wait_until("d")
            self.play(FadeIn(lines[2]))
        self.wait(0.4)
        self.clear_scene()

    def correct(self):
        self.ask(r"An incremental build is \emph{correct} when...", [r"it is fast",
                 r"its outputs equal a clean build's"], 1,
                 say="What does it mean for an incremental build to be correct?",
                 reveal="Its outputs are exactly what a clean build would produce.")
        with self.voiceover(
            "Build systems have their own correctness questions. <bookmark mark='a'/> An incremental build is "
            "correct if its outputs equal those of a clean build, and minimal if nothing ran that did not need to. "
            "<bookmark mark='b'/> Both fail when the declared dependencies are wrong, so newer tools, such as Neil "
            "Mitchell's Rattle, trace every file a task actually reads instead of trusting what it declared. "
            "<bookmark mark='c'/> Version solving wants resolvers that are complete, finding a solution whenever "
            "one exists and proving and explaining it when none does, while staying as fast as a greedy guess on "
            "real universes. <bookmark mark='d'/> And reproducibility at scale is close: Debian and NixOS rebuild "
            "most of their packages bit for bit, and the last few percent are a long tail of compilers, archive "
            "formats and clocks."
        ) as vo:
            B.storyboard(self, vo, ["a", "b", "c", "d", "and the last few"], [
                B.Panel(B.pair(D.gear(0.8), B.say_(r"?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"is the build right?"),
                B.Panel(B.pair(B.pic("two_docs"), B.say_(r"$=$", "#FF7A7A"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"same as from scratch, with no wasted work"),
                B.Panel(B.pair(D.magnifier(), D.folder(2.2), h=2.6, w=3.6, buff=0.7), r"don't trust the list: watch what's read"),
                B.Panel(B.pair(B.pic("puzzle"), B.say_(r"?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"find versions that fit, or prove none do"),
                B.Panel(B.pair(B.pic("two_docs"), B.say_(r"$=$", "#FF9F43"), pix.bits("0110"), h=2.2, w=3.0, buff=0.6), r"rebuild it, bit for bit"),
                B.Panel(B.pair(B.pic("clock"), D.folder(2.2), h=2.6, w=3.6, buff=0.7), r"the last few percent: clocks and formats"),
            ])
        self.clear_scene()

    def open(self):
        with self.voiceover(
            "Open problems. <bookmark mark='a'/> Semantic merge: detecting, before merging, that two changes which "
            "merge cleanly will break each other. <bookmark mark='b'/> Dependency evolution: predicting which upgrade "
            "will break a program, and repairing it automatically. <bookmark mark='c'/> Test selection with "
            "guarantees, choosing the fewest tests that still catch a change's bugs, even when dependencies are "
            "discovered at run time. <bookmark mark='d'/> And safe rollout: the fastest schedule that bounds the "
            "expected harm a bad release can do. <bookmark mark='e'/> This part's research problem asks for the "
            "best merge-queue policy, its batch sizes and the order of its bisection, when each change has its own "
            "learned probability of failing."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"open problems", HEAD),
                B.Panel(B.row(B.note_("A", DATA, 80, 1.6), label("+", font_size=100), B.note_("B", LAM, 80, 1.6), label("=", font_size=100), B.pic("crash", 2.2), buff=0.5), r"clean merges that break each other", WHITE),
                B.Panel(B.row(D.parcel(1.8), B.arrow(), B.crossed(D.laptop(2.4)), B.arrow(), D.wrench(2.0), buff=0.6), r"which upgrade will break you, and the repair", YES),
                B.Panel(B.many(lambda k: pix.box("test", HEAD if k in (2, 9, 13) else GREY_D, 32), 18, 6, 0.2), r"the fewest tests that still catch the bug", HEAD),
                B.Panel(B.plot((lambda x: 0.05 + 0.9 * x ** 2.2, KERN), (lambda x: 0.05 + 0.45 * x, GREY_B)), r"the fastest rollout that stays safe (schematic)", KERN),
                B.Panel(B.row(*[pix.box(rf"{p}\%", c, 54) for p, c in ((1, YES), (3, YES), (20, NO), (2, YES), (8, HEAD))], buff=0.35), r"the best merge queue, when risks differ", LAM),
            ])
        self.clear_scene()

    def agents(self):
        with self.voiceover(
            "One more frontier is arriving quickly: authors that are programs. <bookmark mark='a'/> Automated systems "
            "already made most of the changes to Google's repository in 2016, dependency updates, large refactorings "
            "and generated code, about twenty-four thousand of forty thousand changes a day. "
            "<bookmark mark='b'/> AI coding agents add authors that can write many plausible patches very quickly. "
            "The merge queue, the tests and the canary then become the judge of every one, and Part 40 showed how "
            "much a test suite can miss. <bookmark mark='c'/> Provenance matters more than ever: who or what wrote a "
            "change, from which inputs, and who reviewed it, recorded in signed commits and attestations. "
            "<bookmark mark='d'/> The open question is how to review and test changes at a rate that grows with the "
            "number of authors rather than the number of reviewers."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("robot_head", 2.8), D.laptop(2.8), buff=1.0), r"what if the author is a program?", HEAD),
                B.Panel(B.row(B.donut(24 / 40, HEAD, says=r"60\%"), B.named(B.say_("24,000", HEAD, 110), r"of 40,000 changes a day", GREY_A, 48), buff=1.3), r"Google, 2016: most were automated", HEAD),
                B.Panel(B.row(B.pic("robot_head", 2.0), B.arrow(), *[B.pic("code_page", 1.6) for _ in range(3)], B.arrow(), pix.versus(pix.tick(1.0), pix.cross(0.8)), buff=0.35), r"the tests judge every patch", HEAD),
                B.Panel(B.row(B.pic("code_page", 2.4), B.pic("seal", 2.2), buff=1.0), r"who wrote it, from what, checked by whom?", YES),
                B.Panel(B.row(B.many(lambda k: B.pic("robot_head", 0.9), 12, 6, 0.25), B.arrow(), D.person(2.2, LAM), buff=0.7), r"many authors, few reviewers", LAM),
            ])
        self.clear_scene()


_ = (NO,)
