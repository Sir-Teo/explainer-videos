from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono,
                                   words)

COLS = [DATA, HEAD, YES, NO]


class Sat(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.cdcl()
        self.phase()
        self.famous()

    def way_in(self):
        with self.voiceover(
            "You're lost in a maze, and you hit a wall. A beginner steps back and tries the next turning. "
            "<bookmark mark='a'/> An old hand stops and asks: which of my choices got me stuck? <bookmark "
            "mark='b'/> Then she writes it on the wall. Never go left here after the red door. <bookmark "
            "mark='c'/> From now on, a whole wing of the maze can be skipped. How far could that one habit take a "
            "computer?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("maze > stop_sign"), r"stuck again"),
                B.Panel(picture("person > light_bulb"), r"which choice did this?"),
                B.Panel(B.row(D.chalkboard(3.0),B.pic("door",2.4),buff=0.8), r"write it on the wall"),
                B.Panel(picture("!maze"), r"a whole wing skipped"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"SAT in practice", r"Why do solvers for an NP-complete problem work so well?", lit=(1962, 2016), extra=((1962, r"DPLL"), (1996, r"CDCL"), (2016, r"Pythagorean triples")), part=PART, said="Chapter thirteen. SAT in practice.")

    def cdcl(self):
        s = load("solvers")
        head = label(r"Conflict-driven clause learning", font_size=34).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(r"\textbf{1. decide}: \ pick a variable and a value \ (the most active one: \ VSIDS)", font_size=21,
                  color=WHITE),
            label(r"\textbf{2. propagate}: \ a clause with one free literal forces it \ (two watched literals)",
                  font_size=21, color=DATA),
            label(r"\textbf{3. conflict}: \ some clause is false: \ trace the implications back to a cut",
                  font_size=21, color=NO),
            label(r"\textbf{4. learn}: \ add the clause that forbids that cut \ (the first unique implication point)",
                  font_size=21, color=YES),
            label(r"\textbf{5. backjump}: \ undo to the level where the new clause becomes unit, \ and repeat",
                  font_size=21, color=HEAD),
            label('plus Luby restarts and saved phases; conflict-budget exhaustion returns UNKNOWN, never UNSAT', font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.7)
        rows = [[str(r["n"]), words(int(r["dpll_nodes"])), f"{r['dpll_s'] * 1000:.1f} ms",
                 words(int(r["cdcl_steps"])), f"{r['cdcl_s'] * 1000:.1f} ms"] for r in s["rows"]]
        tab = grid_table([r"$n$", r"DPLL nodes", r"time", r"CDCL steps", r"time"], rows,
                         widths=[1.0, 2.0, 1.6, 2.0, 1.6], row_h=0.36, font_size=18, mono_cols=(),
                         colors=[[WHITE, GREY_A, NO, DATA, YES]] * len(rows))
        tab.next_to(steps, DOWN, buff=0.35).set_x(0)
        tl = label('same 10 formulas per size; medians on this host; DPLL nodes differ from CDCL decisions + conflicts',
                   font_size=18, color=GREY_A).next_to(tab, DOWN, buff=0.12)
        with self.voiceover(
            
            
            "Here's how a modern SAT solver works. <bookmark mark='a'/> Pick a variable, and give it a value. "
            "Variables from recent trouble go first. <bookmark mark='b'/> Follow what has to happen. If a rule "
            "has only one way left to be true, take it. Each rule is watched from just two places, so most of "
            "them are never looked at. <bookmark mark='c'/> Sooner or later some rule is broken. Trace back why. "
            "<bookmark mark='d'/> Out of that comes a new rule: never make this combination again. It follows "
            "from the old ones. <bookmark mark='e'/> Jump back to where the new rule bites, and go on. <bookmark "
            "mark='f'/> Ours also starts afresh now and then. If it runs out of patience it says unknown, never "
            "no. <bookmark mark='g'/> Here it is against the older method, on the same formulas. Compare the "
            "shapes, not the numbers."
        ) as vo:
            self.play(FadeIn(head))
            for mk, st in zip("abcdef", steps):
                vo.wait_until(mk)
                self.play(FadeIn(st, shift=UP * 0.1))
            vo.wait_until("g")
            self.play(FadeIn(tab), FadeIn(tl))
        self.wait(0.3)
        self.clear_scene()

    def phase(self):
        self.ask(r"Random 3-SAT is hardest \\ at clauses per variable about...", [r"1", r"4.27", r"10"], 1,
                 say="Random three-SAT formulas are hardest at a particular ratio of clauses to variables. Which?",
                 reveal="Near four point two seven, where they switch from almost always satisfiable to almost never.")
        d = load("phase")
        head = label(r"The phase transition of random 3-SAT", font_size=32).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[3.0, 6.0, 0.5], y_range=[0, 1.05, 0.25], x_length=5.6, y_length=3.4,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=1.0).shift(DOWN * 0.3)
        ax2 = Axes(x_range=[3.0, 6.0, 0.5], y_range=[0, 3.6, 1], x_length=5.6, y_length=3.4,
                   axis_config={"color": GREY_D, "include_numbers": False}).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.3)
        cols = {"50": GREY_A, "100": DATA, "150": HEAD}
        c1, c2, leg = VGroup(), VGroup(), VGroup()
        for n, rows in d["by_n"].items():
            pts = [ax.c2p(r["ratio"], r["p_sat"]) for r in rows]
            c1.add(VMobject(color=cols[n], stroke_width=3).set_points_as_corners(pts))
            pts2 = [ax2.c2p(r["ratio"], np.log10(max(r["median_conflicts"], 1))) for r in rows]
            c2.add(VMobject(color=cols[n], stroke_width=3).set_points_as_corners(pts2))
            leg.add(label(rf"$n$ = {n}", font_size=18, color=cols[n]))
        leg.arrange(RIGHT, buff=0.4).next_to(head, DOWN, buff=0.25)
        thr = VGroup(DashedLine(ax.c2p(4.27, 0), ax.c2p(4.27, 1.05), color=NO, stroke_width=1.5),
                     DashedLine(ax2.c2p(4.27, 0), ax2.c2p(4.27, 3.6), color=NO, stroke_width=1.5))
        xl = VGroup(*[VGroup(*[label(f"{x:g}", font_size=15, color=GREY_A).next_to(a.c2p(x, 0), DOWN, buff=0.1)
                               for x in (3, 4, 5, 6)]) for a in (ax, ax2)])
        yl1 = VGroup(*[label(f"{y:g}", font_size=15, color=GREY_A).next_to(ax.c2p(3.0, y), LEFT, buff=0.1)
                       for y in (0, 0.5, 1)])
        yl2 = VGroup(*[label(rf"$10^{y}$", font_size=15, color=GREY_A).next_to(ax2.c2p(3.0, y), LEFT, buff=0.1)
                       for y in (0, 1, 2, 3)])
        t1 = label(r"fraction satisfiable", font_size=19, color=WHITE).next_to(ax, UP, buff=0.1)
        t2 = label(r"median conflicts \ (log)", font_size=19, color=WHITE).next_to(ax2, UP, buff=0.1)
        x1 = label(r"clauses per variable, \ $m/n$", font_size=18, color=GREY_A).next_to(ax, DOWN, buff=0.45)
        x2 = label(r"clauses per variable, \ $m/n$", font_size=18, color=GREY_A).next_to(ax2, DOWN, buff=0.45)
        r150 = {r["ratio"]: r for r in d["by_n"]["150"]}
        notes = VGroup(
            label('finite trials: 40 per point at $n=50,100$, 20 at $n=150$; Wilson intervals in notes',
                  font_size=20, color=WHITE),
            label('finite sample peak near predicted 4.27; not an exact limiting-threshold measurement', font_size=20, color=NO),
            label('2026 preprints: threshold existence / computability; upper bound 4.268; dated claims in notes', font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            
            "What happens if you write the rules at random? <bookmark mark='a'/> Each rule names three variables, "
            "with a coin toss for each sign. We made many formulas at each ratio of rules to variables, and "
            "solved them. <bookmark mark='b'/> With few rules nearly every formula works. With many, nearly none "
            "does. In between is a sudden drop, and right there the solver struggles most. The line at four point "
            "two seven is a prediction, and our small samples can't pin down the exact place. <bookmark "
            "mark='c'/> How much is proved? Ehud Friedgut showed that the drop really is sharp. Ding, Sly and Sun "
            "found its exact place when the rules are long enough. For three variables a rule, new papers from "
            "2026 report that the place exists, can be computed, and is at most four point two six eight."
        ) as vo:
            B.meanwhile(self, vo, "a", picture("dice > clipboard"),
                        r"rules written by chance", also=(FadeIn(head),))
            self.play(Create(ax), FadeIn(yl1), FadeIn(t1), FadeIn(x1), FadeIn(leg), FadeIn(xl[0]), Create(c1), run_time=2.0)
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(ax2), FadeIn(yl2), FadeIn(t2), FadeIn(x2), FadeIn(xl[1]), Create(c2), Create(thr),
                      FadeIn(notes[1]), run_time=2.0)
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def famous(self):
        f = load("famous")
        head = label(r"Mathematics by SAT solver", font_size=34).to_edge(UP, buff=0.3)
        col = f.get("schur_44_colouring")
        strip = VGroup()
        if col:
            for i, c in enumerate(col):
                sq = Square(side_length=0.27, stroke_color=BG, stroke_width=1, fill_color=COLS[c], fill_opacity=0.9)
                sq.move_to(RIGHT * i * 0.27)
                strip.add(VGroup(sq, mono(str(i + 1), 9, BG).move_to(sq)))
        strip.next_to(head, DOWN, buff=0.35).set_x(0)
        sl = label(r"1 to 44 in 4 colours, \ no $x + y = z$ in one colour: \ found by our solver", font_size=19,
                   color=GREY_A).next_to(strip, DOWN, buff=0.12)
        s13, s14 = f["schur_13_3"], f["schur_14_3"]
        py = f["pythagorean"]
        lines = VGroup(
            label(rf"\textbf{{Schur}}: 13 works with 3 colours; 14 is UNSAT ({s14['conflicts']} conflicts); \\ 44 works with 4 colours; 45 is UNKNOWN at the conflict limit", font_size=21, color=WHITE),
            label(r"$S(5) = 160$: \ Heule \ (2017), \ a 2-petabyte proof", font_size=21, color=HEAD),
            label(rf"\textbf{{Pythagorean triples}}: \ colour 1 to $n$ in 2 colours with no one-coloured "
                  rf"$a^2 + b^2 = c^2$: \ our solver manages $n$ = {max(r['n'] for r in py if r['status'] == 'sat')}",
                  font_size=21, color=DATA),
            label(rf"Heule, \ Kullmann and Marek \ (2016): \ possible up to 7,824, \ impossible at 7,825 \ "
                  rf"({words(f['pythagorean_7825_triples'])} triples); \ a 200-terabyte proof", font_size=21,
                  color=YES),
            label('local models / one Schur RUP trace checked here; published huge refutations are separate evidence',
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.25).next_to(sl, DOWN, buff=0.4)
        with self.voiceover(
            
            
            "Solvers can do mathematics too. <bookmark mark='a'/> Colour the numbers from one upwards, so that no "
            "x plus y equals z in a single colour. With three colours you can reach thirteen, and with four, "
            "forty-four. That fourteen is impossible we proved and checked step by step. <bookmark mark='b'/> "
            "With five colours the limit is a hundred and sixty. Marijn Heule settled that with an enormous "
            "computation. <bookmark mark='c'/> Now forbid three squares in one colour, like three, four, five. We "
            "found colourings up to the sizes shown. <bookmark mark='d'/> In 2016 Heule, Kullmann and Marek "
            "proved that this works up to seven thousand eight hundred and twenty-four, and no further. Their "
            "proof fills two hundred terabytes. <bookmark mark='e'/> Solving is one job, and checking the proof "
            "is another."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(x) for x in strip], lag_ratio=0.03), FadeIn(sl), FadeIn(lines[0]),
                      run_time=2.5)
            for mk, ln in zip("bcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
