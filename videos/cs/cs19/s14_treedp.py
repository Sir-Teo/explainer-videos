from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.compute import load as load18
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class TreeDp(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tree()
        self.graphs()
        self.sequences()

    def way_in(self):
        with self.voiceover(
            "How many people work for a huge company? The boss doesn't walk around counting. <bookmark mark='a'/> "
            "Every manager asks the people just below them, who ask the people below them. <bookmark mark='b'/> "
            "At the bottom somebody says: one. Then everyone adds up what they hear, and passes a single number "
            "upwards. <bookmark mark='c'/> Which other questions could a whole company answer like that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("office_tower > ?"), r"how many people work here?"),
                B.Panel(picture("org_chart"), r"ask the people just below you"),
                B.Panel(pix.tree(('7', ('3', '1', '1'), ('3', '1', '1'))), r"add up, and pass one number on"),
                B.Panel(picture("org_chart > light_bulb"), r"what else can it answer?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Dynamic programming on trees, \ graphs and sequences", r"What are the subproblems of a tree?", lit=(1967,), extra=((1962, r"Held and Karp"), (1967, r"Viterbi")), part=PART, said="Chapter thirteen. Dynamic programming on trees, graphs and sequences.")

    def tree(self):
        self.ask(r"A party on a company tree: no one with their direct boss. \\ The best guest list takes...",
                 [r"trying every subset", r"linear time, bottom-up"], 1,
                 say="Invite employees to a party, but never anyone together with their direct boss. How hard is the best list?",
                 reveal="Linear time: two numbers per employee, computed from the leaves up.")
        d = load("tree")
        head = label(r"Guests who must not meet their boss", font_size=34).to_edge(UP, buff=0.3)
        parent = {int(k): v for k, v in d["parent"].items()}
        n, w = d["n"], d["w"]
        children = {}
        for v, p in sorted(parent.items()):
            children.setdefault(p, []).append(v)
        depth, xs, cnt = {0: 0}, {}, [0]

        def lay(v):
            for c in children.get(v, []):
                depth[c] = depth[v] + 1
                lay(c)
            if v not in children:
                xs[v] = cnt[0]
                cnt[0] += 1
            else:
                xs[v] = sum(xs[c] for c in children[v]) / len(children[v])
        lay(0)
        span = max(xs.values())
        pos = {v: [-6.2 + 6.4 * xs[v] / span, 2.2 - 0.95 * depth[v], 0] for v in range(n)}
        edges = VGroup(*[Line(pos[p], pos[v], color=GREY_D, stroke_width=1.6) for v, p in parent.items()])
        nodes = {v: VGroup(Circle(radius=0.22, color=DATA, stroke_width=2, fill_color=BG, fill_opacity=1),
                           mono(str(w[v]), 15, WHITE)).move_to(pos[v]) for v in range(n)}
        chosen = set(d["chosen"])
        side = VGroup(
            label(r"a company tree; \ each person has a fun score; \ invite no one together with their boss",
                  font_size=20, color=GREY_A),
            label(r"maximum-weight \textbf{independent set}: \ NP-hard on graphs, \ easy on trees", font_size=21,
                  color=HEAD),
            label(r"for each person $v$, \ two numbers, \ from the children up:", font_size=20, color=GREY_A),
            VGroup(
                MathTex(r"\text{in}(v) = w_v + \sum_c \text{out}(c)", font_size=28, color=LAM),
                MathTex(r"\text{out}(v) = \sum_c \max(\text{in}(c), \text{out}(c))", font_size=28, color=LAM),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.14),
            label(rf"here: \ fun {d['best']}; \ {d['big_n']:,} people in {d['big_s']:.2f} s", font_size=22,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.55)
        if side.width > 5.8:
            side.scale_to_fit_width(5.8).to_edge(RIGHT, buff=0.55)
        take={};skip={}
        def evaluate(v):
            for c in children.get(v,[]): evaluate(c)
            take[v]=w[v]+sum(skip[c] for c in children.get(v,[]))
            skip[v]=sum(max(take[c],skip[c]) for c in children.get(v,[]))
        evaluate(0)
        witness=MathTex(rf"\mathrm{{in}}(0)={take[0]},\quad\mathrm{{out}}(0)={skip[0]},\quad\max={max(take[0],skip[0])}",font_size=25,color=HEAD).to_edge(DOWN,buff=.35)
        with self.voiceover(
            
            "In a tree, each branch can be solved by itself. <bookmark mark='a'/> Everyone at the company has a "
            "fun score, and nobody may come together with their direct boss. <bookmark mark='b'/> On a general "
            "network, this kind of question is hard. On a tree it's easy. <bookmark mark='c'/> Give every person "
            "two numbers: the best total for their branch if they come, and the best if they stay at home. "
            "<bookmark mark='d'/> If someone comes, the people right below them must stay at home. If not, each "
            "of those can do whatever is better. <bookmark mark='e'/> The guest list shown was checked against "
            "every possible one. And the same program handles two hundred thousand people in the time you see "
            "here."
        ) as vo:
            self.play(FadeIn(head), Create(edges), *[FadeIn(nd) for nd in nodes.values()])
            for mk, s in zip("abcd", side[:4]):
                vo.wait_until(mk)
                self.play(FadeIn(s))
            vo.wait_until("e")
            self.play(FadeIn(side[4]),FadeIn(witness), *[nodes[v][0].animate.set_fill(YES, 0.5) for v in chosen])
        self.wait(0.3)
        self.clear_scene()

    def graphs(self):
        h = load18("hard")
        head = label(r"Part 18, \ seen again", font_size=34).to_edge(UP, buff=0.3)
        row16 = next(r for r in h["rows"] if r["n"] == 16)
        rows = [
            [r"Bellman--Ford", r"best path to $v$ using at most $k$ edges", r"$V \cdot E$"],
            [r"Floyd--Warshall", r"best $i \to j$ path through the first $k$ vertices", r"$V^3$"],
            [r"Held--Karp", r"best path through the set $S$, \ ending at $j$", r"$2^n n^2$"],
            [r"DAG longest path", r"best path ending at $v$, \ in topological order", r"$V + E$"],
        ]
        tab = grid_table([r"algorithm", r"subproblem", r"time"], rows, widths=[3.0, 6.8, 2.0], row_h=0.58,
                         font_size=21, mono_cols=(), colors=[[DATA, GREY_A, YES]] * 4).next_to(head, DOWN, buff=0.6)
        pts = VGroup(
            label(r"each is a dynamic programme: \ the subproblems differ, \ the method is the same", font_size=22,
                  color=HEAD),
            label(rf"Held--Karp: \ 16 cities in {row16['held_karp_s']:.1f} s, \ against "
                  rf"${row16['brute'] / 1e11:.1f} \times 10^{{11}}$ tours to try: \ exponential, \ but exponentially better", font_size=21,
                  color=LAM),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.7)
        with self.voiceover(
            
            "The route finders from last time were the same idea all along. <bookmark mark='a'/> Bellman-Ford "
            "allows one more edge each round. Floyd-Warshall allows one more stop on the way. Held-Karp remembers "
            "which cities you've seen, and where you are now. <bookmark mark='b'/> Only the small questions "
            "differ, and so does the price. <bookmark mark='c'/> Held-Karp still has to remember every possible "
            "set of cities, and there are exponentially many. That beats trying every tour by a huge margin, and "
            "it's still far from cheap. The time shown was measured in that earlier part."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.5), run_time=4)
            vo.wait_until("b")
            self.play(FadeIn(pts[0]))
            vo.wait_until("c")
            self.play(FadeIn(pts[1]))
        self.wait(0.3)
        self.clear_scene()

    def sequences(self):
        head = label(r"And on sequences", font_size=34).to_edge(UP, buff=0.3)
        pts = VGroup(
            label(r"\textbf{Viterbi} \ (1967): \ the likeliest hidden states behind observations: \ best path "
                  r"through a trellis \ (\textit{AI, Built}, \ Part 7)", font_size=21, color=DATA),
            label('CYK: substring and grammar states; $O(n^3)$ for a fixed grammar in normal form', font_size=21, color=YES),
            label('convex-hull, divide-and-conquer and Knuth optimizations require structural hypotheses', font_size=21, color=HEAD),
            label(r"the price: \ memory for the table; \ Hirschberg \ (1975) \ recovered edit scripts in linear "
                  r"space", font_size=21, color=LAM),
        ).arrange(DOWN, buff=0.45).next_to(head, DOWN, buff=0.7)
        # An explicit layered state graph gives the introductory sentence a visual referent.
        positions = {(t, state): [-3 + 2*t, -1.0 - .8*state, 0] for t in range(4) for state in range(3)}
        edges = VGroup(*[Line(positions[t, a], positions[t+1, b], buff=.18,
                              color=GREY_D, stroke_width=1)
                         for t in range(3) for a in range(3) for b in range(3)])
        nodes = VGroup(*[VGroup(Circle(radius=.18, stroke_color=DATA, fill_color=BG,
                                       fill_opacity=1, stroke_width=1.5),
                                MathTex(rf"s_{{{state}}}", font_size=16)).move_to(positions[t, state])
                         for t in range(4) for state in range(3)])
        route = [1, 0, 2, 1]
        path = VGroup(*[Line(positions[t, route[t]], positions[t+1, route[t+1]],
                            buff=.18, color=HEAD, stroke_width=3) for t in range(3)])
        times = VGroup(*[MathTex(rf"t_{{{t}}}", font_size=19, color=GREY_A).move_to([-3+2*t, -3.0, 0])
                        for t in range(4)])
        trellis = VGroup(edges, path, nodes, times)
        caption = label("Viterbi example: paths through successive hidden-state layers", font_size=17,
                        color=DATA).to_edge(DOWN, buff=.32)
        with self.voiceover(
            
            "It works along a line too. <bookmark mark='a'/> The Viterbi method finds the likeliest hidden story "
            "behind what you heard, step by step. It's used in radio links and in speech recognition. <bookmark "
            "mark='b'/> CYK works out how a sentence fits a grammar, starting with short pieces and joining them "
            "up. <bookmark mark='c'/> Some problems have extra structure that lets you skip most of the work, as "
            "Knuth's search trees did. You have to prove it's there first. <bookmark mark='d'/> And you can save "
            "memory. Dan Hirschberg found a way to recover the whole list of edits while keeping only a row or "
            "two of the table, in about the same time."
        ) as vo:
            self.play(FadeIn(head), FadeIn(trellis), FadeIn(caption))
            for mk, p in zip("abcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
                if mk == "a":
                    self.play(ShowPassingFlash(path.copy().set_color(YES), time_width=.5), run_time=.8)
        self.wait(0.3)
        self.clear_scene()
