from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs11.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, grid_table, load)


class Theory(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.fifty()
        self.checked()
        self.robson()

    def way_in(self):
        with self.voiceover(
            "Cars of every length park along a street with no marked spaces. All day long they come and go. "
            "<bookmark mark='a'/> Here's a bet. I won't measure anything. I'll count the cars, halve that, and "
            "tell you roughly how many gaps there are between them. <bookmark mark='b'/> It sounds like a trick. "
            "<bookmark mark='c'/> In 1968 Donald Knuth showed why it very nearly works."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.car(1.7), D.truck(2.2), D.car(1.7), D.van(1.9), buff=0.55), r"all sizes, coming and going"),
                B.Panel(B.row(B.say_(r'cars $\div$ 2 $\approx$ gaps', '#FFD166', 110)), r"a bet about the gaps"),
                B.Panel(picture("dice > ?"), r"is it a trick?"),
                B.Panel(picture("light_bulb"), r"Knuth, 1968: here is why"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Knuth's rule \ and Robson's bound", r"How badly can a heap fragment?", lit=(1968, 1971), extra=((1968, r"Knuth: \ the fifty-percent rule"),
                                                     (1971, r"Robson: \ worst-case bounds")), part=PART, said="Chapter eight. Knuth's rule and Robson's bound.")

    def fifty(self):
        self.ask(r"A busy heap with $N$ live blocks. \\ Knuth's rule: about how many free ones?", [r"$N$", r"$N/2$",
                 r"$2N$"], 1,
                 say="A long-running heap holds N live blocks. About how many free blocks sit between them?",
                 reveal="About half as many: Knuth's fifty-percent rule.")
        head = label(r"The fifty-percent rule \ (Knuth, \ 1968)", font_size=34).to_edge(UP, buff=0.3)
        thm = label("stationary coalescing heap, uniform frees: $M \\approx \\tfrac12 p N$ holes",
                    font_size=24, color=HEAD).next_to(head, DOWN, buff=0.3)
        sub = note("$p$: chance of splitting a hole; \\\\ simplified model neglects boundaries and heap growth", font_size=18).next_to(
            thm, DOWN, buff=0.1)
        steps = VGroup(
            label(r"call a block in use \textit{A}, \ \textit{B} or \textit{C} if 0, \ 1 or 2 of its neighbours are "
                  r"free", font_size=21, color=GREY_A),
            label(r"each hole has two neighbours in use: \ $2M = B + 2C$, \ so $M = C + B/2$", font_size=21,
                  color=DATA),
            label(r"freeing an \textit{A} makes a hole; \ a \textit{C}, \ merges two into one; \ a \textit{B}, \ "
                  r"neither", font_size=21, color=GREY_A),
            label(r"an allocation removes a hole with probability $1 - p$", font_size=21, color=GREY_A),
            label("expected balance: $A-C \\approx (1-p)N$; hence $M \\approx \\tfrac12 pN$", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(sub, DOWN, buff=0.35)
        pattern = "UHUUUHUHUU"
        strip = VGroup()
        for k, ch in enumerate(pattern):
            w = 1.0 if ch == "U" else 0.8
            strip.add(Rectangle(width=w, height=0.6, stroke_color=GREY_B, stroke_width=1.2,
                                fill_color=DATA if ch == "U" else GREY_E, fill_opacity=0.45 if ch == "U" else 0.2))
        strip.arrange(RIGHT, buff=0).to_edge(DOWN, buff=1.0)
        kinds = VGroup()
        cols = {"A": GREY_A, "B": CTRL, "C": NO}
        for k, ch in enumerate(pattern):
            if ch == "H":
                kinds.add(label(r"hole", font_size=16, color=GREY_B).move_to(strip[k]))
                continue
            free = sum(1 for j in (k - 1, k + 1) if 0 <= j < len(pattern) and pattern[j] == "H")
            kk = "ABC"[free]
            kinds.add(label(rf"\textit{{{kk}}}", font_size=24, color=cols[kk]).move_to(strip[k]))
        count = label(r"here: \ $M = 3$, \ $B = 4$, \ $C = 1$: \ $2 \cdot 3 = 4 + 2 \cdot 1$", font_size=20,
                      color=DATA).next_to(strip, DOWN, buff=0.2)
        with self.voiceover(
            "Here's the argument. <bookmark mark='a'/> The heap has N blocks in use, and it has settled down: "
            "blocks come and go, at random, at the same rate. And p is the chance that a request takes only part "
            "of a hole, leaving the rest. <bookmark mark='b'/> Give each block a letter. A if neither neighbour "
            "is free, B if one is, C if both are. <bookmark mark='c'/> Now count hole by hole. Each hole has two "
            "blocks beside it. So twice the number of holes is B plus twice C. <bookmark mark='d'/> Free an A, "
            "and you've made a new hole. Free a C, and two holes melt into one. Free a B, and the count stays the "
            "same. <bookmark mark='e'/> A request removes a hole only if it fills it exactly. <bookmark "
            "mark='f'/> In a settled heap, gains and losses must cancel. Work it through, and the number of holes "
            "is about half of p times N. Usually p is close to one, so that's half as many holes as blocks. It's "
            "an average, and it doesn't say how big the holes are.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(thm), FadeIn(sub), FadeIn(strip), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(steps[0], shift=RIGHT * 0.1))
            self.play(LaggedStart(*[FadeIn(k) for k in kinds], lag_ratio=0.15))
            vo.wait_until('c')
            self.play(FadeIn(steps[1], shift=RIGHT * 0.1), FadeIn(count))
            for mk, s in zip('def', steps[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(s, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def checked(self):
        f = load("fifty")
        head = label(r"Checked by simulation: \ first fit", font_size=34).to_edge(UP, buff=0.35)
        body = [[f"{r['N']:,}", f"{r['holes']:.0f}", f"{r['ratio']:.3f}", f"{r['p']:.3f}", f"{r['p'] / 2:.3f}"]
                for r in f["rows"]]
        t = grid_table([r"blocks $N$", r"holes", r"holes $/ N$", r"measured $p$", r"$p / 2$"], body,
                       [2.2, 1.8, 2.2, 2.4, 1.8], row_h=0.6, font_size=24,
                       colors=[[GREY_A, GREY_A, YES, CTRL, HEAD]] * 3, mono_cols=()).move_to(UP * 0.2)
        cap = note(rf"each step frees a random block and allocates one of {f['sizes'][0]} to {f['sizes'][1]} bytes; "
                   r"averages over 30,000 steps after a warm-up", font_size=17).next_to(t, DOWN, buff=0.4)
        punch = label("close agreement on this workload; holes are counts, not free bytes", font_size=24,
                      color=YES).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            (
            
            "Does it work? We kept a heap busy with two hundred blocks, then a thousand, then three thousand. "
            "Again and again we freed one at random, and asked for a new one of a random size. <bookmark "
            "mark='a'/> Then we counted the holes. <bookmark mark='b'/> Here's the number of holes for each "
            "block, next to what the rule predicts. They're close. That's good news for the rule, on requests "
            "like these. Real programs don't behave quite so randomly."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*t.cells[0])), FadeIn(t.rule), FadeIn(cap))
            vo.wait_until("a")
            for r in (1, 2, 3):
                self.play(FadeIn(VGroup(*t.cells[r][:4])), run_time=0.7)
            vo.wait_until("b")
            self.play(*[FadeIn(t.cells[r][4]) for r in (1, 2, 3)], FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()

    def robson(self):
        rb = load("robson")
        rows = rb["first_fit"]
        head = label("An adversarial trace and the worst-case question", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 7.5, 1], y_range=[0, 5, 1], x_length=6.0, y_length=3.6, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).to_edge(LEFT, buff=0.9).shift(DOWN * 0.3)
        xt = VGroup(*[label(rf"{32 * 2 ** k}", font_size=14, color=GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.1)
                      for k in range(8)])
        yt = VGroup(*[label(rf"{v}M", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1)
                      for v in range(1, 6)])
        xl = label(r"largest block so far \ (bytes)", font_size=16, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        bound = ax.plot(lambda k: 1 + k / 2, x_range=[0, 7], color=HEAD, stroke_width=3)
        dots = VGroup(*[Dot(ax.c2p(r["phase"], r["heap_over_M"]), radius=0.08, color=NO) for r in rows])
        bl = label("reference: $M(1+\\tfrac12\\log_2 n)$", font_size=20, color=HEAD).next_to(ax.c2p(4, 3.0), UL,
                                                                                            buff=0.1)
        side = VGroup(
            label(r"the adversary, \ in phases:", font_size=20, color=GREY_A),
            flush(r"fill the heap with blocks of size $s$, \\ up to $M$ bytes live", font_size=19, color=GREY_A),
            flush(r"free half of them, \ choosing so \\ no hole of $2s$ remains", font_size=19, color=GREY_A),
            flush(r"double $s$: \ every new block \\ needs fresh memory", font_size=19, color=GREY_A),
            flush("first fit, simulated: \\\\ matches this reference trace", font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(ax, RIGHT, buff=0.7)
        punch = label("$n =$ largest / smallest block; \\\\ this replay is not a proof against all allocators",
                      font_size=21, color=YES).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "But averages can't protect you from an enemy. <bookmark mark='a'/> In the 1970s John Robson asked "
            "how bad it can get, if somebody picks the requests to hurt you. The more the sizes vary, the worse "
            "it is: the heap needed grows with the logarithm of largest over smallest. That's the curve. "
            "<bookmark mark='b'/> Here's how the enemy works. Fill the heap with small blocks. Free half of them, "
            "chosen so that no hole is quite big enough for the next size. Double the size, and do it again. "
            "<bookmark mark='c'/> We tried it on first fit and best fit. By the time blocks reach four thousand "
            "and ninety-six bytes, they need four and a half times the memory that's really in use. <bookmark "
            "mark='d'/> Robson proved that no allocator that leaves blocks where they are can escape this "
            "entirely. Our run only shows it happening to two.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), Create(bound), FadeIn(bl), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(LaggedStart(*[FadeIn(s) for s in side[:4]], lag_ratio=0.4), run_time=3)
            vo.wait_until('c')
            self.play(LaggedStart(*[FadeIn(d, scale=1.5) for d in dots], lag_ratio=0.2), FadeIn(side[4]))
            vo.wait_until('d')
            self.play(FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()
