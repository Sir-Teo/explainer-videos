from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load, region)

POS = {0: (-6.3, 0), 2: (-5.0, 0), 4: (-3.7, 0.95), 6: (-3.7, -0.95), 5: (-2.4, 0.95), 7: (-2.4, -0.95),
       3: (-1.1, 0), 1: (0.2, 0), 8: (1.3, 0), 9: (2.4, 0), 10: (3.3, 0), 11: (4.4, 0), 12: (5.3, 0), 13: (6.35, 0)}
BENDS = {(0, 1): -1.0, (3, 2): 1.2, (3, 1): 0}


def thompson_diagram(t):
    nodes = {str(k): v for k, v in POS.items()}
    edges = []
    for s, d, lab in t["edges"]:
        edges.append((str(s), str(d), lab, BENDS.get((s, d), 0)))
    return StateDiagram(nodes, edges, radius=0.27, font_size=16, edge_font=15, accept=(str(t["accept"]),))


def fragment(kind):
    """Schematic Thompson fragments: entry on the left, exit on the right."""
    c = lambda: Circle(radius=0.16, stroke_color=DATA, stroke_width=2)
    g = VGroup()
    if kind == "sym":
        a, b = c().move_to(LEFT * 0.8), c().move_to(RIGHT * 0.8)
        g.add(a, b, Arrow(a.get_right(), b.get_left(), buff=0.03, color=GREY_B, stroke_width=2),
              Text("a", font="DejaVu Sans Mono", font_size=18, color=CODE).move_to(UP * 0.22))
    elif kind == "cat":
        r = region(0.9, 0.55, r"$r$", HEAD, font_size=20).move_to(LEFT * 0.6)
        s = region(0.9, 0.55, r"$s$", HEAD, font_size=20).move_to(RIGHT * 0.6)
        g.add(r, s, Arrow(r.get_right(), s.get_left(), buff=0.02, color=GREY_B, stroke_width=2),
              Text("ε", font_size=16, color=GREY_B).move_to(UP * 0.38))
    elif kind == "alt":
        a, b = c().move_to(LEFT * 1.3), c().move_to(RIGHT * 1.3)
        r = region(0.9, 0.5, r"$r$", HEAD, font_size=20).move_to(UP * 0.45)
        s = region(0.9, 0.5, r"$s$", HEAD, font_size=20).move_to(DOWN * 0.45)
        g.add(a, b, r, s)
        for x in (r, s):
            g.add(Arrow(a.get_right(), x.get_left(), buff=0.03, color=GREY_B, stroke_width=2),
                  Arrow(x.get_right(), b.get_left(), buff=0.03, color=GREY_B, stroke_width=2))
    else:
        a, b = c().move_to(LEFT * 1.3), c().move_to(RIGHT * 1.3)
        r = region(0.9, 0.5, r"$r$", HEAD, font_size=20)
        g.add(a, b, r, Arrow(a.get_right(), r.get_left(), buff=0.03, color=GREY_B, stroke_width=2),
              Arrow(r.get_right(), b.get_left(), buff=0.03, color=GREY_B, stroke_width=2),
              CurvedArrow(r.get_right() + UP * 0.25, r.get_left() + UP * 0.25, angle=1.6, color=GREY_B,
                          stroke_width=2, tip_length=0.12),
              CurvedArrow(a.get_bottom(), b.get_bottom(), angle=1.0, color=GREY_B, stroke_width=2, tip_length=0.12))
    return g


class Thompson(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.pieces()
        self.build()
        self.linear()

    def way_in(self):
        with self.voiceover(
            "You're looking for the way out of a maze. You could try one path at a time. <bookmark mark='a'/> Or "
            "you could bring friends. At every fork you split up, and you all take a step at the same time. "
            "<bookmark mark='b'/> When two of you meet in the same spot, one can sit down, since you'd both do "
            "the same from there. <bookmark mark='c'/> So you never need more people than there are spots."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("maze"), r"one path at a time?"),
                B.Panel(B.row(B.people(1), B.arrow(), B.people(4, cols=2), buff=0.7), r"or split up at every fork"),
                B.Panel(B.row(B.people(2), B.arrow(), B.people(1), buff=0.7), r"two meet, one sits down"),
                B.Panel(B.row(B.people(5, cols=5), B.say_(r'$\le$', '#FFFFFF', 130), B.say_(r'spots', '#FFD166', 100), buff=0.6), r"never more people than spots"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Thompson's construction", r"How do you run a regular expression?", lit=(1968,), extra=((1968, r"Thompson: \ regular expression search"),), part=PART, said="Chapter three. Thompson's construction.")

    def pieces(self):
        head = label(r"One small machine per operation", font_size=36).to_edge(UP, buff=0.35)
        names = [(r"a symbol", "sym"), (r"$rs$: \ join with an $\varepsilon$", "cat"),
                 (r"$r|s$: \ split, \ then merge", "alt"), (r"$r^*$: \ loop back, \ or skip", "star")]
        g = VGroup()
        for name, k in names:
            f = fragment(k)
            g.add(VGroup(f, label(name, font_size=20, color=GREY_A).next_to(f, DOWN, buff=0.3)))
        g.arrange_in_grid(2, 2, buff=(1.6, 0.9)).next_to(head, DOWN, buff=0.6)
        nd = label("$\\varepsilon$ consumes no input symbol; computing epsilon closure still costs work", font_size=21, color=HEAD).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "In 1968 Ken Thompson built these machines out of little pieces, like track for a toy "
            "train. <bookmark mark='a'/> Every piece has one way in and one way out. The simplest "
            "has one letter on it. <bookmark mark='b'/> To put one pattern after another, join the "
            "way out to the next way in, with a free step that reads nothing. <bookmark mark='c'/> "
            "For this one or that one, a fork gives you free steps into both, and they meet again at "
            "the end. <bookmark mark='d'/> For the star, one free step goes back to do it again, and "
            "another goes on without it. <bookmark mark='e'/> So at a fork, which way should the "
            "train go? Both. The machine keeps track of every place it could be. The free steps read "
            "no letters, but following them still takes work.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            for mk, x in zip('abcd', g):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(x))
                if mk == 'a':
                    vo.wait_until(mk)
            vo.wait_until('e')
            self.play(FadeIn(nd))
        self.wait(0.3)
        self.clear_scene()

    def build(self):
        t = load("thompson")
        head = label(r"\texttt{(a|b)*abb}: \ 14 states, \ and a run on \texttt{babbabb}", font_size=32).to_edge(
            UP, buff=0.35)
        sd = thompson_diagram(t).shift(UP * 0.9)
        braces = VGroup(
            label(r"\texttt{(a|b)*}", font_size=18, color=HEAD).next_to(VGroup(sd.node["0"], sd.node["1"]), UP,
                                                                       buff=1.25),
            label(r"\texttt{a} \ \texttt{b} \ \texttt{b}", font_size=18, color=HEAD).next_to(
                VGroup(sd.node["8"], sd.node["13"]), UP, buff=0.55))
        text = t["text"]
        cells = VGroup(*[Text(c, font="DejaVu Sans Mono", font_size=30, color=CODE) for c in text]).arrange(
            RIGHT, buff=0.3).shift(DOWN * 1.5)
        ptr = Triangle(color=HEAD, fill_opacity=1).scale(0.1).rotate(PI)
        sets = t["sets"]
        setl = Text("", font="DejaVu Sans Mono", font_size=20)

        def mk(k):
            return Text("{" + ", ".join(map(str, sets[k])) + "}", font="DejaVu Sans Mono", font_size=20,
                        color=DATA).next_to(cells, DOWN, buff=0.45)

        def light(k):
            anims = []
            for name, n in sd.node.items():
                on = int(name) in sets[k]
                anims.append(n.circle.animate.set_fill(YES if on else CTRL, opacity=0.55 if on else 0.12))
            return anims
        res = label(r"after the last \texttt{b}, \ the set contains state 13, \ the accepting state: \ a match",
                    font_size=21, color=YES).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Here's the whole machine for any a's and b's you like, and then a b b. "
            "<bookmark mark='a'/> Our pieces make fourteen states. <bookmark mark='b'/> At the start "
            "it's in several places at once: the first state, and everywhere the free steps lead. "
            "<bookmark mark='c'/> Then it reads a letter. Every place that can follow that letter "
            "moves on, and the free steps are taken again. If two paths meet, they become one. So "
            "however long the word is, it's never in more than fourteen places. <bookmark mark='d'/> "
            "When the letters run out, look at one thing only: is the last state lit? If so, the "
            "whole word fits the pattern.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(sd), FadeIn(braces), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            setl = mk(0)
            self.play(FadeIn(cells), *light(0), FadeIn(setl))
            vo.wait_until('c')
            for k in range(len(text)):
                ptr.next_to(cells[k], UP, buff=0.06)
                new = mk(k + 1)
                self.play(FadeIn(ptr) if k == 0 else ptr.animate.next_to(cells[k], UP, buff=0.06), run_time=0.25)
                self.play(*light(k + 1), Transform(setl, new), cells[k].animate.set_color(GREY_C), run_time=0.6)
            vo.wait_until('d')
            self.play(FadeIn(res), Indicate(sd.node['13'], color=YES))
        self.wait(0.3)
        self.clear_scene()

    def linear(self):
        self.ask(r"Simulate an $m$-state Thompson NFA \\ on $n$ characters. The time grows like...",
                 [r"$m + n$", r"$m \cdot n$", r"$2^m \cdot n$"], 1,
                 say="Simulate an m-state NFA on n characters, tracking every active state. How does the time grow?",
                 reveal="Like m times n: never exponential.")
        b = load("blowup")
        head = label("Fixed pattern: linear input-time upper bound", font_size=36).to_edge(UP, buff=0.35)
        pts = VGroup(
            label("bounded-degree Thompson NFA: $O(mn)$ time, $O(m)$ active storage", font_size=22, color=GREY_A),
            label(r"Thompson compiled the sets into IBM 7094 machine code, \ for the QED editor; \ \texttt{grep} "
                  r"(1973) grew out of the same editors", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(head, DOWN, buff=0.45)
        rows = [[f"{r['n']:,}", f"{1000 * r['s']:.1f} ms"] for r in b["thompson_time"]]
        t = grid_table([r"\texttt{a}'s", r"our NFA simulation \ (Python)"], rows, [2.6, 4.6], row_h=0.5,
                       font_size=21, colors=[[GREY_A, YES]] * len(rows), mono_cols=()).next_to(pts, DOWN, buff=0.5)
        cap = label(rf"\texttt{{(a+)+b}} as a {b['nfa_states']}-state NFA: \ ten times the input, \ about ten times "
                    r"the time", font_size=21, color=YES).next_to(t, DOWN, buff=0.35)
        with self.voiceover(
            "How much work is that? <bookmark mark='a'/> For each letter of the text, you look at each active "
            "state once, and there can't be more active states than the machine has. So the time is at most about "
            "m times n: the size of the pattern times the length of the text. <bookmark mark='b'/> Thompson put "
            "this into a text editor in the 1960s. The tool called grep grew out of editors like it. <bookmark "
            "mark='c'/> Here are our own timings, on the very pattern that took Python so long. Ten times the "
            "input takes about ten times the time. Our program is in plain Python too, so the difference comes "
            "from the method.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(pts[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(pts[1]))
            vo.wait_until('c')
            self.play(FadeIn(VGroup(*t.cells[0])), FadeIn(t.rule))
            self.play(LaggedStart(*[FadeIn(VGroup(*t.cells[r])) for r in range(1, len(t.cells))], lag_ratio=0.3))
            self.play(FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()
