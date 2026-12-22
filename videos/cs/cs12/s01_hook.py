from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, chips, code, load, region)


class Hook(WatchScene):
    def construct(self):
        self.outage()
        self.reading()
        self.preview()
        self.title(PART)

    # ------------------------------------------------------------------
    def outage(self):
        b = load("blowup")
        cf = load("cloudflare")
        head = label(r"Six characters that stop a computer", font_size=36).to_edge(UP, buff=0.35)
        pat = Text("(a+)+b", font="DejaVu Sans Mono", font_size=40, color=HEAD).next_to(head, DOWN, buff=0.4)
        sub = label(r"matched against \texttt{aaa\dots a}, \ with no \texttt{b}: \ the answer is ``no''", font_size=22,
                    color=GREY_A).next_to(pat, DOWN, buff=0.2)
        rows = [r for r in b["python"] if r["s"] is not None]
        ax = Axes(x_range=[rows[0]["n"] - 1, max(r["n"] for r in b["python"]) + 1, 2], y_range=[0, 5.5, 1], x_length=6.0, y_length=3.4, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).to_edge(LEFT, buff=1.0).shift(DOWN * 1.2)
        ylab = VGroup(*[label(t, font_size=14, color=GREY_B).next_to(ax.c2p(13, v + 4), LEFT, buff=0.12)
                        for v, t in ((-3, r"1 ms"), (-1, r"0.1 s"), (0, r"1 s"), (1, r"10 s"))])
        xl = label(r"number of \texttt{a}'s", font_size=17, color=GREY_B).next_to(ax, DOWN, buff=0.15)
        xt = VGroup(*[label(str(n), font_size=14, color=GREY_B).next_to(ax.c2p(n, 0), DOWN, buff=0.1)
                      for n in range(rows[0]["n"], max(r["n"] for r in b["python"]) + 1, 4)])
        import math
        pts = [ax.c2p(r["n"], math.log10(r["s"]) + 4) for r in rows]
        py = VMobject(color=NO, stroke_width=4).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, radius=0.05, color=NO) for p in pts])
        pyl = label(r"Python's \texttt{re}: \ ${\times}4$ per two \texttt{a}'s", font_size=19, color=NO).next_to(
            pts[-1], LEFT, buff=0.25).shift(UP * 0.2)
        g = b["grep"][-1]
        gl = label(rf"GNU grep adjusted, \ a million \texttt{{a}}'s: \ {g['s'] * 1000:.1f} ms", font_size=19, color=YES)
        gl.next_to(ax, RIGHT, buff=0.5).align_to(ax, UP)
        last = rows[-1]
        censored = [r for r in b["python"] if r["s"] is None]
        result_text = rf"{last['n']} \texttt{{a}}'s: {last['s']:.1f} s"
        if censored:
            result_text += rf"; {censored[0]['n']}: timeout at 30 s"
        big = label(result_text, font_size=19, color=NO).next_to(gl, DOWN, buff=.35).align_to(gl, LEFT)
        cfl = VGroup(label(r"2 July 2019: \ Cloudflare", font_size=22, color=HEAD),
                     label(r"one new firewall rule containing \texttt{.*(?:.*=.*)}", font_size=18, color=GREY_A),
                     label(r"every CPU serving its web traffic, \ worldwide, \\ at 100\% \ for 27 minutes",
                           font_size=18, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(big, DOWN, buff=0.45)
        cfl.align_to(gl, LEFT)
        with self.voiceover(
            (
            "Six characters expose an expensive way to say no. The pattern means one or more a's, repeated, "
            "followed by b. <bookmark mark='a'/> Match it against a string containing only a's. No match exists. "
            "<bookmark mark='b'/> On this failing family, the recorded Python timings grow roughly fourfold for "
            "every two added a's. Read the measured values on the graph; a timeout records a limit, not a "
            "completed duration. <bookmark mark='c'/> GNU grep handles a much longer input efficiently here. Its "
            "displayed estimate subtracts a separately measured process baseline and clamps negative differences "
            "to zero; it is a noisy timing proxy, not an exact engine-only cost. <bookmark mark='d'/> In July "
            "2019, a new Cloudflare firewall rule with overlapping repetitions exhausted CPU across its network. "
            "The outage lasted twenty-seven minutes. We will separate that incident from our simplified "
            "experiment and explain how the search space grows."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(pat))
            vo.wait_until("a")
            self.play(FadeIn(sub), Create(ax), FadeIn(ylab), FadeIn(xl), FadeIn(xt))
            vo.wait_until("b")
            self.play(Create(py), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.2), run_time=3)
            self.play(FadeIn(pyl), FadeIn(big))
            vo.wait_until("c")
            self.play(FadeIn(gl))
            vo.wait_until("d")
            self.play(FadeIn(cfl, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def reading(self):
        lx = load("lexer")
        pb = load("pebble")
        head = label(r"Before a compiler can translate a program, \ it has to read it", font_size=32).to_edge(
            UP, buff=0.35)
        src = code(["fn lookup(w: *char, n: int) -> *Node {", "    var p: *Node = head;", "    while p != null {",
                    "        if p.length == n && same(p.letters, w, n) { return p; }", "        p = p.next;",
                    "    }", "    ..."], size=18).next_to(head, DOWN, buff=0.45)
        sl = label(r"the Job, \ in the Pebble language: \ 88 lines", font_size=18, color=GREY_B).next_to(src, UP,
                                                                                                  buff=0.1)
        sl.align_to(src, LEFT)
        toks = chips(lx["sample_tokens"], font_size=15, max_width=12.5).next_to(src, DOWN, buff=0.5)
        tl = label(rf"characters into tokens: \ {lx['chars']:,} characters, \ {lx['tokens']} tokens \ "
                   r"(regular expressions)", font_size=19, color=CTRL).next_to(toks, DOWN, buff=0.25)
        trl = label(rf"tokens into a tree: \ {pb['nodes']} nodes \ (a grammar)", font_size=19, color=YES).next_to(
            tl, DOWN, buff=0.15)
        with self.voiceover("And this part has a job of its own to do. <bookmark mark='a'/> Here is the Job again, written this time in a programming language: the Pebble language, which we design in this part and compile in the next. Before any compiler can translate it, something has to read it. <bookmark mark='b'/> First its characters are grouped into words, called tokens, and the rules for tokens are regular expressions. <bookmark mark='c'/> Then the tokens are fitted to a grammar, which turns a flat list into a tree. Both steps rest on one of the most beautiful theories in computer science: languages, and the machines that recognize them.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(src), FadeIn(sl), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(LaggedStart(*[FadeIn(c) for row in toks for c in row], lag_ratio=0.04), FadeIn(tl), run_time=3)
            vo.wait_until('c')
            self.play(FadeIn(trl))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def preview(self):
        def machine():
            # the machine for (0|1)*1: stay, or guess that this 1 is the last
            a, b = np.array([-1.6, 0, 0]), np.array([1.6, 0, 0])
            loop = CurvedArrow(a + [-0.3, 0.55, 0], a + [0.3, 0.55, 0], angle=-4.2, stroke_width=6, color=GREY_B, tip_length=0.25)
            g = VGroup(loop, Arrow(a, b, buff=0.68, stroke_width=6, color=GREY_B), Circle(radius=0.6, stroke_width=6, color=DATA).move_to(a), Circle(radius=0.6, stroke_width=6, color=YES).move_to(b), Circle(radius=0.48, stroke_width=5, color=YES).move_to(b))
            return g.add(MathTex("0,1", font_size=60, color=DATA).next_to(loop, UP, buff=0.12), MathTex("1", font_size=60, color=DATA).move_to([0, 0.45, 0]))
        with self.voiceover(
            (
            "We will connect five views of reading a program. <bookmark mark='a'/> Regular expressions and finite "
            "automata describe the same languages, with explicit constructions between them. <bookmark mark='b'/> "
            "Engine strategy explains why this failing pattern is fast in grep and expensive in the measured "
            "Python engine. <bookmark mark='c'/> A proof shows why finite memory cannot handle arbitrary nesting; "
            "a stack supplies the missing memory. <bookmark mark='d'/> Grammars then turn tokens into trees, "
            "using several top-down and bottom-up parsing methods. <bookmark mark='e'/> Finally, the Pebble lexer "
            "and parser read the Job, ready for the compiler in the next part."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("code_page", 2.4), B.arrow(), pix.tree(("", ("", "", ""), ("", "", "")), dx=1.0, dy=1.0, color=YES, r=0.28), buff=0.8), r"how is a program read?", HEAD),
                B.Panel(B.row(pix.mono("(0|1)*1", CODE, 80), pix.math(r"\Longleftrightarrow", WHITE, 90), machine(), buff=0.5), r"patterns and machines: the same languages", DATA),
                B.Panel(B.row(B.named(B.pic("clock", 1.9), r"grep", YES, 56), B.named(B.pic("hourglass", 1.9), r"Python", NO, 56), buff=1.8), r"one pattern, two engines", NO),
                B.Panel(B.row(pix.mono("((((...))))", CTRL, 80), pix.over(*[pix.box("(", CTRL, 48, w=1.6, h=0.6) for _ in range(4)], buff=0.06), buff=1.0), r"nesting needs a memory: a stack", CTRL),
                B.Panel(B.row(pix.mono("id + id * id", CODE, 72), B.arrow(), pix.tree(("+", "id", ("$*$", "id", "id")), dx=1.4, dy=1.0, color=YES, r=0.42, size=42), buff=0.7), r"grammars turn tokens into trees", YES),
                B.Panel(B.row(D.bookshelf(2.4), B.arrow(), pix.box(r"lexer", FUNC, 60), B.arrow(), pix.box(r"parser", FUNC, 60), buff=0.5), r"and Pebble's own, reading the Job", FUNC),
            ])
        self.clear_scene()

