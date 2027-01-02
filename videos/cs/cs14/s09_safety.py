from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, bar_chart, load, mono


class Safety(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.statement()
        self.progress()
        self.preservation()
        self.checked()

    def way_in(self):
        with self.voiceover(
            "Put a bishop on a white square of a chessboard, and go and make some tea. <bookmark mark='a'/> You "
            "haven't seen a single move. <bookmark mark='b'/> But you know this: the bishop is on a white square. "
            "It started on one, and every move it may make ends on another. <bookmark mark='c'/> So you can be "
            "sure of something for ever, after checking just two things."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.grid(('0101', '1010', '0101', '1010'), on='#3A465E', off='#E8ECF2', side=0.72, buff=0.0), B.pic('teacup', 2.0), buff=0.9), r"a bishop on white"),
                B.Panel(B.pic('eye_crossed', 2.8), r"you haven't seen a move"),
                B.Panel(B.row(B.say_(r'white', '#FFFFFF', 110), B.arrow(), B.say_(r'white', '#FFFFFF', 110), B.arrow(), B.say_(r'white', '#FFFFFF', 110), buff=0.5), r"every move ends on white"),
                B.Panel(B.row(B.say_(r'start', '#5AC8FA', 110), B.say_(r'+', '#FFFFFF', 110), B.say_(r'step', '#FFD166', 110), B.say_(r'$=$', '#FFFFFF', 110), B.say_(r'always', '#4CD98A', 110), buff=0.45), r"two checks, and it's certain"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Well-typed programs cannot go wrong", r"What exactly does a type promise?", lit=(1978,), extra=((1978, r"Lamport's clocks; \ Milner's slogan"),), part=PART, said="Chapter eight. Well-typed programs cannot go wrong.")

    def statement(self):
        self.wrong_idea(r"Types are annotations \\ for the programmer's benefit",
                        r"A sound type system is a theorem: \\ well-typed programs don't go wrong",
                        narration="It's common to see types as documentation: notes that help programmers read code.",
                        right_narration="In a sound language they're far more: a theorem guarantees that well-typed programs "
                                        "never get stuck.")
        self.clear_scene()
        self.ask(r"A well-typed program in the simply typed core. \\ Can it get stuck?", [r"yes", r"no"], 1,
                 say="Can a well-typed program in the simply typed core ever get stuck?",
                 reveal="No. Progress and preservation together say it never goes wrong.")
        head = label(r"Safety \ $=$ \ progress \ $+$ \ preservation", font_size=36).to_edge(UP, buff=0.3)
        prog = VGroup(label(r"\textbf{Progress}", font_size=26, color=YES),
                      MathTex(r"\vdash t : T \;\implies\; t \text{ is a value, \ or } t \to t' \text{ for some } t'",
                              font_size=32)).arrange(DOWN, buff=0.15)
        pres = VGroup(label(r"\textbf{Preservation}", font_size=26, color=DATA),
                      MathTex(r"\vdash t : T \;\text{ and }\; t \to t' \;\implies\; \vdash t' : T", font_size=32)).arrange(
            DOWN, buff=0.15)
        VGroup(prog, pres).arrange(DOWN, buff=0.6).next_to(head, DOWN, buff=0.6)
        chain = MathTex(r"t_0 \to t_1 \to t_2 \to \cdots", font_size=38).next_to(pres, DOWN, buff=0.6)
        ch_l = label(r"every term along the way has type $T$ \ (preservation), \ so it is never stuck \ (progress)",
                     font_size=22, color=HEAD).next_to(chain, DOWN, buff=0.25)
        with self.voiceover("Milner's slogan is a theorem with two halves. <bookmark mark='a'/> Progress: a closed well-typed term is either a value, a finished answer, or it can take a step. It is never stuck. <bookmark mark='b'/> Preservation: if a well-typed term takes a step, the result has the same type. <bookmark mark='c'/> Put them together along any run of the program. Each term has type T, by preservation, so each one is either an answer or can step again, by progress. A well-typed program never reaches a stuck state.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(prog), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(pres))
            vo.wait_until('c')
            self.play(Write(chain), FadeIn(ch_l))
        self.wait(0.3)
        self.clear_scene()

    def progress(self):
        with self.voiceover("The proofs go by induction on the typing derivation, one case per rule. Here is the interesting case of progress. <bookmark mark='a'/> The term is an application, f of a, where f has type A to B and a has type A. <bookmark mark='b'/> By induction, f is a value or can step. If it can step, so can f of a. <bookmark mark='c'/> If f is a value, then because its type is an arrow, it must be a lambda: the only values of function type are functions. This little lemma, canonical forms, is where the types do their work. <bookmark mark='d'/> Then the argument is a value or can step, and if it is a value, the whole term is a redex. <bookmark mark='e'/> For an if, the condition is either a step away or a value of type bool, which can only be true or false. In every case, the types say which values can appear in which positions, and no stuck combination survives.") as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(pix.over(pix.math(r"\vdash t : T", YES, 130), pix.versus(pix.box(r"$t$ is a value", YES, 56), pix.box(r"$t$ takes a step", DATA, 56)), buff=0.7), r"progress: prove it, one rule at a time", HEAD),
                B.Panel(pix.math((("f", FUNC), ("\\;", WHITE), ("a", DATA), ("\\qquad f : ", GREY_A), ("A \\to B", FUNC), (",\\;\\; a : ", GREY_A), ("A", DATA)), 100), r"the interesting case: a call", WHITE),
                B.Panel(B.row(pix.math(r"f\,a", FUNC, 140), B.arrow(1.4), pix.math(r"f'\,a", FUNC, 140), buff=0.7), r"if $f$ can step, so can $f\,a$", DATA),
                B.Panel(B.row(pix.math(r"f : A \to B", FUNC, 120), B.arrow(), pix.math(r"\lambda x.\,t", LAM, 140), buff=0.7), r"a value of function type must be a $\lambda$", HEAD),
                B.Panel(B.row(pix.math(r"(\lambda x.\,t)\;a", LAM, 120), B.arrow(1.4), pix.math(r"t[x := a]", YES, 120), buff=0.6), r"then $a$ steps, or the whole call does", YES),
                B.Panel(B.row(pix.math(r"\mathsf{if}\;c", CTRL, 120), B.arrow(), pix.over(pix.box(r"true", YES, 54, w=2.2), pix.box(r"false", NO, 54, w=2.2), pix.box(r"a step", DATA, 54, w=2.2), buff=0.22), buff=0.7), r"every case moves on: nothing gets stuck", HEAD),
            ])
        self.clear_scene()

    def preservation(self):
        with self.voiceover(
            "Preservation rests on one lemma. <bookmark mark='a'/> The only step that changes a term's shape much "
            "is beta reduction, which substitutes an argument for a parameter. <bookmark mark='b'/> When we typed "
            "the redex, we typed the body t assuming x is an A, and we typed the argument s as an A. <bookmark "
            "mark='c'/> The substitution lemma says that putting a real A where an A was assumed leaves the "
            "body's type unchanged. It is proved, in turn, by induction on the derivation of t. With it, "
            "preservation follows case by case."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.math(r"t : T", DATA, 120), B.arrow(1.4), pix.math(r"t' : T", DATA, 120), buff=0.7), r"preservation: a step keeps the type", HEAD),
                B.Panel(B.row(pix.math(r"(\lambda x{:}A.\,t)\;s", LAM, 110), B.arrow(1.2), pix.math(r"t[x := s]", YES, 110), buff=0.6), r"the one step that changes much", LAM),
                B.Panel(pix.lines((r"x{:}A \vdash t : B", LAM), (r"\vdash s : A", DATA), size=120, buff=0.6), r"what typing the redex already told us", GREY_A),
                B.Panel(B.row(VGroup(q := RoundedRectangle(corner_radius=0.2, width=4.4, height=2.4, stroke_width=6, stroke_color=YES), pix.box("$A$", DATA, 70, w=1.4, h=1.4).move_to(q)), label(r": $B$", font_size=130, color=YES), buff=0.4), r"a real $A$ where an $A$ was assumed: still $B$", YES),
            ])
        self.clear_scene()

    def checked(self):
        s = load("safety")
        head = label(r"Both theorems, \ checked on random programs", font_size=34).to_edge(UP, buff=0.3)
        h = s["hist"]
        vals = [c for k, c in h if k >= 1]
        names = [str(k) if k % 10 == 0 else " " for k, c in h if k >= 1]
        ch = bar_chart(vals, names, [DATA] * len(vals), height=2.8, bar_w=0.12, gap=0.03, fmt_=lambda v: " ",
                       font_size=16)
        ch.remove(ch.vals)
        ch.move_to(LEFT * 3.3 + DOWN * 0.4)
        zero = label(rf"(plus {h[0][1]:,} terms that were values already: \ 0 steps)", font_size=16,
                     color=GREY_B).next_to(ch, UP, buff=0.3)
        ch.add(zero)
        xl = label(r"steps to finish", font_size=17, color=GREY_B).next_to(ch, DOWN, buff=0.4)
        side = VGroup(
            label(rf"{s['terms']:,} random closed well-typed terms", font_size=22, color=WHITE),
            label(rf"{s['steps_checked']:,} steps: \ after each one, \ the type re-checked", font_size=22,
                  color=DATA),
            label(r"never stuck; \ type never changed", font_size=24, color=YES),
            label(rf"every one finished: \ at most {s['max_steps']} steps", font_size=22, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.5).shift(UP * 0.3)
        note = label("finite regression samples support an implementation check; the theorem needs a proof", font_size=19,
                     color=GREY_B).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "The proof is about the rules. Did we program them correctly? <bookmark mark='a'/> We made five "
            "thousand terms at random, every one of them with a proper type. <bookmark mark='b'/> They all "
            "finished, after fifty thousand five hundred and sixteen steps altogether, and we checked the type "
            "after each single step. <bookmark mark='c'/> Nothing got stuck, and no type ever changed. <bookmark "
            "mark='d'/> The longest took forty-seven steps. Another sample might take longer. But would some term "
            "go on for ever? That's the next chapter.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(side[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(side[1]), FadeIn(ch), FadeIn(xl))
            vo.wait_until('c')
            self.play(FadeIn(side[2]))
            vo.wait_until('d')
            self.play(FadeIn(side[3]), FadeIn(note))
        self.wait(0.3)
        self.clear_scene()
