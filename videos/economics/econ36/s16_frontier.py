from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ36.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 14, r"Frontier: \ market power, \ services, \ time", r"What do the models still leave out?",
             "Chapter fourteen. Frontier: market power, services, time.",
             lit={2019: r"markups and trade", 2023: r"Boehm et al."}, scale=("firm", "world"),
             horizon=("a year", "a decade"))
        self.questions()
        self.gains()

    def questions(self):
        tag = published_tag(tables.BOEHM_2023.tag + r"; \ Autor, \ Dorn and Hanson (2013)", corner=DR, font_size=16)
        with self.voiceover(
            "The frontier. <bookmark mark='a'/> Market power: when trade is dominated by a few large firms, how much "
            "of its gain goes into markups rather than lower prices? <bookmark mark='b'/> Services: the fastest-"
            "growing kind of trade, from software to tourism, and the hardest to measure. <bookmark mark='c'/> "
            "Time: an elasticity of one in the first year and two after a decade, so which governs the gains, and "
            "how should a counterfactual handle the path between? <bookmark mark='d'/> Adjustment: why the places "
            "hit by the China shock were still worse off a decade later. <bookmark mark='e'/> And geography: why "
            "economic activity clusters in a few places at all, the subject of the next part."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.3), label("?", font_size=190, color=E.ACCENT), buff=1.0), r"the frontier", E.ACCENT),
                B.Panel(B.row(D.factory(2.6), D.price_tag("$ up", 1.9), B.coins(5, 1.7), buff=0.9), r"big firms: how much of the gain is markup?", FIRM),
                B.Panel(B.row(D.laptop(2.4), D.headset(1.7), D.plane(2.6), label("?", font_size=160, color=E.ACCENT), buff=0.8), r"services: fastest growing, and hardest to measure", ARCH),
                B.Panel(B.bars([(1, r"1", r"the first year", GREY_B), (2, r"2", r"after a decade", GAIN)], width=1.8, buff=2.8), r"the elasticity grows. so which one counts?", GAIN),
                B.Panel(B.row(B.crossed(D.factory(2.1)), B.pic("hourglass", 1.8), D.house(1.7), label("?", font_size=160, color=E.ACCENT), buff=0.8), r"why were hit towns still worse off ten years on?", CHINA),
                B.Panel(B.row(B.city(3.6), D.wheat(2.2), buff=1.0), r"and why does it all cluster? the next part", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def gains(self):
        G = load("gains_int")
        regs = ("USA", "CHN", "JPN", "DEU", "GBR", "MEX")
        names = {"USA": "America", "CHN": "China", "JPN": "Japan", "DEU": "Germany", "GBR": "Britain",
                 "MEX": "Mexico"}
        idx = [G["regions"].index(r) for r in regs]
        bars = VGroup()
        for k, i in enumerate(idx):
            x = -5.0 + 1.75 * k
            h1, h2 = G["one"][i] * 18, G["inter"][i] * 18
            b1 = Rectangle(width=0.6, height=h1, stroke_width=0, fill_color=GREY_B, fill_opacity=0.8).move_to(
                np.array([x - 0.33, -2.3 + h1 / 2, 0]))
            b2 = Rectangle(width=0.6, height=h2, stroke_width=0, fill_color=GAIN, fill_opacity=0.9).move_to(
                np.array([x + 0.33, -2.3 + h2 / 2, 0]))
            bars.add(VGroup(b1, label(f"{100 * G['one'][i]:.1f}", font_size=15, color=GREY_A).next_to(b1, UP,
                                                                                                    buff=0.05),
                            b2, label(f"{100 * G['inter'][i]:.1f}", font_size=15, color=GAIN).next_to(b2, UP,
                                                                                                    buff=0.05),
                            label(names[regs[k]], font_size=16, color=WHITE).move_to(np.array([x, -2.7, 0]))))
        eq = MathTex(r"1 - \lambda^{1/\theta} \quad \to \quad 1 - \lambda^{1/(\theta(1-\beta))}", font_size=34).to_edge(
            UP, buff=0.4)
        keys = label(rf"percent of real income lost in autarky: \ grey, \ one sector; \ green, \ with a share "
                     rf"$\beta$ = {G['beta']:.1f} of costs in traded inputs", font_size=17, color=GREY_A).next_to(
            eq, DOWN, buff=0.25)
        foot = label(rf"Costinot and Rodr\'iguez-Clare (2018): \\ for America, \ {G['crc_lo']} to {G['crc_hi']}\% "
                     r"of GDP", font_size=18, color=E.ACCENT).move_to(LEFT * 3.6 + UP * 0.9)
        tag = published_tag(r"CEPII 2019 flows; \ Costinot and Rodr\'iguez-Clare (2014, \ 2018)", corner=DR,
                            font_size=11)
        with self.voiceover(
            "One frontier is how large the gains from trade really are. Part thirty-five's formula gave America about "
            f"{100 * G['one'][idx[0]]:.1f} percent of real income. <bookmark mark='a'/> But that formula assumes "
            "one sector and no traded inputs. When firms import parts to make goods that are themselves traded, a "
            "fall in trade costs compounds through the chain: with half of costs in traded inputs, the exponent "
            f"doubles, and America's gain rises to {100 * G['inter'][idx[0]]:.1f} percent, Germany's to "
            f"{100 * G['inter'][idx[3]]:.0f}. <bookmark mark='b'/> Arnaud Costinot and Andrés Rodríguez-Clare showed "
            "how many sectors, intermediate goods and other features change the answer; their later estimates put "
            f"America's gains between {G['crc_lo']} and {G['crc_hi']} percent of GDP. The same simple formula, with "
            "the economy's structure added, gives answers several times larger."
        ) as vo:
            self.play(Write(eq), FadeIn(keys), FadeIn(tag), *[FadeIn(b_[4]) for b_ in bars],
                      LaggedStart(*[FadeIn(b_[:2]) for b_ in bars], lag_ratio=0.15), run_time=2.0)
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b_[2:4], shift=UP * 0.1) for b_ in bars], lag_ratio=0.15), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(foot))
        self.clear_scene()
