from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ35.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ testing Ricardo in the fields", r"Can we see comparative advantage directly?",
             "Chapter fifteen. Frontier: testing Ricardo in the fields.",
             lit={2002: r"Eaton and Kortum", 2012: r"Costinot and Donaldson"}, scale=("world",),
             horizon=("a year", "a decade"))
        self.fields()
        self.questions()

    def fields(self):
        CD = tables.COSTINOT_DONALDSON_2012.data
        cards = point_cards([
            (r"the problem", r"productivity is seen \\ only in goods \\ a country makes: \\ the rest are \\ "
                             r"counterfactual", WHITE, "eye_crossed"),
            (r"the agronomists' answer", rf"an FAO model predicts \\ the yield of {CD['crops']} crops \\ on "
                                        rf"{CD['parcels'] / 1e6:.1f} million plots \\ in {CD['countries']} countries, "
                                        r"\\ grown or not", GAIN, "wheat"),
            (r"the test", rf"log output on \\ predicted output: \\ slope {CD['slope']:.2f}, \\ precisely estimated",
             CAPITAL, "scatter"),
        ], width=12.6, cols=3, font_size=20, fill=5.3).move_to(DOWN * 0.1)
        head = label(r"Costinot and Donaldson (2012): \ Ricardo, \ seen directly", font_size=28,
                     color=E.ACCENT).to_edge(UP, buff=0.5)
        tag = published_tag(r"Costinot and Donaldson, \ \emph{AER P\&P} 102(3) (2012)", corner=DR, font_size=12)
        with self.voiceover(
            "Ricardo's theory is about productivity in goods a country does not make, which is why it is hard to "
            "test. <bookmark mark='a'/> You see how good Portugal is at wine, but not how good it would be at cloth "
            "if it tried. <bookmark mark='b'/> In agriculture, Arnaud Costinot and Dave Donaldson found a way "
            "round it. Agronomists at the Food and Agriculture Organization model how much of each crop any plot of "
            f"land could yield, given its soil and climate, whether or not the crop is grown there: "
            f"{CD['crops']} crops, {CD['parcels'] / 1e6:.1f} million plots, {CD['countries']} countries. "
            "<bookmark mark='c'/> Feed those productivities into a Ricardian model, predict what each country "
            f"should grow, and compare with what it does grow: the slope is {CD['slope']:.2f}, far from one but "
            "clearly positive. Comparative advantage, measured where it can be, has real explanatory power."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for mk, c in zip("abc", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def questions(self):
        tag = published_tag(r"Eaton and Kortum, \ \emph{Econometrica} 70(5) (2002); \ Costinot and "
                            r"Rodr\'iguez-Clare (2014)", corner=DR, font_size=16)
        with self.voiceover(
            "The open questions. <bookmark mark='a'/> In 2002 Jonathan Eaton and Samuel Kortum turned Ricardo into "
            "a model of many countries, each drawing its productivity in each good at random; it is the engine of "
            "Part thirty-six. <bookmark mark='b'/> How large the gains are once there are many sectors and goods "
            "traded as inputs. <bookmark mark='c'/> How fast comparative advantage changes, and whether policy can "
            "change it, the question of industrial policy in Part sixty-six. <bookmark mark='d'/> Who inside a "
            "country gains, and how long adjustment takes. <bookmark mark='e'/> And trade in services and in tasks, "
            "which the old theories were not built for."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.6), label("?", font_size=190, color=E.ACCENT), buff=0.8), r"the open questions", E.ACCENT),
                B.Panel(B.row(B.pic("dice", 2.2), D.world_map(4.4, color=GREY_C), buff=0.9), r"Eaton and Kortum, 2002: productivity drawn at random", WINE),
                B.Panel(B.row(D.gear(0.75), B.arrow(), D.engine(1.7), B.arrow(), D.car(2.4), buff=0.6), r"how large, when parts are traded too?", GAIN),
                B.Panel(B.row(D.capitol(2.2), B.arrow(), D.factory(2.4), label("?", font_size=150, color=E.ACCENT), buff=0.7), r"can policy change what a country is good at?", TARIFF),
                B.Panel(B.row(D.person(2.2, color=GAIN), D.person(2.2, color=CRISIS), B.pic("hourglass", 2.0), buff=0.9), r"who gains inside, and how long does it take?", CRISIS),
                B.Panel(B.row(D.headset(1.7), D.laptop(2.4), D.calculator(1.4), buff=0.9), r"and what of services, and single tasks?", CALM),
            ], tag=tag)
        self.clear_scene()
