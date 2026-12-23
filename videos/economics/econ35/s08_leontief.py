from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ35.common import *  # noqa: F403


class Leontief(VoiceoverScene):
    def construct(self):
        card(self, 7, r"Leontief's paradox \ and the missing trade", r"Does America export capital-intensive goods?",
             "Chapter seven. Leontief's paradox, and the missing trade.",
             lit={1953: r"Leontief", 1980: r"Leamer", 1995: r"Trefler"}, scale=("nation", "world"),
             horizon=("a year",))
        self.table()
        self.answers()
        self.missing()

    def table(self):
        L = load("leontief")
        tag = published_tag(r"Leontief, \ \emph{Proc.\ American Philosophical Society} 97(4) (1953)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "The first serious test of Heckscher and Ohlin came in 1953, from Wassily Leontief, who had built the "
            "input-output table of Part three. <bookmark mark='a'/> He asked how much capital and labour it would "
            "take to make a million dollars of America's exports, counting everything that goes into them, and a "
            "million dollars of the goods America imported, if America had to make them itself. "
            "<bookmark mark='b'/> Per worker-year, the exports needed about fourteen thousand dollars of capital; "
            "the import replacements about eighteen thousand. <bookmark mark='c'/> The richest country in capital "
            "in the world, in 1947, was exporting labour-intensive goods and importing capital-intensive ones. The "
            "opposite of the theory."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.table_(3.2, 2.2), label(r"1953", font_size=140), buff=0.9), r"Wassily Leontief puts it to the test", E.ACCENT),
                B.Panel(B.row(B.named(B.row(D.parcel(1.8), B.arrow(1.4), buff=0.3), r"\$1 million of exports", USA, 42), B.named(B.row(B.arrow(1.4).flip(), D.parcel(1.8), buff=0.3), r"\$1 million of imports, made at home", TARIFF, 42), buff=1.2), r"what capital and labour goes into each?", E.ACCENT),
                B.Panel(B.bars([(L["k_exports"], rf"\${L['k_exports']:,.0f}".replace(",", "{,}"), r"exports", USA), (L["k_imports"], rf"\${L['k_imports']:,.0f}".replace(",", "{,}"), r"what it imported", TARIFF)], width=1.8, buff=2.8), r"capital for each worker-year", CAPITAL),
                B.Panel(B.row(B.crossed(D.book(2.6)), B.say_(r"the opposite", CRISIS, 100), buff=0.9), r"rich in capital, and exporting labour", CRISIS),
            ], tag=tag)
        self.clear_scene()

    def answers(self):
        cards = point_cards([
            (r"skills", r"American workers \\ were more skilled: \\ count human capital, \\ and exports look \\ "
                        r"skill-intensive", LABOUR, "mortarboard"),
            (r"land and resources", r"many imports \\ were minerals \\ and crops that need \\ what America lacked",
             LAND, "field"),
            (r"technology", r"Leontief's own answer: \\ American labour \\ was more productive, \\ so effectively "
                            r"\\ abundant", ISLAND, "gear"),
            (r"the wrong test", r"Leamer (1980): \\ with unbalanced trade, \\ compare production \\ with consumption; "
                                r"\\ then America is \\ capital-abundant", CAPITAL, "!ruler"),
        ], width=12.8, cols=4, font_size=19, fill=5.3).move_to(DOWN * 0.1)
        head = label(r"a paradox with four answers", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.6)
        tag = published_tag(r"Leontief (1953, 1956); \ Leamer, \ \emph{JPE} 88(3) (1980)", corner=DR, font_size=12)
        with self.voiceover(
            "The paradox drew answers for decades. <bookmark mark='a'/> American workers were more skilled than "
            "most; count their skill as a kind of capital, and the exports look intensive in it. "
            "<bookmark mark='b'/> Many imports were raw materials that need land, mines or climate America lacked. "
            "<bookmark mark='c'/> Leontief's own answer was that American workers were so productive that, counted "
            "in efficiency units, labour was America's abundant factor. <bookmark mark='d'/> And in 1980 Edward "
            "Leamer showed that with unbalanced trade, as America's was in 1947, Leontief's comparison is the wrong "
            "test; the right one, comparing what the country produces with what it consumes, shows America "
            "abundant in capital after all."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def missing(self):
        L = load("leontief")
        ax = plane([-3.5, 5], [-3.5, 5], center=LEFT * 2.2 + DOWN * 0.3, x_length=5.2, y_length=5.2,
                   xticks=[-2, 0, 2, 4], yticks=[-2, 0, 2, 4], xlabel=r"predicted by endowments",
                   ylabel=r"measured in trade", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=13)
        diag = seg(ax, -3.5, -3.5, 5, 5, GREY_B, 1.5, dashed=True)
        pts = VGroup(*[Dot(ax.ax.c2p(x, y), radius=0.045, color=CAPITAL if f == "capital" else
                           (LAND if f in ("cropland", "pasture") else LABOUR))
                       for x, y, f in zip(L["predicted"], L["measured"], L["factor"])
                       if -3.5 <= x <= 5 and -3.5 <= y <= 5])
        side = VGroup(
            label(rf"{L['n_countries']} countries, \ {L['n_factors']} factors, \ 1983", font_size=19, color=WHITE),
            flush(r"the theory: \ every point \\ on the dashed line", font_size=19, color=GREY_B),
            flush(rf"right sign: \ {100 * L['sign_test']:.0f}\% \\ (a coin would get 50\%)", font_size=19,
                  color=TARIFF),
            flush(rf"measured variance: \\ {L['variance_ratio']:.3f} of predicted \\ "
                  rf"(Trefler: {L['paper_variance']:.3f})",
                  font_size=19, color=CAPITAL),
            flush(r"the missing trade: \\ fixed by productivity \\ differences and home bias", font_size=18,
                  color=GAIN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        tag = data_tag(r"Trefler, \ \emph{AER} 85(5) (1995): \ his data, \ this film's computation", corner=DR,
                       font_size=12)
        with self.voiceover(
            "The modern test uses every factor and every country at once. <bookmark mark='a'/> In 1995 Daniel "
            "Trefler took thirty-three countries and nine factors, kinds of labour, capital and land, in 1983. "
            "For each, the theory predicts how much of the factor a country's trade should carry, from how much of "
            "it the country has compared with its share of world spending. <bookmark mark='b'/> If the theory held, "
            "every point would sit on the dashed line. <bookmark mark='c'/> Instead, recomputed here from Trefler's "
            f"own data, the measured content has the right sign {100 * L['sign_test']:.0f} percent of the time, "
            "no better than a coin. <bookmark mark='d'/> And the points lie almost flat: the measured factor content "
            f"has about {1 / L['variance_ratio']:.0f} times less variance than the prediction. Trefler called it "
            "the case of the "
            "missing trade. <bookmark mark='e'/> His remedy, and Donald Davis and David Weinstein's after him, was "
            "to let technology differ across countries, as Ricardo had, and to let people prefer goods made at "
            "home. With both, the theory fits far better. Ricardo and Heckscher and Ohlin are not rivals: real "
            "trade needs both."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.004), run_time=2.0)
            vo.wait_until("b")
            self.play(Create(diag), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()
