from __future__ import annotations

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs58.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load, mono
from explainer.industry import draw as D
from explainer import storyboard as B


class Hook(WatchScene):
    def construct(self):
        self.tidy()
        self.three()
        self.title(PART)

    def tidy(self):
        with self.voiceover(
            "You tidy up a piece of code. You rename things, you move things, you make it half as long. <bookmark "
            "mark='a'/> You run the tests, and they pass. <bookmark mark='b'/> Is it still the same program? "
            "<bookmark mark='c'/> The tests tried a few hundred inputs. There are more inputs than atoms in the "
            "universe, and nobody has tried those. <bookmark mark='d'/> To say that two programs are the same, "
            "you first have to say what a program means. That turns out to have three different answers."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("code_page > snip"), r"tidy it, shorten it"),
                B.Panel(picture("code_page > clipboard"), r"the tests pass"),
                B.Panel(picture("two_docs > ?"), r"is it still the same program?"),
                B.Panel(picture("dice > star*9"), r"nobody tried the rest"),
                B.Panel(picture("code_page > speech"), r"what does a program mean?"),
            ])
        self.clear_scene()

    def three(self):
        f = load("fact")
        k = load("kleene")["rows"]
        head = label(r"Three meanings of one program", font_size=36).to_edge(UP, buff=0.3)
        prog = mono("fact n = if n = 0 then 1 else n * fact (n - 1)", size=22, color=WHITE).next_to(head, DOWN,
                                                                                                   buff=0.4)
        col = VGroup()
        steps = VGroup(*[mono(t if len(t) < 34 else t[:31] + "...", size=14, color=GREY_A) for t in
                         [s.replace("(fix fact n -> (if (n = 0) then 1 else (n * (fact (n - 1)))))", "fact")
                          for s in f["trace"][-7:]]]).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        b1 = VGroup(label(r"as steps", font_size=24, color=HEAD), steps).arrange(DOWN, buff=0.25)
        chain = VGroup(*[mono("  ".join("." if v is None else str(v) for v in r["table"][:7]), size=16, color=GREY_A)
                         for r in k[:7]]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        b2 = VGroup(label(r"as a limit", font_size=24, color=YES), chain,
                    label(r"$\bot \sqsubseteq F(\bot) \sqsubseteq F^2(\bot) \sqsubseteq \cdots$", font_size=22,
                          color=YES)).arrange(DOWN, buff=0.25)
        laws = VGroup(MathTex(r"\mathit{fact}\,0 = 1", font_size=30), MathTex(
            r"\mathit{fact}\,(n+1) = (n+1)\cdot \mathit{fact}\,n", font_size=30),
            MathTex(r"\{n \ge 0\}\ \mathit{fact}\,n\ \{r = n!\}", font_size=30)).arrange(DOWN, buff=0.25)
        b3 = VGroup(label(r"as laws", font_size=24, color=DATA), laws).arrange(DOWN, buff=0.25)
        col = VGroup(b1, b2, b3).arrange(RIGHT, buff=0.6, aligned_edge=UP).next_to(prog, DOWN, buff=0.5)
        if col.width > 13.2:
            col.width = 13.2
        foot = note(rf"steps: \ our small-step interpreter, \ {f['steps']} steps for fact 3; \ the limit: \ the "
                    r"Kleene chain of the factorial functional", font_size=16).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "What does a program mean? Here is factorial, and three different answers. <bookmark mark='a'/> First, "
            f"as steps: the meaning is what a machine does with it. Our interpreter rewrites fact of three in "
            f"{f['steps']} small steps, down to six. <bookmark mark='b'/> Second, as a mathematical object: the "
            "meaning is a function, the limit of a chain of approximations. The first knows nothing, the next knows "
            "factorial of zero, the next of zero and one, and the limit is factorial itself. <bookmark mark='c'/> "
            "Third, as laws: the meaning is what can be proved about it, equations and Hoare triples. "
            "<bookmark mark='d'/> These are operational, denotational and axiomatic semantics, and the deep results "
            "of this part say when they agree."
        ) as vo:
            B.meanwhile(self, vo, "a", B.pair(B.pic("code_page"), B.arrow(), B.say_("?", HEAD), h=2.4, w=2.6),
                        r"one program, three answers", HEAD, also=(FadeIn(head), FadeIn(prog),))
            self.play(FadeIn(b1[0]), LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.2), run_time=2)
            vo.wait_until("b")
            self.play(FadeIn(b2[0]), LaggedStart(*[FadeIn(r) for r in chain], lag_ratio=0.25), FadeIn(b2[2]),
                      run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(b3))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()

_ = (BG, DATA, KERN, LAM, NO, YES)
