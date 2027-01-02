from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono,
                                   words)


class Space(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tqbf()
        self.geography()
        self.games()
        self.logspace()

    def way_in(self):
        with self.voiceover(
            "You're playing noughts and crosses, and you say: I can't lose. What do you mean? <bookmark "
            "mark='a'/> That you have a move, so that whatever I do, you have another move, and so on to the end. "
            "<bookmark mark='b'/> To check, we could play out every possible game. That takes ages, but one small "
            "board is enough, rubbed out and used again. <bookmark mark='c'/> So what can be done with little "
            "room and plenty of time?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.over(*[pix.cells(tuple(r),color="#5AC8FA",side=0.75,size=44) for r in ("XO ","OX "," X")],buff=0) if 0 else pix.grid([[1,0,0],[0,1,0],[0,0,1]],on="#FFD166",side=0.9),D.person(2.6),buff=0.9), r"``I can't lose''"),
                B.Panel(B.row(B.say_(r"my move","#4ADE80",64),B.arrow(),B.say_(r"any move","#FF7A7A",64),B.arrow(),B.say_(r"my move","#4ADE80",64),buff=0.5), r"an answer to everything"),
                B.Panel(B.row(D.chalkboard(3.0),B.pic("repeat",2.0),buff=0.8), r"one board, used again"),
                B.Panel(picture("chalkboard + hourglass"), r"little room, much time"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Space: \ games and alternation", r"What can you do with polynomial memory?", lit=(1973, 1988), extra=((1973, r"Stockmeyer--Meyer"), (1988, r"NL = coNL")), part=PART, said="Chapter ten. Space: games and alternation.")

    def tqbf(self):
        self.ask(r"True quantified Boolean formulas. \\ They are complete for...", [r"NP", r"PSPACE"], 1,
                 say="Formulas with for-all and there-exists alternating in front. Which class are they complete for?",
                 reveal="PSPACE: polynomial space, and every two-player game of polynomial length.")
        g = load("games")
        head = label(r"TQBF: \ is a fully quantified formula true?", font_size=32).to_edge(UP, buff=0.35)
        ex = MathTex(r"\exists x_1\, \forall x_2\, \exists x_3\, \forall x_4 \cdots \;\; \varphi(x_1, \ldots, x_n)",
                     font_size=38, color=HEAD).next_to(head, DOWN, buff=0.35)
        rows = [[str(r["n"]), words(r["nodes"]), words(r["full_tree"])] for r in g["tqbf"]]
        tab = grid_table([r"variables", r"nodes evaluated", r"full tree"], rows, widths=[1.8, 2.4, 2.0],
                         row_h=0.42, font_size=20, mono_cols=(), colors=[[WHITE, YES, GREY_A]] * len(rows))
        tab.next_to(ex, DOWN, buff=0.45).to_edge(LEFT, buff=0.7)
        notes = VGroup(
            flush(r"evaluate by recursion: \ try $x_1$ = 0 and 1, \\ the rest recursively", font_size=21,
                  color=WHITE),
            flush('space: depth $n$; polynomial \\\\ assignment storage; this code \\\\ copies partial assignments', font_size=21,
                  color=YES),
            flush(r"\textbf{time}: \ exponential in the worst case \\ (pruning cuts our random ones)", font_size=21,
                  color=NO),
            flush(r"Stockmeyer and Meyer \ (1973): \\ TQBF is \textbf{PSPACE-complete}", font_size=22, color=HEAD),
            label(r"SAT is the case with only $\exists$", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, RIGHT, buff=0.7).align_to(tab, UP)
        fit_right(notes)
        with self.voiceover(
            
            "Here's a formula with a game hidden in it. <bookmark mark='a'/> There's a value for x one, such that "
            "for every value of x two, there's a value for x three, and so on. Is the whole thing true? <bookmark "
            "mark='b'/> To find out, try both values of the first variable, and work out the rest for each. "
            "<bookmark mark='c'/> You only have to remember one line of choices at a time, so it needs little "
            "memory. <bookmark mark='d'/> It can take exponential time, though on our random formulas most of the "
            "tree gets skipped. <bookmark mark='e'/> In 1973 Larry Stockmeyer and Albert Meyer proved that this "
            "is the hardest kind of problem for polynomial memory. <bookmark mark='f'/> And if every variable "
            "says there is, it's plain old SAT."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ex))
            vo.wait_until("b")
            self.play(FadeIn(tab), FadeIn(notes[0]))
            for mk, n_ in zip("cdef", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def geography(self):
        g = load("games")["geo"]
        head = label(r"A quantifier is a move", font_size=34).to_edge(UP, buff=0.3)
        adj = {int(k): v for k, v in g["adj"].items()}
        P = {0: (-5.4, 0.3), 1: (-4.2, 1.4), 2: (-4.2, -0.8), 3: (-2.9, 2.0), 4: (-2.9, 0.3), 5: (-2.9, -1.6),
             6: (-1.6, 1.3), 7: (-1.6, -0.9), 8: (-0.4, 0.2)}
        nodes = VGroup(*[VGroup(Circle(radius=0.26, color=HEAD if k == 0 else DATA, stroke_width=2.5).set_fill(BG, 1)
                                .move_to([*P[k], 0]), mono(str(k), 18, WHITE).move_to([*P[k], 0])) for k in P])
        edges = VGroup(*[Arrow([*P[a], 0], [*P[b], 0], buff=0.28, stroke_width=2, color=GREY_B,
                               max_tip_length_to_length_ratio=0.15) for a, vs in adj.items() for b in vs])
        notes = VGroup(
            flush(r"\textbf{generalized geography}: \ move the token along an arrow \\ to a vertex not yet visited; \ "
                  r"stuck loses", font_size=21, color=WHITE),
            flush(rf"here: \ the player who puts the token on 0 \\ {'wins' if g['first_wins'] else 'loses'}, \ "
                  rf"found by searching {g['positions']} positions", font_size=21, color=YES),
            flush(r"$\exists$ = my move, \ $\forall$ = every reply: \\ TQBF $\le_p$ geography, \ so it is "
                  r"PSPACE-complete \ (Schaefer, 1978)", font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.5)
        fit_right(notes)
        with self.voiceover(
            
            "Here's a real game on a map. <bookmark mark='a'/> The players take turns to move one token along an "
            "arrow, never to a place it has been. If you can't move, you lose. Player one puts the token down, "
            "and player two moves first. <bookmark mark='b'/> Here's who wins, and how many positions we had to "
            "look at. Our program remembers the positions it has seen, so it can use a lot of memory. <bookmark "
            "mark='c'/> It doesn't have to. Play the games out one after another, and remember only the path "
            "you're on. That's enough to put the game in polynomial space, and it's among the hardest problems "
            "there."
        ) as vo:
            self.play(FadeIn(head), Create(edges), FadeIn(nodes))
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def games(self):
        head = label(r"Real games, \ generalized to $n \times n$ boards", font_size=32).to_edge(UP, buff=0.35)
        rows = [[r"Hex", r"PSPACE-complete", r"Reisch \ (1981)"],
                [r"Go \ (no ko fights)", r"PSPACE-hard", r"Lichtenstein and Sipser \ (1980)"],
                [r"Go \ (Japanese ko rule)", r"EXPTIME-complete", r"Robson \ (1983)"],
                [r"chess, \ checkers", r"EXPTIME-complete", r"Fraenkel and Lichtenstein \ (1981); \ Robson \ (1984)"],
                ['offline Tetris: clear target rows', r"NP-complete", r"chapter 7"]]
        tab = grid_table([r"game", 'decision objective / complexity', r"by"], rows, widths=[3.6, 3.0, 5.6], row_h=0.5, font_size=20,
                         mono_cols=(), colors=[[WHITE, LAM, GREY_A], [WHITE, LAM, GREY_A], [WHITE, NO, GREY_A],
                                               [WHITE, NO, GREY_A], [WHITE, HEAD, GREY_A]])
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label('polynomial play length gives a PSPACE upper bound; exact game rules determine hardness results',
                  font_size=21, color=WHITE),
            label(r"EXPTIME-complete means \textbf{provably} not in P \ (chapter 2's hierarchy)", font_size=21,
                  color=NO),
            label(r"one of the few natural problems we \textbf{know} to be hard", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.2).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "What about games people really play, on boards that can grow? <bookmark mark='a'/> Deciding who wins "
            "at Hex needs polynomial memory, and it's as hard as anything there. For Go it depends on the exact "
            "rules about repeating a position. Chess and draughts on growing boards can need exponential time. "
            "<bookmark mark='b'/> It comes down to how long a game can last. If it's over in a polynomial number "
            "of moves, you can search it with little memory. <bookmark mark='c'/> And here's something rare. The "
            "exponential-time games are proved to be outside P. For the others, nobody knows. <bookmark "
            "mark='d'/> Tetris was different, since there's only one player. And all of this is about boards that "
            "grow, not the one on your table."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.4), run_time=3.0)
            for mk, n_ in zip("bcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def logspace(self):
        def nest(*items, dx=1.5, dy=0.75):
            # classes inside classes, the smallest first
            g = VGroup()
            for k, (w, c) in enumerate(items):
                e = Ellipse(width=2.0 + dx * 1.5 * k, height=1.15 + dy * k, stroke_width=5, color=c, fill_color=c, fill_opacity=0.08)
                e.align_to(ORIGIN, DOWN)
                t = label(w, font_size=48, color=c).move_to([0, e.get_top()[1] - (0.57 if k == 0 else 0.38), 0])
                g.add(e, t)
            return g
        with self.voiceover(
            
            "Now go to the other extreme, with hardly any memory. <bookmark mark='a'/> You can read the input as "
            "often as you like, and remember a few counters. That class is called L. <bookmark mark='b'/> Add "
            "guessing, and it's NL. Its typical question: can you get from s to t in a network of one-way "
            "streets? <bookmark mark='c'/> Then, in the late nineteen-eighties, a surprise. Róbert Szelepcsényi "
            "and Neil Immerman each showed that proving you can't get there is as easy as proving you can. The "
            "trick is to count the places you can reach, layer by layer. <bookmark mark='d'/> In 2005 Omer "
            "Reingold showed that with two-way streets you don't need to guess at all. <bookmark mark='e'/> Is L "
            "the same as P? That's as open as P versus NP."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(nest((r"L", HEAD), (r"NL", DATA), (r"P", YES)), r"below P: hardly any memory", HEAD),
                B.Panel(B.row(D.bookshelf(2.8), B.pic("eye", 1.6), pix.cells(("17", "42"), color=HEAD, side=1.1, size=52), buff=0.8), r"read all you like, remember a few counters", WHITE),
                B.Panel(pix.graph({"s": (-3, 0), "a": (-1, 1), "b": (-1, -1), "c": (1, 1), "d": (1, -1), "t": (3, 0)}, ["sa", "sb", "ac", "bd", "da", "ct"], directed=True, lit=("s", "t"), hot=("sa", "ac", "ct"), hue=YES), r"NL: is there a path? guess it, step by step", DATA),
                B.Panel(B.row(pix.graph({"s": (-2, 0), "a": (0, 1), "b": (0, -1), "t": (2, 0)}, ["sa", "sb", "ab"], directed=True, lit=("s", "a", "b")), pix.over(pix.math(r"3 \text{ reachable}", YES, 90), pix.math(r"\mathsf{NL} = \mathsf{coNL}", YES, 100), buff=0.5), buff=1.0), r"count what you can reach: ``no'' is as easy", YES),
                B.Panel(B.row(pix.graph({"s": (-2, 0), "a": (0, 1), "b": (0, -1), "t": (2, 0)}, ["sa", "ab", "bt"], lit=("s", "t")), pix.math(r"\in \mathsf{L}", HEAD, 150), buff=1.0), r"two-way roads: no guessing needed", HEAD),
                B.Panel(pix.math(r"\mathsf{L} \overset{?}{=} \mathsf{P}", NO, 220), r"as open as P against NP", NO),
            ])
        self.clear_scene()
