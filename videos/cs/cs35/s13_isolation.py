from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs35.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load)


class Isolation(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.table()
        self.definitions()

    def way_in(self):
        with self.voiceover(
            "Long school photographs used to be taken by a camera that turned slowly from left to right. "
            "<bookmark mark='a'/> So somebody would stand at the left end, wait for the lens to pass, and run "
            "round the back to the right. <bookmark mark='b'/> One pupil, twice in one picture. <bookmark "
            "mark='c'/> The world moved while the camera was looking. How much of that should a database let you "
            "see?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("eye > p10"), r"the camera turns slowly"),
                B.Panel(B.row(B.people(1, color='#FFD166', h=1.8), B.people(6, h=1.4, cols=6), B.arrow(), buff=0.5), r"wait, then run round the back"),
                B.Panel(B.row(B.people(1, color='#FFD166', h=1.8), B.people(6, h=1.4, cols=6), B.people(1, color='#FFD166', h=1.8), buff=0.5), r"one pupil, twice"),
                B.Panel(picture("eye + clock"), r"the world moved while it looked"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Isolation levels", r"What exactly do the weaker levels give up?", lit=(1992, 1995, 1999), extra=((1995, r"Berenson et al.: \ a critique of ANSI levels"),
                                                           (1999, r"Adya: \ levels as graph conditions")), part=PART, said="Chapter twelve. Isolation levels.")

    def table(self):
        self.ask(r"The default isolation level of most databases:", [r"serializable", r"read committed"], 1,
                 say="What isolation level do most databases give you by default?",
                 reveal="Read committed, which allows several of the classic anomalies.")
        iso = load("isolation")
        head = label(r"Six levels, \ five anomalies, \ each one run", font_size=36).to_edge(UP, buff=0.3)
        an = iso["anomalies"]
        rows, colors = [], []
        for lv in iso["levels"]:
            r = iso["table"][lv]
            rows.append([lv] + [r"\checkmark" if r[a] == "prevented" else r"$\times$" for a in an])
            colors.append([WHITE] + [YES if r[a] == "prevented" else NO for a in an])
        tab = grid_table([r"level"] + [a.replace("non-repeatable", r"non-repeat-\\able") for a in an], rows,
                         widths=[3.0] + [1.9] * len(an), row_h=0.48, font_size=19, colors=colors, mono_cols=())
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        for c in tab.cells[0][1:]:
            if c.width > 1.8:
                c.width = 1.8
        ex = VGroup(
            label(r"\textbf{dirty read}: \ see a write that is later rolled back", font_size=18, color=GREY_A),
            label(r"\textbf{non-repeatable read}: \ read $x$ twice, \ get two values", font_size=18, color=GREY_A),
            label(r"\textbf{lost update}: \ two read-modify-writes, \ one vanishes", font_size=18, color=GREY_A),
            label(r"\textbf{phantom}: \ count the rows twice, \ a new one appears", font_size=18, color=GREY_A),
            label(r"\textbf{write skew}: \ the doctors", font_size=18, color=GREY_A),
        ).arrange_in_grid(rows=3, cols=2, buff=(0.6, 0.12), col_alignments="ll").next_to(tab, DOWN, buff=0.4)
        ex.set_x(0)
        with self.voiceover(
            
            "SQL lets each transaction choose how much it's willing to see move. <bookmark mark='a'/> Our "
            "database has six levels. We turned each of five classic anomalies into a little program, ran it at "
            "every level, and wrote down whether it happened. <bookmark mark='b'/> A dirty read sees a write that "
            "is later rolled back. A non-repeatable read reads the same item twice and gets two values. A lost "
            "update we've seen. A phantom is a row that appears between two counts. And write skew is the "
            "doctors. <bookmark mark='c'/> Read uncommitted permits everything. Read committed, the default in "
            "PostgreSQL, Oracle and SQL Server, stops only dirty reads. Repeatable read, with locks on what was "
            "read, stops all but phantoms. Snapshot isolation stops phantoms, but not write skew. Those last two "
            "fail in different places, so neither is stronger than the other. <bookmark mark='d'/> Only the "
            "serializable levels, by locking or by SSI, stop all five."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab.cells[0][0]), FadeIn(tab.rule), *[FadeIn(r[0]) for r in tab.cells[1:]],
                      *[FadeIn(c) for c in tab.cells[0][1:]])
            vo.wait_until("b")
            self.play(FadeIn(ex))
            vo.wait_until("c")
            for r in tab.cells[1:5]:
                self.play(*[FadeIn(c) for c in r[1:]], run_time=0.5)
            vo.wait_until("d")
            for r in tab.cells[5:]:
                self.play(*[FadeIn(c) for c in r[1:]], run_time=0.5)
        self.wait(0.3)
        self.clear_scene()

    def definitions(self):
        with self.voiceover(
            
            "The standard's definitions turned out to be a problem. <bookmark mark='a'/> SQL-92 described each "
            "level in English, by the things it forbids. <bookmark mark='b'/> In 1995 Hal Berenson, Phil "
            "Bernstein, Jim Gray and colleagues showed that the wording was ambiguous. It missed lost updates and "
            "write skew. And snapshot isolation, already on sale, fitted none of the levels. <bookmark mark='c'/> "
            "Atul Adya's thesis of 1999 put it right. Draw a graph of the committed transactions, with an arrow "
            "for every dependency: who read whose write, who overwrote whose, who overwrote what someone else had "
            "read. <bookmark mark='d'/> Each level forbids a kind of cycle. Serializable forbids them all. "
            "Snapshot isolation allows a cycle with two consecutive anti-dependencies, and that's write skew. "
            "<bookmark mark='e'/> Locks and versions are never mentioned, so this works for any database, and can "
            "be checked afterwards on what really happened. <bookmark mark='f'/> A tool called Elle does exactly "
            "that. It has found many real databases that don't deliver the level they promise."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.box(r"isolation level", HEAD, 76), pix.math("= ?", HEAD, 150), buff=0.6), r"what should it mean?", HEAD),
                B.Panel(B.row(D.book(1.8, GREY_B), B.named(label(r"SQL-92", font_size=84), r"in English", GREY_A, 56), buff=0.9), r"a list of things each level forbids", WHITE),
                B.Panel(B.row(*[B.named(pix.box(t, NO, 56), "missed", NO, 46) for t in (r"lost update", r"write skew")], B.named(pix.box(r"snapshot", LAM, 56), r"fits nowhere", LAM, 46), buff=0.6), r"1995: ambiguous, and with holes", NO),
                B.Panel(pix.graph({"a": (-2, 0.9), "b": (2, 0.9), "c": (0, -1.2)}, ["ab", "bc", "ca"], directed=True, names={"a": "$T_1$", "b": "$T_2$", "c": "$T_3$"}, r=0.55), r"Adya, 1999: draw who depends on whom", HEAD),
                B.Panel(pix.graph({"a": (-2, 0.9), "b": (2, 0.9), "c": (0, -1.2)}, ["ab", "bc", "ca"], directed=True, names={"a": "$T_1$", "b": "$T_2$", "c": "$T_3$"}, hot=("ab", "bc", "ca"), hue=NO, r=0.55), r"each level forbids a kind of cycle", NO),
                B.Panel(B.row(B.crossed(B.pic("lock", 2.0).set_color(GREY_C)), pix.cells(("$w_1$", "$r_2$", "$w_2$", "$r_1$"), color=YES, side=1.2, size=56), pix.tick(1.1), buff=0.8), r"no word of locks: check what happened", YES),
                B.Panel(B.row(D.magnifier(1.1), pix.box(r"Elle", LAM, 90), B.arrow(), pix.cross(1.2), buff=0.8), r"real databases, found breaking their promise", LAM),
            ])
        self.clear_scene()


_ = (DATA, KERN, LAM)
