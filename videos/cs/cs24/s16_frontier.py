from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.learned()
        self.predictions()
        self.gap()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "Look up the word tiger in a paper dictionary. You don't open it in the middle. You open it near the "
            "end. <bookmark mark='a'/> Nobody gave you that rule. You've seen so many words that you can guess "
            "where one will be. <bookmark mark='b'/> And when the guess is a little off, you turn a few pages. "
            "<bookmark mark='c'/> Could a computer learn to guess like that? And what protects it on the day it "
            "guesses badly?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.book(2.4), B.say_(r'tiger', '#FFD166', 120), buff=0.9), r"where do you open it?"),
                B.Panel(picture("brain"), r"you've learned where words are"),
                B.Panel(B.row(B.pic('hand', 2.0), B.arrow(), D.book(2.0), buff=0.6), r"a little off? turn a few pages"),
                B.Panel(picture("robot_head > umbrella"), r"and if the guess is bad?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ learned indexes and predictions", r"Can an algorithm learn its input?", lit=(2018, 2020), extra=((2018, r"Kraska et al.; \ Lykouris--Vassilvitskii"),
                                                     (2020, r"the PGM index")), part=PART, said="Chapter fifteen. Frontier: learned indexes, and algorithms with predictions.")

    def learned(self):
        self.ask(r"Replace a B-tree with a model that predicts positions. \\ Smaller and faster?", [r"never",
                 r"sometimes, on smooth key distributions"], 1,
                 say="Replace a search tree with a learned model that predicts where each key sits. Can it win?",
                 reveal="Sometimes: on smooth distributions it's smaller and faster; on adversarial ones it isn't.")
        f = load("frontier")
        head = label(r"A learned index over the corpus's word offsets", font_size=30).to_edge(UP, buff=0.3)
        rows = [[str(r["eps"]), words(r["segments"]), f"{r['model_bytes'] / 1024:,.1f} KiB", f"{r['binary_ns']:.0f}",
                 f"{r['learned_ns']:.0f}"] for r in f["rows"]]
        tab = grid_table([r"error $\varepsilon$", r"segments", r"model", r"binary search, \ ns",
                          r"learned, \ ns"], rows, widths=[1.6, 1.8, 1.8, 2.8, 2.0], row_h=0.42, font_size=20,
                         mono_cols=(), colors=[[WHITE, LAM, HEAD, NO, YES]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        notes = VGroup(
            label(rf"keys: \ the {words(f['n'])} byte offsets where words start \ ({f['key_bytes'] / 1e6:.0f} MB)",
                  font_size=21, color=WHITE),
            label('anchored greedy fit; validate each search bracket; full-search fallback \\\\ every actual query checked independently', font_size=21, color=LAM),
            label(r"Kraska, \ Beutel, \ Chi, \ Dean and Polyzotis (2018): \ ``The case for learned index structures''; "
                  r"\ Ferragina and Vinciguerra's PGM index (2020)", font_size=20, color=GREY_A),
            label('model bytes include native structs, padding and separator keys \\\\ active storage differs from peak requested storage',
                  font_size=21, color=YES),
        ).arrange(DOWN, buff=0.2).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            
            "Here is a guessing index at work. <bookmark mark='a'/> The keys are the places where words begin in "
            "our novels, all in order. <bookmark mark='b'/> The program lays straight lines along them. Each line "
            "says roughly where a key should be, and we know how wrong it can be, so we search only that small "
            "stretch. If the guess still fails, it falls back on ordinary search. <bookmark mark='c'/> Tim Kraska "
            "and colleagues proposed this in 2018, and the PGM index of 2020 does it better than our small "
            "version. <bookmark mark='d'/> The guide is tiny compared with the keys, and the table shows both "
            "sizes and speeds. But small isn't always fast: you still have to find the right line."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def predictions(self):
        f = load("frontier")
        head = label(r"Algorithms with predictions: \ ski rental, \ again", font_size=32).to_edge(UP, buff=0.3)
        lams = sorted({s["lam"] for s in f["ski"]})
        sigmas = sorted({s["sigma"] for s in f["ski"]})
        get = {(s["lam"], s["sigma"]): s for s in f["ski"]}
        rows = [[f"{lam:g}"] + [f"{get[(lam, sg)]['mean']:.2f}" for sg in sigmas] +
                [f"{get[(lam, sigmas[0])]['worst_case']:.1f}"] for lam in lams]
        tab = grid_table([r"$\lambda$"] + [rf"noise {sg:g}$B$" for sg in sigmas] + [r"worst case"], rows,
                         widths=[1.6] + [1.6] * len(sigmas) + [1.8], row_h=0.44, font_size=20, mono_cols=(),
                         colors=[[WHITE] + [YES] * len(sigmas) + [NO]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label('forecast long: buy on $\\lceil\\lambda B\\rceil$; short: $\\lceil B/\\lambda\\rceil$ \\\\ buy at start of day; rent one unit per earlier day', font_size=21, color=WHITE),
            label('published upper bounds: $1+\\lambda$ consistency, $1+1/\\lambda$ robustness \\\\ table: exact discrete worst ratio; two buy-day witnesses', font_size=21, color=YES),
            label('Gaussian noise SD $\\sigma B$; 4,000 seasons per cell; $B=10$ \\\\ finite means are separate from the exact discrete worst bound', font_size=20, color=GREY_A),
            label(r"the same bargain for caching \ (Lykouris and Vassilvitskii, 2018), \ scheduling, \ and Part 23's "
                  r"online problems", font_size=21, color=LAM),
        ).arrange(DOWN, buff=0.2).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            
            "Guesses can guide decisions too. You start skiing. Rent each day, or buy? <bookmark mark='a'/> "
            "Buying costs as much as B days of renting. If the forecast promises a long season, buy early. If it "
            "says short, buy late. A dial called lambda says how much you trust it. <bookmark mark='b'/> Trust it "
            "more, and you do better when it's right, and worse when it's wrong. Both are limited, and the table "
            "shows the exact worst case. <bookmark mark='c'/> Say buying costs ten, and you trust the forecast "
            "almost completely. It says short, and the season lasts a hundred days. You pay a hundred and nine, "
            "when ten would have done. <bookmark mark='d'/> So a guarantee has to cover the day the forecast is "
            "completely wrong."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def gap(self):
        with self.voiceover(
            
            "Why can't theory simply tell us which search is fastest? <bookmark mark='a'/> We had one search, "
            "written four ways, with the same big O. <bookmark mark='b'/> The usual theory counts operations. It "
            "doesn't count nanoseconds. <bookmark mark='c'/> Another theory counts trips to slow memory, one "
            "block at a time. <bookmark mark='d'/> There are even layouts that are good for every block size, "
            "without being told what it is, as long as memory behaves as the theory assumes. <bookmark mark='e'/> "
            "But a real machine also fetches ahead, guesses at branches and shares itself with others. What's "
            "wanted is a theory that looks at a new program, on a new job, and names the winner in advance."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.math(r"O(\log n)", GREY_A, 130), pix.math(r"\neq", NO, 130), B.pic("clock", 2.2), buff=0.8), r"theory counts one thing, the clock another", HEAD),
                B.Panel(B.row(*[pix.box(t, c, 52) for t, c in ((r"plain", GREY_B), (r"no branches", DATA), (r"new layout", LAM), (r"SIMD", CTRL))], buff=0.35), r"one search, written four ways", WHITE),
                B.Panel(B.row(pix.cells(tuple("0110"), color=NO, side=1.0, size=54), B.arrow(), pix.math("1", NO, 180), buff=0.8), r"one model counts operations", NO),
                B.Panel(B.row(B.pic("disc", 2.0), B.arrow(), pix.cells([""] * 6, color=LAM, lit=range(6), side=0.8), B.arrow(), D.chip(1.9), buff=0.5), r"another counts blocks moved", LAM),
                B.Panel(B.row(pix.math(r"\log_B n", HEAD, 150), B.named(pix.math(r"B = \,?", GREY_A, 110), r"it never needs to know", GREY_A, 50), buff=1.2), r"cache-oblivious: good for every block size", HEAD),
                B.Panel(B.row(pix.box(r"model", YES, 66), B.arrow(), pix.box(r"new workload", GREY_A, 60), B.arrow(), pix.math("?", HEAD, 170), buff=0.5), r"the task: a model that predicts what it has not seen", YES),
            ])
        self.clear_scene()

    def open_(self):
        f = load("frontier")
        rr = f["rows"]
        xs = np.log([r["eps"] for r in rr[:4]])
        ys = np.log([f["n"] / r["segments"] for r in rr[:4]])
        slope = float(np.polyfit(xs, ys, 1)[0])
        head = label('Research plans and established baselines', font_size=36).to_edge(UP, buff=0.4)
        qs = VGroup(
            label(r"a cost model that ranks real implementations: \ caches, \ prefetching, \ SIMD, \ branches",
                  font_size=23, color=YES),
            label('dynamic PGM already exists: reproduce it, then scope a narrower update question', font_size=23,
                  color=LAM),
            flush('finite corpus slope versus the IID fixed-slope MET baseline: \\\\ different procedures and regimes; reproduce before comparing', font_size=23, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).next_to(head, DOWN, buff=0.8)
        star = label(r"$\bigstar$ \ the part's research problem takes the third", font_size=22, color=GREY_A
                     ).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            
            "Here are three things you could work on. <bookmark mark='a'/> Build a model that ranks programs it "
            "has never seen, and test it. <bookmark mark='b'/> Learned indexes that can be updated, with a "
            "guarantee, already exist. So rebuild one first, and then ask where it struggles. <bookmark "
            "mark='c'/> There's a theorem about how many lines a learned index needs, when the gaps between keys "
            "are random and independent. Words in a novel aren't random like that, and our program isn't the one "
            "in the theorem. <bookmark mark='d'/> So start where the theorem holds, and see its numbers appear. "
            "Then try real gaps, shuffled gaps and linked ones. A few points on our chart are a description, and "
            "not yet a law."
        ) as vo:
            self.play(FadeIn(head))
            for mk, q in zip("abc", qs):
                vo.wait_until(mk)
                self.play(FadeIn(q, shift=UP * 0.1))
            vo.wait_until("d")
            self.play(FadeIn(star))
        self.wait(0.5)
        self.clear_scene()
