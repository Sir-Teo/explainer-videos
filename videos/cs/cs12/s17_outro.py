from __future__ import annotations

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from explainer.endscreen import end_screen
from explainer import storyboard as B
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, chips, code, load, region, tree)
from videos.cs.cs12.s03_regex import mod3_diagram


def lr_actions():
    acts = [a["action"][0] + (str(a["action"][1]) if a["action"][0] != "acc" else "") for a in load("lr")["trace"]]
    return ["  ".join(acts[k:k + 4]) for k in range(0, len(acts), 4)]


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        lx = load("lexer")
        head = label(rf"Part {PART}: \ Languages and Automata", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            "That's how a machine reads. Patterns of text turn into small machines, and back again. Some machines "
            "may guess, and taking the guessing away can cost two to the n states. Nothing finite can count "
            "brackets without limit, so we gave the machine a stack. Backtracking can take for ever where a "
            "little bookkeeping takes no time. Grammars turn a flat row of words into a tree, and we built "
            "parsers that start from the top, from the bottom, and from every middle. And now Pebble has a "
            "language of its own, and a parser that has read the Job."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (mod3_diagram(), r"automata", DATA),
                (Text("(0|1(01*0)*1)*", font="DejaVu Sans Mono", font_size=26, color=HEAD), r"Kleene's theorem", HEAD),
                (VGroup(*[Text(f"{x}[{y}{y}]{z}", font="DejaVu Sans Mono", font_size=18, color=NO) for x, y, z in (("a", "a", "aaabbbbb"), ("", "aa", "aaabbbbb"), ("aa", "a", "aabbbbb"))]).arrange(DOWN), r"the pumping lemma", NO),
                (chips(lx["sample_tokens"][:8], font_size=16, max_width=4), r"tokens", CTRL),
                (tree(("E", [("E", [("T", [("F", ["id"])])]), "+", ("T", [("T", [("F", ["id"])]), "*", ("F", ["id"])])]), dx=0.5, dy=0.45, font_size=15), r"grammars and parse trees", YES),
                (code(lr_actions(), size=18), r"LR parsing", FUNC),
            ], cols=3, vo=vo, marks=["small machines", "back again", "Nothing finite", "a flat row", "into a tree", "from the bottom"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"LL or LR: which decides after seeing the whole phrase?", r"LR, bottom-up"),
             (r"Why did the outage regex take so long?", r"Backtracking tried exponentially many splits")],
            narration="Last checkpoint. Which parser decides after seeing the whole phrase, LL or LR? And why did the outage "
                      "pattern take so long?",
            answers_narration="LR, bottom up. And the backtracking engine tried exponentially many ways to split the input.")

    def payoffs(self):
        card = payoff_card([
            (r"the syntax tree, \ compiled", [13]),
            (r"declare-before-use, \ types: \ beyond context-free", [14]),
            (r"CYK as dynamic programming", [19]),
            (r"string matching, \ suffix automata", [21]),
            (r"``is this grammar ambiguous?'' \ undecidable", [25]),
            (r"back-references, \ SETH", [26]),
            (r"tokenizing the web", [47]),
        ], font_size=24)
        with self.voiceover(
            "This comes back. Next, a compiler walks the tree that our parser builds. Then types take over where "
            "grammars stop. The table in CYK is an early taste of a method called dynamic programming, which gets "
            "its own film. And the puzzle behind the frontier chapter, and the class of hard problems it belongs "
            "to, are waiting further on."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"regex engines", "fixed supported patterns: input-linear automata engines; backtracking engines need resource bounds"),
            (r"ReDoS", r"never run an untrusted pattern on a backtracker; \ set timeouts"),
            (r"parser generators", r"bison, \ ANTLR \ (LL(*)), \ tree-sitter \ (incremental, \ for editors)"),
            (r"hand-written", "handwritten recursive descent often combines precedence parsing with semantic disambiguation"),
            (r"formats", r"JSON, \ YAML, \ protocol parsers: \ where security bugs live"),
        ])
        with self.voiceover(
            (
            
            "In practice, be careful with patterns. If strangers can send you text, use an engine whose time "
            "can't explode, or set a limit on how long it may run. If strangers can send you the pattern as well, "
            "be twice as careful. For reading a language, some people write a parser by hand, and others let a "
            "tool like bison or ANTLR build one. Your editor probably uses one called tree-sitter to colour your "
            "code as you type. And when the data comes from outside, remember that text which parses can still be "
            "nonsense."
        )
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Draw a DFA for binary numbers divisible by 5, \ and turn it into a regular expression by state "
            r"elimination.",
            r"Use the pumping lemma to show that $\{\, w \in \{a,b\}^* : w$ has as many $a$'s as $b$'s$\,\}$ is not "
            r"regular.",
            r"Show that $S \to S\,S \mid (\,S\,) \mid \varepsilon$ is ambiguous, \ and write an unambiguous grammar "
            r"for the same language.",
            r"Compute FIRST and FOLLOW for the grammar of problem 3's answer, \ and decide whether it is LL(1).",
            r"\textit{Build.} \ Add \texttt{for} loops and the operators \texttt{+=} and \texttt{++} to the Pebble "
            r"language: \ lexer, \ grammar, \ parser. \ Does the grammar stay LALR(1)?",
            "$\\bigstar$ \\textit{Investigate.} Reproduce one regex complexity result; state pattern type, matching task and model assumptions.",
        ], font_size=22)
        with self.voiceover(
            (
            
            "Here are six problems. Pause on any of them. In the fifth, you add for loops and two new operators "
            "to Pebble, and follow the change through the lexer, the grammar and the parser. The starred one goes "
            "to the edge of what's known about how fast patterns can be matched, and asks you to check what each "
            "result takes for granted."
        )
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        nxt = label(r"Next: \ Part 13, \ The Compiler", font_size=42).to_edge(UP, buff=0.6)
        flow = VGroup(region(2.4, 0.8, r"syntax tree", YES, font_size=22), region(2.6, 0.8, r"control-flow graph",
                                                                                 CTRL, font_size=20),
                      region(2.0, 0.8, r"SSA", DATA, font_size=22), region(2.6, 0.8, r"Pebble machine code", FUNC,
                                                                           font_size=20)).arrange(RIGHT, buff=0.5)
        arrows = VGroup(*[Arrow(flow[k].get_right(), flow[k + 1].get_left(), buff=0.08, color=GREY_B)
                          for k in range(3)])
        q = label(r"can a program write the Job's assembly better than we did by hand?", font_size=28,
                  color=HEAD).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            "Next time. The tree becomes a graph, the graph is optimized as a fixed point over lattices, registers "
            "are allocated by colouring, and out comes Pebble machine code: written by a program, for the first "
            "time in this series. Part 13, The Compiler."
        ):
            self.play(FadeIn(nxt), LaggedStart(*[FadeIn(f) for f in flow], lag_ratio=0.3), FadeIn(arrows))
            self.play(FadeIn(q))
        self.wait(0.5)
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Sipser, \textit{Introduction to the Theory of Computation}, ch. 1--2",
             r"Hopcroft, Motwani and Ullman, \textit{Introduction to Automata Theory, Languages, and Computation}",
             r"Aho, Lam, Sethi and Ullman, \textit{Compilers} (the Dragon Book), ch. 2--4",
             r"Grune and Jacobs, \textit{Parsing Techniques}; \ Nystrom, \textit{Crafting Interpreters}"],
            [r"Kleene, ``Representation of events in nerve nets and finite automata'' (1956)",
             r"Rabin and Scott, ``Finite automata and their decision problems'' (1959)",
             r"Thompson, ``Regular expression search algorithm'' (1968)",
             r"Chomsky, ``Three models for the description of language'' (1956)",
             r"Knuth, ``On the translation of languages from left to right'' (1965)",
             r"Earley, ``An efficient context-free parsing algorithm'' (1970)",
             r"Pratt, ``Top down operator precedence'' (1973)",
             r"Valiant, ``General context-free recognition in less than cubic time'' (1975)",
             r"Cox, ``Regular expression matching can be simple and fast'' (2007)",
             r"Backurs and Indyk, ``Which regular expression patterns are hard to match?'' (2016)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
