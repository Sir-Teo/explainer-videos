from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, load, mono


class Hook(WatchScene):
    def construct(self):
        self.nothing()
        self.numbers()
        self.job()
        self.title(PART)

    def nothing(self):
        with self.voiceover(
            "Take away the numbers. Take away plus and minus, true and false, loops, lists and memory. <bookmark "
            "mark='a'/> Keep one thing: functions. A function takes a function, and gives back a function. There "
            "is nothing else to give it. <bookmark mark='b'/> What could you still compute? <bookmark mark='c'/> "
            "The answer is everything that any computer can. It was known in the 1930s, before there was a "
            "computer to try it on."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[B.crossed(pix.math(x, c, 130)) for x, c in ((r'7', DATA), (r'+', CTRL), (r'\text{true}', YES))], buff=1.0), r"no numbers, no plus, no true"),
                B.Panel(B.row(pix.box(r'$f$', DATA, 90, 2, 1.6), B.arrow(), pix.box(r'$\lambda$', HEAD, 110, 2.4, 2), B.arrow(), pix.box(r'$g$', YES, 90, 2, 1.6), buff=0.5), r"functions in, functions out"),
                B.Panel(picture("lambda > ?"), r"what is left?"),
                B.Panel(picture("lambda = chip"), r"everything a computer can do"),
            ])
        self.clear_scene()

    def job(self):
        h = load("hook")
        head = label(r"A word counter, \ with no types written down", font_size=34).to_edge(UP, buff=0.3)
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
            
            "Now build a real language on top of that idea. This is a program that counts the words in a book, "
            "and it has functions, lists and pairs, and nothing else worth mentioning. <bookmark mark='a'/> "
            "Notice what is missing. Nowhere does it say what kind of thing anything is. <bookmark mark='b'/> Yet "
            "the compiler knows the type of every function. It worked them out by itself, in a few hundred tiny "
            "steps. <bookmark mark='c'/> And some of these types contain a variable, written tick a. bump, the "
            "part that adds one to a count, works for words, but it would work just as well for numbers, or for "
            "anything that can be compared for equality. The machine discovered that too."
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
        head = label(r"Two plus three, \ with no numbers", font_size=34).to_edge(UP, buff=0.3)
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
        with self.voiceover(
            "Start with the numbers. <bookmark mark='a'/> Here is two plus three, written with functions and "
            "nothing else. <bookmark mark='b'/> One rule, applied again and again, rewrites it, <bookmark "
            "mark='c'/> until it stops. And the result is the number five, or rather, a function that applies f "
            "to x five times. Alonzo Church found in the nineteen thirties that this one rule is enough to "
            "compute anything that can be computed.") as vo:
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
