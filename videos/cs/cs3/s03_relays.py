from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs3.common import CODE, CTRL, DATA, HEAD, HIST, NO, ONE, PART, WIRE, YES, lamp, light, switch
from videos.cs.cs2.common import truth_table


def ladder(branches, x0=-4.0, x1=1.0, y0=1.2, dy=1.0, length=0.9):
    """Branches in parallel between two vertical rails; each branch is a list of (literal tex) contacts in series.
    Returns the group and, per branch, its switches."""
    g = VGroup()
    sw = []
    ys = [y0 - k * dy for k in range(len(branches))]
    g.add(Line([x0, ys[0], 0], [x0, ys[-1], 0], color=WIRE, stroke_width=3),
          Line([x1, ys[0], 0], [x1, ys[-1], 0], color=WIRE, stroke_width=3))
    for y, br in zip(ys, branches):
        n = len(br)
        xs = np.linspace(x0, x1, n + 2)[1:-1]
        row = []
        prev = np.array([x0, y, 0])
        for x, lit in zip(xs, br):
            s = switch(False, length=length).move_to([x, y, 0])
            t = MathTex(lit, font_size=30, color=DATA).next_to(s, UP, buff=0.12)
            g.add(Line(prev, s.left(), color=WIRE, stroke_width=3), s, t)
            row.append((s, lit))
            prev = s.right()
        g.add(Line(prev, [x1, y, 0], color=WIRE, stroke_width=3))
        sw.append(row)
    g.rails = (x0, x1, ys)
    return g, sw


class Relays(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.dictionary()
        self.staircase()
        self.simplify()
        self.consensus()

    def way_in(self):
        with self.voiceover(
            "A bank vault opens only when two people turn their keys together. <bookmark mark='a'/> The front "
            "door of a shared house opens for anybody's key. <bookmark mark='b'/> And the light in the fridge "
            "comes on when the door is not closed. <bookmark mark='c'/> And, or, not. Somebody has built three "
            "little words out of metal. Could you read any machine that way?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("key + key > lock"), r"this key and that one"),
                B.Panel(B.row(B.pic('key', 1.5), B.say_(r'or', '#FFD166', 90), B.pic('key', 1.5), B.arrow(), picture('door'), buff=0.5), r"this key or that one"),
                B.Panel(B.row(B.say_(r'not', '#FF7A7A', 120), B.say_(r'closed', WHITE, 80), B.arrow(), B.pic('light_bulb', 2.4), buff=0.6), r"when the door is not closed"),
                B.Panel(B.row(B.say_(r'and', '#5AC8FA', 120), B.say_(r'or', '#FFD166', 120), B.say_(r'not', '#FF7A7A', 120), buff=1.2), r"words made of metal"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Circuits are expressions", r"How does a switching circuit compute?", lit=(1937,), part=PART, said="Chapter two. Circuits are expressions.")

    # ------------------------------------------------------------------
    def dictionary(self):
        def contact(x=0, y=0, w=1.6, color=DATA, name=None):
            # an open switch in a wire
            g = VGroup(Line([x - w / 2, y, 0], [x - 0.35, y, 0], stroke_width=6, color=GREY_A), Line([x + 0.35, y, 0], [x + w / 2, y, 0], stroke_width=6, color=GREY_A),
                       Line([x - 0.35, y, 0], [x + 0.28, y + 0.4, 0], stroke_width=8, color=color), Dot([x - 0.35, y, 0], radius=0.09, color=color), Dot([x + 0.35, y, 0], radius=0.09, color=color))
            if name:
                g.add(MathTex(name, font_size=60, color=color).move_to([x, y - 0.45, 0]))
            return g
        
        
        def parallel():
            side = lambda x: Line([x, 0.75, 0], [x, -0.75, 0], stroke_width=6, color=GREY_A)
            return VGroup(contact(0, 0.75, 2.2, name="x"), contact(0, -0.75, 2.2, name="y"), side(-1.1), side(1.1), Line([-2, 0, 0], [-1.1, 0, 0], stroke_width=6, color=GREY_A), Line([1.1, 0, 0], [2, 0, 0], stroke_width=6, color=GREY_A))
        with self.voiceover(
            "Shannon's thesis is a dictionary between two languages. <bookmark mark='a'/> Switches in series are "
            "multiplication: and. Switches in parallel are addition: or. A contact that opens when its relay is "
            "energized is not. Several contacts worked by the same relay are the same variable, used several times. "
            "<bookmark mark='b'/> And so any network of switches between two points is an expression, which is true "
            "exactly when current can flow. The dictionary works both ways: to analyse a circuit, write its expression; "
            "to design one, write the expression you want, simplify it with the laws, and translate back."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.row(contact(0, 0, 3.0), pix.math(r"\longleftrightarrow", GREY_A, 110), pix.math(r"x", DATA, 170), buff=0.7), r"a dictionary between two languages", HEAD),
                B.Panel(B.row(B.named(VGroup(contact(-0.8, 0, name="x"), contact(0.8, 0, name="y")), r"$x \cdot y$: and", DATA, 60), B.named(parallel(), r"$x + y$: or", DATA, 60), buff=1.6), r"in series, in parallel", CTRL),
                B.Panel(B.row(pix.box(r"circuit", CTRL, 70), B.arrow(), pix.math(r"x\,(y + \bar z)", DATA, 110), B.arrow(), pix.box(r"circuit", YES, 70), buff=0.4), r"read it, simplify it, and build it again", HEAD),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def staircase(self):
        head = label(r"A light with a switch at each end of the stairs", font_size=36).to_edge(UP, buff=0.35)
        g, sw = ladder([[r"A", r"\bar B"], [r"\bar A", r"B"]], x0=-5.2, x1=-0.6, y0=0.9, dy=1.6, length=1.0)
        x0, x1, ys = g.rails
        lp = lamp(False).move_to([0.6, (ys[0] + ys[1]) / 2, 0])
        g.add(Line([x1, (ys[0] + ys[1]) / 2, 0], lp.get_left(), color=WIRE, stroke_width=3))
        tt = truth_table([r"A", r"B", r"\text{lamp}"], [[a, b, a != b] for a, b in ((False, False), (False, True),
                                                                                      (True, False), (True, True))],
                         font_size=32, col_w=1.15, colors={0: DATA, 1: DATA, 2: HEAD}).move_to(RIGHT * 4.6 + UP * 0.4)
        eq = MathTex(r"A \bar B + \bar A B = A \oplus B", font_size=38, color=YES).next_to(tt, DOWN, buff=0.4)
        note_ = note(r"\textsc{xor}: \ flipping either switch flips the light", font_size=22).next_to(eq, DOWN,
                                                                                                  buff=0.15)
        with self.voiceover(
            "An example every house has. A staircase light, with a switch at the bottom and a switch at the top: "
            "flipping either one changes the light. <bookmark mark='a'/> In Shannon's language, the lamp should be on "
            "when A is up and B is down, or A is down and B is up. Two branches in parallel, each with two contacts in "
            "series; the bars are contacts that close when their switch is down. <bookmark mark='b'/> Try the four "
            "positions. <bookmark mark='c'/> The lamp is A exclusive-or B. The real two-way switch in your wall is this "
            "circuit, folded into one clever contact."
        ) as vo:
            self.play(FadeIn(head), Create(g), FadeIn(lp))
            vo.wait_until("a")
            self.play(FadeIn(tt.cells[0][0]), FadeIn(tt.cells[0][1]), FadeIn(tt.cells[0][2]), FadeIn(tt.rule))
            vo.wait_until("b")
            for k, (a, b) in enumerate(((False, False), (False, True), (True, False), (True, True))):
                vals = {r"A": a, r"\bar B": not b, r"\bar A": not a, r"B": b}
                anims = [s.set(vals[lit]) for row in sw for s, lit in row if s.closed != vals[lit]]
                if anims:
                    self.play(*anims, run_time=0.5)
                on = a != b
                self.play(light(lp, on), FadeIn(tt.rows[k]), run_time=0.6)
                self.wait(0.6)
            vo.wait_until("c")
            self.play(Write(eq), FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def simplify(self):
        self.ask(r"Three paths in parallel: \\ $xy$, \\ $xz$, \\ $x\bar y \bar z$. \\ What does the network compute?",
                 [r"$x$", r"$xy$", r"$y + z$"], 0,
                 say="Three parallel paths: x and y, x and z, x and not y and not z. Seven contacts. What do they compute?",
                 reveal="Just x. One contact does the work of seven.")
        head = label(r"Designing by algebra", font_size=38).to_edge(UP, buff=0.35)
        g, _ = ladder([[r"x", r"y"], [r"x", r"z"], [r"x", r"\bar y", r"\bar z"]], x0=-6.2, x1=-1.6, y0=1.3, dy=1.1,
                      length=0.8)
        cnt1 = label(r"7 contacts", font_size=26, color=NO).next_to(g, DOWN, buff=0.3)
        steps = VGroup(*[MathTex(t, font_size=36, color=c) for t, c in (
            (r"x y + x z + x \bar y \bar z", GREY_A),
            (r"= x\,(y + z + \bar y \bar z)", GREY_A),
            (r"= x\,\big((y + z) + \overline{y + z}\big)", GREY_A),
            (r"= x \cdot 1 = x", YES),
        )]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 2.8 + UP * 0.6)
        whys = VGroup(note(r"distributivity", font_size=20), note(r"De Morgan", font_size=20),
                      note(r"complement", font_size=20))
        for w, s in zip(whys, steps[1:]):
            w.next_to(s, RIGHT, buff=0.3)
        one = switch(True, length=1.0).move_to(RIGHT * 2.4 + DOWN * 2.1)
        ol = MathTex("x", font_size=32, color=DATA).next_to(one, UP, buff=0.12)
        cnt2 = label(r"1 contact", font_size=26, color=YES).next_to(one, RIGHT, buff=0.4)
        hist = note(r"Shannon's thesis did this for real telephone circuits, \ and designed an adder with relays "
                    r"(Part 4)", font_size=22).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            "Here is the payoff. <bookmark mark='a'/> A circuit with three parallel paths: x and y; x and z; x and not y "
            "and not z. Seven contacts. <bookmark mark='b'/> Write its expression and apply the laws. Factor out x. "
            "What is left in the bracket is y or z, or the negation of y or z, by De Morgan. Something or its negation "
            "is always true. <bookmark mark='c'/> So the whole network is just x: one contact does the work of seven. "
            "Shannon did exactly this to real telephone circuits, and in the same thesis designed a relay circuit that "
            "adds binary numbers, which is where Part 4 begins."
        ) as vo:
            self.play(FadeIn(head), Create(g), FadeIn(cnt1))
            vo.wait_until("b")
            self.play(FadeIn(steps[0]))
            for s, w in zip(steps[1:], whys):
                self.play(FadeIn(s, shift=DOWN * 0.1), FadeIn(w), run_time=0.8)
            vo.wait_until("c")
            self.play(FadeIn(one), FadeIn(ol), FadeIn(cnt2))
            self.play(FadeIn(hist))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def consensus(self):
        head = label(r"Analysis: \ a contact that does nothing", font_size=38).to_edge(UP, buff=0.35)
        g, _ = ladder([[r"x", r"y"], [r"\bar x", r"z"], [r"y", r"z"]], x0=-6.2, x1=-2.0, y0=1.3, dy=1.1, length=0.8)
        f = MathTex(r"f = x y + \bar x z + y z", font_size=38, color=GREY_A).move_to(RIGHT * 2.6 + UP * 1.6)
        argm = VGroup(*[label(t, font_size=26, color=c) for t, c in (
            (r"if $y = z = 1$: \ either $x = 1$ \ (top path) \ or $x = 0$ \ (middle path)", GREY_A),
            (r"so the bottom path never carries current \ that the others do not", HEAD),
        )]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(f, DOWN, buff=0.4)
        thm = MathTex(r"x y + \bar x z + y z = x y + \bar x z", font_size=38, color=YES).next_to(argm, DOWN, buff=0.45)
        tl = note(r"the \textit{consensus} theorem: \ $yz$ is redundant \ (but see chapter 10)", font_size=22).next_to(
            thm, DOWN, buff=0.15)
        with self.voiceover(
            "The dictionary also works for analysis. <bookmark mark='a'/> Here is a circuit with three paths: x and y; "
            "not x and z; y and z. Its expression is x y plus not x z plus y z. <bookmark mark='b'/> Is the bottom path "
            "doing anything? It conducts when y and z are both closed. But then x is either closed, and the top path "
            "conducts anyway, or open, and the middle one does. The bottom path never adds a connection the others "
            "lack. <bookmark mark='c'/> So y z can be removed: this is the consensus theorem, and synthesis tools apply "
            "it constantly. Chapter ten will show a reason you might deliberately keep that useless contact."
        ) as vo:
            self.play(FadeIn(head), Create(g))
            vo.wait_until("a")
            self.play(Write(f))
            vo.wait_until("b")
            self.play(FadeIn(argm, lag_ratio=0.3))
            vo.wait_until("c")
            self.play(Write(thm), FadeIn(tl))
        self.wait(0.3)
        self.clear_scene()
