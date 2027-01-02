from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs34.common import (FILEC, HEAD, LAM, NO, PART, YES, curve, load, num)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.design_space()
        self.verified()
        self.zoned()

    def way_in(self):
        with self.voiceover(
            "Ten light switches can be set in one thousand and twenty-four ways. You could try them all before "
            "lunch. <bookmark mark='a'/> Twenty switches make a million. Give each try one second, and it takes "
            "twelve days without sleep. <bookmark mark='b'/> With fifty, you'd need longer than people have been "
            "on Earth. <bookmark mark='c'/> So trying everything soon stops working. To be certain, you need "
            "another kind of argument."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.grid([[1,0,1,1,0,0,1,0,1,1]], side=0.9)), r"ten switches: 1,024 ways"),
                B.Panel(picture("calendar + bulb"), r"twenty: twelve days"),
                B.Panel(picture("p10 + hourglass"), r"fifty: longer than all of us"),
                B.Panel(picture("scales > seal"), r"so how can you be certain?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ storage that can be trusted", r"What is still unsolved?", lit=(2015, 2017, 2020), extra=((2015, r"FSCQ: \ a verified file system"),
                                                           (2017, r"Monkey"), (2020, r"zoned namespaces")), part=PART, said="Chapter sixteen. Frontier: storage that can be trusted.")

    def design_space(self):
        d = load("frontier")
        head = label(r"The LSM design space", font_size=36).to_edge(UP, buff=0.3)
        rows = d["monkey"]
        ax = Axes(x_range=[0, 10, 2], y_range=[-2, 1, 1], x_length=6.4, y_length=3.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).move_to([-2.2, -0.3, 0])
        xt = VGroup(*[label(str(x), font_size=16, color=GREY_B).next_to(ax.c2p(x, -2), DOWN, buff=0.1)
                      for x in (2, 4, 6, 8, 10)])
        yt = VGroup(*[MathTex(rf"10^{{{y}}}", font_size=18, color=GREY_B).next_to(ax.c2p(0, y), LEFT, buff=0.1)
                      for y in (-2, -1, 0, 1)])
        xl = label(r"Bloom filter memory, \ bits per key", font_size=17, color=GREY_A).next_to(xt, DOWN, buff=0.08)
        yl = label(r"wasted reads per lookup of an absent key", font_size=17, color=GREY_A).next_to(
            ax, UP, buff=0.1).align_to(ax, LEFT)
        xs = [r["bits"] for r in rows]
        cu = curve(ax, xs, [math.log10(r["uniform"]) for r in rows], NO)
        cm = curve(ax, xs, [math.log10(r["monkey"]) for r in rows], YES)
        r10 = rows[-1]
        notes = VGroup(
            label(r"the same bits per key at every level", font_size=19, color=NO),
            flush(r"Monkey \ (Dayan, Athanassoulis and Idreos, 2017): \\ more bits for the small levels, \ "
                  r"false-positive \\ rates proportional to level size", font_size=19, color=YES),
            flush(rf"at 10 bits a key: \ {r10['uniform']:.3f} against {r10['monkey']:.3f}, \\ "
                  rf"${r10['uniform'] / r10['monkey']:.1f}\times$ fewer, \ for no extra memory", font_size=19,
                  color=WHITE),
            flush(r"Dostoevsky \ (2018), \ lazy leveling, \ and tuning \\ for a changing workload: \ open", font_size=19,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([4.2, 0.0, 0])
        foot = label(rf"a leveled tree of {d['levels']} levels, \ ratio {d['ratio']}: \ the analytic model of the paper",
                     font_size=16, color=GREY_B).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            
            "Chapter 14 found that no LSM design wins on every cost. Could you at least spend the memory better? "
            "<bookmark mark='a'/> The usual tree gives every key the same number of Bloom filter bits, at every "
            "level. So every level is wrong equally often, and a lookup for a missing key wastes that much at "
            "each one. <bookmark mark='b'/> In 2017 Dayan, Athanassoulis and Idreos noticed how different the "
            "levels are in size. Extra bits for a small level cost almost nothing. So give the small levels more "
            "bits per key, and the big one fewer, until each level's false-positive rate is proportional to its "
            "size. <bookmark mark='c'/> With the same memory in total, the wasted reads fall three and a half "
            "times. <bookmark mark='d'/> Their next design, Dostoevsky, mixed leveling and tiering within one "
            "tree. How to choose a design, and change it as the work changes, is still open."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(foot))
            vo.wait_until("a")
            self.play(Create(cu), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(cm), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def verified(self):
        self.ask(r"$k$ writes between flushes. \\ Possible disks after a crash:", [r"$k$", r"$2^k$"], 1,
                 say="With k writes between flushes, how many different disks can a crash leave behind?",
                 reveal="Two to the k: any subset may have landed.")
        d = load("frontier")
        head = label(r"Verified crash consistency", font_size=36).to_edge(UP, buff=0.3)
        # the checker also counts the finished operation, which is the last of the 2^k once more
        g = [{**r, "states": r["states"] - 1} for r in d["grow"]]
        W = 5.0
        mx = math.log10(max(r["states"] for r in g))
        bars = VGroup()
        for k, r in enumerate(g):
            w = max(0.1, W * math.log10(r["states"]) / mx)
            rect = Rectangle(width=w, height=0.42, stroke_width=0, fill_color=NO, fill_opacity=0.8)
            bars.add(VGroup(label(rf"{r['writes']} writes", font_size=18, color=GREY_A), rect,
                            label(rf"{num(r['states'])} crash states", font_size=18, color=WHITE)))
        for k, b in enumerate(bars):
            b[0].move_to([-5.3, 1.6 - 0.6 * k, 0], aligned_edge=LEFT)
            b[1].move_to([-3.7, 1.6 - 0.6 * k, 0], aligned_edge=LEFT)
            b[2].next_to(b[1], RIGHT, buff=0.15)
        bl = label(r"our checker, \ no ordering: \ $2^k$ for $k$ writes between flushes \ (log scale)", font_size=17,
                   color=GREY_B).next_to(bars, UP, buff=0.2).align_to(bars, LEFT)
        items = VGroup(*[VGroup(label(a, font_size=20, color=c), label(b, font_size=17, color=GREY_A)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.05) for a, b, c in (
            (r"FSCQ \ (Chen et al., 2015)", r"a file system proved correct in Coq: \ after any crash, \ recovery "
                                            r"restores a state the specification allows", YES),
            (r"Yggdrasil \ (Sigurbjarnarson et al., 2016)", r"file systems verified push-button, \ by an SMT solver",
             LAM),
            (r"CrashMonkey \ (Mohan et al., 2018)", r"bounded, systematic crash testing of Linux file systems: \ new "
                                                    r"bugs in widely used ones", HEAD),
            (r"still open", r"verified file systems as fast as ext4, \ with concurrency and delayed allocation; \ "
                            r"a precise model of what real drives promise", NO),
        )]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(DOWN, buff=0.4).to_edge(LEFT, buff=0.8)
        with self.voiceover(
            "Our checker tried every crash, and that does not scale. <bookmark mark='a'/> With k writes between "
            "flushes the disk can be left in two to the k states: eight for three writes, over a thousand for ten. "
            "Exhaustive checking works for small operations, not for whole programs. <bookmark mark='b'/> So "
            "researchers prove instead. FSCQ, in 2015, was a file system proved correct in the Coq proof assistant, "
            "with a logic for crashes: whatever point it crashes at, recovery leads to a state its specification "
            "allows. <bookmark mark='c'/> Yggdrasil made such proofs push-button, by handing them to an SMT solver. "
            "<bookmark mark='d'/> CrashMonkey went the other way, testing Linux file systems systematically over "
            "short sequences of operations, and found new bugs in widely used ones. <bookmark mark='e'/> What is "
            "missing is a verified file system as fast as ext4, with concurrency and delayed allocation, and a precise "
            "model of what real drives actually promise."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bl))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.25))
            for mk, it in zip("bcde", items):
                vo.wait_until(mk)
                self.play(FadeIn(it, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def zoned(self):
        d = load("frontier")
        head = label(r"Zoned storage: \ the host does the cleaning", font_size=36).to_edge(UP, buff=0.3)
        zones = VGroup()
        for k, fill in enumerate((1.0, 1.0, 0.55, 0.0, 0.0)):
            z = Rectangle(width=2.0, height=0.7, stroke_color=GREY_B, stroke_width=1.5)
            f = Rectangle(width=max(0.01, 2.0 * fill), height=0.7, stroke_width=0, fill_color=FILEC,
                          fill_opacity=0.5).align_to(z, LEFT)
            wp = Line(UP * 0.4, DOWN * 0.4, color=HEAD, stroke_width=3).move_to(z.get_left() + RIGHT * 2.0 * fill) \
                if 0 < fill < 1 else VectorizedPoint()
            zones.add(VGroup(z, f, wp, label(rf"zone {k}", font_size=15, color=GREY_B).next_to(z, DOWN, buff=0.08)))
        zones.arrange(RIGHT, buff=0.15).next_to(head, DOWN, buff=0.6)
        wpl = label(r"write pointer: \ append only; \ reset a whole zone at once", font_size=18, color=HEAD).next_to(
            zones, DOWN, buff=0.35)
        z = d["zns"]
        lines = VGroup(
            label(r"shingled disks \ (tracks overlap like roof tiles) \ and NVMe zoned SSDs \ (2020) \ expose "
                  r"zones", font_size=20, color=WHITE),
            label(rf"no hidden garbage collector: \ the host writes sequentially: \ amplification {z['sequential']:.1f}, "
                  rf"\ against {z['random']:.1f} for random writes on 7\% spare \ (chapter 3's simulator)",
                  font_size=20, color=YES),
            label(r"log-structured designs fit at once: \ LFS, \ LSM trees \ (RocksDB on zones), \ F2FS", font_size=20,
                  color=LAM),
            label(r"open: \ general file systems and databases on zones, \ without the device's help", font_size=20,
                  color=NO),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Chapter 3's translation layer hides flash behind the old interface of rewritable blocks, and pays for it "
            "in write amplification and spare capacity. Zoned storage stops pretending. <bookmark mark='a'/> Shingled "
            "disks, whose tracks overlap like roof tiles, and the zoned SSDs standardized for NVMe in 2020, divide "
            "themselves into zones. Each zone is written strictly in order, at a write pointer, and reset as a "
            "whole. <bookmark mark='b'/> The device no longer cleans; the host does, and it can write sequentially by "
            "design. In our simulator, rewriting pages in order gives an amplification of exactly one, against seven "
            "and a half for random writes on the same spare space. <bookmark mark='c'/> Log-structured software fits "
            "zones naturally: LFS, LSM trees, flash file systems. <bookmark mark='d'/> Bringing everything else along "
            "is open."
        ) as vo:
            self.play(FadeIn(head), FadeIn(zones), FadeIn(wpl))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()
