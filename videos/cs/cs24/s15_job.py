from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (COST, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class TheJob(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.engineered()
        self.breakdown()
        self.ledger()

    def way_in(self):
        with self.voiceover(
            "A racing team has a car that already runs well. <bookmark mark='a'/> The mechanics change the tyres, "
            "then the gears, then move one heavy part closer to the road. <bookmark mark='b'/> So how do they "
            "know it's faster? They take it back to the same track, and time it again. <bookmark mark='c'/> Our "
            "word counter goes into the garage now."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("race_car"), r"already a good car"),
                B.Panel(picture("wrench + gear + gear"), r"one small change at a time"),
                B.Panel(picture("race_car > clock"), r"same track, timed again"),
                B.Panel(B.row(D.bookshelf(2.6), B.arrow(), B.say_(r'the: ?', '#FFD166', 110), buff=0.7), r"now our word counter"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"The Job, \ engineered", r"How fast can the word count go on this machine?", lit=(2017,), extra=((2017, r"Swiss tables"),), part=PART, said="Chapter fourteen. The Job, engineered.")

    def engineered(self):
        self.ask(r"The engineered Job, SIMD and a Swiss table. \\ Against the textbook hash version?",
                 [r"about the same", r"several times faster"], 1,
                 say="The Job engineered with vector scanning and a Swiss table. Against the textbook hash table?",
                 reveal="Several times faster, with the same big-O.")
        d = load("job")
        tb, en = d["textbook"], d["engineered"]
        head = label(r"Part 17's hash table, \ engineered for this machine", font_size=32).to_edge(UP, buff=0.3)
        changes = VGroup(
            label(r"\textbf{1.} \ words found 32 bytes at a time \ (chapter 10's AVX2 scan)", font_size=22, color=DATA),
            flush('\\textbf{2.} \\ hash letter blocks; retain exact key equality', font_size=22, color=LAM),
            label(r"\textbf{3.} \ a Swiss-style table: \ 16 control bytes per group, \ one SSE2 compare", font_size=22,
                  color=HEAD),
            label(r"\textbf{4.} \ the first 8 letters, \ the length and the count live \textbf{in the slot}: \ a short "
                  r"word never leaves the table", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(head, DOWN, buff=0.45)
        rows = [[r"Part 17's open addressing", f"{tb['best'] * 1000:.0f} ms", f"{tb['median'] * 1000:.0f} ms",
                 f"{tb['best'] * 1e9 / d['bytes']:.1f}"],
                [r"engineered", f"{en['best'] * 1000:.0f} ms", f"{en['median'] * 1000:.0f} ms",
                 f"{d['ns_per_byte']:.1f}"]]
        tab = grid_table([r"C, \ the 30 novels", r"best of 7", r"median", r"ns per byte"], rows,
                         widths=[4.6, 2.0, 2.0, 2.2], row_h=0.48, font_size=22, mono_cols=(),
                         colors=[[GREY_A] * 4, [YES] * 4])
        tab.next_to(changes, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label(rf"{words(d['words'])} words, \ {words(d['distinct'])} distinct; \ both print the same twenty lines, "
                  r"byte for byte, \ as the Python reference", font_size=21, color=WHITE),
            label(rf"{d['speedup']:.1f}$\times$ by best time; \ the engineered runs spread widely \ (chapter 12: "
                  r"this machine is shared)", font_size=21, color=YES),
            label('fixed-capacity corpus experiment; no measured cache-miss floor', font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.2).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            
            "The Job is the same as ever: count every word in thirty novels, and print the twenty most common. "
            "<bookmark mark='a'/> First change: find the words thirty-two bytes at a time. <bookmark mark='b'/> "
            "Second, hash several letters together, and still compare the full word. <bookmark mark='c'/> Third, "
            "a Swiss table, checking sixteen slots at once. <bookmark mark='d'/> Fourth, keep the first eight "
            "letters, the length and the count right there in the slot, so a short word never sends us anywhere "
            "else. <bookmark mark='e'/> Seven runs of each program, and both print the same twenty lines. A "
            "separate count in Python agrees on every word. <bookmark mark='f'/> So the gain is real, for these "
            "two programs on this machine. We can't say it's the fastest possible."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", changes):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
            vo.wait_until("e")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.4), FadeIn(notes[0]))
            vo.wait_until("f")
            self.play(FadeIn(notes[1]), FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def breakdown(self):
        head=label('Amdahl model: assumed phase fraction, not a Job profile',font_size=30).to_edge(UP,buff=0.35)
        def bar(y,phase,caption):
            x=-3.8;g=VGroup()
            for value,color in [(70,NO),(phase,DATA)]:
                if value:
                    rect=Rectangle(width=value*0.075,height=0.6,stroke_width=0).set_fill(color,0.8)
                    rect.move_to([x+value*0.075/2,y,0]);g.add(rect);x+=value*0.075
            g.add(label(caption,font_size=19).next_to(g,LEFT,buff=0.2))
            g.add(label(rf"{70+phase:g} units",font_size=18,color=WHITE).move_to([4.7,y,0]))
            return g
        b1=bar(1.4,30,'baseline');b2=bar(0.2,3,'phase10x');b3=bar(-1.0,0,'phase infinite')
        notes=VGroup(*[label(s,font_size=21,color=c) for s,c in [('assume $f=0.30$ of 100 baseline units; phase acceleration $s=10$',DATA),('$T_{new}/T_{old}=(1-f)+f/s=0.73$; speedup $\\approx1.37$',HEAD),('isolated tokenizer times do not identify whole-program phases',YES)]]).arrange(DOWN,buff=0.22).to_edge(DOWN,buff=0.4)
        with self.voiceover(
            "How much can speeding up one part help the whole? <bookmark mark='a'/> Suppose, just as an example, "
            "that one part takes thirty minutes out of a hundred. <bookmark mark='b'/> Make it ten times faster, "
            "and the total falls from a hundred to seventy-three. Make it infinitely fast, and the other seventy "
            "are still there. That is Amdahl's law. <bookmark mark='c'/> So before you polish a part, measure how "
            "big a share of the whole it is, in the same program on the same job.") as vo:
            self.play(FadeIn(head),FadeIn(b1))
            vo.wait_until('a');self.play(FadeIn(notes[0]))
            vo.wait_until('b');self.play(FadeIn(b2),FadeIn(notes[1]))
            vo.wait_until('c');self.play(FadeIn(b3),FadeIn(notes[2]))
        self.wait(0.3);self.clear_scene()

    def ledger(self):
        d = load("job")
        led = d["ledger"]
        row = led[-1]
        head = label(r"Ledger row 10", font_size=36).to_edge(UP, buff=0.35)
        tab = ledger_table(led, shown=len(led), highlight=(len(led) - 1,), font_size=20, row_h=0.34,
                           label_width=4.8).scale(0.92).move_to(UP * 1.0)
        notes=VGroup(label('rows1--9: modeled Pebble costs; native row: measured host wall time',font_size=21,color=WHITE),label('model/native ratios are not empirical cross-processor speedups',font_size=21,color=WHITE),label('same-host native comparison: identical corpus, complete checked counts',font_size=21,color=WHITE),label('seven observations per native program; minimum and median retained',font_size=21,color=WHITE)).arrange(DOWN,buff=0.22).to_edge(DOWN,buff=0.4)
        with self.voiceover(
            
            "So the ledger gets a new row, and it's a different kind of number. <bookmark mark='a'/> The earlier "
            "rows are costs we worked out for Pebble, the computer we designed on paper. This one is real time, "
            "on a real machine. <bookmark mark='b'/> So dividing one by the other wouldn't tell you how much "
            "faster one computer is than another. <bookmark mark='c'/> The fair comparison is this: two programs, "
            "on the same machine, reading the same books and giving the same counts. <bookmark mark='d'/> One "
            "kind of number explains how the tower works, and the other tells you how long you'll wait."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.axis), FadeIn(tab.rows[:-1]))
            self.play(FadeIn(tab.rows[-1]))
            for mk, n_ in zip("abcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()
