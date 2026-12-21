from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ54.common import *  # noqa: F403


class Identify(VoiceoverScene):
    def construct(self):
        card(self, 8, r"Identification", r"What in the data pins down what in the model?",
             "Chapter eight. Identification.", lit={1949: r"Koopmans", 2017: r"Andrews, Gentzkow and Shapiro"},
             scale=("household",), horizon=("a century",))
        self.idea()
        self.bars()
        self.fragile()

    def idea(self):
        tag = published_tag(r"Koopmans (1949); \ Andrews, \ Gentzkow and Shapiro, \ QJE 132(4) (2017)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "Behind every estimate is a question that has nothing to do with sample size. <bookmark mark='a'/> A "
            "parameter is identified if, with unlimited data, only one value of it would fit. Tjalling Koopmans "
            "and the Cowles Commission put the question at the centre of econometrics from 1949. "
            "<bookmark mark='b'/> The Play it showed a weak case: four facts that leave a whole line of values almost "
            "equally good. <bookmark mark='c'/> Rust's buses showed another: the discount factor barely moves the "
            "likelihood. <bookmark mark='d'/> What identifies a parameter is variation in the data that moves its "
            "footprint and not the others'. <bookmark mark='e'/> And in practice the useful question is: which "
            "moments is this estimate leaning on? Isaiah Andrews, Matthew Gentzkow and Jesse Shapiro answered it "
            "with one matrix, built from the same pieces as the standard errors. It says how far each estimate "
            "moves when each moment moves a little."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.crossed(B.many(lambda j: Dot(radius=0.09, color=DATA), 60, 12, 0.14)), label("?", font_size=170, color=E.ACCENT), buff=1.0), r"a question more data can't answer", E.ACCENT),
                B.Panel(VGroup(B.plot((lambda x: 0.1 + 0.8 * 2.72 ** (-40 * (x - 0.5) ** 2), EST)), Dot([3.3, 0.9 * 3.5, 0], radius=0.16, color=WHITE)), r"identified: only one value would fit", EST),
                B.Panel(B.plot((lambda x: 0.8 - 0.25 * (abs(x - 0.5) * 2) ** 8, ERR)), r"the Play it: a whole line fits as well (schematic)", ERR),
                B.Panel(B.row(D.wrench(2.0), B.named(B.say_(r"$\beta$", PATIENCE, 170), r"barely matters", GREY_A, 44), buff=1.2), r"Rust's buses: the discount factor hardly shows", PATIENCE),
                B.Panel(B.row(B.named(B.bars([(1, "", "", DATA), (2.4, "", "", CAUTION), (1.1, "", "", DATA)], height=1.9, width=0.6, buff=0.25), r"moves with this one", CAUTION, 42), B.named(B.bars([(2.2, "", "", PATIENCE), (1, "", "", DATA), (1, "", "", DATA)], height=1.9, width=0.6, buff=0.25), r"moves with the other", PATIENCE, 42), buff=1.8, edge=DOWN), r"each needs a footprint of its own (schematic)", DATA),
                B.Panel(B.row(B.pic("scatter", 2.0), B.arrow(), B.table_(w=3.0, h=2.0), B.arrow(), B.say_(r"$\hat\theta$", EST, 150), buff=0.6), r"one matrix: which facts is it leaning on?", EST),
            ], tag=tag)
        self.clear_scene()

    def bars(self):
        L = load("lifecycle")
        lam = np.array(L["Lambda"])[1]
        d = np.array(L["data"])
        eff = lam * 0.01 * d
        n = len(eff)
        ax = plane([-0.7, n - 0.3], [-6.5, 4.5], center=LEFT * 1.3 + DOWN * 0.1, x_length=9.4, y_length=4.8,
                   xticks=[], yticks=[-6, -4, -2, 0, 2, 4], ylabel=r"change in $\hat\gamma$",
                   yfmt=lambda v: f"{v:+.0f}".replace("-", "{-}") if v else "0", font_size=14)
        zero = DashedLine(ax.ax.c2p(-0.7, 0), ax.ax.c2p(n - 0.3, 0), color=GREY_D, stroke_width=1.2)
        ages = L["ages"]
        bars = VGroup()
        labs = VGroup()
        for k, v in enumerate(eff):
            col = DATA if k < 10 else CAUTION
            p0, p1 = ax.ax.c2p(k - 0.35, 0), ax.ax.c2p(k + 0.35, v)
            h = p1[1] - p0[1]
            r = Rectangle(width=p1[0] - p0[0], height=max(abs(h), 0.01), fill_color=col, fill_opacity=0.85,
                          stroke_width=0).move_to(((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0))
            bars.add(r)
            age = ages[k] if k < 10 else ages[k - 6]
            labs.add(label(f"{age - 2.5:.0f}", font_size=12, color=col).next_to(ax.ax.c2p(k, -6.5), DOWN,
                                                                                buff=0.12))
        key = VGroup(label(r"blue: \ consumption at each age", font_size=18, color=DATA),
                     label(r"pink: \ wealth at each age", font_size=18, color=CAUTION)).arrange(
            RIGHT, buff=0.6).to_edge(UP, buff=0.5)
        side = VGroup(
            label(r"each bar: \ if this one \\ fact in the data were \\ 1\% higher", font_size=18, color=WHITE),
            label(rf"the standard error \\ of $\hat\gamma$: \ {L['se'][1]:.2f}", font_size=18, color=THEORY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.3)
        tag = island_tag(r"simulated: \ the Island's households", corner=DR, font_size=13)
        with self.voiceover(
            "Here it is for caution, in the Island's life-cycle estimate. <bookmark mark='a'/> Each bar is one of "
            "the sixteen facts: consumption at ten ages in blue, wealth at six in pink. Its height is how far the "
            "estimate of caution would move if that one fact in the data were one percent higher. "
            f"<bookmark mark='b'/> The standard error of the estimate is {L['se'][1]:.2f}. <bookmark mark='c'/> The bars are "
            f"enormous by comparison, and they alternate in sign. One percent more wealth at sixty-five moves it by "
            f"{say_num(eff[-1], 1)}; one percent more wealth at sixty, by {say_num(eff[-2], 1)}. The efficient "
            "estimate is reading tiny differences between facts that move almost together, the line from the "
            "Play it, and amplifying them."
        ) as vo:
            self.play(FadeIn(ax), Create(zero), FadeIn(key), FadeIn(tag))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN if v >= 0 else UP) for b, v in zip(bars, eff)],
                                  lag_ratio=0.08), FadeIn(labs), FadeIn(side[0]), run_time=2.5)
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Indicate(bars[-1], color=WHITE, scale_factor=1.05), Indicate(bars[-2], color=WHITE,
                                                                                    scale_factor=1.05))
        self.clear_scene()

    def fragile(self):
        F = load("fragile")
        L = load("lifecycle")
        e = F["efficient"]
        tag = island_tag(r"simulated: \ the Island's households", corner=DR, font_size=16)
        with self.voiceover(
            "So test it. <bookmark mark='a'/> Suppose the survey overstated every household's wealth by one "
            "percent, a tiny error by the standards of any real survey. <bookmark mark='b'/> Adding up the pink "
            f"bars, the matrix predicts that caution's estimate moves by {say_num(e['pred'][1], 2)}. "
            f"<bookmark mark='c'/> Estimating the whole model again, it moves by {say_num(e['actual'][1], 2)}: the matrix "
            "was right, and it took no new estimation to know. <bookmark mark='d'/> That shift is "
            f"{abs(e['actual'][1]) / L['se'][1]:.0f} standard errors. <bookmark mark='e'/> A standard error "
            "measures how much the estimate would vary with a new sample from the same world. It says nothing "
            "about an assumption that is slightly wrong. The sensitivity matrix shows which assumptions matter, "
            "and a careful paper reports it beside the estimates."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.magnifier(1.2), B.say_(r"test it", E.ACCENT, 110), buff=0.9), r"what if one fact is a little off?", E.ACCENT),
                B.Panel(B.row(B.pic("clipboard", 2.3), B.say_(r"$+1\%$", DATA, 170), buff=1.0), r"a survey overstates wealth by one percent", DATA),
                B.Panel(B.row(B.table_(w=2.8, h=1.9), B.arrow(), B.say_(rf"${e['pred'][1]:+.2f}$", CAUTION, 150), buff=0.8), r"the matrix predicts: caution moves", CAUTION),
                B.Panel(B.row(D.laptop(2.8), B.arrow(), B.say_(rf"${e['actual'][1]:+.2f}$", CAUTION, 150), buff=0.8), r"estimated all over again: it was right", GAIN),
                B.Panel(B.row(B.say_(rf"{abs(e['actual'][1]) / L['se'][1]:.0f}", ERR, 230), buff=1), r"standard errors, from a tiny slip", ERR),
                B.Panel(B.row(B.named(B.pic("dice", 1.9), r"a new sample: in the standard error", GREY_A, 40), B.named(B.pic("chain_break", 1.9), r"a wrong assumption: not in it", ERR, 40), buff=1.2), r"so show the matrix beside the estimates", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
