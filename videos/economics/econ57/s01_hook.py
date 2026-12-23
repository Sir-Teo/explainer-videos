from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ57.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.two_scorecards()
        self.question()
        self.title()

    def two_scorecards(self):
        sam = history_card(1966, r"Paul Samuelson, \ in \emph{Newsweek}", r"`Wall Street indexes predicted nine out "
                           r"of the last five recessions'", color=NOW, width=6.0, font_size=21, pic="newspaper")
        sam.to_edge(UP, buff=0.5).to_edge(LEFT, buff=0.5)
        alarms = VGroup(*[Circle(radius=0.18, stroke_color=NOW, stroke_width=2.5, fill_color=NOW,
                                 fill_opacity=0.25 if k >= 5 else 0.9) for k in range(9)]).arrange(RIGHT, buff=0.12)
        alarms.next_to(sam, DOWN, buff=0.4)
        al_l = label(r"nine alarms; \ five recessions", font_size=19, color=NOW).next_to(alarms, DOWN, buff=0.15)
        # 153 recessions: lit as forecasters saw them coming
        cells = VGroup(*[Square(side_length=0.2, stroke_width=0.8, stroke_color=GREY_D, fill_color=GREY_D,
                                fill_opacity=0.25) for _ in range(153)]).arrange_in_grid(9, 17, buff=0.06)
        cells.to_edge(RIGHT, buff=0.6).shift(DOWN * 0.6)
        ajl = history_card(2018, r"An, \ Jalles and Loungani", r"153 recessions in 63 countries, \ 1992--2014: \ how "
                           r"many did forecasters see coming?", color=SPF, width=6.0, font_size=21, pic="world")
        ajl.to_edge(UP, buff=0.5).to_edge(RIGHT, buff=0.5)
        cells.next_to(ajl, DOWN, buff=0.45)
        lab_a = label(r"by April of the year before: \ 5", font_size=20, color=EST).next_to(cells, DOWN, buff=0.25)
        lab_b = label(r"by October of the year itself: \ 118", font_size=20, color=SPF).next_to(lab_a, DOWN,
                                                                                               buff=0.15)
        tag = published_tag(r"Samuelson, \ Newsweek, \ 19 September 1966; \ An, \ Jalles and Loungani, \ "
                            r"International Finance 21(2) (2018)", corner=DL, font_size=12)
        with self.voiceover(
            "Two scorecards. <bookmark mark='a'/> In 1966 Paul Samuelson joked that the stock market had predicted "
            "nine of the last five recessions: too many alarms. <bookmark mark='b'/> Economists err the other way. "
            "Zidong An, João Tovar Jalles and Prakash Loungani took the forecasts made for 63 countries between "
            "1992 and 2014, and found 153 recessions, years in which output fell. <bookmark mark='c'/> In April of "
            "the year before, forecasters expected a fall in five of them. <bookmark mark='d'/> By October of the "
            "recession year itself, with the year nearly over, in 118. Recessions are mostly recognized, not "
            "forecast. This part is about how anyone reads an economy in real time: how its numbers are made and "
            "revised, how to see the present before the statistics arrive, and how to score a guess about the "
            "future."
        ) as vo:
            self.play(FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(sam, shift=UP * 0.1))
            self.play(LaggedStart(*[FadeIn(a_) for a_ in alarms], lag_ratio=0.15), FadeIn(al_l), run_time=1.6)
            vo.wait_until("b")
            self.play(FadeIn(ajl, shift=UP * 0.1), FadeIn(cells), run_time=1.5)
            vo.wait_until("c")
            self.play(*[cells[k].animate.set_fill(EST, opacity=0.95) for k in range(5)], FadeIn(lab_a))
            vo.wait_until("d")
            self.play(LaggedStart(*[cells[k].animate.set_fill(SPF, opacity=0.8) for k in range(5, 118)],
                                  lag_ratio=0.02), FadeIn(lab_b), run_time=3.0)
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "The question: what is the economy doing right now, and how good is anyone's guess about next year? "
            "<bookmark mark='a'/> How is a number like GDP made, and how much does it change later? <bookmark "
            "mark='b'/> How can anyone see this quarter before the statistics are out? <bookmark mark='c'/> Which "
            "signals warn of a recession, and how often do they cry wolf? <bookmark mark='d'/> And how should a "
            "forecast be scored, and its uncertainty told?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("gauge_face", 2.4), B.pic("clock", 1.8), label("?", font_size=180, color=E.ACCENT), buff=0.9), r"what is the economy doing now, and what will it do next?", E.ACCENT),
                B.Panel(B.row(D.newspaper(2.2), B.pic("repeat", 1.6), D.newspaper(2.2), label("?", font_size=160, color=E.ACCENT), buff=0.7), r"how is GDP made, and how much does it change later?", FIRST),
                B.Panel(B.row(B.pic("eye", 1.6), D.cart(1.8), D.factory(1.7), D.newspaper(1.8).set_opacity(0.3), buff=0.8), r"how can anyone see it before the statistics?", NOW),
                B.Panel(B.row(B.pic("bell", 2.0), D.storm(2.1), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"which signals warn, and which cry wolf?", ERR),
                B.Panel(B.row(D.trophy(1.9), D.magnifier(1.0), B.pic("dice", 1.7), buff=0.9), r"how to score a forecast, and tell its doubt?", SPF),
            ])
        self.clear_scene()

    def title(self):
        F = load("film")
        mini = plane([F["t"][0], F["t"][-1]], [0, 1], x_length=4.2, y_length=1.4)
        v = np.array(F["p"])
        v = (v - np.nanmin(v)) / (np.nanmax(v) - np.nanmin(v))
        logo = path(mini, F["t"], v, NOW, 2.2, smooth=False)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 57 \ $\cdot$ \ Reading the Economy in Real Time", font_size=34, color=E.ACCENT)
        VGroup(logo, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part fifty-seven: reading the economy in real time."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
