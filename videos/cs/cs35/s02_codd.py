from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs35.common import (CODE, DATA, HEAD, LAM, NO, PART, YES, box, code, load, mono)


class Codd(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.before()
        self.relations()
        self.independence()

    def way_in(self):
        with self.voiceover(
            "Turn left at the red door, then go past the shop with the dog. <bookmark mark='a'/> That works well, "
            "until somebody paints the door. <bookmark mark='b'/> An address works differently. You say where you "
            "want to be, and leave the route to the driver. <bookmark mark='c'/> Dig up the street, and the "
            "address is still good. For years, asking a computer for data meant giving directions."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("door > shop + dog"), r"left at the red door"),
                B.Panel(B.row(D.paint_can(2.4), B.arrow(), B.door(), buff=0.7), r"until somebody paints it"),
                B.Panel(picture("house > taxi"), r"an address, and a driver"),
                B.Panel(picture("crane + house"), r"the address still works"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Ask for what, \ not how", r"Can a program stop caring where the data is?", lit=(1968, 1970), extra=((1968, r"IBM's IMS"), (1970, r"Codd: \ the relational model")), part=PART, said="Chapter one. Ask for what, not how.")

    def before(self):
        head = label(r"Before Codd: \ databases you walk", font_size=36).to_edge(UP, buff=0.3)
        root = box(2.0, 0.6, r"\text{library}", GREY_B, font_size=20).move_to([-4.2, 1.8, 0])
        books = VGroup(*[box(1.8, 0.55, rf"\text{{{b}}}", DATA, font_size=18) for b in ("Emma", "Dracula")]).arrange(
            RIGHT, buff=0.5).move_to([-4.2, 0.6, 0])
        chs = VGroup(*[box(1.0, 0.5, rf"\text{{ch {k}}}", HEAD, font_size=16) for k in (1, 2, 3)]).arrange(
            RIGHT, buff=0.2).move_to([-5.1, -0.6, 0])
        e = VGroup(*[Line(root.get_bottom(), b.get_top(), color=GREY_B) for b in books],
                   *[Line(books[0].get_bottom(), c.get_top(), color=GREY_B) for c in chs])
        tree = VGroup(root, books, chs, e)
        prog = code([
            "GU   BOOK(TITLE='Emma')       get unique",
            "GNP  CHAPTER                  get next within parent",
            "GNP  CHAPTER",
            "...                           (until status GE)",
        ], size=16).move_to([2.8, 1.2, 0])
        lines = VGroup(
            label(r"IBM's IMS \ (1968, \ for Apollo's parts lists): \ records in a hierarchy; \ CODASYL \ (1969): "
                  r"records joined by pointers", font_size=20, color=WHITE),
            label(r"a program \textbf{navigates}: \ start at a record, \ follow pointers one at a time", font_size=20,
                  color=HEAD),
            label(r"a new question means a new program; \ a new layout on disk means rewriting the old ones",
                  font_size=20, color=NO),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "The first databases were structures you walked. <bookmark mark='a'/> IBM's IMS, built in the 1960s "
            "for the parts lists of the Apollo programme, stored records in a hierarchy: a library holds books, a "
            "book holds chapters. The CODASYL standard of 1969 joined records with pointers into a network. "
            "<bookmark mark='b'/> A program navigated: get this book; get the next chapter within it; and again, "
            "until the status code said there were no more. <bookmark mark='c'/> Every new question was a new "
            "program, written by someone who knew the pointers. And if the data was reorganised on disk, for speed, "
            "the old programs broke."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tree), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(prog), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()

    def relations(self):
        self.wrong_idea(r"a query tells the database how to find the data",
                        r"a query says \emph{what}; \\ the database decides how",
                        narration="A natural assumption: a query is a little program, telling the database where to look.",
                        right_narration="Codd's point was the opposite. A query only says what you want. Indexes, join orders "
                                        "and algorithms are the database's choice, and can change without touching the query.")
        self.clear_scene()
        with self.voiceover(
            "In 1970 Edgar Codd, a mathematician at IBM, proposed something else. <bookmark mark='a'/> Users of "
            "large shared databases, he wrote, must be protected from having to know how the data is organised in the "
            "machine. <bookmark mark='b'/> Data should be relations: sets of tuples, tables, with no pointers and no "
            "order. <bookmark mark='c'/> Tables connect through values: a key that identifies a book appears in the "
            "rows that refer to it. <bookmark mark='d'/> A query states what the result is, in logic, and the system "
            "works out how to compute it. <bookmark mark='e'/> And so the physical design, indexes, layout, the order "
            "of rows, can change without changing a single query. <bookmark mark='f'/> Many at IBM doubted it could be "
            "made fast. System R and Berkeley's Ingres proved it could, and System R's query language, SEQUEL, became "
            "SQL."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.person(2.2), B.named(B.pair(B.say_(r"1970", "#5AC8FA")), r"Edgar Codd, IBM", size=40), buff=0.9), r"another way"),
                B.Panel(B.pair(B.crossed(D.gear(0.8)), D.person(2.2), h=2.6, w=3.6, buff=0.7), r"users shouldn't have to know the machinery"),
                B.Panel(B.pair(B.table_(), h=3.2, w=6.0), r"just tables: no pointers, no order"),
                B.Panel(B.pair(B.table_(2.4, 1.8), B.pic("key"), B.table_(2.4, 1.8), h=2.2, w=3.0, buff=0.6), r"tables meet through shared values"),
                B.Panel(B.then(B.pair(pix.mono("SELECT", "#5AC8FA", 64)), B.pair(D.gear(0.8))), r"say what, not how"),
                B.Panel(B.then(B.pair(D.gear(0.8)), B.pair(D.gear(0.8, color="#5BC98C"), pix.mono("SELECT", "#5AC8FA", 64))), r"change the insides; the question stays"),
                B.Panel(B.pair(D.trophy(2.0), pix.mono("SQL", "#F6C453", 80), h=2.6, w=3.6, buff=0.7), r"doubted, then everywhere"),
            ])
        self.clear_scene()

    def independence(self):
        self.ask(r"Add an index on the word column. \\ The whale query...", [r"must be rewritten",
                 r"stays the same, and runs faster"], 1,
                 say="We add an index on the word column. What happens to the query about whales?",
                 reveal="Not one character changes, and it runs faster. The database noticed the index by itself.")
        with self.voiceover(
            "We can watch data independence at work in our own database. Here is a question about the novels: which "
            "books use the word whale most? <bookmark mark='a'/> Without an index on the word column, the database "
            "must read every page of the words table: twelve hundred pages, on a sample of the corpus. <bookmark "
            "mark='b'/> Add a B-plus tree on that column, and the same query, unchanged, reads 85 pages, because the "
            "optimizer now finds the whale rows through the index. <bookmark mark='c'/> Moby Dick, of course. The "
            "query never mentioned the index. That is Codd's point."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(B.pic("whale"), B.say_(r"?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"which novels say whale most?"),
                B.Panel(B.row(pix.over(pix.mono("whale?", "#5AC8FA", 60), B.table_(3.0, 1.8)), B.named(B.pair(B.say_(r"1{,}200", "#FF7A7A")), r"pages read", size=40), buff=0.9), r"without an index"),
                B.Panel(B.row(pix.over(pix.mono("whale?", "#5AC8FA", 60), pix.tree(("", ("", "", ""), ("", "", "")), lit=(0, 1))), B.named(B.pair(B.say_(r"85", "#4CD98A")), r"pages read", size=40), buff=0.9), r"the same question, with one"),
                B.Panel(B.pair(D.book(1.8), B.pic("whale"), h=2.6, w=3.6, buff=0.7), r"Moby-Dick, of course"),
            ])
        self.clear_scene()


_ = (CODE,)
