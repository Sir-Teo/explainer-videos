from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)

X0, UNIT = -6.3, 0.36


def bar(iv, y, color, h=0.26, op=0.75):
    s, f = iv
    return Rectangle(width=(f - s) * UNIT, height=h, stroke_color=color, stroke_width=1.5, fill_color=color,
                     fill_opacity=op).move_to([X0 + (s + f) / 2 * UNIT, y, 0])


class Greedy(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.schedule()
        self.exchange()
        self.rules()
        self.huffman()

    def way_in(self):
        with self.voiceover(
            "It's a day of music, and the concerts overlap. You want to hear as many as you can. <bookmark "
            "mark='a'/> Do you start with the one that begins first? It might play all afternoon. <bookmark "
            "mark='b'/> The shortest? It might get in the way of two others. <bookmark mark='c'/> One simple rule "
            "never fails. But how could you ever be sure of a thing like that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("ticket*6"), r"as many concerts as you can"),
                B.Panel(picture("microphone > hourglass"), r"first to start, but how long?"),
                B.Panel(VGroup(pix.box(' ', color='#FF7A7A', w=1.8, h=0.7), VGroup(pix.box(' ', color='#4CD98A', w=3.2, h=0.7), pix.box(' ', color='#4CD98A', w=3.2, h=0.7)).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.3), r"short, and in the way"),
                B.Panel(picture("clipboard > seal"), r"one rule never fails. Why?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Greedy, \ and the exchange argument", r"When is the best-looking step safe?", lit=(1952,), extra=((1952, r"Huffman codes"),), part=PART, said="Chapter one. Greedy, and the exchange argument.")

    def schedule(self):
        d = load("greedy")
        head = label(r"One room, \ many meetings", font_size=34).to_edge(UP, buff=0.3)
        ivs = sorted(map(tuple, d["ivs"]), key=lambda iv: iv[1])
        pick = set(map(tuple, d["pick"]))
        bars = VGroup(*[bar(iv, 2.2 - 0.38 * i, GREY_B, op=0.35) for i, iv in enumerate(ivs)])
        axis = NumberLine(x_range=[0, 22, 2], length=22 * UNIT, include_numbers=False, color=GREY_D).move_to(
            [X0 + 11 * UNIT, -2.2, 0])
        ticks = VGroup(*[label(str(t), font_size=15, color=GREY_B).next_to(axis.n2p(t), DOWN, buff=0.1)
                         for t in range(0, 23, 4)])
        pts = VGroup(
            label(r"choose as many non-overlapping meetings as possible", font_size=21, color=GREY_A),
            flush(r"greedy rule: \\ take the one that \textbf{finishes first}, \\ drop everything it overlaps, \\ "
                  r"repeat", font_size=21, color=YES),
            label(rf"here: \ {len(pick)} meetings, \ the most possible", font_size=22, color=HEAD),
            label(r"sort once, \ scan once: \ $O(n \log n)$", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            
            "Each meeting has a start and an end. They all count the same, and one may begin the moment another "
            "ends. <bookmark mark='a'/> Pick as many as you can without an overlap. <bookmark mark='b'/> The "
            "rule: sort them by finishing time, and take the next one that starts after the last one you took has "
            "finished. <bookmark mark='c'/> Here that gives four meetings, and a separate check agrees that four "
            "is the most possible. <bookmark mark='d'/> Sorting costs n log n, and then a single pass is enough. "
            "Other rules sound just as good, and they fail."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bars), Create(axis), FadeIn(ticks))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            last = -1
            for i, iv in enumerate(ivs):
                if iv in pick:
                    self.play(bars[i].animate.set_fill(YES, 0.9).set_stroke(YES), run_time=0.45)
                    for j, jv in enumerate(ivs):
                        if jv not in pick and jv[0] < iv[1] and iv[0] < jv[1] and j > last:
                            bars[j].set_fill(GREY_D, 0.15).set_stroke(GREY_D)
                    last = i
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()

    def exchange(self):
        head = label(r"The exchange argument", font_size=34).to_edge(UP, buff=0.3)
        g = [(0, 5), (7, 10), (12, 15), (17, 20)]
        o = [(1, 6), (8, 11), (12, 16), (17, 22)]           # an abstract best schedule, first meeting different
        gb = VGroup(*[bar(iv, 1.6, YES) for iv in g])
        ob = VGroup(*[bar(iv, 0.4, LAM) for iv in o])
        gl = label(r"greedy", font_size=20, color=YES).next_to(gb, UP, buff=0.15).align_to(gb, LEFT)
        ol = label(r"any best schedule", font_size=20, color=LAM).next_to(ob, UP, buff=0.15).align_to(gb, LEFT)
        new = bar(g[0], 0.4, YES)
        steps = VGroup(
            label(r"greedy's first meeting $g_1$ ends no later than any other meeting", font_size=21, color=GREY_A),
            label(r"in a best schedule, \ swap its first meeting for $g_1$: \ nothing new overlaps, \ the count is "
                  r"unchanged", font_size=21, color=YES),
            label(r"so some best schedule starts with $g_1$; \ repeat the argument on what is left", font_size=21,
                  color=GREY_A),
            label(r"by induction greedy is never behind: \ it stays ahead at every step", font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "The proof is called an exchange argument. <bookmark mark='a'/> The first meeting greedy picks "
            "finishes no later than any other. <bookmark mark='b'/> So take any best schedule, and swap its first "
            "meeting for greedy's. Greedy's ends no later, so it clashes with nothing that follows. The schedule "
            "still works, and it's just as large. <bookmark mark='c'/> So some best schedule starts the way "
            "greedy does. For the meetings after that, the same argument applies again. <bookmark mark='d'/> Step "
            "by step, greedy is never behind. Nearly every greedy proof goes like this: turn a best answer into "
            "the greedy one, one swap at a time, without making it worse."
        ) as vo:
            self.play(FadeIn(head), FadeIn(gb), FadeIn(ob), FadeIn(gl), FadeIn(ol))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]), Indicate(gb[0], color=WHITE))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]), Transform(ob[0], new))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
        self.wait(0.3)
        self.clear_scene()

    def rules(self):
        self.wrong_idea(r"If every step is the best available, \\ the result is the best possible",
                        r"Only with special structure: \\ greedy needs a proof",
                        narration="Here's an appealing rule: at every step, take the best-looking choice.",
                        right_narration="Sometimes it's optimal. Often it isn't. Greedy needs a proof, and the structure "
                                        "behind the proofs has a name.")
        self.clear_scene()
        self.ask(r"Fit in the most meetings. \\ Pick next the one that...", [r"ends first", r"is shortest",
                 r"starts first"], 0,
                 say="To fit in the most meetings, which should you pick next: the one that ends first, the shortest one, or "
                     "the one that starts first?",
                 reveal="The one that ends first. Shortest-first and earliest-start both fail on some inputs.")
        d = load("greedy")
        head = label(r"Plausible rules that fail", font_size=34).to_edge(UP, buff=0.3)
        st = d["stats"]
        T = d["trials"]
        rows = [[r"finishes first", f"{st['finish']:,} of {T:,}", r"always \ (proved)"],
                [r"fewest overlaps", f"{st['fewest']:,} of {T:,}", rf"fails on {len(d['bad']['fewest']['ivs'])} "
                                                                    r"meetings"],
                [r"shortest", f"{st['shortest']:,} of {T:,}", r"fails on 3 meetings"],
                [r"starts first", f"{st['start']:,} of {T:,}", r"fails on 4 meetings"]]
        tab = grid_table([r"greedy rule", r"optimal on random cases", r"counterexample"], rows,
                         widths=[3.4, 3.8, 3.8], row_h=0.5, font_size=21, mono_cols=(),
                         colors=[[YES] * 3, [HEAD] * 3, [LAM] * 3, [NO] * 3]).next_to(head, DOWN, buff=0.5)
        ex = d["bad"]["shortest"]["ivs"]
        exb = VGroup(*[bar(tuple(iv), y, c) for iv, y, c in ((ex[0], -1.3, GREY_B), (ex[1], -1.7, NO),
                                                              (ex[2], -1.3, GREY_B))]).shift(RIGHT * 1.4)
        exl = label(r"shortest first takes the middle one, \\ and blocks two", font_size=19,
                    color=GREY_A).next_to(exb, RIGHT, buff=0.5)
        coins = VGroup(
            label(r"coins $\{1, 3, 4\}$: \ greedy pays 6 as $4 + 1 + 1$, \ the best is $3 + 3$", font_size=21,
                  color=NO),
            label(rf"amounts 1--99: greedy fails {d['coins134_fail_n']} times for 1,3,4; none for 1,5,10,25", font_size=20,
                  color=GREY_B),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Sounding right isn't enough. <bookmark mark='a'/> Here are four rules, each tried on two thousand "
            "random cases. Earliest finish was right every time. Fewest conflicts comes close, and still fails on "
            "the fifteen meetings shown. <bookmark mark='b'/> Shortest first takes the middle one and loses the "
            "two around it. Starting first can lose many. <bookmark mark='c'/> Coins show the same trap. With "
            "coins of one, three and four, greedy pays six with three coins, when two would do. The count of "
            "failures covers every amount from one to ninety-nine. With one, five, ten and twenty-five, greedy is "
            "right for all of those amounts. That's a check up to ninety-nine, and for larger amounts you'd need "
            "a proof."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(exb), FadeIn(exl))
            vo.wait_until("c")
            self.play(FadeIn(coins))
        self.wait(0.3)
        self.clear_scene()

    def huffman(self):
        d = load("greedy")
        head = label(r"Huffman's code, \ greedy too \ (1952)", font_size=34).to_edge(UP, buff=0.3)
        codes = d["codes"]
        rows = [[(r"space" if s == " " else s), f"{100 * p:.1f}\\%", str(L)] for s, L, p in codes[:9]]
        rows.append([r"\ldots", "", ""])
        rows += [[s, f"{100 * p:.2f}\\%", str(L)] for s, L, p in codes[-3:]]
        tab = grid_table([r"symbol", r"share", r"bits"], rows, widths=[1.6, 1.8, 1.2], row_h=0.36, font_size=19,
                         mono_cols=(), colors=[[WHITE, GREY_A, YES]] * len(rows)).next_to(head, DOWN, buff=0.4).to_edge(
            LEFT, buff=0.8)
        pts = VGroup(
            flush(r"repeatedly merge the two rarest symbols \\ into one; \ the merges build the code tree", font_size=21,
                  color=GREY_A),
            flush(r"exchange argument: \ some optimal tree has the two rarest \\ as deepest siblings", font_size=21,
                  color=HEAD),
            flush(rf"on the thirty novels' {d['symbols']} symbols: \\ {d['avg_bits']:.2f} bits each, \ against "
                  rf"{d['fixed_bits']} for a fixed code", font_size=22, color=YES),
            flush(rf"Shannon's bound, \ the entropy: \ {d['entropy']:.2f} bits \\ (\textit{{AI, Built}}, \ Part 1)",
                  font_size=21, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            
            "Huffman's code gives common letters short patterns and rare letters long ones, so a text takes as "
            "few bits as possible. <bookmark mark='a'/> Find the two rarest symbols and join them into one. Then "
            "do it again. <bookmark mark='b'/> Why is that safe? In some best code, the two rarest sit side by "
            "side at the very bottom. Join them, and you have a smaller problem of the same kind. <bookmark "
            "mark='c'/> These frequencies come from thirty novels, counting letters and the spaces between words. "
            "We checked the finished code in a second, separate way. <bookmark mark='d'/> The entropy is a floor "
            "that no such code can go below. Coding one symbol at a time may not reach it. Coding whole blocks "
            "can get closer."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, p in zip("abcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()
