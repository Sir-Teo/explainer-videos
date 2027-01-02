from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, big, code, grid_table, load,
                                   mono, words)


class JobSketch(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.design()
        self.program()
        self.memory()
        self.ledger()
        self.gamble()

    def way_in(self):
        with self.voiceover(
            "In 1982 you could buy a home computer with forty-eight kilobytes of memory. <bookmark mark='a'/> Our "
            "thirty novels would fill it hundreds of times over. <bookmark mark='b'/> Even a list of the "
            "different words in them wouldn't fit. <bookmark mark='c'/> So surely it could never tell you the "
            "twenty commonest. Or could it, with half its memory to spare?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(picture('tv').scale_to_fit_height(2.2), B.say_('48 KB', '#FFD166', 110), buff=0.9), r"a home computer of 1982"),
                B.Panel(picture("bookshelf > !tv"), r"the novels don't fit"),
                B.Panel(B.row(B.bars([(442,'442 KB','','#FF7A7A'),(48,'48 KB','','#FFD166')],3.0,1.3,1.0)), r"the different words don't fit either"),
                B.Panel(picture("tv > trophy"), r"and with half to spare?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"The Job in kilobytes", 'Can we find top words without retaining the whole vocabulary?', lit=(2002,), extra=((2002, r"conservative update"),), part=PART, said='Chapter ten. The Job in kilobytes.')

    def design(self):
        with self.voiceover(
            (
            
            "Now we rebuild the word counter, so that it never stores all the words. <bookmark mark='a'/> A "
            "sketch of four rows, each with 1021 counters, estimates how often each word has come. <bookmark "
            "mark='b'/> We keep the actual letters of only thirty-two words, the candidates for the top twenty. A "
            "new word replaces the weakest, if its estimate is higher. <bookmark mark='c'/> A small table of a "
            "hundred and twenty-eight slots finds a candidate quickly. When one is thrown out, its neighbours "
            "move up to close the gap. <bookmark mark='d'/> One refinement, by Estan and Varghese: raise only the "
            "counters that are already the lowest. It still never counts too few, and it disturbs other words "
            "much less. <bookmark mark='e'/> And one division per word is enough for all four rows."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.bookshelf(3.4), B.arrow(), pix.box(r"top 20 words", HEAD, 58), buff=0.8), r"the Job, without storing the vocabulary", HEAD),
                B.Panel(B.row(pix.grid([[int((3 * r + 7 * c + r * c) % 5 == 0) for c in range(16)] for r in range(4)], on=DATA, side=0.44), label(r"$4 \times 1021$", font_size=70, color=DATA), buff=0.6), r"Count-Min: every word's count, estimated", DATA),
                B.Panel(B.row(pix.tree(("61", ("74", "90", "88"), ("70", "99", "81")), dx=1.15, dy=1.15, lit=(0,), color=LAM, r=0.42, size=36), label(r"32 words", font_size=76, color=LAM), buff=0.9), r"a heap of candidates: the weakest on top", LAM),
                B.Panel(pix.cells(("the", "", "sir", "", "", "of", "king", ""), color=CTRL, side=1.3, size=44, lit=(6,), hue=HEAD), r"128 slots, to find a candidate", CTRL),
                B.Panel(B.row(pix.cells(("7", "4", "9", "4"), color=GREY_B, lit=(1, 3), hue=YES, side=1.2), B.arrow(), pix.cells(("7", "5", "9", "5"), color=GREY_B, lit=(1, 3), hue=YES, side=1.2), buff=0.5), r"raise only the smallest counters", YES),
                B.Panel(B.row(pix.math("h", HEAD, 130), B.arrow(), pix.math(r"h,\; h + g,\; h + 2g,\; h + 3g", YES, 96), buff=0.5), r"one division gives all four rows", HEAD),
            ])
        self.clear_scene()

    def program(self):
        d = load("job")
        src = d["source"]
        k = next(i for i, ln in enumerate(src) if ln.startswith("fn seen"))
        body = src[k:k + 40]

        def ln(i):
            return body[i].split("//")[0].rstrip()
        groups = [
            ([ln(0)], None),
            ([ln(1), ln(2), ln(4), ln(5), "    ...   (y and z the same way: the rows at x, y, z)"], 0),
            ([ln(14), ln(15), "    ...   (and the other two rows)"], 1),
            ([ln(19), "    ...", ln(23)], 2),
            ([ln(24), ln(25)], 3),
            ([ln(26), ln(27)], 4),
            ([ln(28), "        ...   (join the heap, sift up)", "    }", ln(35), ln(36) + " " + ln(37).strip() + " " +
              ln(38).strip()], 5),
            ([ln(39)], None),
        ]
        lines = [x for g, _ in groups for x in g]
        head = label(r"The heart of it, \ in the Pebble language", font_size=34).to_edge(UP, buff=0.3)
        snippet = code(lines, size=17, color=CODE)
        if snippet.height > 6.2:
            snippet.scale_to_fit_height(6.2)
        snippet.next_to(head, DOWN, buff=0.3).to_edge(LEFT, buff=0.5)
        texts = [r"four row indices, \ one division", r"the estimate: \ the smallest counter",
                 r"conservative update", r"most words stop here", r"already a candidate: \ sift down",
                 r"else join, \ or replace the weakest"]
        cols = [HEAD, DATA, YES, LAM, CTRL, CTRL]
        side = VGroup()
        boxes = VGroup()
        at = 0
        for g, gi in groups:
            if gi is not None:
                grp = VGroup(*snippet[at:at + len(g)])
                boxes.add(SurroundingRectangle(grp, color=cols[gi], buff=0.05, stroke_width=1.5))
                side.add(label(texts[gi], font_size=20, color=cols[gi]).set_y(grp.get_y()))
            at += len(g)
        x0 = max(b.get_right()[0] for b in boxes) + 0.4
        for t in side:
            t.align_to([x0, 0, 0], LEFT)
        with self.voiceover(
            (
            "Here is the function that runs once per word, compiled by Part 13's compiler. <bookmark mark='a'/> "
            'First the four counter positions, each the last plus the step g, wrapped by a subtraction instead of a '
            "division. <bookmark mark='b'/> The estimate is the smallest of the four counters, <bookmark mark='c'/> "
            "and only the counters equal to it are raised. <bookmark mark='d'/> Then the test that makes the program"
            " cheap: if the heap is full and this word's estimate can't beat the weakest candidate, we are done. "
            "Almost every word in English stops here. <bookmark mark='e'/> A word that is already a candidate gets "
            "its new estimate and moves down the heap. <bookmark mark='f'/> Anything else joins, or replaces the "
            'weakest candidate.'
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(snippet))
            for mk, s_, b in zip("abcdef", side, boxes):
                vo.wait_until(mk)
                self.play(FadeIn(s_, shift=LEFT * 0.1), Create(b))
        self.wait(0.3)
        self.clear_scene()

    def memory(self):
        self.ask(r"The Job with a Count-Min sketch. \\ Its memory, against Part 17's exact table?", [r"about the same",
                 r"kilobytes instead of megabytes"], 1,
                 say="The Job rebuilt around a sketch. How much memory, against the exact hash table?",
                 reveal="Kilobytes instead of megabytes, and it still found the top twenty.")
        d = load("job")
        g = d["globals"]
        head = label(r"What the program remembers", font_size=34).to_edge(UP, buff=0.35)
        items = [("cm", r"the sketch", DATA), ("cword", r"candidates' letters", LAM), ("slot", r"slots", CTRL),
                 ("chash", r"hash", LAM), ("clen", r"length", LAM), ("cest", r"estimate", LAM),
                 ("cpos", r"heap place", LAM), ("heap", r"heap", LAM), ("word", r"current word", GREY_B)]
        total = d["footprint"]
        W = 12.0
        x = -W / 2
        strip = VGroup()
        labels_ = VGroup()
        for key, name, col in items:
            w = W * g[key] / total
            r = Rectangle(width=max(w, 0.02), height=0.7, stroke_width=0.5, stroke_color=BLACK, fill_color=col,
                          fill_opacity=0.8).move_to([x + w / 2, 1.2, 0])
            strip.add(r)
            x += w
        labels_.add(label(rf"the sketch: \ {words(g['cm'])} bytes", font_size=20, color=DATA).next_to(strip[0], DOWN,
                                                                                                   buff=0.2))
        labels_.add(label(rf"everything else: \ {words(total - g['cm'])} bytes", font_size=20, color=LAM
                          ).next_to(VGroup(*strip[1:]), DOWN, buff=0.2).shift(LEFT * 0.4))
        tot = label(rf"{words(total)} bytes, \ about {total / 1000:.1f} KB, \ in one contiguous block", font_size=24,
                    color=YES).next_to(strip, UP, buff=0.3)
        v2 = VGroup(
            label(rf"the Job v2, \ Part 17: \ every distinct word \ ({words(d['vocab'])}), \ its entry and "
                  r"its slot", font_size=22, color=WHITE),
            label(rf"{d['v2_bytes'] / 1e6:.1f} MB", font_size=30, color=NO),
            label(rf"the v3 needs {d['memory_ratio']:.0f}$\times$ less", font_size=28, color=YES),
            label(r"sampled data working set fits the modeled L1; \ full-corpus stall count is extrapolated",
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            (
            f"What does the program remember? <bookmark mark='a'/> The sketch contains four-byte counters; the "
            f"retained candidates, letters, heap and index slots add storage. <bookmark mark='b'/> The complete "
            f'global-data block contains '
            f'{words(total)}'
            f' bytes, about eighteen and a half decimal kilobytes. This excludes the host interpreter, input corpus, '
            f"code and stack. <bookmark mark='c'/> Part 17's modeled exact table stores every distinct word and uses "
            f"{d['v2_bytes'] / 1000000.0:.1f}"
            f" decimal megabytes. <bookmark mark='d'/> This comparison is about a hundredfold data-storage reduction."
            f" <bookmark mark='e'/> A "
            f"{d['passage_bytes'] // 1000}"
            f"-kilobyte passage was traced through Part 9's cache model: "
            f"{d['traced_lines']}"
            f' distinct data lines, at most '
            f"{d['max_lines_per_set']}"
            f' in one eight-way set. We extrapolate its stalls under the fixed-working-set model; we did not trace '
            f'every full-corpus cache access.'
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowFromEdge(r, LEFT) for r in strip], lag_ratio=0.15), FadeIn(labels_))
            vo.wait_until("b")
            self.play(FadeIn(tot))
            vo.wait_until("c")
            self.play(FadeIn(v2[0]), FadeIn(v2[1]))
            vo.wait_until("d")
            self.play(FadeIn(v2[2]))
            vo.wait_until("e")
            self.play(FadeIn(v2[3]))
        self.wait(0.3)
        self.clear_scene()

    def ledger(self):
        d = load("job")
        led = d["ledger"]
        r8, r9 = led[-2], led[-1]
        head = label(r"Ledger row 9", font_size=36).to_edge(UP, buff=0.35)
        tab = ledger_table(led, shown=len(led), highlight=(len(led) - 1,), font_size=20, row_h=0.34,
                           label_width=4.8).scale(0.92).move_to(UP * 1.25)
        rows = [
            [r"instructions", big(r8["instructions"]), big(r9["instructions"])],
            [r"instructions per cycle", f"{r8['ipc']:.2f}", f"{r9['ipc']:.2f}"],
            [r"cycles waiting for memory", big(r8["stall_cycles"]), words(r9["stall_cycles"])],
            [r"memory", f"{r8['memory_bytes'] / 1e6:.1f} MB", f"{r9['memory_bytes'] / 1000:.1f} KB"],
            [r"projected seconds", f"{r8['seconds']:.2f}", f"{r9['seconds']:.2f}"],
        ]
        cmp_ = grid_table([r"", r"row 8: \ a hash table", r"row 9: \ Count-Min"], rows, widths=[4.0, 3.0, 3.0],
                          row_h=0.34, font_size=18, mono_cols=(),
                          colors=[[GREY_A, GREY_A, COST]] * 4 + [[WHITE, GREY_A, COST]]).to_edge(DOWN, buff=0.3)
        cmp_.set_x(0)
        with self.voiceover(
            (
            (
            f'The ledger gets its ninth row. The emulator executed all '
            f"{d['instructions']:,}"
            f' instructions on the complete corpus, about '
            f"{d['per_byte']:.0f}"
            f' per byte. The full output matched both the sketch reference and the exact top-word counts for this '
            f"fixed seed. <bookmark mark='a'/> The displayed processor time is a projection: full instruction count "
            f"divided by IPC from three short passages, plus sampled cache stalls, at the ledger's clock frequency. "
            f"<bookmark mark='b'/> The sampled core includes the sketch's comparison dependencies. It is not a whole-"
            f"corpus core simulation. <bookmark mark='c'/> Cache costs for both versions also belong to their stated "
            f"trace and projection models. <bookmark mark='d'/> Read row nine as a modeled time-storage tradeoff, "
            f"alongside the independently measured complete emulator runtime. The emulator's wall time and the "
            f'projected processor time are different quantities.'
        )
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.axis), FadeIn(tab.rows[:-1]))
            self.play(FadeIn(tab.rows[-1]))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*cmp_.cells[0])), FadeIn(cmp_.rule), FadeIn(VGroup(*cmp_.cells[5])))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*cmp_.cells[1])), FadeIn(VGroup(*cmp_.cells[2])))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*cmp_.cells[3])))
            vo.wait_until("d")
            self.play(FadeIn(VGroup(*cmp_.cells[4])), Indicate(cmp_.cells[4][2], color=YES))
        self.wait(0.3)
        self.clear_scene()

    def gamble(self):
        sw = {(r["d"], r["w"], r["conservative"]): r for r in load("sweep")["rows"]}
        head = label(r"How lucky was that?", font_size=36).to_edge(UP, buff=0.35)
        order = [((2, 1021, True), r"2 rows $\times$ 1021"), ((4, 509, True), r"4 $\times$ 509"),
                 ((4, 1021, False), r"4 $\times$ 1021, \ plain update"), ((4, 1021, True), r"4 $\times$ 1021 \ "
                                                                                           r"(the program)"),
                 ((4, 2039, True), r"4 $\times$ 2039"), ((4, 4093, True), r"4 $\times$ 4093")]
        rows = [[name, f"{sw[k]['kb']:.0f} KiB", f"{sw[k]['mean_overlap']:.1f}", f"{sw[k]['worst_overlap']}",
                 f"{sw[k]['exact_share'] * 100:.0f}\\%"] for k, name in order]
        tab = grid_table([r"sketch", r"size", r"top 20 right \ (mean)", r"worst", r"all exact"], rows,
                         widths=[4.6, 1.4, 3.0, 1.3, 1.8], row_h=0.44, font_size=19, mono_cols=(),
                         colors=[[GREY_A, GREY_A, LAM, NO, YES]] * len(rows)).next_to(head, DOWN, buff=0.4)
        hl = SurroundingRectangle(VGroup(*tab.cells[4]), color=HEAD, buff=0.06, stroke_width=1.5)
        ex = sw[(4, 1021, True)]["example_intruder"]
        occ = "once" if ex[2] == 1 else f"{ex[2]} times"
        notes = VGroup(
            label(r"twenty different hash functions per row, \ the same text", font_size=20, color=GREY_A),
            label(rf"an intruder: \ \textit{{{ex[0]}}}, \ which occurs {ex[2]} time, \ estimated at "
                  rf"{words(ex[1])}", font_size=20, color=NO),
            label(r"bounded storage; \ top-20 exactness observed for 5/20 seeds; \ no universal guarantee here", font_size=22,
                  color=HEAD),
            label(r"the true top 20 were always among the 32 candidates: \ a second pass, \ counting only them, "
                  r"\ is exact every time", font_size=20, color=WHITE),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            f'Was the exact answer luck? We reran the algorithm in C with twenty fixed polynomial-hash multipliers '
            f'and several sketch sizes. This is an empirical seed sweep, not a universal-hash proof. <bookmark '
            f"mark='a'/> At four rows of 1021 counters, five of twenty seeds gave exactly the correct top twenty and "
            f"counts. The program's seed was one. Average word overlap was 19.1, with eighteen the minimum. <bookmark"
            f" mark='b'/> One rare intruder was "
            f'{ex[0]}'
            f', occurring '
            f'{occ}'
            f", but estimated near fifty-nine thousand. Collisions need not respect a word's real frequency. "
            f"<bookmark mark='c'/> The observed exact shares increased at the wider configurations shown. <bookmark mark='d'/> Storage and per-update work"
            f" are bounded by the design, while complete top-twenty correctness has no theorem here. A single item's "
            f"Count-Min bound does not certify the retained candidate set. <bookmark mark='e'/> All true top words "
            f'survived among the thirty-two candidates in these twenty runs. A second pass counting those candidates '
            f'would repair these runs. For a new stream, missing a true top word would still defeat that repair.'
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(notes[0]))
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.25))
            vo.wait_until("a")
            self.play(Create(hl))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(Indicate(VGroup(*tab.cells[3]), color=NO), Indicate(VGroup(*tab.cells[6]), color=YES))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]))
            vo.wait_until("e")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does a Bloom filter never do?", r"Give a false negative"),
             (r"What does two-choice hashing buy?", r"Max load $\log\log n$ instead of $\log n / \log\log n$")],
            narration="Checkpoint. What mistake does a Bloom filter never make? And what do two choices buy?",
            answers_narration="A false negative. And a fullest bin of log log n, instead of log n over log log n.")
