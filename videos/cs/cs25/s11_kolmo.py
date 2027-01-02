from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (fit_right, CTRL, DATA, HEAD, LAM, NO, PART, YES, bar_chart, grid_table, load, mono, words)


class Kolmogorov(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.compress()
        self.invariance()
        self.counting()
        self.berry()

    def way_in(self):
        with self.voiceover(
            "You're on the phone, reading out a long code to a friend. If it goes one zero one zero one zero, you "
            "say: one zero, fifty times. <bookmark mark='a'/> If it came from tossing a coin, there's no such "
            "shortcut. You have to read every digit. <bookmark mark='b'/> Both codes are a hundred digits long, "
            "and one of them is hardly anything at all. <bookmark mark='c'/> How much is really in a message, "
            "once you've squeezed out everything you can?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.phone(2.4), B.say_(r'10 10 10 ...', '#4CD98A', 110), buff=0.9), r"ten, fifty times"),
                B.Panel(B.row(D.coin(0.9), B.say_(r'1001110100...', '#FF7A7A', 110), buff=0.9), r"no shortcut here"),
                B.Panel(picture("scales"), r"same length, not the same amount"),
                B.Panel(B.row(D.carton(2.6), B.arrow(), D.carton(0.9), B.say_('?', '#FFD166', 150), buff=0.6), r"how small can it get?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Kolmogorov complexity", r"How much information is in a string?", lit=(1960, 1975), extra=((1965, r"Kolmogorov"), (1975, r"Chaitin's incompleteness")), part=PART, said="Chapter ten. Kolmogorov complexity.")

    def compress(self):
        k = load("kolmo")
        head = label(r"The shortest description", font_size=34).to_edge(UP, buff=0.3)
        defn = MathTex(r"C(x) = \min\{\, |p| \;:\; U(p) = x \,\}", font_size=38, color=HEAD).next_to(head, DOWN,
                                                                                                    buff=0.3)
        rows = k["rows"]
        names = [r["name"].replace("...", r"\ldots") for r in rows]
        vals = [r["best"] for r in rows]
        ch = bar_chart(vals, names, [NO, DATA, DATA, YES, YES, YES], height=2.6, bar_w=0.62, gap=0.5, log=True,
                       vmax=1.2e5, fmt_=lambda v: words(v), font_size=18)
        ch.next_to(defn, DOWN, buff=0.6).to_edge(LEFT, buff=0.7)
        cl = label(rf"best of zlib, bz2, xz \ (bytes, log scale), \ each input {words(k['n'])} bytes", font_size=18,
                   color=GREY_A).next_to(ch, DOWN, buff=0.15)
        notes = VGroup(
            label('this random-byte sample: all three retained compressed outputs are larger', font_size=20, color=NO),
            label('container bytes shown; every output is decompressed and compared in full', font_size=20,
                  color=DATA),
            flush('finite pi printer: length input, caller and interpreter also required; \\\\ all 100,000 digits independently certified', font_size=20, color=HEAD),
            label('plain $C$: compressed bytes $\\times8$ PLUS fixed decoder, interpreter and framing costs', font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(ch, RIGHT, buff=0.6).align_to(ch, UP)
        fit_right(notes)
        with self.voiceover(
            
            
            "So measure a message by the shortest program that prints it. <bookmark mark='a'/> That length, in "
            "bits, is called its Kolmogorov complexity. <bookmark mark='b'/> Here are six files of a hundred "
            "thousand bytes, squeezed by ordinary zip programs. Random bytes don't shrink. They even grow a "
            "little. <bookmark mark='c'/> English shrinks a lot. <bookmark mark='d'/> And the digits of pi? A zip "
            "program sees almost nothing in them. But a short program can print them all, as long as you also "
            "count the language it needs to run. <bookmark mark='e'/> So a zip file says: at most this big. It "
            "never says: nothing smaller."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(defn))
            vo.wait_until("b")
            self.play(FadeIn(ch), FadeIn(cl), FadeIn(notes[0]))
            for mk, n_ in zip("cde", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def invariance(self):
        with self.voiceover(
            
            
            "But which language is the program written in? Wouldn't another one give another number? <bookmark "
            "mark='a'/> Hardly. There's a best kind of language, one that can imitate any other at a fixed extra "
            "cost. <bookmark mark='b'/> The cost is one interpreter, a program that runs the other language. "
            "<bookmark mark='c'/> Put it in front of any program written there, and out comes the same message. "
            "<bookmark mark='d'/> So two best languages never differ by more than a constant. <bookmark "
            "mark='e'/> For a short message, that constant can still be bigger than everything else. <bookmark "
            "mark='f'/> And being able to run any program isn't enough to be best."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(*[B.named(B.pic("code_page", 2.0), t, c, 52) for t, c in ((r"in one language", DATA), (r"in another", LAM))], pix.math("?", HEAD, 160), buff=1.1), r"does the language change the length?", HEAD),
                B.Panel(pix.math(r"C_U(x) \le C_V(x) + c_V", HEAD, 160), r"an optimal machine loses at most a constant", HEAD),
                B.Panel(B.row(pix.box(r"interpreter for $V$", LAM, 56, h=1.4), pix.math(r"= c_V", LAM, 110), buff=0.6), r"that constant is one fixed program", WHITE),
                B.Panel(B.row(pix.box(r"interpreter for $V$", LAM, 48, h=1.3), pix.box(r"$V$'s program", DATA, 48, h=1.3), B.arrow(), pix.math("x", YES, 150), buff=0.2), r"put it in front of any $V$ program", WHITE),
                B.Panel(pix.math(r"|\,C_U(x) - C_V(x)\,| \le c", YES, 160), r"two optimal machines agree, within a constant", YES),
                B.Panel(B.row(pix.box("$x$", DATA, 60, w=1.2, h=1.4), pix.box(r"the constant", LAM, 64, w=6.0, h=1.4), buff=0.1), r"which can still swamp a short string", DATA),
                B.Panel(B.row(pix.box(r"universal", GREY_B, 60), pix.math(r"\neq", NO, 140), pix.box(r"optimal", YES, 60), buff=0.7), r"not every universal machine will do", GREY_A),
            ])
        self.clear_scene()

    def counting(self):
        self.ask(r"Can most 1000-bit strings \\ be compressed by even 10 bits?", [r"yes",
                 r"no: fewer than 1 in 1000 can"], 1,
                 say="Take all thousand-bit strings. Can most of them be compressed by even ten bits?",
                 reveal="No: fewer than one in a thousand can. There aren't enough short programs.")
        head = label(r"Most strings cannot be compressed", font_size=34).to_edge(UP, buff=0.35)
        n = 8
        cols = []
        for L in range(n + 1):
            cnt = 2 ** L
            col = VGroup(*[Square(side_length=0.09, stroke_width=0, fill_color=DATA if L < n else HEAD,
                                  fill_opacity=0.9) for _ in range(min(cnt, 256))])
            col.arrange_in_grid(cols=max(1, min(16, cnt // 16 or 1)), buff=0.02)
            lab = label(rf"{cnt}", font_size=16, color=GREY_A).next_to(col, DOWN, buff=0.08)
            ll = label(rf"$|p| = {L}$", font_size=15, color=GREY_B).next_to(lab, DOWN, buff=0.04)
            cols.append(VGroup(col, lab, ll))
        row = VGroup(*cols).arrange(RIGHT, buff=0.18, aligned_edge=DOWN).next_to(head, DOWN, buff=0.4)
        if row.width > 12.5:
            row.width = 12.5
        row.set_x(0)
        lines = VGroup(
            MathTex(r"1 + 2 + 4 + \cdots + 2^{n-k-1} \;=\; 2^{n-k} - 1 \;<\; 2^{n-k}", font_size=34, color=WHITE),
            label(r"programs shorter than $n - k$ bits: \ too few to print more than a $2^{-k}$ fraction of the "
                  r"$2^n$ strings", font_size=22, color=DATA),
            label('fewer than $2^{-10}$ have $C(x)<n-10$; some length-$n$ string has $C(x)\\ge n$', font_size=22, color=YES),
            label('fixed deficit $c$: at least $1-2^{-c}$ have $C(x)\\ge n-c$; chosen-machine incompressibility', font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.28).next_to(row, DOWN, buff=0.45)
        with self.voiceover(
            
            
            "How many messages can be squeezed? <bookmark mark='a'/> There are fewer than two to the n programs "
            "shorter than n bits, and there are two to the n messages of n bits. So at least one message can't be "
            "made any shorter. <bookmark mark='b'/> And for every bit you hope to save, the number of short "
            "enough programs halves. <bookmark mark='c'/> So fewer than one message in a thousand and twenty-four "
            "can be squeezed by more than ten bits. <bookmark mark='d'/> Almost every message is as good as "
            "random, give or take a few bits. So no zip program can shrink everything."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(c) for c in cols], lag_ratio=0.15), run_time=1.2)
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def berry(self):
        head = label(r"$C$ is uncomputable, \ and randomness unprovable", font_size=32).to_edge(UP, buff=0.35)
        code_lines = [
            "def berry(L):",
            "    for x in all_strings():   # shortest first",
            "        if C(x) > L:",
            "            return x",
        ]
        prog = VGroup(*[mono(ln, 21, LAM) for ln in code_lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        prog.next_to(head, DOWN, buff=0.45).to_edge(LEFT, buff=0.9)
        frame = SurroundingRectangle(prog, color=LAM, buff=0.2, corner_radius=0.08)
        side = VGroup(
            label(r"Berry's paradox \ (1906): \ ``the smallest number \\ not nameable in under sixty letters''",
                  font_size=19, color=GREY_A),
        ).next_to(frame, RIGHT, buff=0.5)
        lines = VGroup(
            label(r"if $C$ were computable, \ \texttt{berry(L)} would print a string of complexity $> L$", font_size=22,
                  color=WHITE),
            label(r"but \texttt{berry} with $L$ written in is only $\log_2 L + c$ bits long: \ for large $L$, \ "
                  r"$\log_2 L + c < L$", font_size=22, color=DATA),
            label(r"a short program printed a string that needs a long one: \ so $C$ is \textbf{not computable}",
                  font_size=22, color=NO),
            label('Chaitin: enumerate proofs in an EFFECTIVELY AXIOMATIZED SOUND arithmetic theory $T$', font_size=22, color=HEAD),
            label('for $L>c_T$, $T$ proves $C(x)>L$ for no $x$; effectiveness and soundness are essential', font_size=22, color=YES),
        ).arrange(DOWN, buff=0.27).next_to(frame, DOWN, buff=0.45).set_x(0)
        with self.voiceover(
            
            "Think of the smallest number that can't be named in under sixty letters. <bookmark mark='a'/> I've "
            "just named it, in under sixty letters. That's Berry's paradox. <bookmark mark='b'/> Now turn it into "
            "a program. Go through all strings, the shortest first, and print the first one whose complexity is "
            "more than L. <bookmark mark='c'/> The program itself is tiny. It needs only the number L, and a "
            "fixed bit more. <bookmark mark='d'/> So a short program has printed what no short program can. So "
            "nobody can compute complexity. <bookmark mark='e'/> Gregory Chaitin went further. Instead of "
            "computing it, search for a proof that some string is complex. <bookmark mark='f'/> The same thing "
            "happens. So beyond a certain limit, a sound system can't prove of any string that it's that complex, "
            "though most of them are."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(side))
            vo.wait_until("b")
            self.play(Create(frame), FadeIn(prog), FadeIn(lines[0]))
            for mk, ln in zip("cdef", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why are most strings incompressible?", r"Fewer than $2^n$ programs are shorter than $n$ bits"),
             (r"How does halting give G\"odel's theorem?", r"A complete theory would decide halting")],
            narration="Checkpoint. Why are most strings incompressible? And how does halting give Gödel's theorem?",
            answers_narration="There are fewer short programs than strings. And a complete, consistent theory could decide "
                              "halting, which is impossible.")
