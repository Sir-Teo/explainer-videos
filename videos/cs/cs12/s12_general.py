from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load, region)


def item_text(prod, dot, origin):
    lhs, rhs = prod.split(" → ")
    syms = [] if rhs == "ε" else rhs.split()
    return f"{lhs} → {' '.join(syms[:dot] + ['•'] + syms[dot:])}   ({origin})"


class General(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.cyk()
        self.earley()
        self.cost()

    def way_in(self):
        with self.voiceover(
            "A letter has been torn into scraps, and you want to put it back together. <bookmark mark='a'/> You "
            "begin with pairs. These two could go together, and so could those. <bookmark mark='b'/> Then you "
            "join those into bigger pieces, writing down everything that could fit. <bookmark mark='c'/> It's "
            "slow. But if there's any way at all to make a whole letter, you'll have found it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("puzzle"), r"a letter in scraps"),
                B.Panel(B.row(pix.cells(('', ''), side=1.0, lit=(0, 1)), pix.cells(('', ''), side=1.0, lit=(0, 1), hue='#5AC8FA'), buff=1.2), r"start with pairs"),
                B.Panel(B.row(pix.cells([''] * 2, side=0.8), B.arrow(), pix.cells([''] * 3, side=0.8), B.arrow(), pix.cells([''] * 5, side=0.8), buff=0.4), r"then bigger and bigger"),
                B.Panel(picture("envelope"), r"slow, but it can't miss"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Parsing any grammar: \ CYK and Earley", r"Can every context-free grammar be "
                                                                          r"parsed efficiently?", lit=(1967, 1970), extra=((1967, r"Younger: \ CYK in $n^3$"), (1970, r"Earley")), part=PART, said="Chapter eleven. Parsing any grammar: CYK and Earley.")

    def cyk(self):
        self.ask(r"CYK parses a string of length $n$, \\ for any fixed grammar. Its time grows like...",
                 [r"$n$", r"$n^2$", r"$n^3$"], 2,
                 say="CYK parses any context-free grammar. How does its time grow with the length of the input?",
                 reveal="Like n cubed: every substring, split every way.")
        c = load("cyk")
        toks = c["tokens"]
        n = len(toks)
        head = label(r"CYK: \ dynamic programming over every substring", font_size=34).to_edge(UP, buff=0.3)
        cnf = label(r"first rewrite the grammar so every rule is $A \to BC$ or $A \to a$ \ (Chomsky normal form): \ "
                    rf"{len(c['cnf'])} rules", font_size=19, color=GREY_B).next_to(head, DOWN, buff=0.2)
        W, H = 2.0, 0.62
        cells, texts = {}, VGroup()
        grid = VGroup()
        x0 = -W * n / 2 + W / 2
        y0 = -2.7
        for l in range(1, n + 1):
            for i in range(n - l + 1):
                x = x0 + W * (i + (l - 1) / 2)
                y = y0 + H * (l - 1) * 1.05
                r = Rectangle(width=W * 0.96, height=H * 0.95, stroke_color=GREY_C, stroke_width=1.2, fill_opacity=0)
                r.move_to([x, y, 0])
                nts = c["cells"][f"{i},{l}"]
                t = Text(" ".join(nts) if nts else "·", font="DejaVu Sans Mono", font_size=14,
                         color=YES if "E₀" in nts and l == n else (CTRL if nts else GREY_D))
                if t.width > W * 0.9:
                    t.scale_to_fit_width(W * 0.9)
                t.move_to(r)
                cells[(i, l)] = VGroup(r, t)
                grid.add(cells[(i, l)])
        tokrow = VGroup(*[Text(t, font="DejaVu Sans Mono", font_size=22, color=CODE).move_to(
            [x0 + W * i, y0 - 0.65, 0]) for i, t in enumerate(toks)])
        expl = VGroup(
            label(r"row $\ell$, \ column $i$: \ every nonterminal that derives the $\ell$ tokens starting at $i$",
                  font_size=19, color=GREY_A),
            label(r"fill it from the cells below: \ split the span in two, \ look for a rule $A \to BC$", font_size=19,
                  color=GREY_A),
            label(r"the start symbol in the top cell: \ the sentence is in the language", font_size=19, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_corner(UL, buff=0.35).shift(DOWN * 1.15)
        with self.voiceover(
            "Here is a method that works for any grammar. It's called CYK. <bookmark mark='a'/> First rewrite the "
            "rules so that each one makes either two pieces or a single token. Any grammar can be put in that "
            "form. <bookmark mark='b'/> Then fill in a table. Each box stands for a stretch of the sentence, and "
            "holds everything that stretch could be. The bottom row is single tokens. <bookmark mark='c'/> For a "
            "longer stretch, try every place to cut it in two. If a rule joins what's on the left with what's on "
            "the right, write it down. <bookmark mark='d'/> At the top is the whole sentence. If it can be the "
            "start symbol, the answer is yes. All those stretches and cuts cost about n cubed steps.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(cnf), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(tokrow), FadeIn(expl[0]))
            self.play(LaggedStart(*[FadeIn(cells[i, 1]) for i in range(n)], lag_ratio=0.2))
            vo.wait_until('c')
            self.play(FadeIn(expl[1]))
            for l in range(2, n + 1):
                self.play(LaggedStart(*[FadeIn(cells[i, l]) for i in range(n - l + 1)], lag_ratio=0.2), run_time=0.9)
            vo.wait_until('d')
            self.play(FadeIn(expl[2]), Indicate(cells[0, n], color=YES))
        self.wait(0.3)
        self.clear_scene()

    def earley(self):
        head = label(r"Earley's parser: \ items with a dot", font_size=34).to_edge(UP, buff=0.3)
        sets = [
            [("E' → E", 0, 0), ("E → E + T", 0, 0), ("E → T", 0, 0), ("T → T * F", 0, 0), ("T → F", 0, 0),
             ("F → ( E )", 0, 0), ("F → id", 0, 0)],
            [("F → id", 1, 0), ("T → F", 1, 0), ("E → T", 1, 0), ("T → T * F", 1, 0), ("E' → E", 1, 0),
             ("E → E + T", 1, 0)],
            [("E → E + T", 2, 0), ("T → T * F", 0, 2), ("T → F", 0, 2), ("F → id", 0, 2)],
            [("F → id", 1, 2), ("T → F", 1, 2), ("E → E + T", 3, 0), ("E' → E", 1, 0)],
        ]
        toks = ["id", "+", "id"]
        cols = VGroup()
        for k, S in enumerate(sets):
            hdr = label(rf"set {k}" + (rf" \ (after \texttt{{{toks[k - 1]}}})" if k else r" \ (start)"),
                        font_size=18, color=HEAD)
            items = VGroup(*[Text(item_text(*it), font="DejaVu Sans Mono", font_size=14,
                                  color=YES if it == ("E' → E", 1, 0) and k == 3 else GREY_A) for it in S]).arrange(
                DOWN, aligned_edge=LEFT, buff=0.08)
            cols.add(VGroup(hdr, items).arrange(DOWN, aligned_edge=LEFT, buff=0.15))
        cols.arrange(RIGHT, buff=0.35, aligned_edge=UP).next_to(head, DOWN, buff=0.4)
        if cols.width > 13.2:
            cols.scale_to_fit_width(13.2)
        ops = VGroup(
            label(r"an item: \ a rule, \ a dot saying how much has been seen, \ and where it started", font_size=19,
                  color=GREY_A),
            label(r"\textbf{predict}: \ dot before a nonterminal $\to$ add its rules \quad \textbf{scan}: \ dot before "
                  r"the next token $\to$ move the dot", font_size=19, color=CTRL),
            label(r"\textbf{complete}: \ a finished item advances the items that were waiting for it", font_size=19,
                  color=DATA),
            label("any CFG, including left recursion: cubic worst-case bound for fixed grammar; faster on suitable classes", font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "Jay Earley's method takes a grammar as it is, and reads from left to right. <bookmark mark='a'/> At "
            "each place in the sentence it keeps notes. A note is a rule with a dot in it. Everything before the "
            "dot has been seen, and the note also says where the rule began. <bookmark mark='b'/> There are three "
            "moves. Predict: if the dot stands before a phrase, add the rules for that phrase. Scan: if the next "
            "token is what we wanted, move the dot past it. <bookmark mark='c'/> Complete: when a phrase is "
            "finished, go back to whoever was waiting for it, and move their dot. <bookmark mark='d'/> If a note "
            "for the whole sentence is finished at the end, it's a yes. In the worst case that's n cubed again, "
            "but on easy grammars it's much quicker.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(cols[0]), FadeIn(ops[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(cols[1]), FadeIn(cols[2]), FadeIn(ops[1]))
            vo.wait_until('c')
            self.play(FadeIn(cols[3]), FadeIn(ops[2]))
            vo.wait_until('d')
            self.play(FadeIn(ops[3]))
        self.wait(0.3)
        self.clear_scene()

    def cost(self):
        c = load("cyk")
        tm = c["timing"]
        head = label(r"Measured: \ Earley's items, \ ambiguous and not", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 70, 10], y_range=[0, 2500, 500], x_length=7.0, y_length=4.2, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16, "include_numbers": True}).to_edge(LEFT, buff=1.0)
        ax.shift(DOWN * 0.4)
        xl = label(r"tokens", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.35)
        yl = label(r"Earley items", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        u = VMobject(color=YES, stroke_width=4).set_points_as_corners([ax.c2p(r["n"], r["earley_items"]) for r in tm])
        a = VMobject(color=NO, stroke_width=4).set_points_as_corners(
            [ax.c2p(r["n"], r["earley_ambiguous_items"]) for r in tm])
        ul = label("$E,T,F$: near-linear items (this sample)", font_size=19, color=YES).next_to(ax.c2p(60, tm[-1]["earley_items"]),
                                                                                  UP, buff=0.15)
        al = label(r"$E \to E + E \mid E * E \mid \dots$: \ quadratic", font_size=19, color=NO).next_to(
            ax.c2p(42, 1800), LEFT, buff=0.1)
        last = tm[-1]
        side = VGroup(
            label(rf"{last['n']} tokens:", font_size=20, color=GREY_B),
            label(rf"Earley, \ unambiguous: \ {last['earley_items']} items", font_size=20, color=YES),
            label(rf"Earley, \ ambiguous: \ {last['earley_ambiguous_items']:,} items", font_size=20, color=NO),
            flush(rf"CYK: \ {1000 * last['cyk']:.1f} ms \\ fixed-grammar cubic upper bound", font_size=20, color=CTRL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(ax, RIGHT, buff=0.6)
        with self.voiceover(
            "How much does the Earley parser have to write down? We counted its notes. "
            "<bookmark mark='a'/> On ordinary sums, with our careful grammar, twice as many words "
            "means about twice as many notes. <bookmark mark='b'/> On the grammar that can't make up "
            "its mind, they pile up faster: two thousand three hundred and seventy-seven for a "
            "sentence of sixty-five words. That's still tiny beside the number of possible trees, "
            "because it never writes the trees out one by one. <bookmark mark='c'/> So this parser "
            "can read any grammar at all. But most programming languages don't need that much power. "
            "If we choose the grammar with care, the next two chapters can do it faster and more "
            "simply."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl))
            self.play(Create(u), FadeIn(ul), FadeIn(side[0]), FadeIn(side[1]), run_time=.6)
            vo.wait_until("a")
            self.play(Indicate(u, color=YES), run_time=.4)
            vo.wait_until("b")
            self.play(Create(a), FadeIn(al), FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What makes a grammar ambiguous?", r"Some string has two parse trees"),
             (r"What does a pushdown automaton add to a DFA?", r"A stack")],
            narration="Checkpoint. What makes a grammar ambiguous? And what does a pushdown automaton add?",
            answers_narration="Some string has two different parse trees. And a stack, which is exactly what nesting needs.")
