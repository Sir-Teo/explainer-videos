from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class FmIndex(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.backward()
        self.query_work()
        self.wavelet()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "A suitcase is packed so tightly that you had to sit on it. And now you need to know how many socks "
            "are inside. <bookmark mark='a'/> You'd have to open it, and then pack it all over again. <bookmark "
            "mark='b'/> Files are like that too. To search one that's squeezed, you first have to unsqueeze it. "
            "<bookmark mark='c'/> Or could you just ask the closed suitcase?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("briefcase + ?"), r"how many socks are in there?"),
                B.Panel(picture("briefcase > tshirt*6"), r"open it, and it all comes out"),
                B.Panel(picture("folder > parcel > folder"), r"squeezed files are the same"),
                B.Panel(picture("speech > briefcase"), r"could you ask it while it's closed?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Searching compressed text: \ the FM-index", r"Can we search a text we never "
                            r"decompress?", lit=(2000,), extra=((2000, r"Ferragina--Manzini"),), part=PART, said="Chapter nine. Searching compressed text: the FM-index.")

    def backward(self):
        self.ask(r"Count a pattern's occurrences with an FM-index. \\ The time depends on...",
                 [r"the length of the text", r"the length of the pattern"], 1,
                 say="Count how often a pattern occurs, using an FM-index. What does the time depend on?",
                 reveal="Only the pattern's length: one rank step per character, however big the text.")
        d = load("fm")
        b = load("bwt")
        head = label(r"Backward search for \texttt{ana}", font_size=34).to_edge(UP, buff=0.3)
        rots = b["rotations"]
        rows = VGroup()
        for k, r in enumerate(rots):
            rows.add(VGroup(mono(str(k), 18, GREY_B), mono(r[0], 24, DATA), mono(r[1:-1], 24, GREY_D),
                            mono(r[-1], 24, YES)).arrange(RIGHT, buff=0.25))
        rows.arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to(LEFT * 3.8 + DOWN * 0.3)
        formula = MathTex(r"[lo, hi) \;\to\; [\,C[c] + \mathrm{rank}_c(L, lo),\ \ C[c] + \mathrm{rank}_c(L, hi)\,)",
                          font_size=30, color=LAM).next_to(head, DOWN, buff=0.35).shift(RIGHT * 1.6)
        notes = VGroup(
            label(r"$C[c]$: \ how many characters of the text are smaller than $c$", font_size=20, color=GREY_A),
            label(r"$\mathrm{rank}_c(L, i)$: \ how many $c$'s are in $L$ before row $i$", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(formula, DOWN, buff=0.3)
        trace = d["banana_trace"]
        steps = VGroup()
        for k, (c, lo, hi) in enumerate(trace):
            steps.add(label(rf"read \texttt{{{c}}} \ (pattern {'a' if k == 0 else 'na' if k == 1 else 'ana'}): \ rows "
                            rf"$[{lo}, {hi})$", font_size=21, color=HEAD))
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(notes, DOWN, buff=0.4).align_to(notes, LEFT)
        res = label(r"two rows: \ \texttt{ana} occurs twice; \ two rank queries per character", font_size=22,
                    color=YES).next_to(steps, DOWN, buff=0.35).align_to(steps, LEFT)
        box = None
        with self.voiceover(
            
            "In 2000 Paolo Ferragina and Giovanni Manzini saw that the transform is an index too. <bookmark "
            "mark='a'/> All the places where a word occurs are rows next to each other. You find them by reading "
            "the word backwards. <bookmark mark='b'/> Start with its last letter, a. Rows one to three begin with "
            "a. <bookmark mark='c'/> Which rows begin with n a? Count the n's in the last column above row one, "
            "and above row four. That tells you: rows five and six. <bookmark mark='d'/> Once more, for a n a: "
            "rows two and three. <bookmark mark='e'/> Two rows, so it occurs twice. Each letter takes two counts, "
            "however long the text is."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rows))
            vo.wait_until("a")
            self.play(FadeIn(formula), FadeIn(notes))
            for mk, (st, (c, lo, hi)) in zip("bcd", zip(steps, trace)):
                vo.wait_until(mk)
                nb = SurroundingRectangle(VGroup(*rows[lo:hi]), color=HEAD, buff=0.06)
                if box is None:
                    self.play(Create(nb), FadeIn(st))
                else:
                    self.play(Transform(box, nb), FadeIn(st))
                box = box or nb
            vo.wait_until("e")
            self.play(FadeIn(res))
        self.wait(0.3)
        self.clear_scene()

    def query_work(self):
        row = load("fm")["rows"][0]
        head = label(r"Count and locate answer different questions",font_size=34).to_edge(UP,buff=0.4)
        count = VGroup(
            label(r"count \texttt{Queequeg}",font_size=23,color=DATA),
            label(rf"{row['ranks']} rank requests",font_size=23,color=LAM),
            label(rf"interval: {row['count']} matching rows",font_size=23,color=YES),
        ).arrange(RIGHT,buff=1.0).move_to(UP*1.3)
        locate = VGroup(
            label(r"choose first 5 rows",font_size=23,color=DATA),
            label(rf"LF walks: {row['locate_ranks']} rank requests",font_size=23,color=LAM),
            label(r"5 checked text positions",font_size=23,color=YES),
        ).arrange(RIGHT,buff=0.9).move_to(DOWN*0.5)
        arrows = VGroup(*[Arrow(lane[i].get_right(),lane[i+1].get_left(),buff=0.1,color=GREY_B) for lane in (count,locate) for i in (0,1)])
        notes = VGroup(
            label(r"pattern search gives an interval; \ locating its rows adds output-dependent work",font_size=22,color=WHITE),
            label(r"index build and input storage are separate costs; \ rank requests are not character comparisons",font_size=21,color=GREY_A),
        ).arrange(DOWN,buff=0.25).to_edge(DOWN,buff=0.6)
        with self.voiceover(
            "Counting and finding are two different jobs. <bookmark mark='a'/> Ask how often Queequeg occurs, and "
            "you get a block of two hundred and fifty-three rows. That's quick. <bookmark mark='b'/> Ask where, "
            "and you have to trace each row back to its place in the text, one step at a time. Here we do that "
            "for the first five rows only. <bookmark mark='c'/> The picture counts the work for both. <bookmark "
            "mark='d'/> Building the index costs extra, and one step here does more than comparing one letter.") as vo:
            self.play(FadeIn(head),FadeIn(count[0]))
            vo.wait_until("a")
            self.play(FadeIn(count[1:]),Create(arrows[:2]))
            vo.wait_until("b")
            self.play(FadeIn(locate),Create(arrows[2:]))
            vo.wait_until("c")
            self.play(FadeIn(notes[0]),Indicate(count[1]),Indicate(locate[1]))
            vo.wait_until("d")
            self.play(FadeIn(notes[1]))
        self.clear_scene()

    def wavelet(self):
        head = label(r"Rank queries in compressed space: \ the wavelet tree", font_size=32).to_edge(UP, buff=0.3)
        L = "annb$aa"

        def bits(s, left):
            return "".join("0" if c in left else "1" for c in s)
        root_bits = bits(L, "$a")
        lsub = "".join(c for c in L if c in "$a")
        rsub = "".join(c for c in L if c in "bn")
        nodes = VGroup(
            VGroup(mono(L, 26, YES), mono(root_bits, 26, DATA), label(r"$\{\$, a\}$ \ vs \ $\{b, n\}$", font_size=18,
                                                                     color=GREY_A)).arrange(DOWN, buff=0.1),
            VGroup(mono(lsub, 24, WHITE), mono(bits(lsub, "$"), 24, DATA), label(r"$\$$ \ vs \ $a$", font_size=18,
                                                                               color=GREY_A)).arrange(DOWN, buff=0.1),
            VGroup(mono(rsub, 24, WHITE), mono(bits(rsub, "b"), 24, DATA), label(r"$b$ \ vs \ $n$", font_size=18,
                                                                               color=GREY_A)).arrange(DOWN, buff=0.1),
        )
        nodes[0].move_to(UP * 1.4 + LEFT * 2.6)
        nodes[1].move_to(DOWN * 0.6 + LEFT * 4.4)
        nodes[2].move_to(DOWN * 0.6 + LEFT * 0.8)
        edges = VGroup(Line(nodes[0].get_bottom(), nodes[1].get_top(), color=GREY_B),
                       Line(nodes[0].get_bottom(), nodes[2].get_top(), color=GREY_B))
        side = VGroup(
            flush(r"split the alphabet in half; \\ one bit per character says which half", font_size=22, color=WHITE),
            flush(r"recurse on each half: \\ $\log_2 \sigma$ levels of bit vectors", font_size=22, color=WHITE),
            flush(r"$\mathrm{rank}_n(L, i)$: \ a binary rank at each level, \\ following $n$ down", font_size=22,
                  color=LAM),
            flush(r"binary rank in $O(1)$ with $o(n)$ extra bits \\ (Jacobson, \ 1989)", font_size=22, color=HEAD),
            flush('compressed wavelet vectors: \\ zero-order entropy plus redundancy; \\\\ higher-order bounds need more machinery',
                  font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.4)
        if side.width > 6.2:
            side.width = 6.2
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "That needs fast counting, in a text that's squeezed. Here's how. <bookmark mark='a'/> Split the "
            "alphabet in two. For each letter, write a zero if it's in the first half, and a one if it's in the "
            "second. <bookmark mark='b'/> Then do the same inside each half, and again, until every letter stands "
            "alone. <bookmark mark='c'/> To count the n's above a row, count the ones at the top, follow that "
            "number down to the right, and count again. <bookmark mark='d'/> Counting ones can be instant. In "
            "1989 Guy Jacobson showed how, with only a few extra bits. <bookmark mark='e'/> Squeeze those rows of "
            "bits as well, and the whole index takes about as much room as the packed text."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(nodes[0]), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(edges), FadeIn(nodes[1]), FadeIn(nodes[2]), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), Indicate(nodes[0][1], color=LAM), Indicate(nodes[2][1], color=LAM))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("fm")
        head = label(r"The FM-index of the novels", font_size=34).to_edge(UP, buff=0.35)
        rows = [[r["pattern"], words(r["count"]), f"{r['t_count'] * 1000:.2f} ms", f"{r['t_locate'] * 1000:.2f} ms" if r['count'] else r"---"]
                for r in d["rows"]]
        tab = grid_table([r"pattern", r"count", r"counting", 'locate mean (first 5)'], rows, widths=[5.0, 1.8, 2.2, 2.4],
                         row_h=0.4, font_size=20, mono_cols=(0,), colors=[[DATA, YES, HEAD, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        notes = VGroup(
            label('locate: \\ LF to a sample with text offset divisible by 32; \\ at most 31 LF steps', font_size=20,
                  color=WHITE),
            label(rf"teaching buffers + modeled samples: \ {sum(d['sizes'].values()) / 1e6:.1f} MB; \ Python overhead excluded", font_size=20, color=NO),
            label(rf"BWT file reference: \ bzip2 {d['bz2_bwt'] / 1e6:.1f} MB; \ rank structures and locate samples cost extra", font_size=20,
                  color=YES),
            label(r"in practice: \ BWA and Bowtie align billions of DNA reads to the 3-gigabase human genome",
                  font_size=20, color=LAM),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Here's our own index, on all thirty novels. <bookmark mark='a'/> These are the times for one count, "
            "and for finding each of the first five places. A dash means that there was nothing to find. We noted "
            "every thirty-second place in the text, so the trace is never longer than thirty-one steps. <bookmark "
            "mark='b'/> Ours is built to be read, and it isn't small. It takes more room than the text does. "
            "<bookmark mark='c'/> The bzip2 size is there to compare. A real index needs a bit more than that, "
            "for the counting and the noted places. <bookmark mark='d'/> And real ones are at work every day. BWA "
            "and Bowtie use them to find pieces of DNA in the human genome."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
