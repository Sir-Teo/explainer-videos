from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs17.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, slots, words)


class Probing(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.linear()
        self.knuth()
        self.measured()
        self.robin()

    def way_in(self):
        with self.voiceover(
            "You drive into a long car park, heading for your usual space. Somebody is in it. <bookmark "
            "mark='a'/> So you take the next one along, or the one after that. <bookmark mark='b'/> On a quiet "
            "morning that costs nothing. On a Saturday you crawl past a whole row, and then you're in the next "
            "driver's way too. <bookmark mark='c'/> How full can it get before everyone is crawling?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("car > !car"), r"your usual space is taken"),
                B.Panel(pix.cells(['','','','',''], lit=(1, 2), side=1.5), r"try the next one along"),
                B.Panel(picture("car*12"), r"a whole row to crawl past"),
                B.Panel(picture("gauge_face > ?"), r"how full is too full?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Open addressing", r"Can the table itself hold the overflow?", lit=(1963,), extra=((1963, r"Knuth: \ linear probing analysed"),), part=PART, said="Chapter three. Open addressing.")

    def linear(self):
        self.ask(r"Linear probing, the table 90\% full. \\ An unsuccessful search takes about...",
                 [r"2 probes", r"10 probes", r"50 probes"], 2,
                 say="A linear-probing table is ninety percent full. About how many probes does an unsuccessful search take?",
                 reveal="About fifty: Knuth's formula, one half of one plus one over one minus alpha, squared.")
        d = load("probing")
        head = label(r"Linear probing: \ try the next slot", font_size=34).to_edge(UP, buff=0.3)
        snaps = d["snaps"]
        rows = VGroup()
        for s in snaps:
            sl = slots(s["slots"], w=0.17, h=0.42, color=DATA)
            lab = label(rf"{s['n']} keys", font_size=18, color=GREY_B).next_to(sl, LEFT, buff=0.25)
            cl = label(rf"longest cluster {s['clusters'][0]}", font_size=17, color=NO).next_to(sl, RIGHT, buff=0.25)
            rows.add(VGroup(lab, sl, cl))
        rows.arrange(DOWN, buff=0.3, aligned_edge=RIGHT).next_to(head, DOWN, buff=0.5)
        if rows.width > 13:
            rows.scale_to_fit_width(13)
        pts = VGroup(
            label(r"every key lives in the table: \ on a collision, \ probe $h, h+1, h+2, \ldots$ until a free slot",
                  font_size=21, color=GREY_A),
            label(r"one array, \ no pointers: \ the next probe is usually in the same cache line", font_size=21,
                  color=YES),
            label(r"but runs of full slots merge and grow: \ \textbf{primary clustering}", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "A chain sends you all over memory. What if every key stayed in the table itself? <bookmark "
            "mark='a'/> When a slot is taken, try the next one, and the next, until you find a free one. To find "
            "a key, follow the same path. That's called linear probing. <bookmark mark='b'/> It's fast, because "
            "the next slot is almost always in the piece of memory the processor has just fetched. <bookmark "
            "mark='c'/> But watch a table of sixty-four slots fill up. Full slots form runs. Any key that lands "
            "in a run joins its end, so long runs grow faster than short ones, and then they merge. This is "
            "clustering."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]), FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), FadeIn(rows[3]), FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def knuth(self):
        with self.voiceover(
            
            "Donald Knuth worked out how long these walks are, when keys land at random in a large table. "
            "<bookmark mark='a'/> To find a key that's there takes about this many steps on average. Alpha is how "
            "full the table is. <bookmark mark='b'/> To learn that a key isn't there, or to add one, the free "
            "fraction is squared. Near the end, that's far worse. <bookmark mark='c'/> If every probe jumped to a "
            "random place instead, this simpler formula would be close. <bookmark mark='d'/> Half full, linear "
            "probing takes one and a half steps to find a key, and two and a half to miss one. Ninety percent "
            "full, it's five and a half, and fifty and a half. <bookmark mark='e'/> So leave some room. The empty "
            "slots are what keep the walks short."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(pix.cells([""] * 10, color=DATA, lit=(1, 4, 5, 6, 7), side=0.95), r"how long is the walk to a free slot?", HEAD),
                B.Panel(B.row(B.named(pix.tick(1.2), r"found", YES, 60), pix.math(r"\tfrac12\Bigl(1 + \tfrac{1}{1 - \alpha}\Bigr)", YES, 130), buff=1.0), r"searching for a key that is there", YES),
                B.Panel(B.row(B.named(pix.cross(1.2), r"not there", NO, 60), pix.math(r"\tfrac12\Bigl(1 + \tfrac{1}{(1 - \alpha)^2}\Bigr)", NO, 130), buff=1.0), r"for one that is not: a square appears", NO),
                B.Panel(B.row(B.pic("dice", 2.2), pix.math(r"\tfrac{1}{1 - \alpha}", GREY_A, 170), buff=1.0), r"if every probe were at random", GREY_A),
                B.Panel(B.bars([(1.5, "1.5", r"half full: found", YES), (2.5, "2.5", r"half full: not", NO), (5.5, "5.5", r"90\% full: found", YES), (50.5, "50.5", r"90\% full: not", NO)], 2.0, 1.2), r"steps on average, and what a crowded table costs", HEAD),
                B.Panel(pix.cells([""] * 10, color=DATA, lit=(0, 1, 2, 4, 6, 7), side=0.95), r"so leave some room", GREY_A),
            ])
        self.clear_scene()

    def measured(self):
        d = load("probing")
        rows = [r for r in d["rows"] if r["alpha"] <= 0.9]
        head = label(rf"Measured: \ a table of {words(d['m'])} slots", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 0.95, 0.1], y_range=[0, np.log10(60), 0.5], x_length=6.6, y_length=4.0,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=0.9).shift(DOWN * 0.3)

        def curve(key, color, dash=False):
            pts = [ax.c2p(r["alpha"], np.log10(r[key])) for r in rows]
            if dash:
                return DashedVMobject(VMobject().set_points_smoothly(pts), num_dashes=30).set_color(color)
            return VGroup(VMobject(color=color, stroke_width=3).set_points_as_corners(pts),
                          *[Dot(p, radius=0.05, color=color) for p in pts])
        lm, lt = curve("linear_miss", NO), curve("knuth_miss", NO, dash=True)
        hm, ht = curve("linear_hit", YES), curve("knuth_hit", YES, dash=True)
        dm = curve("double_miss", LAM)
        xt = VGroup(*[label(f"{v:.1f}", font_size=15, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1)
                      for v in (0.1, 0.3, 0.5, 0.7, 0.9)])
        yt = VGroup(*[label(t, font_size=15, color=GREY_B).next_to(ax.c2p(0, np.log10(v)), LEFT, buff=0.1)
                      for v, t in ((1, "1"), (3, "3"), (10, "10"), (30, "30"))])
        xl = label(r"load factor \ $\alpha$", font_size=17, color=GREY_B).next_to(xt, DOWN, buff=0.1)
        yl = label(r"probes, \ log scale", font_size=17, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        key = VGroup(
            label(r"linear probing, \ insert: \ measured \ (dashed: \ Knuth)", font_size=19, color=NO),
            label(r"linear probing, \ successful find", font_size=19, color=YES),
            label(r"double hashing: \ observed misses; \ not uniform permutations", font_size=19, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.5).shift(UP * 0.6)
        r5 = next(r for r in rows if r["alpha"] == 0.5)
        r8 = next(r for r in rows if r["alpha"] == 0.8)
        nums = label(rf"at $\alpha = 0.5$: \ {r5['linear_miss']:.2f} \ (Knuth {r5['knuth_miss']:.2f}); \ "
                     rf"at $0.8$: \ {r8['linear_miss']:.1f} \ ({r8['knuth_miss']:.1f})", font_size=19,
                     color=GREY_A).next_to(key, DOWN, buff=0.4).align_to(key, LEFT)
        panel = VGroup(key, nums)
        if panel.width > 5.7:
            panel.scale_to_fit_width(5.7)
        panel.to_edge(RIGHT, buff=0.45)
        with self.voiceover(
            
            
            "Now measure it. <bookmark mark='a'/> Each dot is a new table, with new keys and a new random hash. "
            "Red is the cost of finding that a key isn't there. <bookmark mark='b'/> The dashed line is Knuth's "
            "formula. Each dot is a single table, so small gaps don't mean much. <bookmark mark='c'/> Green is "
            "the cost of finding a key that is there. <bookmark mark='d'/> The last line is double hashing. After "
            "a collision, each key jumps ahead by a step of its own."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(Create(lm), Create(lt), FadeIn(key[0]), run_time=2)
            vo.wait_until("b")
            self.play(FadeIn(nums))
            vo.wait_until("c")
            self.play(Create(hm), Create(ht), FadeIn(key[1]))
            vo.wait_until("d")
            self.play(Create(dm), FadeIn(key[2]))
        self.wait(0.3)
        self.clear_scene()

    def robin(self):
        d = load("probing")
        r = next(x for x in d["rows"] if x["alpha"] == 0.9)
        head = label(r"Robin Hood hashing \ (Celis, \ 1986)", font_size=34).to_edge(UP, buff=0.3)
        tab = grid_table([r"$\alpha = 0.9$", r"mean probes", r"variance", r"worst"], [
            [r"linear probing", f"{r['linear_mean']:.2f}", f"{r['linear_var']:.1f}",
             str(r["linear_max"] + 1)],
            [r"Robin Hood", f"{r['robin_mean']:.2f}", f"{r['robin_var']:.1f}", str(r["robin_max"] + 1)],
        ], widths=[3.6, 2.6, 2.4, 2.0], row_h=0.6, font_size=22, mono_cols=(),
            colors=[[NO, WHITE, NO, NO], [YES, WHITE, YES, YES]]).next_to(head, DOWN, buff=0.42)
        pts = VGroup(
            label(r"on a collision, \ the key farther from its home slot keeps the slot; \ the other moves on",
                  font_size=22, color=GREY_A),
            label(r"identical keys/order/home hash: \ same displacement sum; \ observed spread differs",
                  font_size=22, color=YES),
            label(r"grouped-control-byte tables are a distinct design; \ vector widths depend on the implementation "
                  r"and target hardware", font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.3)
        # keys 0..4 have shared homes [0,0,1,0,2].
        from explainer.cs.algo import ds as D
        home = lambda k: [0, 0, 1, 0, 2][k]
        lp, rh = D.LinearProbing(8, home), D.RobinHood(8, home)
        for k in range(5):
            lp.insert(k); rh.insert(k)
        examples = VGroup()
        for name, table, color in [('LP', lp, NO), ('RH', rh, YES)]:
            values = [(v[0] if isinstance(v, tuple) else v) for v in table.t]
            row = slots([v is not None for v in values], w=0.55, h=0.42, color=color)
            labels = VGroup(*[mono(str(v), 17, WHITE).move_to(row[i]) for i,v in enumerate(values) if v is not None])
            tag = mono(name, 18, color).next_to(row, LEFT, buff=0.16)
            examples.add(VGroup(row, labels, tag))
        examples.arrange(DOWN, buff=0.2).move_to(DOWN * 0.5)
        witness_note = label(r"keys 0..4: \ homes 0,0,1,0,2; \ same occupied slots and total displacement",
                             font_size=19, color=HEAD).next_to(examples, DOWN, buff=0.18)
        with self.voiceover(
            
            "Could the luck be shared out more fairly? <bookmark mark='a'/> In Robin Hood hashing, the key that's "
            "further from home takes the slot, and the one that's closer moves on. <bookmark mark='b'/> Both "
            "tables hold the same keys in the same slots, so the average search is exactly as long. But the "
            "spread is smaller, and so is the worst case. <bookmark mark='c'/> Many modern tables do something "
            "else, and check a whole group of slots at once."
        ) as vo:
            self.play(FadeIn(head), FadeIn(examples), FadeIn(witness_note))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(tab), FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()
