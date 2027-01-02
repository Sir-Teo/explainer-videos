from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs41.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load)


class Ci(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.trunk()
        self.merge_queue()
        self.selection()
        self.savings()

    def way_in(self):
        with self.voiceover(
            "You have sixty-four blood samples to check for a rare illness. <bookmark mark='a'/> Here's a trick. "
            "Mix a drop from each, and test the mixture once. If it's clean, all sixty-four people are clear. "
            "<bookmark mark='b'/> If it isn't, split them into halves, and test again. <bookmark mark='c'/> When "
            "the illness is rare, that saves nearly all the work. Busy teams of programmers check their changes "
            "the same way."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("test_tubes*6"), r"sixty-four samples to check"),
                B.Panel(picture("test_tubes > vial"), r"mix a drop of each, test once"),
                B.Panel(B.row(B.say_(r'64', '#FF7A7A', 140), B.arrow(), B.say_(r'32', '#5AC8FA', 120), B.say_(r'32', '#FFD166', 120), buff=0.6), r"found something? halve it"),
                B.Panel(picture("scales + coins_up"), r"worth it when trouble is rare"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Continuous integration", r"How does a busy main branch stay green?", lit=(1999, 2020), extra=((1999, r"Beck: \ Extreme Programming"),
                                                     (2019, r"Uber: \ SubmitQueue")), part=PART, said="Chapter six. Continuous integration.")

    def merge_queue(self):
        self.ask(r"Two changes each pass their tests alone. \\ Merged together, they can...", [r"never break main",
                 r"break main"], 1,
                 say="Two changes each pass all their tests on their own. Merged together, can they break the main line?",
                 reveal="Yes. A merge queue tests them in the order they will land.")
        q = load("queue")
        head = label(r"A merge queue", font_size=36).to_edge(UP, buff=0.3)
        bs = (1, 4, 16, 64)
        rows = []
        for b in bs:
            row = [f"{b}"]
            for p in (0.01, 0.03, 0.1):
                r = next(x for x in q["rows"] if x["batch"] == b and abs(x["p_bad"] - p) < 1e-9)
                row.append(f"{r['runs_per_change']:.2f} \\ ({r['p_green'] * 100:.0f}\\% green)")
            rows.append(row)
        tab = grid_table([r"batch size", r"1\% of changes bad", r"3\% bad", r"10\% bad"], rows,
                         widths=[2.0, 3.6, 3.4, 3.4], row_h=0.5, font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.55).set_x(0)
        best = {}
        for j, p in enumerate((0.01, 0.03, 0.1), 1):
            vals = [next(x for x in q["rows"] if x["batch"] == b and abs(x["p_bad"] - p) < 1e-9)["runs_per_change"]
                    for b in bs]
            k = vals.index(min(vals))
            tab.cells[k + 1][j].set_color(YES)
            best[p] = bs[k]
        lines = VGroup(
            wrapped_label(r"test runs per change: \ the queue tests a batch on top of main; \ if it fails, \ it "
                          r"bisects the batch to find the bad changes, \ and only tested combinations ever land", 12.4,
                          font_size=20, color=WHITE),
            wrapped_label(r"a batch of $b$ is green with probability $(1-p)^b$: \ large batches save runs when "
                          r"changes are rarely bad, \ and waste them when they often are", 12.4, font_size=21,
                          color=HEAD),
            wrapped_label(r"so main is always green, \ even with thousands of changes a day \ (Uber's SubmitQueue, "
                          r"\ GitHub's and GitLab's merge queues)", 12.4, font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "Continuous integration means that everyone's work joins the main line at least once a day, and every "
            "change is tested. With hundreds of engineers, testing one change at a time is too slow. And two "
            "changes that each pass alone can still break things together. <bookmark mark='a'/> A merge queue "
            "puts the changes in order and tests a batch of them at once, on top of everything ahead. If the "
            "batch passes, all of it goes in. If not, the queue keeps halving it to find the bad ones, and lets "
            "in the rest. <bookmark mark='b'/> We simulated twenty thousand changes. When one in a hundred is "
            "bad, batches of sixty-four need only an eighth of a test run per change. When one in ten is bad, big "
            "batches nearly always fail, and the best size is about four. <bookmark mark='c'/> Either way, only "
            "combinations that were tested ever go in, so the main line keeps working. That's how Uber, GitHub "
            "and GitLab let thousands of changes a day through. Uber's system even predicts how likely each "
            "change is to fail. Risky ones are tested alone, and safe ones in large groups."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
        self.wait(0.4)
        self.clear_scene()

    def selection(self):
        a = load("affected")
        head = label(r"Which tests must run?", font_size=36).to_edge(UP, buff=0.3)
        rows = [[rf"\texttt{{{r['module'].replace('_', chr(92) + '_')}}}", f"{r['modules_affected']:,}",
                 f"{r['tests_affected']} of {a['tests']}"] for r in a["rows"] if r["module"] != "explainer.cs"]
        tab = grid_table([r"change this module", r"modules that import it, \ directly or not", r"test modules to run"],
                         rows, widths=[4.4, 4.6, 3.0], row_h=0.48, font_size=19, mono_cols=())
        tab.next_to(head, DOWN, buff=0.55).set_x(0)
        lines = VGroup(
            wrapped_label(r"walk the import graph of Part 40 backwards from the changed module: \ only tests in that "
                          r"set can be affected", 12.4, font_size=21, color=WHITE),
            wrapped_label(r"a leaf module touches one test file; \ the narration engine, \ caught in Part 40's cycle "
                          r"with the library's root, \ reaches almost everything", 12.4, font_size=21, color=NO),
            wrapped_label(r"Bazel and Google's TAP do this at scale: \ a precise dependency graph is what makes "
                          r"testing every change affordable", 12.4, font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            "The other way to make testing affordable is to run only the tests a change could affect. "
            "<bookmark mark='a'/> Walk the import graph of this repository, the one we measured in Part 40, backwards "
            "from the changed module: everything that imports it, directly or indirectly, could behave differently, "
            "and nothing else can. <bookmark mark='b'/> Change the module behind our KWIC experiment, and one test "
            "file must run. Change Pebble's assembler, and twenty-two test modules out of two hundred. Change the "
            "narration engine, caught in Part 40's cycle with the library's root, and the change reaches nearly two "
            "thousand modules and seventy-one test files. <bookmark mark='c'/> Google's test platform and Bazel do "
            "this at enormous scale. A precise dependency graph, and an architecture without needless cycles, is "
            "what makes testing every change affordable."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
        self.wait(0.4)
        self.clear_scene()

    def trunk(self):
        def trunk():
            g = pix.graph({k: (1.5 * k, 0) for k in range(7)}, [(k, k + 1) for k in range(6)], names={k: "" for k in range(7)}, colors={k: YES for k in range(7)}, r=0.28)
            for k in (0, 2, 4):
                g.add(pix.graph({0: (1.5 * k + 0.75, 1.1)}, [], names={0: ""}, colors={0: DATA}, r=0.22), Line([1.5 * k + 0.2, 0.3, 0], [1.5 * k + 0.62, 0.92, 0], stroke_width=5, color=DATA), Line([1.5 * k + 0.9, 0.92, 0], [1.5 * k + 1.35, 0.3, 0], stroke_width=5, color=DATA))
            return g
        with self.voiceover(
            "Merge queues serve a way of working. <bookmark mark='a'/> In trunk-based development everyone commits "
            "to one main line, in small changes, at least daily, and branches live for hours rather than weeks. "
            "Part 40's simulation showed why: conflicts per week of work grow with a branch's lifetime. "
            "<bookmark mark='b'/> Fast tests run before a change lands. Slower and broader ones run after, on the "
            "merged result, and when they fail, the failure is bisected to the change that caused it. "
            "<bookmark mark='c'/> Flaky tests threaten all of it. A suite of a thousand tests, each flaky one percent "
            "of the time independently, fails somewhere on almost every run, and people learn to ignore red. They "
            "must be quarantined and fixed, never allowed to block. <bookmark mark='d'/> And unfinished features "
            "ship switched off, behind flags, instead of living on long branches."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.person(2.2, YES), D.person(2.2, DATA), D.person(2.2, LAM), B.arrow(), pix.box(r"main", YES, 60), buff=0.5), r"merge queues serve a way of working", HEAD),
                B.Panel(trunk(), r"one main line; branches live hours, not weeks", YES),
                B.Panel(B.row(B.named(B.pic("clock", 1.8), r"fast tests: before", YES, 44), B.arrow(), pix.box(r"main", YES, 56), B.arrow(), B.named(B.pic("hourglass", 1.8), r"slow tests: after", HEAD, 44), buff=0.5), r"and a late failure is bisected to its change", HEAD),
                B.Panel(B.row(B.pic("dice", 2.0), pix.math(r"0.99^{1000} \approx 0.00004", NO, 100), buff=0.9), r"1000 tests, each 1\% flaky: almost never green", NO),
                B.Panel(B.row(pix.box(r"new feature", GREY_B, 54), pix.switch(False, 1.4), label(r"off", font_size=90, color=LAM), buff=0.8), r"unfinished work ships behind a flag", LAM),
            ])
        self.clear_scene()

    def savings(self):
        s = load("selection")
        head = label(r"How much testing does selection save?", font_size=36).to_edge(UP, buff=0.3)
        top = max(s["hist"])
        bars = VGroup()
        x0, w, hmax, y0 = -6.0, 0.7, 3.4, -2.3
        for i, v in enumerate(s["hist"]):
            hh = max(0.03, hmax * v / top)
            b = Rectangle(width=w * 0.85, height=hh, stroke_width=0, fill_color=YES if i == 0 else HEAD,
                          fill_opacity=0.85).move_to([x0 + i * w, y0 + hh / 2, 0])
            t = label(f"{v}", font_size=15, color=GREY_A).next_to(b, UP, buff=0.05)
            lb = label(f"{i * 10}\\%", font_size=14, color=GREY_B).move_to([x0 + i * w, y0 - 0.22, 0])
            bars.add(VGroup(b, t, lb))
        xl = label(r"share of the test suite a change can affect", font_size=17, color=GREY_A).move_to(
            [x0 + 3.2, y0 - 0.6, 0])
        notes = VGroup(
            label(rf"each of the library's {s['modules']} modules, \ changed in turn", font_size=20, color=GREY_A),
            label(rf"median: \ {s['median'] * 100:.0f}\% of the {s['tests']} test modules", font_size=22,
                  color=YES),
            label(rf"mean: \ {s['mean'] * 100:.1f}\%; \ {s['under_5pct'] * 100:.0f}\% of modules need under 5\%",
                  font_size=20, color=WHITE),
            wrapped_label(r"the cost is a correct graph: \ a dependency that the graph misses \ (a file read at "
                          r"run time, \ a dynamic import) \ is a test that should have run and did not", 5.4,
                          font_size=19, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([3.6, 0.3, 0])
        with self.voiceover(
            "How much does selection save in this repository? <bookmark mark='a'/> We changed each of the library's "
            "modules in turn, in imagination, and counted the test modules that could be affected. "
            "<bookmark mark='b'/> For the median module, one percent of the tests. On average, under five percent, "
            "and for four fifths of the modules less than that. Even the modules at the root of everything reach only "
            "about a third. <bookmark mark='c'/> The saving rests on the graph being right: a "
            "dependency the graph does not see, a file read at run time or an import computed from a string, is a "
            "test that should have run and did not."
        ) as vo:
            self.play(FadeIn(head), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bars], lag_ratio=0.1), FadeIn(xl))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]), FadeIn(notes[2]))
            vo.wait_until("c")
            self.play(FadeIn(notes[3]))
        self.wait(0.4)
        self.clear_scene()


_ = (DATA, KERN, LAM)
