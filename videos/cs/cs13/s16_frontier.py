from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import (CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load, mono, region)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.employment()
        self.superopt()
        self.egraph()
        self.open()

    def way_in(self):
        with self.voiceover(
            "Take a scrambled Rubik's cube. How few turns will solve it? <bookmark mark='a'/> People kept finding "
            "shorter ways. In 2010, with a great deal of computer time, it was settled: twenty turns are always "
            "enough, and sometimes needed. <bookmark mark='b'/> So for the cube, we know the best there is. "
            "<bookmark mark='c'/> Could we ever say that about a program? That nothing shorter, or faster, can "
            "exist?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.grid(('rgb', 'yor', 'bwg'), side=0.95, colors=dict(r='#F25F5C', g='#4CD98A', b='#5BA8FF', y='#FFD166', o='#FF9F43', w='#FFFFFF')), B.say_(r'?', '#FFFFFF', 150), buff=0.7), r"how few turns?"),
                B.Panel(B.say_(r'20', '#FFD166', 220), r"always enough, sometimes needed"),
                B.Panel(picture("trophy"), r"the best there is"),
                B.Panel(picture("code_page > ?"), r"is this the best program?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ searching for the best program", r"Can a machine find the optimal "
                            r"code?", lit=(1987, 2009), extra=((1987, r"Massalin's superoptimizer"),
                                                               (2009, r"equality saturation")), part=PART, said="Chapter fifteen. Frontier: searching for the best program.")

    def employment(self):
        self.wrong_idea(r"An optimizing compiler produces \\ the best possible code",
                        r"It applies rules that usually help. \\ The best program is undecidable in general",
                        narration="It's easy to believe that an optimizing compiler produces the best possible code.",
                        right_narration="It doesn't, and in general it can't: finding the best equivalent program is undecidable. "
                                        "It applies rules that usually help.")
        self.clear_scene()
        with self.voiceover(
            "An optimizing compiler makes programs better. It never promises the best. <bookmark mark='a'/> Even "
            "asking whether two programs do the same thing can be impossible to answer. <bookmark mark='b'/> "
            "Picture a program that runs some machine M, and prints a letter if M ever stops. Could we replace it "
            "with a program that does nothing at all, for ever? Only if M never stops. <bookmark mark='c'/> So a "
            "compiler that could always tell would also solve the halting problem, and nobody can. That needs "
            "memory without limit. A real machine has a limit, but checking everything it could do would take far "
            "too long. <bookmark mark='d'/> Appel's name for this is full employment for compiler writers: there "
            "will always be something left to improve. For small restricted pieces of code, though, we can search "
            "for the best, and that's what comes next.") as vo:
            B.storyboard(self, vo, ["a", "b", "c", "Appel's", "For small restricted"], [
                B.Panel(B.then(B.pair(B.pic("code_page")), B.pair(B.pic("code_page"))), r"better, not best"),
                B.Panel(B.pair(B.pic("code_page"), B.say_(r"$=$", "#FF7A7A"), B.say_(r"?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"even “the same?” can be impossible"),
                B.Panel(B.then(B.pair(pix.box("M", "#F6C453", 72, 1.8, 1.8)), B.pair(B.bubble(r"!", "#4CD98A", 60))), r"prints only if M halts"),
                B.Panel(B.pair(pix.box("M", "#F6C453", 72, 1.8, 1.8), B.pic("hourglass"), B.say_(r"?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"so the check would solve halting"),
                B.Panel(B.pair(D.briefcase(2.4), B.say_(r"$\infty$", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"full employment for compiler writers"),
                B.Panel(B.pair(B.pic("puzzle"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"small fragments can still be searched"),
            ])
        self.clear_scene()

    def superopt(self):
        self.ask(r"The shortest program for a small function: \\ can a computer find it?", [r"no",
                 r"yes, for very short ones"], 1,
                 say="Can a computer find the shortest program that computes a small function?",
                 reveal="Yes, for very short ones, by searching; the cost explodes with the length.")
        so = load("superopt")
        head = label("Superoptimization: search candidates, then prove them", font_size=32).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(r"1. \ enumerate Pebble sequences of length 1, 2, 3, ...", font_size=20, color=GREY_A),
            flush("2. \\ filter on a fixed finite test set; observation pruning is incomplete", font_size=20,
                  color=GREY_A),
            label(r"3. \ prove the survivors with z3, \ for all $2^{32}$ inputs", font_size=20, color=GREY_A),
            label(r"Massalin, \ 1987: \ found tricks no human had", font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(head, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        rows, cols = [], []
        for t in so["targets"]:
            rows.append([t["name"], str(t["length"]), "; ".join(" ".join(x.split()) for x in t["program"]),
                         f"{t['seconds']:.2f} s"])
            cols.append([WHITE, YES, WHITE, GREY_B])
        tab = grid_table([r"target", r"length", "found Pebble candidate (SMT-proved)", r"search + SMT"], rows,
                         widths=[2.3, 1.1, 7.4, 1.4], row_h=0.42, font_size=17, colors=cols,
                         mono_cols=(0, 2)).next_to(steps, DOWN, buff=0.35).set_x(0)
        absrow = [k for k, t in enumerate(so["targets"]) if t["name"] == "|x|"][0]
        explain = label("$|x|$: \\ $(x+(x\\gg31))\\oplus(x\\gg31)$; \\ wraps at $x=-2^{31}$", font_size=19, color=HEAD).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "In 1987 a researcher named Massalin had a bold idea: for a very short piece of code, just try everything. We "
            "built a small version. <bookmark mark='a'/> Try every program of one instruction, then two, then "
            "three. A few test numbers throw most of them out at once. <bookmark mark='b'/> For those that "
            "survive, a prover called z3 checks every possible input, more than four billion of them, by logic. "
            "That covers sums like these, and leaves out memory and calls. <bookmark mark='c'/> Here are some we "
            "found. They're proved correct. They aren't proved to be the shortest, because our search takes some "
            "short cuts of its own. <bookmark mark='d'/> The absolute value needs no branch at all: shift, add, "
            "exclusive-or. Even the edges are right. The most negative number has no positive partner in "
            "thirty-two bits, and it wraps round to itself, just as the rules say.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(steps[:2]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(steps[2:]))
            vo.wait_until('c')
            self.play(FadeIn(tab.rule), *[FadeIn(c) for c in tab.cells[0]])
            for r in tab.cells[1:5]:
                self.play(*[FadeIn(c) for c in r], run_time=0.5)
            vo.wait_until('d')
            for r in tab.cells[5:]:
                self.play(*[FadeIn(c) for c in r], run_time=0.5)
            self.play(Indicate(VGroup(*tab.cells[absrow + 1]), color=HEAD), FadeIn(explain))
        self.wait(0.3)
        self.clear_scene()



    def eclass(self, items, color, title=None):
        t = VGroup(*[mono(s, 17, WHITE) for s in items]).arrange(DOWN, buff=0.14)
        box = DashedVMobject(RoundedRectangle(width=t.width + 0.5, height=t.height + 0.4, corner_radius=0.15,
                                              stroke_color=color, stroke_width=2), num_dashes=40)
        box.move_to(t)
        g = VGroup(box, t)
        if title:
            g.add(mono(title, 15, color).next_to(box, UP, buff=0.05).align_to(box, LEFT))
        g.items = t
        return g

    def egraph(self):
        head = label("Equality saturation: retain equivalent alternatives", font_size=32).to_edge(UP, buff=0.3)
        start = mono("(a * 2) * 2", 24, CODE).next_to(head, DOWN, buff=0.35)
        rules = VGroup(*[mono(r, 15, GREY_A) for r in ("x * 2  →  x << 1", "(x * y) * z  →  x * (y * z)",
                                                       "2 * 2  →  4", "x * 4  →  x << 2")]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).to_corner(UR, buff=0.4).shift(DOWN * 0.6)
        rl = label(r"rewrite rules \ (all true mod $2^{32}$)", font_size=16, color=GREY_B).next_to(rules, UP,
                                                                                               buff=0.08)
        greedy = VGroup(label(r"one rule at a time:", font_size=19, color=NO),
                        mono("(a << 1) * 2  →  (a << 1) << 1", 16, NO),
                        label(r"two shifts, \ and associativity no longer applies", font_size=17, color=NO)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).to_edge(LEFT, buff=0.5).shift(UP * 1.0)
        c1 = self.eclass(["a * 2", "a << 1"], CTRL, "c1")
        c4 = self.eclass(["2 * 2", "4"], CTRL, "c4")
        root = self.eclass(["c1 * 2", "c1 << 1", "a * c4", "a << 2"], YES, "root")
        root.move_to(UP * 0.0 + RIGHT * 0.6)
        c1.move_to(DOWN * 2.3 + LEFT * 1.4)
        c4.move_to(DOWN * 2.3 + RIGHT * 2.6)
        ar = VGroup(
            Arrow(root.items[0].get_left(), c1[0].get_top(), buff=0.1, color=GREY_B, stroke_width=1.6, tip_length=0.12),
            Arrow(root.items[1].get_left(), c1[0].get_top(), buff=0.1, color=GREY_B, stroke_width=1.6, tip_length=0.12),
            Arrow(root.items[2].get_right(), c4[0].get_top(), buff=0.1, color=GREY_B, stroke_width=1.6,
                  tip_length=0.12),
        )
        best = SurroundingRectangle(root.items[3], color=HEAD, buff=0.06)
        notes = VGroup(
            label(r"an \textbf{e-graph}: \ each dashed class holds expressions known to be equal", font_size=19,
                  color=GREY_A),
            label("apply sound rules subject to resource limits; extract under a stated cost model",
                  font_size=19, color=GREY_A),
            label("retained alternatives reduce commitment to an early rewrite order", font_size=19, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(DOWN, buff=0.2).to_edge(RIGHT, buff=0.3)
        for n in notes:
            if n.width > 6.0:
                n.width = 6.0
        with self.voiceover(
            (
            
            "The order of the tricks matters. Do one too early, and you may block a better one. What if you never "
            "had to choose? <bookmark mark='a'/> Take a times two times two. Several rules apply, and all of them "
            "are true for our thirty-two-bit numbers. <bookmark mark='b'/> If you turn the first multiplication "
            "into a shift straight away, the rule that joins two multiplications doesn't fit any more. <bookmark "
            "mark='c'/> So keep both. An e-graph is a structure that holds all the ways we know of writing the "
            "same thing, side by side. <bookmark mark='d'/> Each rule adds more ways, until nothing new comes, or "
            "until you run out of patience, because these can grow very large. <bookmark mark='e'/> Only then do "
            "you choose the cheapest. Here it's one shift by two. Ross Tate and his colleagues introduced this, "
            "and a library called egg has made it practical for all sorts of jobs."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(start))
            vo.wait_until("a")
            self.play(FadeIn(rl), FadeIn(rules))
            vo.wait_until("b")
            self.play(FadeIn(greedy))
            vo.wait_until("c")
            self.play(FadeOut(greedy), FadeIn(c1), FadeIn(c4), FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(FadeIn(root), Create(ar), FadeIn(notes[1]))
            vo.wait_until("e")
            self.play(Create(best), FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()


    def open(self):
        with self.voiceover(
            "What don't we know yet? <bookmark mark='a'/> In SSA form, sharing out registers is easy, as long as "
            "there are enough. If there aren't, which values should go to memory? For some simple versions we "
            "have fast methods. For others, it's been proved hard. The notes say which is which. <bookmark "
            "mark='b'/> With e-graphs, picking the cheapest is easy if you count every piece each time it "
            "appears. If shared pieces count only once, it can be very hard. <bookmark mark='c'/> Can a proved "
            "compiler be as fast as the usual ones, and cover as much? People are working on that now. <bookmark "
            "mark='d'/> And can we search for the best program when there's a loop in it? Then memory and "
            "stopping come into the question. <bookmark mark='e'/> The starred problem starts from one of the "
            "easy versions, which is solved, and asks you to find where the unsolved part begins.") as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"open questions", HEAD),
                B.Panel(B.row(pix.cells(("a", "b", "c"), color=FUNC, side=1.2, size=62), B.named(pix.cells(("d",), color=NO, side=1.2, size=62), r"to memory", NO, 50), pix.math("?", HEAD, 170), buff=0.8), r"too few registers: which values must leave?", GREY_A),
                B.Panel(B.row(pix.over(pix.mono("x * 2", CODE, 72), pix.mono("x + x", CODE, 72), pix.mono("x << 1", CODE, 72), buff=0.3), D.price_tag("$$$", 2.2, HEAD), buff=1.1), r"many equal programs: pick the cheapest", GREY_A),
                B.Panel(B.row(B.pic("shield_check", 2.4), B.pic("gauge_face", 2.2), buff=1.0), r"proved compilers, as fast as the others?", GREY_A),
                B.Panel(B.row(B.pic("repeat", 2.4), pix.math("?", HEAD, 180), buff=0.9), r"finding programs that loop", GREY_A),
                B.Panel(B.row(pix.cells(("a", "b", "c"), color=FUNC, side=1.1, size=58), B.pic("clipboard", 2.4), buff=1.0), r"the research problem: the first one", HEAD),
            ])
        self.clear_scene()
