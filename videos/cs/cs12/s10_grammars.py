from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load, region,
                                   tree)

EXPR_TREE = ("E", [("E", [("T", [("F", ["id"])])]), "+", ("T", [("T", [("F", ["id"])]), "*", ("F", ["id"])])])
LEFT_TREE = ("E", [("E", [("E", ["id"]), "+", ("E", ["id"])]), "*", ("E", ["id"])])
RIGHT_TREE = ("E", [("E", ["id"]), "+", ("E", [("E", ["id"]), "*", ("E", ["id"])])])


class Grammars(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.rules()
        self.derive()
        self.ambiguity()
        self.dangling()

    def way_in(self):
        with self.voiceover(
            "I saw the astronomer with the telescope. <bookmark mark='a'/> Did I use a telescope to see the "
            "astronomer? <bookmark mark='b'/> Or was the astronomer carrying one? <bookmark mark='c'/> Every word "
            "is the same, in the same order. What's different is which words belong together. If a sentence can "
            "mean two things, a person can ask. A computer needs the grouping settled."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.say_(r'I saw the astronomer with the telescope', '#FFD166', 62), r"one sentence"),
                B.Panel(B.row(B.people(1), B.pic('eye', 1.8), B.arrow(), B.pic('star', 1.8), B.people(1), buff=0.45), r"I had the telescope?"),
                B.Panel(B.row(B.people(1), B.arrow(), B.people(1, color='#FFD166'), D.magnifier(1.8), buff=0.5), r"or did the astronomer?"),
                B.Panel(B.row(pix.tree(('', ('', 'A', 'B'), 'C')), B.say_(r'or', '#FFFFFF', 70), pix.tree(('', 'A', ('', 'B', 'C'))), buff=0.9), r"which words belong together?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Context-free grammars", r"How do you describe a language with nesting?", lit=(1956, 1960), extra=((1956, r"Chomsky: \ phrase-structure grammars"),
                                                     (1960, r"Backus and Naur: \ ALGOL 60")), part=PART, said="Chapter nine. Context-free grammars.")

    def rules(self):
        with self.voiceover("Nesting needs a more powerful description: a grammar. <bookmark mark='a'/> Here is a grammar for arithmetic expressions. It has three rules, each with alternatives separated by a bar. <bookmark mark='b'/> E, T and F are nonterminals: names for kinds of phrase, an expression, a term and a factor. Plus, times, the brackets and id are terminals: the tokens the lexer produces. A rule says that wherever its left side appears, it may be replaced by its right side, whatever surrounds it; that is what context-free means. Notice the third rule: an expression in brackets is a factor, so the grammar can nest without limit. <bookmark mark='c'/> Noam Chomsky defined such grammars in 1956 as a model of human language. Four years later John Backus and Peter Naur used the same idea to define ALGOL 60, the first major programming language defined by a formal grammar, and nearly every language since has had one.") as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.mono("( ( id ) )", CTRL, 96), B.arrow(), pix.tree(("", ("", ("",))), dx=1.0, dy=0.9, color=YES, r=0.3), buff=0.9), r"nesting needs a stronger description", HEAD),
                B.Panel(pix.code("E → E + T | T", "T → T * F | F", "F → ( E ) | id", color=CODE, size=70), r"a grammar for arithmetic", CODE),
                B.Panel(B.row(pix.mono("F", HEAD, 120), B.arrow(), pix.mono("( E )", YES, 120), buff=0.8), r"replace the left by the right, anywhere", HEAD),
                B.Panel(B.row(B.named(label(r"Chomsky", font_size=80, color=DATA), r"human language, 1956", GREY_A, 50), B.arrow(), B.named(label(r"Backus and Naur", font_size=80, color=YES), r"ALGOL 60", GREY_A, 50), buff=0.8), r"from linguistics to programming", GREY_A),
            ])
        self.clear_scene()

    def derive(self):
        head = label(r"A derivation, \ and its parse tree", font_size=36).to_edge(UP, buff=0.3)
        steps = ["E", "E + T", "T + T", "F + T", "id + T", "id + T * F", "id + F * F", "id + id * F", "id + id * id"]
        lines = VGroup(*[Text(("⇒ " if k else "   ") + s, font="DejaVu Sans Mono", font_size=21,
                              color=CODE if k < len(steps) - 1 else YES) for k, s in enumerate(steps)]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        t = tree(EXPR_TREE, dx=0.85, dy=0.68, font_size=22).to_edge(RIGHT, buff=1.0).shift(UP * 0.15)
        note_ = label(r"leftmost: \ always rewrite the leftmost nonterminal", font_size=19, color=GREY_B).next_to(
            lines, UP, buff=0.25).align_to(lines, LEFT)
        cap = label(r"the tree records \textit{which rule built which part}: \ \texttt{*} sits below \texttt{+}, \ "
                    r"so it is done first", font_size=20, color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "To show that a string is in the language, derive it. <bookmark mark='a'/> Start from E, and rewrite "
            "one nonterminal at a time, here always the leftmost. E becomes E plus T; that E becomes T, then F, "
            "then id. Then T becomes T times F, and so on, until only tokens are left: id plus id times id. "
            "<bookmark mark='b'/> The same derivation, drawn as a tree, is the parse tree: each nonterminal's "
            "children are what it was rewritten into. <bookmark mark='c'/> And the tree is the point. Because the "
            "multiplication was built inside a T, below the plus, it binds more tightly. The grammar has encoded "
            "the precedence of the operators in its shape."
        ) as vo:
            self.play(FadeIn(head), FadeIn(note_))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(l, shift=DOWN * 0.05) for l in lines], lag_ratio=0.5), run_time=7)
            vo.wait_until("b")
            self.play(FadeIn(t.edges), LaggedStart(*[FadeIn(m) for m, _ in t.nodes], lag_ratio=0.08), run_time=3)
            vo.wait_until("c")
            self.play(FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()

    def ambiguity(self):
        self.ask(r"$E \to E + E \mid E * E \mid \mathit{id}$. \\ Parse trees for $\mathit{id} + \mathit{id} * \mathit{id}$?",
                 [r"1", r"2", r"3"], 1,
                 say="With this grammar, how many parse trees does id plus id times id have?",
                 reveal="Two: one adds first, one multiplies first. The grammar is ambiguous.")
        c = load("cfg")
        head = label(r"Ambiguity: \ more than one tree", font_size=36).to_edge(UP, buff=0.3)
        gram = Text("E → E + E | E * E | id", font="DejaVu Sans Mono", font_size=24, color=CODE).next_to(head, DOWN,
                                                                                                   buff=0.3)
        t1 = tree(LEFT_TREE, dx=0.65, dy=0.62, font_size=19)
        t2 = tree(RIGHT_TREE, dx=0.65, dy=0.62, font_size=19)
        VGroup(t1, t2).arrange(RIGHT, buff=1.5).next_to(gram, DOWN, buff=0.45).shift(LEFT * 2.0)
        l1 = label(r"$(\mathrm{id} + \mathrm{id}) \times \mathrm{id}$", font_size=20, color=NO).next_to(t1, DOWN,
                                                                                                    buff=0.15)
        l2 = label(r"$\mathrm{id} + (\mathrm{id} \times \mathrm{id})$", font_size=20, color=YES).next_to(t2, DOWN,
                                                                                                     buff=0.15)
        rows = [[str(r["operands"]), f"{r['trees']:,}"] for r in c["catalan"] if r["operands"] in (2, 3, 4, 5, 6, 8,
                                                                                                10, 12)]
        tab = grid_table([r"operands", r"trees"], rows, [1.7, 1.7], row_h=0.38, font_size=18,
                         colors=[[GREY_A, NO]] * len(rows), mono_cols=()).to_edge(RIGHT, buff=0.5).shift(UP * 0.2)
        tl = label(r"counted by CYK \ (chapter 11): \ the Catalan numbers", font_size=18, color=GREY_B).next_to(
            tab, UP, buff=0.15)
        fix = label(rf"the layered $E$, $T$, $F$ grammar: \ exactly {c['unambiguous_trees']} tree, \ always",
                    font_size=21, color=YES).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "A simpler grammar for the same expressions would say: an expression is two expressions joined by plus "
            "or times, or an id. <bookmark mark='a'/> But then id plus id times id has two parse trees. In one, "
            "the addition is done first; in the other, the multiplication. Two trees, two meanings, two different "
            "answers. The grammar is ambiguous. <bookmark mark='b'/> And it gets worse quickly. With more "
            "operands, the number of trees grows like the Catalan numbers: fourteen for five operands, and over "
            "fifty-eight thousand for twelve. We counted them with the CYK algorithm of chapter eleven. <bookmark "
            "mark='c'/> The layered grammar with expressions, terms and factors describes the same strings with "
            "exactly one tree each. Removing ambiguity is part of designing a language."
        ) as vo:
            self.play(FadeIn(head), FadeIn(gram))
            vo.wait_until("a")
            self.play(FadeIn(t1), FadeIn(l1))
            self.play(FadeIn(t2), FadeIn(l2))
            vo.wait_until("b")
            self.play(FadeIn(tl), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            self.play(LaggedStart(*[FadeIn(VGroup(*tab.cells[r])) for r in range(1, len(tab.cells))], lag_ratio=0.2))
            vo.wait_until("c")
            self.play(FadeIn(fix))
        self.wait(0.3)
        self.clear_scene()

    def dangling(self):
        head = label(r"The dangling \texttt{else}", font_size=36).to_edge(UP, buff=0.3)
        src = Text("if c then if c then x else x", font="DejaVu Sans Mono", font_size=26, color=CODE).next_to(
            head, DOWN, buff=0.4)
        a = code(["if c then", "    if c then x", "    else x       # the inner if"], size=19, color=YES)
        b = code(["if c then", "    if c then x", "else x           # the outer if"], size=19, color=NO)
        VGroup(a, b).arrange(RIGHT, buff=1.5).next_to(src, DOWN, buff=0.5)
        two = label(r"two trees: \ CYK counts 2", font_size=20, color=NO).next_to(VGroup(a, b), DOWN, buff=0.3)
        fixes = VGroup(
            label("nearest-unmatched-if convention: express it by grammar design or parser resolution", font_size=20, color=GREY_A),
            label(r"the Pebble language: \ every branch is a \texttt{\{ block \}}, \ so the question never arises",
                  font_size=20, color=YES),
            label(r"and in general? \ ``Is this grammar ambiguous?'' \ is \textit{undecidable} \ (1962; \ Part 25)",
                  font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Here's a famous trap. <bookmark mark='a'/> If it rains, then if it's cold, stay in, else go out. "
            "Which if does the else belong to? <bookmark mark='b'/> This grammar allows both, and here are the "
            "two trees. <bookmark mark='c'/> Most languages say: the nearest one. That's an extra rule, because "
            "the grammar alone doesn't decide. <bookmark mark='d'/> Pebble makes you put braces round every "
            "branch, so the question never comes up. <bookmark mark='e'/> Can a program find out, for any grammar "
            "you give it, whether it's ambiguous? No. It has been proved that nothing can always tell. If you've "
            "looked and found no double meaning, that only means you haven't found one yet.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(src), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(a), FadeIn(b), FadeIn(two))
            for mk, f in zip('cde', fixes):
                vo.wait_until(mk)
                self.play(FadeIn(f, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()
