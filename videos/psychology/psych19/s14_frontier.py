from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych19.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.board()
        self.budget()
        self.codes()

    def card(self):
        card = chapter_card(13, r"Frontier: \ what is the limit for?", r"Is a small working memory a flaw, \ or a design?",
                            lit={2012: r"Sims et al.", 2018: r"van den Berg \& Ma"}, part=PART, scale=("mind", "brain"),
                            marr=("what", "how"))
        with self.voiceover("Chapter thirteen. Frontier: what is the limit for?"):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def board(self):
        with self.voiceover(
            "Where the field stands. <bookmark mark='a'/> Settled: a brief, large visual store feeds a small "
            "workspace. Most short-term forgetting is interference, not decay. Without rehearsal people hold about "
            "three or four items. Precision falls continuously as more is held. And practice on memory tasks does "
            "not transfer far. <bookmark mark='b'/> Open: whether the limit has slots at all, or variable precision "
            "with a few slots. Whether items are held in firing, in silent synapses, or both. Whether the executive "
            "is one thing. And the deepest question: why is the workspace so small?"
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.pic("slots"), r"where the field stands"),
                B.Panel(B.pair(B.pic("slots"), B.pic("shield_check")), r"settled: three or four items, blurred by each other"),
                B.Panel(B.pair(B.pic("slots"), B.pic("cloud_head")), r"open: slots or blur, and why so small?"),
            ])
        self.clear_scene()

    def budget(self):
        d = load("budget")
        head = heading(r"A fixed budget of information, \ shared out")
        A = axes([0, 8], [0, 90], x_length=6.4, y_length=3.6, xticks=[1, 2, 4, 6, 8], yticks=[0, 30, 60, 90],
                 xlabel=r"squares held", ylabel=r"error s.d., \ degrees", center=[-2.7, 0.45, 0], font_size=18)
        ax = A.ax
        pts = scatter(ax, d["N"], d["sd"], DATA, 0.09, 1)
        c = curve_in(ax, d["n"], d["fit"], MODEL, 4)
        eq = MathTex(r"\sigma_N = \sigma_1\,2^{\,R - R/N}", font_size=40, color=MODEL).move_to([3.6, 2.2, 0])
        rows = rows_of([
            (r"rate-distortion theory: \ each extra bit halves a Gaussian memory's error", WHITE),
            (rf"share $R$ bits among $N$ items: \ fitted, \ $R$ = {d['bits']:.1f} bits, \ "
             rf"$\sigma_1$ = {d['sd1']:.0f}$^\circ$", MODEL),
            (r"the open data's spreads, \ one per set size, \ fall near the curve", DATA),
            (r"the limit as an optimum: \ spend precision where it pays, \ given a cost of information", EXEC),
            (r"Sims, \ Jacobs and Knill, \ 2012; \ van den Berg and Ma, \ 2018: \ Part 58", GREY_A),
        ], 5.4, 22, 0.3).move_to([3.85, -0.4, 0])
        ptag = psyche_tag(r"\texttt{wm.budget\_sd}: \ least squares on log s.d.")
        tag = published_tag(archive.BAYS_2009.cite)
        with self.voiceover(
            "One answer treats the limit not as a flaw but as a budget. <bookmark mark='a'/> Information theory's "
            "rate-distortion result says that for a Gaussian quantity, each extra bit spent on encoding halves the "
            "error's standard deviation. <bookmark mark='b'/> Suppose working memory has a fixed number of bits, "
            f"shared equally among the items. Fitted to the Bays data, the budget is about {d['bits']:.1f} bits, and "
            f"one item alone is held to about {d['sd1']:.0f} degrees. <bookmark mark='c'/> The four observed "
            "spreads fall near the curve, with only two parameters for four set sizes. <bookmark mark='d'/> Go one "
            "step further and make the budget itself a choice: information costs metabolic energy, so a rational "
            "system spends precision where it pays, and fewer bits when the reward for accuracy is small. "
            "<bookmark mark='e'/> Chris Sims, Robert Jacobs and David Knill proposed working memory as such an "
            "efficient channel in 2012, and van den Berg and Ma's resource-rational model of 2018 derived the set-size "
            "effect itself as an optimum. That idea, the brain as an efficient code, is Part 58."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(pts))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(eq), Create(c), FadeIn(rows[1]), FadeIn(ptag), run_time=1.5)
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), Indicate(pts, color=DATA))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
            vo.wait_until("e")
            self.play(FadeIn(rows[4]))
        self.clear_scene()

    def codes(self):
        with self.voiceover(
            "Three threads to follow from here. <bookmark mark='a'/> Many researchers now distinguish a focus of "
            "attention, perhaps a single item held in an especially active state, from a wider set of items held "
            "more quietly, which may be the silent synapses of chapter eight. <bookmark mark='b'/> In 2018 Klaus "
            "Oberauer and a large group of colleagues published a list of benchmark findings that any model of "
            "working memory should explain, an attempt to turn a field of rival boxes into a field of tested "
            "theories. <bookmark mark='c'/> Some argue that working memory is not a separate store at all, but the "
            "currently activated part of long-term memory, which is where Part 20 picks up. <bookmark mark='d'/> And "
            "the machines of Part 60 are a strange contrast. A language model attends over a context of thousands "
            "of words with no small workspace at all. <bookmark mark='e'/> Whether our four items are a limitation "
            "to engineer around, or a constraint that forces compression and abstraction, is one of the questions "
            "that part takes up."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.say_(r"3", "#5AC8FA"), B.pic("links"), h=2.6, w=3.6, buff=0.7), r"three threads to follow"),
                B.Panel(B.row(B.named(B.pair(B.pic("target")), r"one in focus", size=40), B.named(B.pair(B.pic("tiles")), r"others, quietly", size=40), buff=0.9), r"a focus, and a wider set"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("two_docs"), h=2.6, w=3.6, buff=0.7), r"2018: a list any theory must explain"),
                B.Panel(B.pair(B.pic("brain"), D.bookshelf(2.4), h=2.6, w=3.6, buff=0.7), r"or simply long-term memory, switched on"),
                B.Panel(B.pair(B.pic("robot_head"), D.bookshelf(2.4), h=2.6, w=3.6, buff=0.7), r"a language model holds thousands of words"),
                B.Panel(B.pair(B.say_(r"4", "#48D6C8"), B.say_("?", "#48D6C8"), B.pic("light_bulb"), h=2.2, w=3.0, buff=0.6), r"a limit, or what forces us to abstract?"),
            ])
        self.clear_scene()
