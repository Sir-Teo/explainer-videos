from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, load, mono


class Hook(WatchScene):
    def construct(self):
        self.job()
        self.numbers()
        self.preview()
        self.title(PART)

    def job(self):
        h = load("hook")
        head = label(r"The Job, \ with no types written down", font_size=34).to_edge(UP, buff=0.3)
        src = h["source"]
        k = next(i for i, l in enumerate(src) if l.startswith("let rec bump"))
        excerpt = src[k:k + 6] + [""] + [l for l in src if l.startswith("let rec count")] + [""] + \
            [l for l in src if l.startswith("let job")]
        prog = code(excerpt, size=17, color=CODE).to_edge(LEFT, buff=0.5).shift(UP * 0.6)
        tl = label(r"the Job in the $\lambda$-core: \ functions, \ lists, \ pairs", font_size=19,
                   color=GREY_B).next_to(prog, UP, buff=0.15).align_to(prog, LEFT)
        types = VGroup(*[VGroup(mono(n, 17, WHITE), mono(": " + t, 17, YES)).arrange(RIGHT, buff=0.15)
                         for n, t in h["types"] if n in ("lower", "words", "bump", "count", "insert", "take",
                                                         "job")]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        types.to_edge(DOWN, buff=0.45).to_edge(LEFT, buff=0.5)
        ty_l = label(r"every type, \ inferred", font_size=21, color=YES).next_to(types, UP, buff=0.15).align_to(
            types, LEFT)
        poly = label(r"$'a$: \ \textit{any} type \ --- \ \texttt{bump} works for words, \ numbers, \ anything with "
                     r"$=$", font_size=19, color=HEAD).next_to(ty_l, RIGHT, buff=0.8)
        with self.voiceover(
            "Here is the Job once more, written in a new language: the lambda core, which this part builds. It has "
            "functions, lists and pairs, and nothing else worth mentioning. <bookmark mark='a'/> Notice what is "
            "missing. There is not one type annotation. bump adds one to a word's count in the table, count runs "
            "over all the words, and job puts the pieces together. <bookmark mark='b'/> Yet the compiler knows "
            "the type of every function. It worked them out by itself, in a few hundred tiny steps. <bookmark "
            "mark='c'/> And some of these types contain a variable, written tick a. bump works for words, but it "
            "would work just as well for numbers, or for anything that can be compared for equality. The machine "
            "discovered that too."
        ) as vo:
            self.play(FadeIn(head), FadeIn(prog), FadeIn(tl))
            vo.wait_until("a")
            self.play(Indicate(prog[:6], color=HEAD))
            vo.wait_until("b")
            self.play(FadeIn(ty_l), LaggedStart(*[FadeIn(t, shift=RIGHT * 0.1) for t in types], lag_ratio=0.25),
                      run_time=3)
            vo.wait_until("c")
            self.play(FadeIn(poly), Indicate(types[2], color=HEAD))
        self.wait(0.3)
        self.clear_scene()

    def numbers(self):
        h = load("hook")
        head = label(r"And underneath: \ not even numbers", font_size=34).to_edge(UP, buff=0.3)
        steps = VGroup(*[mono(s.replace("\\", "λ"), 17, CODE if k < len(h["plus"]) - 1 else YES) for k, s in enumerate(h["plus"])])
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(head, DOWN, buff=0.5)
        if steps.width > 13:
            steps.scale_to_fit_width(13)
        arrows = VGroup(*[MathTex(r"\to_\beta", font_size=24, color=GREY_B).next_to(s, LEFT, buff=0.2)
                          for s in steps[1:]])
        cap = VGroup(
            label(r"$2 + 3$, \ written with functions alone", font_size=22, color=GREY_A),
            label(rf"{len(h['plus']) - 1} steps of one rule, \ and the answer is the numeral 5: \ apply $f$ five "
                  r"times", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.45)
        with self.voiceover("And underneath the lambda core there is something even smaller. <bookmark mark='a'/> Here is two plus three, written with functions and nothing else: no numbers, no addition, only functions applied to functions. <bookmark mark='b'/> One rule, applied again and again, rewrites it, <bookmark mark='c'/> until it stops. And the result is the number five, or rather, a function that applies f to x five times. Alonzo Church found in the nineteen thirties that this one rule is enough to compute anything that can be computed. Part 1 met his lambda calculus; this part takes it seriously.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(steps[0]), FadeIn(cap[0]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            # Fit the intermediate reductions before the spoken result cue.
            step_time = min(0.7, max(0.05, vo.mark_time('c') - vo.elapsed() - 0.1) / max(1, len(steps) - 2))
            for s, a in zip(steps[1:-1], arrows[:-1]):
                self.play(FadeIn(s), FadeIn(a), run_time=step_time)
            vo.wait_until('c')
            self.play(FadeIn(steps[-1]), FadeIn(arrows[-1]), FadeIn(cap[1]))
        self.wait(0.3)
        self.clear_scene()

    def preview(self):
        with self.voiceover(
            (
            "Here is the route through the lesson. <bookmark mark='a'/> Build numbers, booleans, lists and "
            "recursion from functions in the pure untyped calculus. <bookmark mark='b'/> Compare full reduction "
            "with weak evaluation: strategies can differ in termination and cost, while beta normal forms remain "
            "unique when they exist. <bookmark mark='c'/> Add a specific simple type system and prove progress "
            "and preservation for its closed programs. <bookmark mark='d'/> Infer principal types in a small ML "
            "core, then examine which richer features change those guarantees. <bookmark mark='e'/> Finally, read "
            "types as propositions and terms as evidence in a stated logical calculus. Keeping the model visible "
            "lets these connections explain one another without promising the same theorem for every programming "
            "language."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(pix.math(r"\lambda", LAM, 380), r"the route through this part", HEAD),
                B.Panel(B.row(pix.math(r"\lambda", LAM, 220), B.arrow(), *[pix.box(t, LAM, 50) for t in (r"0, 1, 2", r"true", r"[1, 2, 3]")], buff=0.5), r"numbers, truth, lists: from functions alone", LAM),
                B.Panel(pix.graph({"a": (0, 0), "b": (2.2, 1.1), "c": (2.2, -1.1), "d": (4.4, 0)}, ["ab", "ac", "bd", "cd"], directed=True, names={k: "" for k in "abcd"}, colors={"d": YES}, r=0.42), r"many orders of evaluation, one answer", CTRL),
                B.Panel(B.row(pix.math(r"\vdash t : T", YES, 150), B.pic("shield_check", 2.4), buff=0.9), r"well-typed programs cannot go wrong", YES),
                B.Panel(B.row(pix.math(r"\lambda x.\,\lambda y.\,x", DATA, 96), B.arrow(), pix.math(r"\alpha \to \beta \to \alpha", HEAD, 96), buff=0.6), r"types that nobody wrote", DATA),
                B.Panel(pix.over(B.row(pix.box(r"type", HEAD, 60, w=2.6), label("=", font_size=90), pix.box(r"theorem", HEAD, 60, w=3.2), buff=0.6), B.row(pix.box(r"program", YES, 60, w=2.6), label("=", font_size=90), pix.box(r"proof", YES, 60, w=3.2), buff=0.6)), r"types as propositions", HEAD),
            ])
        self.clear_scene()

