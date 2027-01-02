from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, bar_chart, box, fmt,
                                  load, mono)

VICTIM = ["victim: lw   t2, 0(s1)       # array1_size",
          "        bgeu a0, t2, out     # the bounds check: x < size?",
          "        add  t3, s0, a0",
          "        lbu  t3, 0(t3)       # array1[x]",
          "        slli t3, t3, 6",
          "        add  t3, t3, s2",
          "        lbu  t3, 0(t3)       # probe[array1[x] * 64]",
          "out:    ret"]


class Spectre(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.channel()
        self.gadget()
        self.attack()
        self.probe()
        self.mitigate()
        self.world()

    def way_in(self):
        with self.voiceover(
            "You come home, and your brother says he's been doing his homework all afternoon. <bookmark "
            "mark='a'/> The television is off. The remote is back in its place. Nothing to see. <bookmark "
            "mark='b'/> Then you put your hand on the back of the set, and it's warm. <bookmark mark='c'/> A "
            "processor can guess wrong and take everything back, neatly. But what about the warmth?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.3, '#FFD166'), B.pic('speech', 1.7), B.pic('quill', 2.0), buff=0.6), r"homework, all afternoon"),
                B.Panel(B.row(D.tv(3.2), pix.tick(1.1), buff=0.9), r"everything in its place"),
                B.Panel(B.row(D.tv(2.9), B.pic('hand', 2.0), B.pic('thermometer', 2.2), buff=0.6), r"but it's warm"),
                B.Panel(B.row(D.chip(2.4), B.pic('thermometer', 2.2), B.say_(r'?', '#FFD166', 140), buff=0.8), r"what does a wrong guess leave?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Spectre", "Can squashed execution leave a cache trace?", lit=(2014, 2018), extra=((2014, r"Flush+Reload"), (2018, r"Spectre and Meltdown")), part=PART, said="Chapter nine. Spectre.")

    # ------------------------------------------------------------------
    def channel(self):
        head = label(r"A cache remembers what was touched", font_size=36).to_edge(UP, buff=0.35)
        n = 16
        lines = VGroup(*[Rectangle(width=0.6, height=0.6, stroke_color=GREY_C, stroke_width=1.5) for _ in range(n)])
        lines.arrange(RIGHT, buff=0.08).move_to(UP * 1.0)
        idx = VGroup(*[label(str(k), font_size=16, color=GREY_B).next_to(l, DOWN, buff=0.08) for k, l in
                       enumerate(lines)])
        cap = note(r"a probe array: \ 256 cache lines, \ one per possible byte \ (16 shown)", font_size=20).next_to(
            lines, UP, buff=0.2)
        hot = lines[11].copy().set_fill(YES, opacity=0.8).set_stroke(YES)
        times = VGroup()
        for k, l in enumerate(lines):
            t = 2 if k == 11 else 60
            times.add(label(str(t), font_size=18, color=YES if k == 11 else NO).next_to(idx[k], DOWN, buff=0.25))
        tl = note(r"cycles to read each line", font_size=20).next_to(times, DOWN, buff=0.15)
        facts = VGroup(
            label(r"1. \ flush every line \quad 2. \ let the victim run \quad 3. \ time a read of every line",
                  font_size=24, color=GREY_A),
            label(r"the fast one is the line the victim touched: \ Flush+Reload \ (Yarom and Falkner, 2014)",
                  font_size=24, color=HEAD),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "Remember: memory is slow, so a processor keeps what it used last in a small, fast store, the cache. "
            "That can be used to spy. Everything here happens inside our simulator. <bookmark mark='a'/> Lay out "
            "two hundred and fifty-six lines of memory, one for every value that a byte can have. Here are "
            "sixteen of them. <bookmark mark='b'/> Now the victim touches one of them. That line is now in the "
            "cache. <bookmark mark='c'/> Then read them all, and time each one. A cold line takes sixty cycles. "
            "The warm one takes two, plus the time it takes to measure. <bookmark mark='d'/> The fast one gives "
            "it away. This only works if the two of them share that memory, and if the spy has a good clock. On "
            "our machine, both are true."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cap))
            self.play(LaggedStart(*[FadeIn(l) for l in lines], lag_ratio=0.05), FadeIn(idx))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(hot))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(t) for t in times], lag_ratio=0.05), FadeIn(tl))
            vo.wait_until("d")
            self.play(FadeIn(facts))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def gadget(self):
        self.ask(r"The bounds check rejects an out-of-range index. \\ Can the byte out there still leak?", [r"no",
                 r"yes, through the cache"], 1,
                 say="The bounds check rejects the index. Can the secret byte out there still leak?",
                 reveal="Yes. The core ran ahead before the check finished, and the cache remembers what it touched.")
        head = label(r"The victim: \ a bounds check", font_size=36).to_edge(UP, buff=0.3)
        c = VGroup(mono("if (x < array1_size)", 24), mono("    y = probe[array1[x] * 64];", 24)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.15).move_to(UP * 2.0)
        code = VGroup(*[mono(s, 19) for s in VICTIM]).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(c, DOWN,
                                                                                                    buff=0.45)
        mem = VGroup()
        cells = ["0"] * 4 + ["…"] + ["0"] * 2 + ["P", "E", "B", "B", "L", "E"]
        for k, t in enumerate(cells):
            r = Rectangle(width=0.5, height=0.5, stroke_color=INF if k < 7 else NO, stroke_width=1.5)
            mem.add(VGroup(r, Text(t, font="DejaVu Sans Mono", font_size=16, color=GREY_A if k < 7 else NO).move_to(r)))
        mem.arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.9)
        b1 = Brace(mem[:7], DOWN, color=INF)
        l1 = label(r"array1: \ 16 bytes", font_size=20, color=INF).next_to(b1, DOWN, buff=0.08)
        b2 = Brace(mem[7:], DOWN, color=NO)
        l2 = label(r"a secret, \ just past the end", font_size=20, color=NO).next_to(b2, DOWN, buff=0.08)
        with self.voiceover(
            
            "Here's the victim. It's an ordinary piece of code, and it's careful. <bookmark mark='a'/> You give "
            "it a number, and it checks that the number is within the array. Only then does it read that byte, "
            "and use it to pick one of the lines. <bookmark mark='b'/> These are the actual instructions. First "
            "the check, then the byte, then a shift to find the right line. <bookmark mark='c'/> And just past "
            "the end of the array lies a secret: six bytes that spell PEBBLE. Ask for number sixteen, and the "
            "check says no. So the secret is safe. Isn't it?"
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(c))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(x) for x in code], lag_ratio=0.1))
            vo.wait_until("c")
            self.play(FadeIn(mem), FadeIn(b1), FadeIn(l1), FadeIn(b2), FadeIn(l2))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def attack(self):
        head = label("The attack in the simulated core/cache", font_size=36).to_edge(UP, buff=0.3)
        steps = VGroup(
            flush("1. \\ flush probes, then train six in-bounds calls; \\ line 0 becomes warm", font_size=24, color=DATA),
            flush("2. \\ evict \\texttt{array1\\_size}, \\ then execute the model timer barrier", font_size=24,
                  color=INF),
            label(r"3. \ call it with x = 16, \ 17, \ \dots: \ past the end", font_size=24, color=NO),
            flush("4. \\ time probe lines 1 to 255; \\ omit training-warmed line 0", font_size=24, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_corner(UL, buff=0.45).shift(DOWN * 0.5)
        # a schematic of step 3, from the core's behaviour
        x0, y0, cw = -2.2, -1.2, 0.075
        bars = VGroup()
        rows = [(r"\texttt{lw t2, size}", 0, 60, INF, r"a miss: \ 60 cycles"),
                (r"\texttt{bgeu}: \ guessed \textit{in bounds}", 60, 61, NO, r""),
                (r"\texttt{lbu}: \ array1[16] = `P'", 3, 5, CTRL, r""),
                (r"\texttt{lbu}: \ probe[`P' $\times$ 64]", 7, 67, CTRL, r"fills a cache line"),
                (r"check resolves: \ squash", 61, 62, NO, r"")]
        for k, (nm, a, b, col, side) in enumerate(rows):
            y = y0 - k * 0.48
            lab = label(nm, font_size=19, color=GREY_A).move_to([x0 - 0.2, y, 0], aligned_edge=RIGHT)
            bar = Rectangle(width=(b - a) * cw, height=0.3, stroke_width=0, fill_color=col, fill_opacity=0.8)
            bar.move_to([x0 + a * cw + (b - a) * cw / 2, y, 0])
            s = label(side, font_size=17, color=col).next_to(bar, UP, buff=0.04).align_to(bar, RIGHT) if side else \
                VectorizedPoint()
            bars.add(VGroup(lab, bar, s))
        bars.shift(RIGHT * 2.2)
        squash = DashedLine([x0 + 2.2 + 61 * cw, y0 + 0.4, 0], [x0 + 2.2 + 61 * cw, y0 - 2.3, 0], color=NO)
        after = label("younger architectural results are squashed; \\\\ the transient access leaves a modeled cache effect",
                      font_size=22, color=HEAD).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "Here's the attack, step by step. <bookmark mark='a'/> Clear all the lines. Then call the victim six "
            "times with honest numbers. The predictor learns: the check always passes. <bookmark mark='b'/> Next, "
            "push the size of the array out of the cache. Now the check has to wait for slow memory. <bookmark "
            "mark='c'/> And now ask for number sixteen. The machine can't check yet, so it guesses: fine, as "
            "always. It reads the secret byte, a P, and touches the line for P. <bookmark mark='d'/> Then the "
            "size arrives. Wrong guess. Everything is thrown away, and the program sees nothing. But the line for "
            "P is still warm."
        ) as vo:
            self.play(FadeIn(head))
            for mk, s in zip("ab", steps[:2]):
                if mk != "a":
                    vo.wait_until(mk)
                self.play(FadeIn(s, shift=RIGHT * 0.1))
                if mk == "a":
                    vo.wait_until(mk)
            vo.wait_until("c")
            self.play(FadeIn(steps[2]))
            self.play(FadeIn(bars[0]))
            self.play(FadeIn(bars[2]), FadeIn(bars[3]))
            vo.wait_until("d")
            self.play(FadeIn(bars[1]), FadeIn(bars[4]), Create(squash))
            self.play(FadeIn(after), FadeIn(steps[3]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def probe(self):
        d = load("spectre")
        head = label("Step 4: \\ time lines 1 to 255; \\ training warmed line 0", font_size=36).to_edge(UP, buff=0.3)
        r = d["rounds"][0]
        ax = Axes(x_range=[0, 256, 32], y_range=[0, 70, 20], x_length=11.5, y_length=3.2, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(UP * 0.2)
        ax.y_axis.add_numbers([0, 20, 40, 60], font_size=16, num_decimal_places=0)
        bars = VMobject(color=NO, stroke_width=2.5).set_points_as_corners([ax.c2p(k + 1, v) for k, v in enumerate(r)])
        k = int(np.argmin(r)) + 1
        dip = Dot(ax.c2p(k, min(r)), radius=0.1, color=YES)
        tag = label(rf"line {k} \ = \ `{chr(k)}': \ {min(r)} cycles", font_size=24, color=YES).next_to(
            ax.c2p(k, 30), RIGHT, buff=0.2)
        xl = note(r"probe line \ (a byte value)", font_size=20).next_to(ax, DOWN, buff=0.15)
        yl = note(r"cycles to read it", font_size=20).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        out = d["leaked"]
        letters = VGroup(*[Text(ch, font="DejaVu Sans Mono", font_size=40, color=NO) for ch in out]).arrange(
            RIGHT, buff=0.25).to_edge(DOWN, buff=0.6)
        cap = label(rf"six rounds, \ {d['cycles']:,} cycles: \ the console prints", font_size=24,
                    color=GREY_A).next_to(letters, UP, buff=0.25)
        with self.voiceover(
            
            "Now put your hand on the back of the television. We read lines one to two hundred and fifty-five. "
            "Line zero is no use, because the honest calls warmed it. <bookmark mark='a'/> Each bar is the time "
            "for one line. <bookmark mark='b'/> One is fast: line eighty. Five cycles, and sixty-three for all "
            "the others. Eighty is the code for the letter P. <bookmark mark='c'/> Do it again for the next byte, "
            "and the next. Six rounds, and there it is: PEBBLE. This is our own little machine, with its own "
            "rules. It doesn't show that any computer you own would leak."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl))
            self.play(Create(bars), run_time=2.5)
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(dip, scale=2), FadeIn(tag))
            vo.wait_until("c")
            self.play(FadeIn(cap))
            self.play(LaggedStart(*[FadeIn(l, scale=1.4) for l in letters], lag_ratio=0.35), run_time=2.0)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def mitigate(self):
        d = load("spectre")
        m = d["mitigations"]
        v = d["victim_cost"]
        head = label(r"Two fixes, \ and what they cost", font_size=36).to_edge(UP, buff=0.3)
        fence = VGroup(mono("bgeu a0, t2, out", 17), mono("lw   t3, 8(a5)    # barrier", 17,
                                                          color=HEAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        mask = VGroup(mono("bgeu a0, t2, out", 17), mono("sltu t3, a0, t2   # 1 if in bounds", 17, color=HEAD),
                      mono("sub  t3, zero, t3  # all ones, or 0", 17, color=HEAD),
                      mono("and  a0, a0, t3    # x, or 0", 17, color=HEAD)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08)
        t1 = label("custom model timer barrier; follow ISA-specific rules on hardware", font_size=22, color=DATA)
        t2 = label("unsigned index mask; valid element zero and preserved dependency", font_size=22, color=YES)
        col1 = VGroup(t1, fence).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        col2 = VGroup(t2, mask).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        cols = VGroup(col1, col2).arrange(RIGHT, buff=1.0, aligned_edge=UP).move_to(UP * 1.2)
        if cols.width > 13.0:
            cols.scale_to_fit_width(13.0)
        res = VGroup(
            label("both decoders fail to recover \\texttt{PEBBLE}; \\\\ tested nonzero lines: 63 cycles each in these mitigated runs", font_size=22, color=GREY_A),
            label(rf"cost per call of the victim: \ {v['None']['per_call']:.1f} \ $\to$ \ "
                  rf"{v['fence']['per_call']:.1f} cycles \ (barrier), \ {v['mask']['per_call']:.1f} \ (mask)",
                  font_size=24, color=HEAD),
        ).arrange(DOWN, buff=0.2).move_to(DOWN * 1.3)
        why = label("finite gadget result; barrier and masking guarantees depend on the model", font_size=24,
                    color=GREY_A).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "How do you stop it? Here are two ways. <bookmark mark='a'/> The first puts a barrier after the "
            "check. Nothing behind it may run until it's settled. Ours is home-made. Real chips each have their "
            "own kind. <bookmark mark='b'/> The second does a bit of arithmetic. If the number is allowed, it "
            "stays as it is. If not, it becomes zero. <bookmark mark='c'/> So even on the wrong path, the machine "
            "can only read the first byte of the array, and that's no secret. <bookmark mark='d'/> With either "
            "one, our attack comes back with nothing. <bookmark mark='e'/> And both cost time on every honest "
            "call, as you can see. On a real program, you'd have to measure it, and check that nothing undoes the "
            "protection."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(col1))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(col2))
            vo.wait_until("c")
            self.play(FadeIn(res[0]))
            vo.wait_until("d")
            self.play(FadeIn(res[1]))
            vo.wait_until("e")
            self.play(FadeIn(why))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def world(self):
        with self.voiceover(
            
            "The world found out in January 2018. There were two families of attack. <bookmark mark='a'/> Spectre "
            "tricks the processor into a wrong guess, and reads the traces. What you just saw is one kind of it. "
            "<bookmark mark='b'/> Meltdown was different. Some processors checked too late whether a program was "
            "allowed to read something at all. <bookmark mark='c'/> Operating systems, browsers, compilers and "
            "chips all had to change. Which fix you need depends on which chip you have. Speculation does not "
            "make every chip open to every attack. But we learned something: a program can be perfectly correct, "
            "and the machine can still tell its secrets."
        ) as vo:
            B.storyboard(self, vo, ["a", "b", "c", "Speculation does not"], [
                B.Panel(B.pair(B.pic("calendar"), B.say_(r"2018", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"January 2018"),
                B.Panel(B.then(B.pair(B.pic("dice")), B.pair(B.pic("speaker"))), r"Spectre: a wrong guess that leaves a trace"),
                B.Panel(B.pair(B.door(), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"Meltdown: the check that came late"),
                B.Panel(B.pair(D.chip(1.6), B.pic("browser"), D.laptop(2.4), h=2.2, w=3.0, buff=0.6), r"everyone had to patch"),
                B.Panel(B.pair(B.pic("shield_check"), B.say_(r"?", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"not every chip, not every attack"),
            ])
        self.clear_scene()
        self.checkpoint(
            [(r"Why does a reorder buffer make exceptions precise?", r"Results commit in program order; younger ones can be discarded"),
             (r"How did Spectre leak a secret?", r"Speculative loads left traces in the cache, read back by timing")],
            narration="Checkpoint. How does the reorder buffer make exceptions precise? And how did Spectre leak a secret?",
            answers_narration="Results commit in program order, so anything younger than a fault can be discarded. And "
                              "speculative loads left traces in the cache that timing could read back.")
