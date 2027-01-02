from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, chips, code, load, region)


class Hook(WatchScene):
    def construct(self):
        self.outage()
        self.small()
        self.reading()
        self.title(PART)

    def outage(self):
        with self.voiceover(
            "On the second of July 2019, websites all over the world stopped answering. For twenty-seven minutes, "
            "visitors saw an error page. <bookmark mark='a'/> Nobody had attacked anything. <bookmark mark='b'/> "
            "An engineer at Cloudflare, a company that stands in front of millions of websites, had added one new "
            "rule for spotting attacks. Inside the rule was a short search pattern. <bookmark mark='c'/> Checking "
            "that pattern took so many steps that processors all over the network had no time for anything else. "
            "<bookmark mark='d'/> How can a few characters of text bring down that many computers?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("outage"), r"27 minutes of error pages"),
                B.Panel(picture("!bug"), r"it was not an attack"),
                B.Panel(B.row(B.pic('shield_check', 2.6), pix.mono('.*(?:.*=.*)', HEAD, 90), buff=0.8), r"one new rule, one short pattern"),
                B.Panel(picture("chip > explosion"), r"too many steps, no time left"),
                B.Panel(picture("code_page > server_rack*4"), r"how can so little stop so much?"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def small(self):
        b = load("blowup")
        head = label(r"Six characters are enough", font_size=36).to_edge(UP, buff=0.35)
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
        with self.voiceover(
            (
            
            "Six characters are enough to see it. This pattern means one or more a's, repeated, followed by b. "
            "<bookmark mark='a'/> Give it a line of nothing but a's. There is no b, so the answer is no. "
            "<bookmark mark='b'/> But watch how long Python takes to say so. Every two letters we add make it "
            "about four times slower. <bookmark mark='c'/> Another program, grep, looks for the very same pattern "
            "in a line far longer, and hardly notices. One of them is trying every possible way to cut the line "
            "into groups. The other never tries the same thing twice."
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
