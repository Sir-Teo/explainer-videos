from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ30.common import *  # noqa: F403


class Evidence(VoiceoverScene):
    def construct(self):
        card(self, 2, r"The evidence on price setting", r"How do firms actually set their prices?", "Chapter two. "
             "The evidence on price setting.", lit={1986: r"Cecchetti", 1998: r"Blinder and coauthors"},
             scale=("firm",), horizon=("a month", "a year"))
        self.surveys()
        self.spread()
        self.facts()

    def surveys(self):
        tag = published_tag(r"Cecchetti, \ \emph{J.\ Econometrics} 31(3) (1986); \ Blinder, \ Canetti, \ Lebow and "
                            r"Rudd, \ \emph{Asking About Prices} (1998)", corner=DR, font_size=16)
        with self.voiceover(
            "There are three ways to find out how prices are set. <bookmark mark='a'/> Follow one product for "
            "decades. Stephen Cecchetti followed the newsstand prices of American magazines, and found they "
            "changed rarely, and more often when inflation was high. <bookmark mark='b'/> Ask. Alan Blinder and "
            "his coauthors interviewed the price setters of two hundred American firms in the 1990s: the median "
            "firm changed its price about once a year. <bookmark mark='c'/> The explanation they rated highest was "
            "coordination: nobody wants to raise prices first. Contracts with customers, written or understood, "
            "also ranked high. "
            "<bookmark mark='d'/> Or read the records, as Bils, Klenow, Nakamura and Steinsson did. "
            "<bookmark mark='e'/> All three agree. Many prices stay fixed for months, even though some change every "
            "week."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.magnifier(1.3), D.price_tag("$ ?", 2.6), buff=0.9), r"three ways to find out how prices are set", E.ACCENT),
                B.Panel(B.row(D.newspaper(2.4), D.price_tag("$", 1.9), B.pic("hourglass", 2.0), buff=0.8), r"1. follow one thing: magazines rarely changed price", STICKY),
                B.Panel(B.row(B.pic("speech", 2.0), D.factory(2.2), B.say_(r"once a year", STICKY, 100), buff=0.7), r"2. ask: 200 firms, and the median answer", STICKY),
                B.Panel(B.row(*[D.shop(1.7) for _ in range(3)], B.bubble(r"you first", PRICE, 62), buff=0.5), r"why? nobody wants to raise prices first", PRICE),
                B.Panel(B.row(B.pic("clipboard", 2.4), D.cart(2.2), buff=1.0), r"3. read the records", FLEX),
                B.Panel(B.row(B.named(B.many(lambda j: D.price_tag("$", 1.0), 6, 3, 0.2), r"fixed for months", STICKY, 46), B.named(B.pic("repeat", 1.7), r"changed every week", FLEX, 46), buff=1.8), r"all three agree: many stick, some don't (schematic)", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def spread(self):
        S = load("sticky")
        t = np.array(S["t"])
        k = (t >= 1985) & (t < 2020)
        ax = plane([1985, 2020], [-4, 8], center=LEFT * 1.6 + DOWN * 0.3, x_length=8.8, y_length=4.8,
                   xticks=[1985, 1995, 2005, 2015], yticks=[-4, 0, 4, 8], ylabel=r"inflation over 12 months, \ \%",
                   xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=15)
        zero = seg(ax, 1985, 0, 2020, 0, GREY_D, 1.5)
        flex = path(ax, t[k], np.clip(np.array(S["flex"])[k], -4, 8), FLEX, 2.2, smooth=False)
        stk = path(ax, t[k], np.clip(np.array(S["sticky"])[k], -4, 8), STICKY, 3, smooth=False)
        side = VGroup(
            label(r"1985--2019", font_size=21, color=E.ACCENT),
            label(rf"flexible prices: \\ s.d.\ {S['sd_flex']:.1f} points", font_size=20, color=FLEX),
            label(rf"sticky prices: \\ s.d.\ {S['sd_sticky']:.1f} points", font_size=20, color=STICKY),
            label(r"a sticky price must \\ look ahead: \ it will be \\ in force for months", font_size=20,
                  color=GREY_A),
            label(r"so sticky inflation \\ carries expectations", font_size=20, color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.35)
        tag = published_tag(r"Bryan and Meyer, \ Federal Reserve Bank of Atlanta (2010); \ data via FRED",
                            corner=DR, font_size=12)
        with self.voiceover(
            "The Atlanta Fed's two indexes show what the difference does in calmer times. "
            f"<bookmark mark='a'/> From 1985 to 2019, <bookmark mark='b'/> inflation in the flexible prices had a "
            f"standard deviation of {S['sd_flex']:.1f} points; <bookmark mark='c'/> in the sticky prices, "
            f"{S['sd_sticky']:.1f}. <bookmark mark='d'/> A price that will be in force for months has to be set "
            "with the future in mind. <bookmark mark='e'/> So sticky-price inflation carries what firms expect, "
            "and Michael Bryan and Brent Meyer found it the better guide to where inflation is heading."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(zero), FadeIn(tag), Create(flex), Create(stk), run_time=1.5)
            for mk, r_ in zip("abcde", side):
                vo.wait_until(mk)
                self.play(FadeIn(r_, shift=UP * 0.1))
        self.clear_scene()

    def facts(self):
        f = next(x for x in facts.FACTS if x.key == "sticky_prices")
        data_m = label(r"median duration: \\ 4.3 months with sales, \\ 8--11 without", font_size=18, color=WHITE)
        theory_m = label(r"menu costs, \ contracts, \\ coordination: \\ chapter three", font_size=18, color=PRICE)
        agora_m = label(r"the Island: \ a price \\ lasts 9 months \\ on average (Calvo)", font_size=18,
                        color=E.AGORA)
        fc = fact_card(tex_safe(f.statement), columns=((r"the data", data_m), (r"the theory", theory_m),
                                                         (r"Agora", agora_m)), width=12.4, font_size=22,
                       colors=(WHITE, PRICE, None)).move_to(UP * 0.3)
        tag = published_tag(r"Bils and Klenow (2004); \ Nakamura and Steinsson (2008); \ the Island", corner=DR,
                            font_size=12)
        with self.voiceover(
            "That is one of the series' facts. <bookmark mark='a'/> In the data, the median price lasts four point "
            "three months counting sales, eight to eleven without. <bookmark mark='b'/> The theory of why comes "
            "next. <bookmark mark='c'/> And the Island's prices, from chapter five on, last nine months on average, "
            "the calibration in Jordi Galí's textbook, between the two."
        ) as vo:
            self.play(FadeIn(fc.card), FadeIn(fc[1][0]), *[FadeIn(c[:2]) for c in fc.cols], FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(fc.cols[0][2:]))
            vo.wait_until("b")
            self.play(FadeIn(fc.cols[1][2:]))
            vo.wait_until("c")
            self.play(FadeIn(fc.cols[2][2:]))
        self.clear_scene()
