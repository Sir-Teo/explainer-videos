from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs54.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, bar_chart, code_block, load, mono, tag_box

TRIANGLE = ["def triangle(a, b, c):",
            "    if a <= 0 or b <= 0 or c <= 0:",
            "        return \"invalid\"",
            "    if a + b <= c or a + c <= b or b + c <= a:",
            "        return \"invalid\"",
            "    if a == b and b == c:",
            "        return \"equilateral\"",
            "    if a == b or b == c or a == c:",
            "        return \"isosceles\"",
            "    return \"scalene\""]

INSERT = ["def insert(xs, x):          # xs is sorted",
          "    i = 0",
          "    while i < len(xs) - 1 and xs[i] < x:",
          "        i += 1",
          "    return xs[:i] + [x] + xs[i:]"]


def list_boxes(xs, color=DATA, size=20):
    """A Python list drawn as a row of boxes (an empty list as a bracket pair)."""
    if not xs:
        return mono("[]", size=size, color=color)
    return VGroup(*[tag_box(str(v), color=color, size=size, w=0.75, h=0.5) for v in xs]).arrange(RIGHT, buff=0.08)


def py(v) -> str:
    return str(v).replace("'", "")


class Testing(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.coverage()
        self.blind()
        self.mutation()
        self.properties()
        self.fuzzing()

    def way_in(self):
        with self.voiceover(
            "Somebody has read through your essay and found no mistakes. Is that good news? It depends on the "
            "reader. <bookmark mark='a'/> So here's a trick. Put in ten mistakes on purpose, and ask them to read "
            "it again. <bookmark mark='b'/> They find three. <bookmark mark='c'/> A test that passes is like a "
            "reader who says: looks fine to me. How do you find out whether it was even awake?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("two_docs > seal"), r"no mistakes found"),
                B.Panel(picture("quill > two_docs"), r"put in ten, on purpose"),
                B.Panel(B.donut(0.3, '#FFD166', says=r'3 of 10'), r"three of them found"),
                B.Panel(picture("clipboard + bed"), r"was the test even awake?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Testing as science", r"What does a passing test tell us?", lit=(1990, 2000), extra=((1990, r"Miller: \ random input to Unix utilities"),
                                   (2000, r"QuickCheck")), part=PART, said="Chapter thirteen. Testing as science.")

    def coverage(self):
        tri = load("coverage")["triangle_random"]
        assert [s.strip() for s in tri["missed_source"]] == ['return "invalid"', 'return "equilateral"']
        head = label(r"Coverage: \ where the tests have been", font_size=36).to_edge(UP, buff=0.3)
        code = code_block(TRIANGLE, size=19).next_to(head, DOWN, buff=0.45).to_edge(LEFT, buff=0.5)
        # the instrument numbers lines from the def, with a docstring on line 1; our listing has no docstring
        missed = {m - 1 for m in tri["missed_lines"]}
        marks = VGroup()
        for k, ln in enumerate(code):
            if k == 0:
                continue
            col = NO if k in missed else YES
            marks.add(Rectangle(width=0.14, height=ln.height + 0.06, stroke_width=0, fill_color=col,
                                fill_opacity=0.9).next_to(code, LEFT, buff=0.12).set_y(ln.get_y()))
        kinds = dict(tri["kinds"])
        names = ["invalid", "scalene", "isosceles", "equilateral"]
        vals = [kinds.get(k, 0) for k in names]
        chart = bar_chart([max(v, 0.001) for v in vals], names, [GREY_B, DATA, LAM, NO], height=2.4, bar_w=0.6,
                          gap=0.5, vmax=max(vals), fmt_=lambda v: f"{v:.0f}", font_size=18)
        chart.move_to([3.9, 0.9, 0])
        cap = label(rf"{tri['tests']} random tests, \ sides 1 to 100", font_size=19, color=GREY_A).next_to(
            chart, UP, buff=0.3)
        stats = VGroup(
            label(rf"lines: \ {tri['lines_hit']} of {tri['lines']} \ ({100 * tri['line_coverage']:.0f}\%)",
                  font_size=21, color=YES),
            label(rf"branch outcomes: \ {tri['branches_hit']} of {tri['branches']} \ "
                  rf"({100 * tri['branch_coverage']:.0f}\%)", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(chart, DOWN, buff=0.45)
        why = wrapped_label(r"no side was ever $\le 0$; \ three equal sides come up once in 10,000 draws", 5.6,
                            font_size=19, color=NO).next_to(stats, DOWN, buff=0.3)
        cite = note(r"Myers, \ \textit{The Art of Software Testing} \ (1979)", font_size=17).next_to(code, DOWN,
                                                                                                buff=0.35)
        cite.align_to(code, LEFT)
        with self.voiceover(
            "Coverage measures where the tests have been. <bookmark mark='a'/> Glenford Myers's triangle classifier, "
            "from his 1979 book on testing, takes three sides and names the triangle. <bookmark mark='b'/> Run three "
            "hundred random tests, with sides from one to a hundred. <bookmark mark='c'/> They reach seven of the "
            "nine lines, and six of the eight branch outcomes. <bookmark mark='d'/> Two lines never ran. No side was "
            "ever zero or negative, and no triangle was equilateral: with random sides, all three agree once in ten "
            "thousand draws. Coverage points at exactly what the tests missed."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(code), FadeIn(cite))
            vo.wait_until("b")
            self.play(FadeIn(cap), FadeIn(chart[0]),
                      LaggedStart(*[AnimationGroup(GrowFromEdge(b, DOWN), FadeIn(v), FadeIn(n))
                                    for b, v, n in zip(chart.bars, chart.vals, chart.names)], lag_ratio=0.3),
                      run_time=2)
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.1), FadeIn(stats))
            vo.wait_until("d")
            self.play(*[Indicate(code[k], color=NO) for k in sorted(missed)], FadeIn(why))
        self.wait(0.4)
        self.clear_scene()

    def blind(self):
        ins = load("coverage")["insert_unit"]
        prop = ins["property"]
        assert ins["unit_tests_pass"] and ins["line_coverage"] == 1.0 and not prop["ok"]
        xs, x = prop["shrunk"]
        head = label(r"What coverage cannot see", font_size=36).to_edge(UP, buff=0.3)
        code = code_block(INSERT, size=20).next_to(head, DOWN, buff=0.45).to_edge(LEFT, buff=0.7)
        marks = VGroup(*[Rectangle(width=0.14, height=ln.height + 0.06, stroke_width=0, fill_color=YES,
                                   fill_opacity=0.9).next_to(code, LEFT, buff=0.12).set_y(ln.get_y())
                         for ln in code[1:]])
        units = [([1, 3, 5], 4), ([], 2), ([2, 4], 1)]
        tests = VGroup(*[mono(f"insert({py(a)}, {b}) == {py(sorted(a + [b]))}", size=19, color=WHITE)
                         for a, b in units]).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        ticks = VGroup(*[label(r"pass", font_size=18, color=YES).next_to(t, RIGHT, buff=0.3) for t in tests])
        ut = VGroup(tests, ticks).next_to(code, DOWN, buff=0.5).align_to(code, LEFT)
        cov = label(rf"lines {ins['lines_hit']}/{ins['lines']}, \ branch outcomes {ins['branches_hit']}/"
                    rf"{ins['branches']}: \ 100\% coverage", font_size=21, color=YES).next_to(ut, DOWN, buff=0.35)
        cov.align_to(code, LEFT)
        law = MathTex(r"\mathit{sorted}(\mathit{insert}(xs, x))", r"\;\wedge\;",
                      r"\mathit{insert}(xs, x) \sim xs + [x]", font_size=28, color=HEAD)
        lawl = label(r"the property: \ ordered, \ and the right elements", font_size=18, color=HEAD)
        got = buggy_insert(xs, x)
        ce = VGroup(label(rf"fails on random input {prop['trials']}: \ {py(prop['original'])}", font_size=19,
                          color=NO),
                    label(rf"shrunk: \ \texttt{{insert({py(xs)}, {x})}} returns \texttt{{{py(got)}}}", font_size=21,
                          color=NO))
        right = VGroup(law, lawl, ce.arrange(DOWN, buff=0.2, aligned_edge=LEFT)).arrange(DOWN, buff=0.25)
        right.to_edge(DOWN, buff=0.45).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            "Full coverage proves less than it seems. <bookmark mark='a'/> This insert puts a number into a sorted "
            "list, and its scan stops one element early. <bookmark mark='b'/> Three unit tests pass, <bookmark "
            "mark='c'/> and between them they run every line and both outcomes of the loop test: full coverage. "
            "<bookmark mark='d'/> A property test checks that the output is ordered and holds the right elements. It "
            "fails on its ninth random input, shrunk to inserting one into the list holding zero, and the answer "
            "comes out one, zero. Coverage says where tests have been, not that what they saw was right."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(code))
            self.play(Indicate(code[2], color=NO))
            vo.wait_until("b")
            self.play(LaggedStart(*[AnimationGroup(FadeIn(t), FadeIn(k)) for t, k in zip(tests, ticks)],
                                  lag_ratio=0.4))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.15), FadeIn(cov))
            vo.wait_until("d")
            self.play(FadeIn(law), FadeIn(lawl))
            self.play(FadeIn(ce[0]))
            self.play(FadeIn(ce[1]))
        self.wait(0.4)
        self.clear_scene()

    def mutation(self):
        head = label(r"Testing the tests: \ mutation", font_size=36).to_edge(UP, buff=0.3)
        orig = mono("while i < len(xs) and xs[i] < x:", size=20, color=WHITE)
        ol = label(r"the correct loop test", font_size=18, color=GREY_A)
        og = VGroup(orig, ol).arrange(RIGHT, buff=0.4).next_to(head, DOWN, buff=0.4)
        # worked by hand against the three unit tests of the last slide
        muts = [("i < len(xs) - 1", r"survives: \ it \textit{is} the bug of the last slide", NO),
                ("xs[i] <= x", r"survives, \ but \textbf{equivalent}: \ no test can kill it", GREY_B),
                ("xs[i] > x", r"\textbf{killed} by 2 of the 3 tests", YES),
                ("i += 2", r"survives; \ \texttt{insert([1, 3], 2)} would kill it", NO)]
        rows = VGroup()
        for k, (m, verdict, col) in enumerate(muts):
            tag = label(rf"M{k + 1}", font_size=19, color=HEAD)
            code = mono(m, size=20, color=col)
            v = label(verdict, font_size=19, color=col)
            rows.add(VGroup(tag, code, v))
        for r in rows:
            r[1].next_to(r[0], RIGHT, buff=0.35)
            r[2].next_to(r[1], RIGHT, buff=0.5)
        rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(og, DOWN, buff=0.5).to_edge(LEFT, buff=0.8)
        vx = max(r[1].get_right()[0] for r in rows) + 0.5
        for r in rows:
            r[2].next_to(r[1], RIGHT, buff=0.5).set_x(vx, direction=LEFT)
        score = VGroup(
            MathTex(r"\text{score}", r"=", r"\frac{\text{killed}}{\text{mutants} - \text{equivalent}}", font_size=32),
            MathTex(r"\text{score}", r"=", r"\frac{1}{4 - 1}", font_size=32),
            MathTex(r"\text{score}", r"=", r"\frac{1}{3}", font_size=32, color=NO),
        ).arrange(RIGHT, buff=0.8).to_edge(DOWN, buff=0.75)
        ill = note(r"illustrative: \ four mutants, \ worked by hand against the three unit tests", font_size=17
                   ).to_edge(DOWN, buff=0.2)
        cite = note(r"DeMillo, \ Lipton and Sayward \ (1978)", font_size=17).next_to(og, DOWN, buff=0.08)
        with self.voiceover(
            
            "Would the tests notice a bug? Put some in and see. That's mutation testing, and it dates from 1978. "
            "<bookmark mark='a'/> Make small changes to the correct program. Each one is a mutant. <bookmark "
            "mark='b'/> Stop the scan one early, and the unit tests still pass. It's the very bug they missed. "
            "<bookmark mark='c'/> Less-or-equal passes too, but no test could catch it, because the list comes "
            "out the same either way. That's called an equivalent mutant. <bookmark mark='d'/> Greater-than is "
            "caught by two tests. <bookmark mark='e'/> Stepping by two isn't caught. <bookmark mark='f'/> Count "
            "the ones caught, out of those that could be: one in three. The tests are weak, and now we know "
            "where."
        ) as vo:
            self.play(FadeIn(head), FadeIn(og), FadeIn(cite), FadeIn(ill))
            for k, mk in enumerate("abcde"):
                vo.wait_until(mk)
                if k == 0:
                    self.play(*[FadeIn(r[0]) for r in rows], *[FadeIn(r[1], shift=RIGHT * 0.2) for r in rows])
                else:
                    self.play(FadeIn(rows[k - 1][2]))
            self.play(FadeIn(rows[3][2]))
            vo.wait_until("f")
            self.play(FadeIn(score[0]))
            self.play(TransformMatchingTex(score[0].copy(), score[1]))
            self.play(TransformMatchingTex(score[1].copy(), score[2]))
        self.wait(0.4)
        self.clear_scene()

    def properties(self):
        r = load("pbt")["sort_dedup"]
        assert not r["ok"]
        steps = r["steps"]
        head = label(r"Properties, \ and shrinking", font_size=36).to_edge(UP, buff=0.3)
        law = MathTex(r"\forall xs.\ ", r"\mathit{ordered}(\mathit{sort}(xs))", r"\;\wedge\;",
                      r"\mathit{sort}(xs) \sim xs", font_size=34, color=HEAD).next_to(head, DOWN, buff=0.4)
        lawl = label(r"a law, \ not an example: \ in order, \ and a rearrangement of the input", font_size=19,
                     color=HEAD).next_to(law, DOWN, buff=0.12)
        impl = mono("def sort(xs): return sorted(set(xs))", size=20, color=WHITE).next_to(lawl, DOWN, buff=0.35)
        cur = list_boxes(steps[0], NO).move_to([0, -0.4, 0])
        cl = label(rf"random input {r['trials']} fails", font_size=19, color=NO).next_to(cur, DOWN, buff=0.25)
        labels_ = [r"remove the first element: \ still fails", r"remove the last: \ still fails",
                   r"shrink both copies toward zero together: \ still fails"]
        hist = VGroup(*[list_boxes(s, GREY_B, size=18) for s in steps[:-1]]).arrange(RIGHT, buff=0.5)
        hist.to_edge(DOWN, buff=1.1)
        hl = label(r"the shrinking steps", font_size=17, color=GREY_B).next_to(hist, UP, buff=0.15)
        out = label(rf"{r['candidates_tried']} candidates tried: \ \texttt{{sort({py(steps[-1])})}} returns "
                    rf"\texttt{{{py(sorted(set(steps[-1])))}}}: \ the duplicate is lost", font_size=21,
                    color=YES).to_edge(DOWN, buff=0.4)
        cite = note(r"Claessen and Hughes, \ QuickCheck \ (2000)", font_size=17).to_corner(UR, buff=0.35)
        assert len(steps) == 4
        with self.voiceover(
            "Property-based testing replaces examples with laws; Koen Claessen and John Hughes's QuickCheck made it "
            "practical in 2000. <bookmark mark='a'/> The law for a sort: the output is in order, and rearranges the "
            "input. <bookmark mark='b'/> Random lists come small ones first. This sort goes through a set, and the "
            "twenty-seventh list breaks it: three, minus three, minus three, one. <bookmark mark='c'/> Then it "
            "shrinks. Without the three, still failing. <bookmark mark='d'/> Without the one, still failing. "
            "<bookmark mark='e'/> Both copies of minus three move toward zero together: zero, zero. <bookmark "
            "mark='f'/> After eleven candidates the report is the smallest failing case: sorting zero, zero returns "
            "one zero."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cite))
            vo.wait_until("a")
            self.play(FadeIn(law), FadeIn(lawl))
            vo.wait_until("b")
            self.play(FadeIn(impl))
            self.play(FadeIn(cur, shift=UP * 0.2), FadeIn(cl))
            self.play(FadeIn(hl))
            for k, mk in enumerate("cde"):
                vo.wait_until(mk)
                nxt = list_boxes(steps[k + 1], NO).move_to(cur)
                cap = label(labels_[k], font_size=19, color=GREY_A).move_to(cl)
                self.play(FadeIn(hist[k]), ReplacementTransform(cur, nxt), Transform(cl, cap))
                cur = nxt
            vo.wait_until("f")
            self.play(FadeIn(out), Transform(cur, list_boxes(steps[-1], YES).move_to(cur)))
        self.wait(0.4)
        self.clear_scene()

    def fuzzing(self):
        self.ask(r"1990: random characters fed to Unix utilities. \\ Crashed or hung:", [r"almost none",
                 r"a quarter to a third"], 1,
                 say="In 1990, students fed random characters to standard Unix utilities. How many crashed or hung?",
                 reveal="A quarter to a third of them.")
        head = label(r"Coverage-guided fuzzing", font_size=36).to_edge(UP, buff=0.3)
        code = code_block(["if buf[0] == 'F':", "    if buf[1] == 'U':", "        if buf[2] == 'Z':",
                           "            crash()"], size=20)
        code.next_to(head, DOWN, buff=0.5).to_edge(LEFT, buff=0.6)
        ill = note(r"illustrative", font_size=17).next_to(code, DOWN, buff=0.15).align_to(code, LEFT)
        rnd = MathTex(r"P(\text{reach}) = 256^{-3}", r"=", r"1/16{,}777{,}216", font_size=30, color=NO)
        rndl = label(r"pure random bytes: \ all three at once", font_size=18, color=NO)
        rg = VGroup(rnd, rndl).arrange(DOWN, buff=0.1).next_to(ill, DOWN, buff=0.45).align_to(code, LEFT)
        # the corpus: inputs kept because each reached a new branch
        corpus = [("AAAA", 0), ("FAAA", 1), ("FUAA", 2), ("FUZA", 3)]
        chips = VGroup(*[tag_box(s, color=[GREY_B, DATA, LAM, NO][d], size=20, w=1.4, h=0.55) for s, d in corpus])
        chips.arrange(RIGHT, buff=0.55).move_to([2.9, 1.4, 0])
        arr = VGroup(*[Arrow(chips[k].get_right(), chips[k + 1].get_left(), buff=0.06, color=GREY_B,
                             stroke_width=2, max_tip_length_to_length_ratio=0.25) for k in range(3)])
        tags = VGroup(*[label(t, font_size=16, color=GREY_A).next_to(c, DOWN, buff=0.12)
                        for t, c in zip([r"seed", r"new branch", r"new branch", r"crash"], chips)])
        cl = label(r"the corpus: \ inputs kept because they reached a new branch", font_size=18,
                   color=HEAD).next_to(chips, UP, buff=0.3)
        tries = MathTex(r"\approx 3 \times 256", r"\text{ tries}", font_size=30, color=YES).next_to(tags, DOWN,
                                                                                                   buff=0.4)
        tl = label(r"one byte at a time: \ each found by mutating the last kept input", font_size=18,
                   color=YES).next_to(tries, DOWN, buff=0.1)
        notes = wrapped_label(r"Miller \ (1990): \ random input crashed or hung about a quarter to a third of Unix "
                              r"utilities. \ AFL \ (Zalewski, \ 2013) \ added branch coverage as the guide; \ "
                              r"OSS-Fuzz \ (Google, \ 2016) \ runs fuzzers on open-source projects continuously", 6.0,
                              font_size=19, color=GREY_A).next_to(tl, DOWN, buff=0.5)
        notes.align_to(chips, LEFT)
        if notes.get_right()[0] > 6.85:
            notes.shift(LEFT * (notes.get_right()[0] - 6.85))
        with self.voiceover(
            
            "In 1990 Barton Miller's students fed random characters to Unix programs, and crashed or hung about a "
            "quarter to a third of them. <bookmark mark='a'/> But pure chance rarely gets deep. To reach this "
            "crash it has to guess three bytes at once: about one chance in seventeen million. <bookmark "
            "mark='b'/> In 2013 Michał Zalewski's American Fuzzy Lop watched which branches each input takes. "
            "<bookmark mark='c'/> If an input gets somewhere new, keep it, and change it a little more. So it "
            "finds the F, then the U, then the Z, in a few hundred tries each. <bookmark mark='d'/> Since 2016 "
            "Google has run such fuzzers day and night on open-source projects."
        ) as vo:
            self.play(FadeIn(head), FadeIn(code), FadeIn(ill))
            vo.wait_until("a")
            self.play(FadeIn(rg))
            vo.wait_until("b")
            self.play(FadeIn(cl), FadeIn(chips[0]), FadeIn(tags[0]))
            vo.wait_until("c")
            for k in range(3):
                self.play(GrowArrow(arr[k]), FadeIn(chips[k + 1]), FadeIn(tags[k + 1]),
                          Indicate(code[k], color=[DATA, LAM, NO][k]), run_time=0.9)
            self.play(FadeIn(tries), FadeIn(tl))
            vo.wait_until("d")
            self.play(FadeIn(notes))
        self.wait(0.4)
        self.clear_scene()



def buggy_insert(xs, x):
    """The insert on screen (Part 54's ``testing.buggy_insert``), to print what it returns."""
    i = 0
    while i < len(xs) - 1 and xs[i] < x:
        i += 1
    return xs[:i] + [x] + xs[i:]


_ = (BG, DATA, HEAD, KERN, LAM, NO, YES)
