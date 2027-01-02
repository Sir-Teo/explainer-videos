from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs40.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, code_block, grid_table, load, module_box)


class Parnas(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.complexity()
        self.two_ways()
        self.changes()
        self.rule()

    def way_in(self):
        with self.voiceover(
            "In one busy kitchen, every cook fetches their own ingredients. One night the store room is "
            "rearranged, and the next day nobody can find the salt. <bookmark mark='a'/> Next door, one person "
            "runs the store room, and the cooks just ask. <bookmark mark='b'/> Their shelves are rearranged too, "
            "and the cooks never notice. <bookmark mark='c'/> The difference is how many people knew where the "
            "salt was."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.people(4, '#FF7A7A', 1.8, 4, None), B.arrow(), B.pic('salt', 2.0), B.say_(r'?', '#FFD166', 150), buff=0.7), r"everybody fetches the salt"),
                B.Panel(picture("p1 > door > salt"), r"one person runs the store"),
                B.Panel(picture("shuffle"), r"the shelves are rearranged"),
                B.Panel(picture("p1 vs p4"), r"how many had to know?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Complexity, \ and Parnas' rule", r"How should a program be divided into modules?", lit=(1972, 1986), extra=((1972, r"Parnas: \ On the Criteria"),
                                                     (1986, r"Brooks: \ No Silver Bullet")), part=PART, said="Chapter one. Complexity, and Parnas' rule.")

    def complexity(self):
        with self.voiceover(
            
            "Eighteen years after Garmisch, Brooks wrote an essay called No Silver Bullet. He split the "
            "difficulty of software in two. <bookmark mark='a'/> Some of it is in the problem itself: the tax "
            "law, the network protocol, the physics you're simulating. No tool can take that away. He called it "
            "essential. <bookmark mark='b'/> The rest comes from how we build: managing memory by hand, waiting "
            "for slow builds, untangling code. He called that accidental, and better languages have removed a lot "
            "of it. <bookmark mark='c'/> Once the accidental part is small, Brooks argued, no single technique "
            "can make you ten times faster within a decade. <bookmark mark='d'/> What's left is the hard problem, "
            "and the main tool for that is to divide it, into parts that can each be understood, built and "
            "changed alone. But divide it along which lines?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.box(r"software is hard", NO, 60), B.arrow(), pix.box(r"why?", HEAD, 76), buff=0.7), r"Brooks, 1986: No Silver Bullet", HEAD),
                B.Panel(B.row(*[B.named(m, t, HEAD, 48) for m, t in ((D.folder(2.0), r"tax law"), (B.pic("hubs", 1.9), r"a protocol"), (pix.orbit(1.9), r"physics"))], buff=1.3), r"essential: hard because the problem is", HEAD),
                B.Panel(B.row(*[B.named(m, t, DATA, 48) for m, t in ((pix.code("malloc", "free", size=40), r"memory by hand"), (B.pic("hourglass", 1.8), r"slow builds"), (pix.ring(8, 0.9, chords=[(0, 3), (0, 5), (1, 4), (1, 6), (2, 5), (2, 7), (3, 6), (4, 7)], color=GREY_B), r"tangled code"))], buff=1.0), r"accidental: hard because of how we build", DATA),
                B.Panel(B.row(pix.math(r"\times 10", NO, 200), pix.cross(1.4), buff=0.8), r"so no single trick is a tenfold gain", NO),
                B.Panel(B.row(pix.box(r"", GREY_B, 40, w=3.2, h=3.2), B.arrow(), pix.grid([[1, 1], [1, 1]], on=YES, side=1.5), buff=0.8), r"what is left: divide it. But along which lines?", YES),
            ])
        self.clear_scene()

    def _d1(self):
        names = ["Input", "Circular Shift", "Alphabetizer", "Output"]
        mods = VGroup(*[module_box(n, DATA, w=1.85, font=17) for n in names]).arrange(RIGHT, buff=0.22)
        master = module_box("Master", GREY_B, w=1.6, font=17)
        data = module_box(r"shared data: \ words, \ line starts, \ shifts", NO, w=7.6, h=0.6, font=16)
        master.next_to(mods, UP, buff=0.55)
        data.next_to(mods, DOWN, buff=0.7)
        arrows = VGroup(*[Line(m.get_bottom(), [m.get_x(), data.get_top()[1], 0], color=NO, stroke_width=2.5)
                          for m in mods])
        calls = VGroup(*[Line(master.get_bottom(), m.get_top(), color=GREY_C, stroke_width=1.5) for m in mods])
        g = VGroup(calls, arrows, master, mods, data)
        g.mods = {n: m for n, m in zip(names, mods)}
        return g

    def _d2(self):
        inp = module_box("Input", DATA, w=1.6, font=17)
        sh = module_box("Circular Shifter", YES, w=2.1, font=17)
        al = module_box("Alphabetizer", YES, w=1.85, font=17)
        out = module_box("Output", DATA, w=1.6, font=17)
        row = VGroup(inp, sh, al, out).arrange(RIGHT, buff=0.45)
        master = module_box("Master", GREY_B, w=1.6, font=17).next_to(row, UP, buff=0.55)
        st = module_box("Line Storage", YES, w=2.6, font=17).next_to(row, DOWN, buff=0.7)
        st.set_x((inp.get_x() + sh.get_x()) / 2)

        def uses(a, b, start=None, end=None):
            return Arrow(start if start is not None else a.get_bottom(), end if end is not None else b.get_top(),
                         buff=0.06, stroke_width=2.5, color=GREY_B, max_tip_length_to_length_ratio=0.15)
        arrows = VGroup(uses(inp, st, end=st.get_top() + LEFT * 0.5), uses(sh, st, end=st.get_top() + RIGHT * 0.5),
                        uses(al, sh, start=al.get_left(), end=sh.get_right()),
                        uses(out, al, start=out.get_left(), end=al.get_right()),
                        CurvedArrow(out.get_bottom() + LEFT * 0.2, sh.get_bottom() + RIGHT * 0.3, angle=-0.9,
                                    color=GREY_B, stroke_width=2))
        calls = VGroup(*[Line(master.get_bottom(), m.get_top(), color=GREY_C, stroke_width=1.5) for m in row])
        g = VGroup(calls, arrows, master, row, st)
        g.mods = {"Line Storage": st, "Input": inp, "Circular Shifter": sh, "Alphabetizer": al, "Output": out}
        return g

    def two_ways(self):
        k = load("kwic")
        head = label(r"KWIC, \ built twice", font_size=36).to_edge(UP, buff=0.3)
        sample = code_block(k["index"][:6], size=16).to_corner(UL, buff=0.5).shift(DOWN * 0.6)
        sl = label(r"a keyword-in-context index: \ every circular shift of every title, \ sorted", font_size=19,
                   color=GREY_A).next_to(sample, UP, buff=0.15).align_to(sample, LEFT)
        d1 = self._d1().scale(0.78).move_to([-3.55, -1.0, 0])
        d2 = self._d2().scale(0.78).move_to([3.55, -1.0, 0])
        l1 = label(r"1. \ the flowchart: \ one module per step", font_size=21, color=NO).next_to(d1, UP, buff=0.3)
        l2 = label(r"2. \ one module per design decision", font_size=21, color=YES).next_to(d2, UP, buff=0.3)
        with self.voiceover(
            
            "In 1972 David Parnas answered with an experiment on paper, and we'll run it for real. <bookmark "
            "mark='a'/> The program makes an index. Take a list of titles, write each one out starting from every "
            "one of its words in turn, and sort the lot. Now you can look up any word and see it in context. "
            "<bookmark mark='b'/> The obvious design follows the steps: a module for input, one for shifting, one "
            "for sorting, one for output, and all of them share the same tables. <bookmark mark='c'/> Parnas' "
            "design looks almost the same, but the cut is different. One module owns how the lines are stored, "
            "and nobody else knows. Another owns how a shifted line is represented. Another owns when and how the "
            "sorting happens. We wrote both, and they produce the same thirty-one lines."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(sl), FadeIn(sample))
            vo.wait_until("b")
            self.play(FadeOut(sample), FadeOut(sl), FadeIn(l1), FadeIn(d1))
            vo.wait_until("c")
            self.play(FadeIn(l2), FadeIn(d2))
        self.wait(0.3)
        self.d1, self.d2, self.heads = d1, d2, VGroup(head, l1, l2)

    def changes(self):
        self.ask(r"Store each word as a number in a vocabulary. \\ Modules to change: flowchart design vs hiding design",
                 [r"the same", r"three against one"], 1,
                 say="Change one decision: store each word as a number. How many modules must change in each design?",
                 reveal="Three in the flowchart design, one in the design that hides the decision.")
        k = load("kwic")
        d1, d2 = self.d1, self.d2
        r0 = k["rows"][0]
        lit1 = [d1.mods[m][0].animate.set_fill(NO, 0.55) for m in r0["d1"]["modules"]]
        lit2 = [d2.mods[m][0].animate.set_fill(NO, 0.55) for m in r0["d2"]["modules"]]
        cap = label(r"change: \ store each word as a number in a vocabulary", font_size=22, color=HEAD).to_edge(
            DOWN, buff=0.35)
        with self.voiceover(
            "Now change one design decision, as Parnas did. <bookmark mark='a'/> Store each word as a number in a "
            "vocabulary, to save memory. <bookmark mark='b'/> In the flowchart design, three of the five modules "
            "read the word tables directly, so all three must be rewritten, sixteen lines in all. "
            "<bookmark mark='c'/> In Parnas' design, one module changes: line storage, nine lines. Nobody else knew "
            "how words were stored."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(cap))
            vo.wait_until("b")
            self.play(*lit1)
            vo.wait_until("c")
            self.play(*lit2)
        self.wait(0.4)
        self.clear_scene()
        head = label(r"Four changes, \ both designs, \ every output checked", font_size=34).to_edge(UP, buff=0.3)
        rows = []
        for r in k["rows"]:
            rows.append([r["change"], rf"{r['d1']['n']} of {r['d1']['of']}", f"{r['d1']['lines']}",
                         rf"{r['d2']['n']} of {r['d2']['of']}", f"{r['d2']['lines']}",
                         r"yes" if r["d1"]["same_output"] and r["d2"]["same_output"] else r"no"])
        tab = grid_table([r"change", r"flowchart: \ modules", r"lines", r"Parnas: \ modules", r"lines",
                          r"same index"], rows, widths=[3.8, 2.3, 1.1, 2.2, 1.1, 1.7], row_h=0.5, font_size=21,
                         mono_cols=())
        tab.next_to(head, DOWN, buff=0.6).set_x(0)
        for i in range(1, len(rows) + 1):
            tab.cells[i][1].set_color(NO if k["rows"][i - 1]["d1"]["n"] > 1 else WHITE)
            tab.cells[i][3].set_color(YES)
        foot = wrapped_label(r"the input format is a decision both designs hid in one module, \ so both change in one "
                             r"place; \ every decision the flowchart exposed in its shared tables costs two or three "
                             r"modules", 12.4, font_size=21, color=WHITE).next_to(tab, DOWN, buff=0.5)
        with self.voiceover(
            "We made four of Parnas' changes to both programs and checked every variant against the original index. "
            "<bookmark mark='a'/> Changing the input format touches one module in both designs, because both kept "
            "reading input in one place. Storing shifts in full instead of as positions: three modules against one. "
            "Sorting on demand instead of all at once: two against one. <bookmark mark='b'/> Each time, the cost of a "
            "change is the number of modules that knew about the decision being changed."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()

    def rule(self):
        def deep(w, top, body, color):
            # a module: the height of the top band is its interface, the rest is what it does for you
            a = Rectangle(width=w, height=top, stroke_width=0, fill_color=HEAD, fill_opacity=0.95)
            b = Rectangle(width=w, height=body, stroke_width=4, stroke_color=color, fill_color=color, fill_opacity=0.3).next_to(a, DOWN, buff=0)
            return VGroup(a, b)
        with self.voiceover(
            "Parnas stated the principle in one sentence. <bookmark mark='a'/> Begin with a list of difficult design "
            "decisions, or decisions likely to change, and design each module to hide one of them from the others. "
            "<bookmark mark='b'/> What a module promises is its interface; everything else is its secret. "
            "<bookmark mark='c'/> John Ousterhout calls the best modules deep: a small interface over a lot of "
            "functionality, like the handful of Unix calls, open, read, write, seek and close, in front of the whole "
            "file system of Part 34. <bookmark mark='d'/> Most of this part is variations on Parnas: contracts state "
            "the interface precisely, coupling measures how much leaks through it, and tests pin it down."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.person(2.6, DATA), B.named(label(r"Parnas", font_size=90, color=HEAD), r"1972", GREY_A, 60), buff=1.0), r"the principle, in one sentence", HEAD),
                B.Panel(B.row(*[VGroup(b := pix.box("", KERN, 40, w=2.3, h=2.3), B.pic("lock", 1.2).move_to(b)) for _ in range(3)], buff=0.6), r"each module hides one decision likely to change", HEAD),
                B.Panel(B.row(B.named(pix.box(r"read()", YES, 64), r"the promise", YES, 52), B.named(VGroup(b := pix.box("", NO, 40, w=2.6, h=1.8), B.pic("lock", 1.2).move_to(b)), r"the secret", NO, 52), buff=1.4), r"an interface, and everything else", WHITE),
                B.Panel(B.row(deep(4.6, 0.5, 2.6, YES), pix.math(r"\text{not}", GREY_B, 64), deep(4.0, 1.4, 0.5, GREY_B), buff=1.0), r"deep modules: a small door, a big room", YES),
                B.Panel(B.row(*[B.named(m, t, LAM, 48) for m, t in ((D.gavel(1.5), r"contracts"), (B.pic("graph", 1.7), r"coupling"), (B.pic("clipboard", 1.8), r"tests"))], buff=1.4), r"the rest of the part is variations on this", LAM),
            ])
        self.clear_scene()


_ = (KERN,)
