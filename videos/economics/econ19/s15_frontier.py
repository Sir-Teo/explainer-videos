from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ19.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 13, r"Frontier: \ deep roots and persistence", r"Does the distant past still decide which countries "
             r"are rich, \ and how would we know?", "Chapter thirteen. Frontier: deep roots and persistence.",
             lit={2009: r"Spolaore and Wacziarg", 2013: r"Ashraf and Galor", 2019: r"Kelly"},
             scale=("nation", "world"), horizon=("a century",))
        self.roots()
        self.noise()
        self.open_q()

    def roots(self):
        tag = published_tag(r"Comin, Easterly and Gong, AEJ Macro 2(3) (2010); \ Spolaore and Wacziarg, QJE 124(2) "
                            r"(2009); \ Ashraf and Galor, AER 103(1) (2013)", corner=DR, font_size=11)
        with self.voiceover(
            "The frontier asks how deep the roots of the escape go. <bookmark mark='a'/> If it spread out from "
            "north-western Europe, who caught it first, and why? <bookmark mark='b'/> Diego Comin, William Easterly "
            "and Erick Gong found that the technologies a region used in 1500, and even in 1000 BC, predict its "
            "income today. <bookmark mark='c'/> Enrico Spolaore and Romain Wacziarg found that populations more "
            "distant in ancestry from the leaders adopted new ideas later, and read it as a barrier of language and "
            "custom to the spread of know-how, not as anything in the genes themselves. <bookmark mark='d'/> "
            "Quamrul Ashraf and Oded Galor went further, relating a country's genetic diversity to its income. "
            "<bookmark mark='e'/> That paper was sharply criticized by anthropologists and geneticists for what such "
            "data can and cannot mean."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("hourglass", 2.4), D.magnifier(1.2), buff=0.9), r"how deep do the roots go?", E.ACCENT),
                B.Panel(B.row(D.world_map(5.4, color=GREY_C), label("?", font_size=170, color=E.ACCENT), buff=0.7), r"who caught it first, and why?", UK),
                B.Panel(B.row(B.named(D.wrench(1.7), r"tools, 1000 BC and 1500", TECH, 44), B.arrow(), B.named(B.coins(6, 1.9), r"income today", GDP, 44), buff=1.1), r"Comin, Easterly and Gong: one predicts the other", TECH),
                B.Panel(B.row(B.pic("light_bulb", 1.6), B.arrow(), B.pic("speech", 1.7), B.arrow(), B.pic("hourglass", 1.7), buff=0.7), r"distance slows ideas: language and custom, not genes", EDU),
                B.Panel(B.row(B.pic("scatter", 2.4), B.say_(r"diversity, income", GREY_A, 90), buff=0.9), r"Ashraf and Galor went further", GREY_A),
                B.Panel(B.row(B.people(4, DEATH, 1.3), B.bubble(r"the data can't say that", DEATH, 58), buff=0.5), r"sharply criticized, by anthropologists and geneticists", DEATH),
            ], tag=tag)
        self.clear_scene()

    def noise(self):
        nz = load("noise")
        bars = plane([-0.6, 1.6], [0, 0.7], center=LEFT * 3.0 + DOWN * 0.5, x_length=5.0, y_length=4.4,
                     yticks=[0, 0.05, 0.2, 0.4, 0.6], ylabel=r"share called significant", font_size=17,
                     yfmt=lambda v: f"{v:g}")
        vals = [(nz["independent"]["reject"], r"no spatial \\ pattern", GREY_B),
                (nz["smooth"]["reject"], r"smooth \\ patterns", DEATH)]
        bg = VGroup()
        for k, (v, name, c) in enumerate(vals):
            r = Polygon(bars.ax.c2p(k - 0.3, 0), bars.ax.c2p(k + 0.3, 0), bars.ax.c2p(k + 0.3, v), bars.ax.c2p(k - 0.3, v),
                        stroke_width=0, fill_color=c, fill_opacity=0.85)
            bg.add(VGroup(r, label(rf"{100 * v:.0f}\%", font_size=22, color=WHITE).next_to(r, UP, buff=0.08),
                          label(name, font_size=18, color=GREY_A).next_to(bars.ax.c2p(k, 0), DOWN, buff=0.12)))
        five = DashedLine(bars.ax.c2p(-0.6, 0.05), bars.ax.c2p(1.6, 0.05), color=E.ACCENT, stroke_width=2)
        rows = VGroup(
            flush(r"Morgan Kelly, \ 2019: \ many persistence studies regress \\ one map on another", font_size=21),
            label(rf"Agora: \ {nz['n_sites']} places, \ two unrelated random maps, \ {nz['reps']} times", font_size=21,
                  color=GREY_A),
            label(rf"with no pattern, \ {100 * nz['independent']['reject']:.0f}\% look significant, \ as they should",
                  font_size=21, color=GREY_B),
            label(rf"with smooth patterns, \ {100 * nz['smooth']['reject']:.0f}\% do", font_size=22, color=DEATH),
            flush(r"nearby places are not independent evidence: \\ standard errors must allow for space", font_size=21,
                  color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35).shift(UP * 0.4)
        for r in rows:
            if r.width > 6.4:
                r.width = 6.4
        tag = agora_tag(corner=DR, font_size=14)
        with self.voiceover(
            "There is also a warning about method. <bookmark mark='a'/> Morgan Kelly noticed that many persistence "
            "studies regress one map on another: a medieval pattern against a modern one. Nearby places resemble "
            "each other, in both. <bookmark mark='b'/> Agora shows what that does. Take "
            f"{nz['n_sites']} places, draw two random maps that have nothing to do with each other, regress one on "
            f"the other, and repeat {nz['reps']} times. <bookmark mark='c'/> If the maps have no spatial pattern, "
            f"about {100 * nz['independent']['reject']:.0f} percent of the regressions look significant, as they "
            "should. <bookmark mark='d'/> If each map varies smoothly over space, like most real ones, about "
            f"{100 * nz['smooth']['reject']:.0f} percent do. <bookmark mark='e'/> Nearby places are not independent "
            "pieces of evidence, and standard errors that pretend they are can find deep roots in pure noise."
        ) as vo:
            self.play(FadeIn(bars), Create(five), FadeIn(rows[0]), FadeIn(tag))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(bg[0], shift=UP * 0.1), FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(bg[1], shift=UP * 0.1), FadeIn(rows[3]))
            vo.wait_until("e")
            self.play(FadeIn(rows[4]))
        self.clear_scene()

    def open_q(self):
        with self.voiceover(
            "Some questions remain open. <bookmark mark='a'/> Was the escape inevitable once ideas could spread, or "
            "an accident of one island? <bookmark mark='b'/> How much did empire, slavery and colonial trade "
            "contribute to it? <bookmark mark='c'/> Can poor countries repeat it faster today, and with what? Part "
            "forty-six takes that up. <bookmark mark='d'/> And if more people meant more ideas, what happens to "
            "growth when populations begin to shrink?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.6), label("?", font_size=190, color=E.ACCENT), buff=0.8), r"still open", E.ACCENT),
                B.Panel(B.row(B.named(B.arrow(2.6, GDP), r"inevitable?", GDP, 50), label(r"or", font_size=60), B.named(B.pic("dice", 1.8), r"an accident?", GREY_A, 50), buff=1.4), r"was the escape bound to come?", E.ACCENT),
                B.Panel(B.row(D.world_map(4.6, color=GREY_C), B.pic("chain_break", 2.2), buff=0.9), r"how much came from empire, slavery and colonial trade?", DEATH),
                B.Panel(B.row(D.factory(2.2), B.arrow(), D.laptop(2.4), label("?", font_size=160, color=E.ACCENT), buff=0.8), r"can poor countries do it faster now? Part 46", IN),
                B.Panel(B.row(B.named(B.people(8, POP, 0.9, 4), r"now", GREY_A, 44), B.arrow(), B.named(B.people(3, POP, 0.9, 3), r"later", GREY_A, 44), B.pic("light_bulb", 1.5), label("?", font_size=130, color=E.ACCENT), buff=0.6), r"fewer people: fewer ideas?", POP),
            ])
        self.clear_scene()
