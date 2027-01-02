from __future__ import annotations

from explainer.cs import *  # noqa: F403
from videos.cs.cs35.common import (CODE, DATA, HEAD, LAM, NO, PART, YES, box, code, grid_table, load, mono, num)
from explainer.industry import draw as D
from explainer import storyboard as B


class Hook(WatchScene):
    def construct(self):
        self.two_ways()
        self.how()
        self.title(PART)

    def two_ways(self):
        j = load("job")
        head = label(r"The Job, \ twice", font_size=36).to_edge(UP, buff=0.3)
        left = code([
            "words = tokenize(text)              # Part 12",
            "table = HashTable(65536)            # Part 17",
            "for w in words:",
            "    table[w] = table.get(w, 0) + 1",
            "pairs = list(table.items())",
            "pairs.sort(key=count, reverse=True) # Part 16",
            "print(pairs[:20])",
        ], size=17)
        lt = label(r"how: \ every step chosen by hand", font_size=20, color=NO).next_to(left, UP, buff=0.15)
        lg = VGroup(lt, left).move_to([-3.4, 1.0, 0])
        sql = mono("SELECT word, COUNT(*) FROM words", 19, YES)
        sql2 = mono("GROUP BY word ORDER BY 2 DESC LIMIT 20", 19, YES)
        rt = label(r"what: \ one line of SQL", font_size=20, color=YES)
        rg = VGroup(rt, VGroup(sql, sql2).arrange(DOWN, aligned_edge=LEFT, buff=0.08)).arrange(DOWN, buff=0.2)
        rg.move_to([3.3, 1.5, 0])
        top = j["top"][:6]
        tab = grid_table([r"word", r"count"], [[w, num(c)] for w, c in top], widths=[1.6, 1.8], row_h=0.36,
                         font_size=18, mono_cols=(0,))
        tab.next_to(rg, DOWN, buff=0.4)
        lines = VGroup(
            label(rf"over the thirty novels: \ {num(j['rows'])} rows, \ the same twenty answers as Part 17's "
                  r"program", font_size=21, color=WHITE),
            label(rf"sqlite3 on this machine: \ {j['sqlite_seconds']:.2f} s, \ with no instructions about how",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Suppose you want the twenty commonest words in thirty novels. You could write a program: cut the "
            "text into words, count them in a table, sort the table, and print the top twenty. <bookmark "
            "mark='a'/> You would have to choose every one of those steps yourself. <bookmark mark='b'/> Or you "
            "could write this one line. It says what you want: for each word, how many times it occurs, the "
            "twenty most common. It says nothing about how. <bookmark mark='c'/> Give it to a database holding "
            "four point six million words, and it comes back with exactly the same twenty answers, <bookmark "
            "mark='d'/> in about two seconds on this machine, with no instructions at all about tables or "
            "sorting."
        ) as vo:
            B.meanwhile(self, vo, "a", B.pair(D.book(), B.arrow(), B.pic("hash"), B.arrow(), B.pic("clipboard"), h=2.7, w=2.0),
                        r"count the words, sort, print the top twenty", HEAD, also=(FadeIn(head),))
            self.play(FadeIn(lg))
            vo.wait_until("b")
            self.play(FadeIn(rg))
            vo.wait_until("c")
            self.play(FadeIn(tab), FadeIn(lines[0]))
            vo.wait_until("d")
            self.play(FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()

    def how(self):
        j = load("job")
        head = label(r"So who decides how?", font_size=36).to_edge(UP, buff=0.3)
        stages = VGroup(*[box(2.3, 0.8, t, c, font_size=22) for t, c in (
            (r"\text{SQL}", YES), (r"\text{parser}", GREY_B), (r"\text{optimizer}", HEAD), (r"\text{executor}", DATA),
            (r"\text{answer}", YES))]).arrange(RIGHT, buff=0.55).next_to(head, DOWN, buff=0.6)
        arrows = VGroup(*[Arrow(stages[i].get_right(), stages[i + 1].get_left(), buff=0.06, color=GREY_B,
                                stroke_width=2) for i in range(4)])
        ex = VGroup(*[mono(ln, 16, CODE) for ln in j["explain"].splitlines()]).arrange(DOWN, aligned_edge=LEFT,
                                                                                         buff=0.08)
        el = label(r"our database's plan for the Job \ (EXPLAIN)", font_size=19, color=HEAD)
        eg = VGroup(el, ex).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(stages, DOWN, buff=0.6)
        if eg.width > 12.5:
            eg.width = 12.5
        lines = VGroup(
            label(r"the \textbf{optimizer} chooses among many correct plans by estimating what each costs",
                  font_size=21, color=HEAD),
            label(r"and the \textbf{transaction manager} lets thousands of users share the data as if each were "
                  r"alone, \ through crashes", font_size=21, color=LAM),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "So who decides how? <bookmark mark='a'/> A database turns the query into a plan in stages. The parser "
            "reads the SQL; the optimizer considers many plans that would all give the right answer, and estimates "
            "what each would cost; the executor runs the cheapest. <bookmark mark='b'/> Here is the plan our own "
            "database, built for this part, chose for the Job: scan the words, aggregate them in a hash table, and "
            "keep the top twenty in a heap. It found Part 17's program by itself. <bookmark mark='c'/> And underneath "
            "is a second machine, the transaction manager, which lets thousands of users read and write at once, "
            "each as if alone, even through crashes."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(s) for s in stages], lag_ratio=0.2), *[GrowArrow(a) for a in arrows])
            vo.wait_until("b")
            self.play(FadeIn(eg), FadeIn(lines[0]))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()



_ = (DATA, LAM)
