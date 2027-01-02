from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs40.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, load)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.evidence()
        self.natural()
        self.agents()
        self.open()

    def way_in(self):
        with self.voiceover(
            "You try a new tool, and your work flies. You'd swear it made you twice as fast. <bookmark mark='a'/> "
            "But perhaps it was an easy job. Perhaps somebody else will spend tomorrow fixing what you did today. "
            "<bookmark mark='b'/> A friend swears the opposite. <bookmark mark='c'/> To find out, you need more "
            "than two people and their feelings. That's just as true of a machine that writes code."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("rocket"), r"twice as fast, you'd swear"),
                B.Panel(B.row(B.pic('light_bulb', 1.9), B.pic('cloud', 1.9), D.wrench(1.9), B.say_(r'?', '#FFD166', 150), buff=0.8), r"or was it just an easy job?"),
                B.Panel(picture("speech vs speech"), r"two people, two feelings"),
                B.Panel(picture("scales + clipboard"), r"time to measure"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Frontier: \ evidence, \ and machines that code", r"How would we know what works?", lit=(2012, 2024), extra=((2012, r"Hindle et al.: \ the naturalness of software"),
                                                     (2021, r"Chen et al.: \ HumanEval"),
                                                     (2023, r"Jimenez et al.: \ SWE-bench")), part=PART, said="Chapter twelve. Frontier: evidence, and machines that write code.")

    def evidence(self):
        with self.voiceover(
            "Software engineering is still building its evidence base. <bookmark mark='a'/> Controlled experiments "
            "are expensive and small: a few dozen students for a few hours stand in for professionals working over "
            "years. <bookmark mark='b'/> Mining software repositories gives scale, millions of commits, reviews and "
            "bug reports, but mostly correlations. <bookmark mark='c'/> Some findings have held up well, and some "
            "can be checked in minutes on any codebase. <bookmark mark='d'/> Natural experiments, preregistered studies and replications are arriving, "
            "late, as they did in medicine and psychology."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("blocks_tower", 2.6), pix.math("?", HEAD, 170), buff=0.9), r"what do we actually know?", HEAD),
                B.Panel(B.row(B.people(6, NO, h=1.2, cols=3), pix.math(r"\neq", GREY_A, 130), B.people(18, GREY_B, h=0.8, cols=6), buff=0.9), r"students for hours stand in for teams for years", NO),
                B.Panel(B.row(B.pic("commits", 2.4), B.arrow(), B.pic("scatter", 2.4), buff=0.8), r"millions of commits: patterns, seldom causes", HEAD),
                B.Panel(B.row(B.pic("code_page", 2.2), D.magnifier(0.9), pix.tick(1.0), buff=0.8), r"some findings you can check yourself", YES),
                B.Panel(B.row(B.pic("clipboard", 2.2), B.pic("repeat", 2.0), buff=1.1), r"preregistered, and repeated: late, but coming", LAM),
            ])
        self.clear_scene()

    def agents(self):
        m = load("mutation")["mutation"]
        surv = len(m["survivors"])
        with self.voiceover(
            "Programs that write programs need the same scrutiny as people do. <bookmark mark='a'/> OpenAI's "
            "HumanEval of 2021 posed a hundred and sixty-four small functions, each with tests. Sample n programs "
            "from a model, count the c that pass, and this formula estimates the chance that at least one of k "
            "attempts would. <bookmark mark='b'/> SWE-bench, in 2023, raised the bar to real issues from GitHub "
            "projects: an agent's patch counts as a fix if the tests the human developers wrote for that issue pass. "
            "<bookmark mark='c'/> But tests are an incomplete oracle. Later audits found accepted patches that were "
            "wrong, and benchmark problems that had leaked into the models' training data. "
            "<bookmark mark='d'/> Our own measurements show why. The tests of our assembler, which pass, also pass "
            "on many slightly broken versions of it, as the mutation chapter showed. Any of those, submitted as a "
            "patch, would be scored as correct."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("robot_head", 2.4), B.arrow(), B.pic("code_page", 2.4), pix.math("?", HEAD, 160), buff=0.7), r"judge a program that writes programs", HEAD),
                B.Panel(pix.math(r"1 - \binom{n-c}{k} \Big/ \binom{n}{k}", WHITE, 150), r"HumanEval: does one of $k$ tries pass?", WHITE),
                B.Panel(B.row(pix.box(r"a real bug report", GREY_A, 52), B.arrow(), B.pic("robot_head", 1.8), B.arrow(), pix.box(r"their tests", YES, 52), buff=0.4), r"SWE-bench: fix real issues", YES),
                B.Panel(B.row(pix.box(r"tests pass", YES, 60), pix.math(r"\neq", NO, 140), pix.box(r"correct", HEAD, 60), buff=0.7), r"some accepted patches were wrong", NO),
                B.Panel(B.row(B.named(B.say_(str(surv), NO, 170), rf"of {m['mutants']} broken versions", GREY_A, 52), pix.tick(1.2), buff=1.0), r"our own tests let these through", KERN),
            ])
        self.clear_scene()

    def open(self):
        with self.voiceover(
            "Where the field is. <bookmark mark='a'/> The oracle problem: when tests are incomplete, how can a "
            "machine judge whether a patch is right? Comparing against other implementations, writing "
            "specifications, and scoring tests by the mutants they kill all help, and none is complete. "
            "<bookmark mark='b'/> Measuring productivity: what does a tool, a process or an AI assistant really "
            "change, measured in the field rather than by asking people how they feel? <bookmark mark='c'/> "
            "Maintainability: a number that predicts how expensive code will be to change better than its size "
            "already does. <bookmark mark='d'/> And flaky tests: predicting them from their code, and repairing "
            "them automatically. <bookmark mark='e'/> This part's research problem asks for a score of a test "
            "suite that predicts whether a patch it accepts is really correct, checked on patches whose correctness "
            "we know: our assembler's mutants."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), pix.math("?", HEAD, 180), buff=0.7), r"where the field is", HEAD),
                B.Panel(B.row(B.pic("code_page", 2.2), B.arrow(), pix.box(r"right?", HEAD, 76), buff=0.8), r"who says a patch is right, when tests are partial?", WHITE),
                B.Panel(B.row(D.person(2.4, YES), B.pic("robot_head", 1.8), B.pic("gauge_face", 2.2), buff=0.9), r"what does a tool really change?", YES),
                B.Panel(B.row(pix.ring(8, 1.2, chords=[(0, 3), (0, 5), (1, 4), (1, 6), (2, 5), (2, 7), (3, 6), (4, 7)], color=GREY_B), B.arrow(), D.coin_stack(6, 0.6), pix.math("?", HEAD, 150), buff=0.8), r"what will this code cost to change?", HEAD),
                B.Panel(B.row(pix.tick(1.1), pix.cross(1.0), pix.tick(1.1), pix.tick(1.1), pix.cross(1.0), buff=0.6), r"flaky tests: predict them, repair them", KERN),
                B.Panel(B.row(B.pic("clipboard", 2.4), B.arrow(), pix.box(r"trust: 0.9", LAM, 66), buff=0.8), r"the research problem: score the tests", LAM),
            ])
        self.clear_scene()

    def natural(self):
        self.ask(r"A trigram model: on the novels, or on this repository's code, \\ which is more predictable?",
                 [r"the novels", r"the code"], 1,
                 say="Train a model that predicts each word from the two before it. Which is more predictable: the novels, or this repository's code?",
                 reveal="The code: a little over four bits per token against eight per word.")
        n = load("natural")
        head = label(r"Code is natural", font_size=36).to_edge(UP, buff=0.3)
        top = 9.0
        bars = VGroup()
        items = [(r"English: \ the thirty novels", n["english_unigram_bits"], n["english_bits"], LAM),
                 (r"Python: \ this repository's library", n["code_unigram_bits"], n["code_bits"], YES)]
        for i, (name, uni, tri, col) in enumerate(items):
            y = 1.3 - i * 1.7
            nm = label(name, font_size=20, color=col).move_to([-4.2, y + 0.35, 0])
            b1 = Rectangle(width=uni / top * 8.0, height=0.32, stroke_width=0, fill_color=GREY_C,
                           fill_opacity=0.6)
            b1.move_to([-6.0 + b1.width / 2, y - 0.05, 0])
            b2 = Rectangle(width=tri / top * 8.0, height=0.32, stroke_width=0, fill_color=col, fill_opacity=0.85)
            b2.move_to([-6.0 + b2.width / 2, y - 0.45, 0])
            t1 = label(rf"one word at a time: \ {uni:.1f} bits", font_size=17, color=GREY_A).next_to(b1, RIGHT,
                                                                                                buff=0.15)
            t2 = label(rf"from the two before: \ {tri:.1f} bits", font_size=17, color=col).next_to(b2, RIGHT,
                                                                                              buff=0.15)
            bars.add(VGroup(nm, b1, b2, t1, t2))
        nm0 = bars[0][0]
        nm0.align_to(bars[0][1], LEFT)
        bars[1][0].align_to(bars[1][1], LEFT)
        lines = VGroup(
            wrapped_label(rf"a trigram model \ (the $n$-gram models of \textit{{AI, Built}}), \ trained on 80\% and scored on the "
                          rf"held-out 20\%: \ {n['code_tokens']:,} tokens of each; \ bits per token \ = \ surprise", 12.4,
                          font_size=20, color=GREY_A),
            wrapped_label(r"code is far more predictable than prose \ --- \ Hindle, Barr, Su, Gabel and Devanbu found "
                          r"the same in 2012 on Java and C; \ it is why code completion works, \ and why language "
                          r"models write code so well", 12.4, font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Here is a finding from that evidence base that we can replicate in a minute. <bookmark mark='a'/> Train "
            "a trigram model, which predicts each word from the two before it, on four fifths of the thirty "
            "novels, and measure its surprise on the last fifth: about eight bits per word. "
            "<bookmark mark='b'/> Do the same on the Python code of this repository's library, token by token: a "
            "little over four bits. Code is far more predictable than prose. <bookmark mark='c'/> Abram Hindle and his "
            "colleagues found the same in 2012 for Java and C, and called it the naturalness of software. It is why "
            "code completion works, and it is the observation that grew into today's code-writing models."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(FadeIn(bars[0]))
            vo.wait_until("b")
            self.play(FadeIn(bars[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
        self.wait(0.4)
        self.clear_scene()


_ = (DATA,)
